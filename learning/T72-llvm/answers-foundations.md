# Foundation practice · Answer notes

## Lesson 01

1. With `x = 7`, multiplication gives 14 and addition gives 15.
2. `%result` has type `i32`. Its operands are `%twice` and the integer constant 1.
3. An SSA name has one definition. A second result needs a distinct name.

## Lesson 02

1. Signed comparison makes `-2 > -5` true. The function returns -2.
2. Returning `%a` always ignores the case where `%b` is larger. For 2 and 6 it would return 2.
3. The comparison is false, so the right predecessor supplies `%b`. Both values are equal.

## Lesson 03

1. The no path reaches the return without passing through the definition of `%x`.
2. The yes path returns 5 and the no path returns 7.
3. Both 0 and 7 are structurally valid incoming constants. The intended specification determines which is correct.
