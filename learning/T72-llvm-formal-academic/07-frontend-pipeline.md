**[LLVM · Formal academic edition](README.md) / 07 · From tokens to a frontend / Entry 8 of 35**

**[← Previous](06-modules-and-functions.md) · [Index](README.md) · [Next →](08-lowering-expressions.md)**

---

# 07 · From tokens to a frontend

**Stage** — C · Foundation

The frontend determines the interpretation of source constructs before presenting their operations to LLVM. LLVM knows how to add two integer values. It does not know whether a name in the source language refers to a local variable, whether multiplication binds more tightly than addition, or what should happen when a program divides by zero. Those decisions belong to the language implementation.

The [runnable expression compiler](../T72-llvm/examples/expression.py) follows a small example all the way from text to LLVM IR. Its language accepts decimal integers, the parameters x and y, parentheses, unary minus and the operators +, − and *. Arithmetic wraps modulo 2^64. This intentionally small contract lets us examine the boundaries between the frontend's stages.

## Lexical analysis

Lexical analysis groups characters into tokens, preserving the information needed to relate each token to the source. For the text `x + 3 * y`, the token stream contains a name, a plus sign, an integer, a star, another name and an end marker. Each token also carries the position at which it began.

| Text | Kind | Zero-based position |
| --- | --- | ---: |
| x | name | 0 |
| + | + | 2 |
| 3 | int | 4 |
| * | * | 6 |
| y | name | 8 |
| end of input | end | 9 |

Whitespace separates tokens but is otherwise ignored in this language. The lexer matches at the current position, so it cannot silently skip an unrecognized character. For example, `x @ y` stops at the at sign. The reported column is one-based for the reader.

A token is already more useful than a raw string. The parser can distinguish the name `x` from the integer `3` without repeating character-level decisions. The example stores the original spelling too, which makes diagnostics easier.

## Parsing and precedence

The parser constructs a tree in which the precedence of the operators determines the relation among the subexpressions. Multiplication has higher precedence than addition, so the right child of the addition is a multiplication.

![Expression tree for x plus three times y](../T72-llvm/assets/07-frontend-pipeline-1.png)

The example uses precedence climbing. Each binary operator has a numeric precedence. A call to `expression(minimum)` reads an initial operand and then consumes operators whose precedence is at least the minimum. When it parses the right operand, it raises the minimum by one. This makes operators of the same precedence associate to the left.

For `x - y - 1`, the first subtraction parses its right operand with a minimum above subtraction's precedence. That recursive call reads y and stops before the second minus. The outer call builds x − y, then consumes the next minus and builds (x − y) − 1. Parentheses explicitly start a new expression and require a matching closing parenthesis.

Unary minus uses a still higher minimum. Thus `-x * y` groups as `(-x) * y`. These choices are language rules implemented by the parser. LLVM cannot recover the intended grouping if the parser gets it wrong.

## Names and semantic checks

A syntactically well-formed tree may nevertheless contain a reference to an unknown name. The example checks names during emission and accepts only x and y. A larger frontend normally resolves names in a separate semantic pass, associates each use with a declaration, and checks types before emitting IR. This separation helps report several useful errors without creating partially valid output.

The example's tree uses tuples. A binary node contains an operator and two child nodes. A name node retains its source position. Real languages often use explicit node classes and source spans covering entire expressions, allowing diagnostics to underline the relevant text.

## Running the example

From this directory, run the following with Python 3.

```sh
python3 examples/expression.py 'x + 3 * y'
```

The program writes an LLVM function named `expression`. Its first arithmetic instruction multiplies 3 by y. Its second adds x to the product. The output is text, so generating it does not require LLVM to be installed. A compatible LLVM toolchain is needed to verify or compile it.

The implementation is deliberately limited. It has no declarations, floating-point values, function calls or control flow. Those features require additional syntax and semantic rules. The next chapter follows the existing tree into SSA values and explains where control flow changes that process.

## Implementation · Tokens and parsing

The following two listings are the first part of the example. The token records preserve both spelling and position. The scanner anchors each match at the current offset, so invalid characters cannot disappear between matches.

```python
"""Compile an integer expression over x and y to LLVM IR."""
import re
import sys
from dataclasses import dataclass

@dataclass(frozen=True)
class Token:
    kind: str
    text: str
    pos: int

def tokenize(source):
    tokens = []
    pattern = re.compile(r"\s+|[0-9]+|[A-Za-z_][A-Za-z_0-9]*|[()+*\-]")
    pos = 0
    while pos < len(source):
        match = pattern.match(source, pos)
        if not match:
            raise ValueError(f"unexpected character at column {pos + 1}")
        s = match.group()
        if not s.isspace():
            kind = "int" if s.isdigit() else "name" if s[0].isalpha() or s[0] == "_" else s
            tokens.append(Token(kind, s, pos))
        pos = match.end()
    tokens.append(Token("end", "", pos))
    return tokens
```

The end token makes the end of input explicit. It also gives a position for errors such as an expression ending with a plus sign. The parser can inspect the next token without separately handling an empty list.

```python
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.i = 0

    def peek(self):
        return self.tokens[self.i]

    def take(self):
        t = self.peek()
        self.i += 1
        return t

    def expect(self, kind):
        if self.peek().kind != kind:
            raise ValueError(f"expected {kind} at column {self.peek().pos + 1}")
        return self.take()

    def expression(self, minimum=0):
        t = self.take()
        if t.kind == "int":
            n = int(t.text)
            if n >= 2**64:
                raise ValueError(f"integer out of range at column {t.pos + 1}")
            left = ("int", n)
        elif t.kind == "name":
            left = ("name", t.text, t.pos)
        elif t.kind == "-":
            left = ("neg", self.expression(30))
        elif t.kind == "(":
            left = self.expression()
            self.expect(")")
        else:
            raise ValueError(f"expected expression at column {t.pos + 1}")
        precedence = {"+": 10, "-": 10, "*": 20}
        while precedence.get(self.peek().kind, -1) >= minimum:
            op = self.take().kind
            right = self.expression(precedence[op] + 1)
            left = (op, left, right)
        return left
```

The call to expression with a minimum precedence is the key to grouping. For x + 3 * y, the outer call first reads x. It consumes plus and asks for a right operand with minimum 11. That call reads 3 and then accepts multiplication because 20 is at least 11. The multiplication's right operand is parsed with minimum 21 and contains y. When the parser reaches the end marker, it returns the multiplication to the addition.

The precedence table gives the end marker and closing parenthesis a fallback precedence of minus one. Since normal minimum values are nonnegative, these tokens end the binary-operator loop. The surrounding caller then checks whether the token is the expected closing parenthesis or end marker.

For x - y - 1, the right operand of the first subtraction is parsed with minimum 11. The next subtraction has precedence 10, so it remains for the outer call. The resulting tree groups the operations from the left. Raising the right-hand minimum is what makes this associativity explicit.

The parser constructs a tree and does not emit instructions. This separation allows the compiler to change its output representation without changing precedence rules. Chapter 08 supplies the emitter for this tree.

## Analytical synthesis

Lexical analysis, parsing and semantic checking establish distinct properties of a source program. A tree may be grammatically well formed whilst containing an unknown name, and the frontend must retain sufficient source information to explain that failure.

---

**[← Previous](06-modules-and-functions.md) · [Index](README.md) · [Next →](08-lowering-expressions.md)**
