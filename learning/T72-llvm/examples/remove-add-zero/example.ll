define i32 @example(i32 %x) {
entry:
  %sum = add i32 %x, 0
  %result = mul i32 %sum, 4
  ret i32 %result
}
