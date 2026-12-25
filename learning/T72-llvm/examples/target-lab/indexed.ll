define i32 @indexed_add(ptr %base, i64 %index, i32 %extra) {
entry:
  %addr = getelementptr i32, ptr %base, i64 %index
  %value = load i32, ptr %addr, align 4
  %sum = add i32 %value, %extra
  ret i32 %sum
}
