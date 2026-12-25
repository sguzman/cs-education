# 07 · From tokens to a frontend

**Stage** — C · Foundation

A frontend turns source text into a representation that later stages can analyze. The process typically separates lexical analysis, parsing, semantic checks and IR generation.

```mermaid
flowchart LR
  A["Source text"] --> B["Tokens"]
  B --> C["Syntax tree"]
  C --> D["Type checking"]
  D --> E["LLVM IR"]
```

## A small expression language

Imagine a language containing integer literals, names and addition. The text `x + 3 * 2` becomes a sequence of tokens. Parsing produces a tree in which multiplication binds more tightly than addition.

```mermaid
flowchart TD
  A["add"] --> B["name x"]
  A --> C["multiply"]
  C --> D["3"]
  C --> E["2"]
```

A parser records the structure of the expression. A semantic pass checks that x is defined and that the operands have compatible types. An IR emitter then creates values for the multiplication and addition.

The constant multiplication can be folded to 6 if the language's arithmetic rules permit it. Folding may occur in the frontend or in an optimization pass. Keeping the distinction clear helps when debugging a compiler that produces an unexpected result.

## Error reporting

A frontend should preserve source locations through parsing and type checking. If x is undefined, a diagnostic tied to its source location is more useful than an error about a missing LLVM value. IR verification remains valuable as a check on the compiler implementation.

## Following a token stream

For the expression `x + 3 * 2`, a lexer can produce a name token, plus, integer, star and integer. The parser uses precedence to construct an addition whose right child is a multiplication.

A parser that instead groups the expression as `(x + 3) * 2` changes its meaning. With x equal to 4, the intended result is 10 and the other result is 14. This small difference shows why parsing establishes structure before IR generation begins.

Type checking then resolves x and verifies the arithmetic operators. The emitter receives a tree whose meaning has already been established.

## Parsing precedence

A recursive-descent parser can give multiplication tighter precedence by placing it in a lower-level parsing routine. A sum consists of products separated by plus signs. A product consists of atoms separated by multiplication signs.

```text
sum     := product ("+" product)*
product := atom ("*" atom)*
atom    := integer | name | "(" sum ")"
```

For `x + 3 * 2`, the sum parser first obtains the atom x through the product parser. It then sees the plus and requests another product. That product consumes both 3 and 2. The resulting tree has addition at the root and multiplication on the right.

Parentheses call the sum parser recursively. This lets `(x + 3) * 2` form a different tree without changing the arithmetic instructions available in LLVM. The frontend determines source grouping before emitting IR.

A parser should also retain the source span of each node. When a closing parenthesis is missing, the diagnostic can point to the relevant token instead of reporting a later failure in code generation.

## A small parser in detail

A lexer reads characters and produces tokens with kinds, values and source spans. For the text `x + 3 * 2`, the token kinds are name, plus, integer, star and integer. The parser builds a tree according to precedence.

```text
sum     := product ("+" product)*
product := atom ("*" atom)*
atom    := integer | name | "(" sum ")"
```

A sum parser first reads one product. It then consumes each plus and the following product. The product parser consumes multiplication before returning to the sum parser. As a result, the tree for the example has addition at its root and multiplication on the right.

```mermaid
flowchart TD
  A["Add"] --> B["Name x"]
  A --> C["Multiply"]
  C --> D["Integer 3"]
  C --> E["Integer 2"]
```

A simple emitter visits the children before their parent. It resolves x to its current binding, creates the multiplication result, then emits the addition. With x equal to 4, the right child produces 6 and the root produces 10.

Parsing establishes grouping. Name resolution and type checking establish whether the grouped expression is meaningful. IR generation then implements that meaning. Keeping these responsibilities distinct makes it easier to identify which stage introduced an error.

[Course index](README.md)
