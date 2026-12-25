	.text
	.file	"input.ll"
	.globl	indexed_add
	.p2align	2
	.type	indexed_add,@function
indexed_add:
	.cfi_startproc
	ldr	w8, [x0, x1, lsl #2]
	add	w0, w8, w2
	ret
.Lfunc_end0:
	.size	indexed_add, .Lfunc_end0-indexed_add
	.cfi_endproc

	.section	".note.GNU-stack","",@progbits
