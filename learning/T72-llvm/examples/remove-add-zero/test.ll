; RUN: opt -load-pass-plugin %plugin -passes='function(remove-add-zero),verify' -S %s | FileCheck %s

; CHECK-LABEL: define i32 @identity(
; CHECK-NOT: add i32
; CHECK: ret i32 %x
define i32 @identity(i32 %x) {
entry:
  %sum = add i32 %x, 0
  ret i32 %sum
}

; CHECK-LABEL: define i32 @two_uses(
; CHECK-NOT: add i32
; CHECK: %product = mul i32 %x, %x
; CHECK: ret i32 %product
define i32 @two_uses(i32 %x) {
entry:
  %sum = add i32 %x, 0
  %product = mul i32 %sum, %sum
  ret i32 %product
}

; CHECK-LABEL: define i32 @add_one(
; CHECK: %sum = add i32 %x, 1
; CHECK: ret i32 %sum
define i32 @add_one(i32 %x) {
entry:
  %sum = add i32 %x, 1
  ret i32 %sum
}
