"""Exercise the ORC C API independently of the C++ example."""
import ctypes as C
import os
L=C.CDLL(os.environ.get("LLVM_LIBRARY", "libLLVM.so.19.1"))
P,S,I=C.c_void_p,C.c_char_p,C.c_int
def bind(n,r,*a):
 f=getattr(L,n); f.restype=r; f.argtypes=list(a); return f
for part in ("TargetInfo","Target","TargetMC","AsmPrinter","AsmParser"):
 bind("LLVMInitializeX86"+part,None)()
geterr=bind("LLVMGetErrorMessage",P,P)
freeerr=bind("LLVMDisposeErrorMessage",None,P)
def check(err):
 if err:
  msg=geterr(err); s=C.string_at(msg).decode(); freeerr(msg); raise RuntimeError(s)
jit=P()
check(bind("LLVMOrcCreateLLJIT",P,C.POINTER(P),P)(C.byref(jit),None))
tsc=bind("LLVMOrcCreateNewThreadSafeContext",P)()
ctx=bind("LLVMOrcThreadSafeContextGetContext",P,P)(tsc)
src=b"define i32 @twice(i32 %x) { entry: %r = add i32 %x, %x\n ret i32 %r\n}\n"
buf=bind("LLVMCreateMemoryBufferWithMemoryRangeCopy",P,S,C.c_size_t,S)(src,len(src),b"jit.ll")
mod,err=P(),P()
if bind("LLVMParseIRInContext",I,P,P,C.POINTER(P),C.POINTER(P))(ctx,buf,C.byref(mod),C.byref(err)):
 raise RuntimeError(C.string_at(err).decode())
bind("LLVMSetTarget",None,P,S)(mod,bind("LLVMOrcLLJITGetTripleString",S,P)(jit))
bind("LLVMSetDataLayout",None,P,S)(mod,bind("LLVMOrcLLJITGetDataLayoutStr",S,P)(jit))
tsm=bind("LLVMOrcCreateNewThreadSafeModule",P,P,P)(mod,tsc)
bind("LLVMOrcDisposeThreadSafeContext",None,P)(tsc)
dylib=bind("LLVMOrcLLJITGetMainJITDylib",P,P)(jit)
check(bind("LLVMOrcLLJITAddLLVMIRModule",P,P,P,P)(jit,dylib,tsm))
addr=C.c_uint64()
check(bind("LLVMOrcLLJITLookup",P,P,C.POINTER(C.c_uint64),S)(jit,C.byref(addr),b"twice"))
twice=C.CFUNCTYPE(I,I)(addr.value)
assert twice(21)==42
print("LLVM 19.1 ORC C API: twice(21) =",twice(21))
check(bind("LLVMOrcDisposeLLJIT",P,P)(jit))
