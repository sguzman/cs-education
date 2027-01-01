**[LLVM · Formal academic edition](README.md) / 08 · Lowering expressions and variables / Entry 9 of 35**

**[← Previous](07-frontend-pipeline.md) · [Index](README.md) · [Next →](09-frontend-diagnostics.md)**

---

# 08 · Lowering expressions and variables

**Stage** — C · Foundation

Lowering translates a representation of source constructs into one whose operations and dependencies are explicit in IR. In the [expression compiler](../T72-llvm/examples/expression.py), the parser produces a tree and the emitter produces LLVM instructions. The emitter's central operation returns the name or literal representing the value of each subtree.

## Recursive emission

The expression x + 3 * y has addition at its root, with multiplication in the right subtree. The tree's root is addition. To emit it, first obtain the left operand, then emit the right subtree. A name such as x already has an IR representation, `%x`. The multiplication needs a new instruction. Its result becomes the right operand of the addition.

```llvm
define i64 @expression(i64 %x, i64 %y) {
entry:
  %v0 = mul i64 3, %y
  %v1 = add i64 %x, %v0
  ret i64 %v1
}
```

The implementation maintains a counter to generate distinct local names. Emitting an instruction appends it to the current block and returns its name. A literal needs no instruction. A variable reference needs no instruction when the variable already denotes an SSA value.

For `(x + y) * (x - y)`, the emitter generates two independent results before multiplying them. Their order follows the traversal. For this language, the arithmetic operations have no side effects and wrap on overflow. A language with trapping arithmetic or effectful calls would require additional reasoning about evaluation order.

## The environment

The compiler maintains an environment in which source names are associated with their bindings. A binding can contain a type, a declaration location and a representation. For an immutable local, the representation may be an SSA value. For a mutable local, an initial implementation can use a stack allocation.

Suppose a source program declares x, changes x, and then reads it. The frontend can emit a store for the initial value, a load to obtain the old value, an addition, a store for the new value and a final load. The local's source-level name remains stable while its contents change.

```llvm
define i32 @increment(i32 %initial) {
entry:
  %slot = alloca i32, align 4
  store i32 %initial, ptr %slot, align 4
  %old = load i32, ptr %slot, align 4
  %next = add i32 %old, 1
  store i32 %next, ptr %slot, align 4
  %result = load i32, ptr %slot, align 4
  ret i32 %result
}
```

For a promotable local, the memory-to-register pass can replace this sequence with the addition and return. Entry-block allocations used only in suitable loads and stores are a common frontend strategy. Escaping addresses and other uses can prevent direct promotion.

## Scope and shadowing

A nested scope may introduce a binding which conceals an outer binding of the same name. An implementation can keep a stack of maps. Name lookup starts at the innermost map and proceeds outward. On leaving the scope, the compiler removes its map.

For example, an outer x might refer to `%a` while an inner x refers to `%b`. After the inner scope ends, a reference to x must again resolve to `%a`. Mutating the outer map when introducing the inner binding would lose that information. The emitted IR could still verify while computing the wrong result.

## Conditional values

The representation of a conditional expression may require distinct blocks for the two alternatives and a merge for their values. Imagine a language expression that returns x + 1 when a condition is true and x − 1 otherwise.

```llvm
define i32 @adjust(i1 %condition, i32 %x) {
entry:
  br i1 %condition, label %yes, label %no
yes:
  %up = add i32 %x, 1
  br label %join
no:
  %down = sub i32 %x, 1
  br label %join
join:
  %result = phi i32 [ %up, %yes ], [ %down, %no ]
  ret i32 %result
}
```

The phi chooses the value associated with the edge that entered the join block. If a branch itself contains a conditional, its final predecessor may be a newly created block. The emitter must record the actual block that branches to the join. It must also avoid adding a branch after a terminator when a branch already returned.

A select can represent some conditional values without branching, but the instructions producing its operands may execute before the select. If one side performs an observable action, evaluating both sides can violate source semantics.

## Verification and limits

The LLVM verifier checks structural properties such as type consistency and phi predecessors. It cannot determine whether a source name resolved to the intended binding. A useful implementation keeps source-level semantic checks separate from IR construction and preserves source locations for diagnostics.

The runnable example writes textual IR to standard output. Real frontends often use LLVM's APIs and an IR builder to manage types, insertion points and instruction construction. The same invariants still apply. Every block needs a terminator, and each SSA use must be dominated by its definition.

## Implementation · Emitting the tree

The following listing continues the parser implementation from chapter 07. It emits a function with two parameters and one return value. Its arithmetic is modulo 2^64 because the generated integer operations have no overflow flags.

```python
def compile_expression(source):
    parser = Parser(tokenize(source))
    tree = parser.expression()
    parser.expect("end")
    lines = ["define i64 @expression(i64 %x, i64 %y) {", "entry:"]
    counter = 0

    def emit(node):
        nonlocal counter
        kind = node[0]
        if kind == "int":
            return str(node[1])
        if kind == "name":
            if node[1] not in ("x", "y"):
                raise ValueError(f"unknown name {node[1]} at column {node[2] + 1}")
            return "%" + node[1]
        if kind == "neg":
            a, b, op = "0", emit(node[1]), "sub"
        else:
            a = emit(node[1])
            b = emit(node[2])
            op = {"+": "add", "-": "sub", "*": "mul"}[kind]
        name = f"%v{counter}"
        counter += 1
        lines.append(f"  {name} = {op} i64 {a}, {b}")
        return name

    result = emit(tree)
    lines.extend([f"  ret i64 {result}", "}"])
    return "\n".join(lines) + "\n"
```

The lines list begins with a function definition and an entry block label. Each recursive emit call returns an operand spelling. Integer nodes return a decimal literal. Name nodes resolve to the parameter names already declared in the function header. Unknown names are rejected before the function is printed.

For an operator node, the emitter first obtains its operands. Recursive calls may append instructions before the current instruction is emitted. The counter gives each result a distinct local name. Returning that name lets the parent use the result as an operand.

For (x + y) * (x - y), the left subtree emits an addition, the right subtree emits a subtraction and the root emits a multiplication. The resulting function is

```llvm
define i64 @expression(i64 %x, i64 %y) {
entry:
  %v0 = add i64 %x, %y
  %v1 = sub i64 %x, %y
  %v2 = mul i64 %v0, %v1
  ret i64 %v2
}
```

The order of definitions makes every temporary available before its use in this single block. With branches, textual ordering alone would be insufficient. The definition must dominate its use, and a phi's incoming values are associated with predecessor edges.

The compiler returns one complete string. This means an error encountered during recursive emission cannot leave a partial module on standard output. A larger compiler may build an in-memory module, run semantic checks before emission and write the module only after verification.

## Analytical synthesis

The environment of bindings supplies the connection between a source name and its current representation. Conditional expressions require particular care, since the blocks which produce their values must agree with the incoming edges of any merge.

---

**[← Previous](07-frontend-pipeline.md) · [Index](README.md) · [Next →](09-frontend-diagnostics.md)**
