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

if __name__ == "__main__":
    try:
        if len(sys.argv) != 2:
            raise ValueError("usage: expression.py 'x + 3 * y'")
        print(compile_expression(sys.argv[1]), end="")
    except ValueError as error:
        print(error, file=sys.stderr)
        sys.exit(1)
