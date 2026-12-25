declare i32 @transform(i32)

define i32 @combine(i32 %x) {
entry:
  %y = call i32 @transform(i32 %x)
  %sum = add i32 %y, %x
  ret i32 %sum
}
