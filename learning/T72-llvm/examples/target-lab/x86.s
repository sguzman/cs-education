	.text
	.intel_syntax noprefix
	.file	"input.ll"
	.globl	indexed_add
	.p2align	4, 0x90
	.type	indexed_add,@function
indexed_add:
	.cfi_startproc
	mov	eax, edx
	add	eax, dword ptr [rdi + 4*rsi]
	ret
.Lfunc_end0:
	.size	indexed_add, .Lfunc_end0-indexed_add
	.cfi_endproc

	.section	".note.GNU-stack","",@progbits
