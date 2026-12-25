	.text
	.intel_syntax noprefix
	.file	"input.ll"
	.globl	combine
	.p2align	4, 0x90
	.type	combine,@function
combine:
	.cfi_startproc
	push	rbx
	.cfi_def_cfa_offset 16
	.cfi_offset rbx, -16
	mov	ebx, edi
	call	transform@PLT
	add	eax, ebx
	pop	rbx
	.cfi_def_cfa_offset 8
	ret
.Lfunc_end0:
	.size	combine, .Lfunc_end0-combine
	.cfi_endproc

	.section	".note.GNU-stack","",@progbits
