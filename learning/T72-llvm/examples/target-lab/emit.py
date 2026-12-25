import ctypes as C
import sys
import os
L=C.CDLL(os.environ.get("LLVM_LIBRARY", "libLLVM.so.19.1"))
P=C.c_void_p
S=C.c_char_p
I=C.c_int
def bind(name, ret, *args):
    f=getattr(L,name); f.restype=ret; f.argtypes=list(args); return f
if len(sys.argv)>3:
    args=[b"llvm-emit", *[s.encode() for s in sys.argv[3:]]]
    argv=(S*len(args))(*args)
    bind("LLVMParseCommandLineOptions",None,I,C.POINTER(S),S)(len(args),argv,b"")
triple=sys.argv[1].encode()
arch="X86" if triple.startswith(b"x86") else "AArch64"
for part in ["TargetInfo","Target","TargetMC","AsmPrinter","AsmParser"]:
    bind("LLVMInitialize"+arch+part,None)()
ctx=bind("LLVMContextCreate",P)()
src=open(sys.argv[2],"rb").read()
buf=bind("LLVMCreateMemoryBufferWithMemoryRangeCopy",P,S,C.c_size_t,S)(src,len(src),b"input.ll")
mod=P(); err=P()
def check(status):
    if status: raise RuntimeError(C.string_at(err.value).decode() if err.value else "LLVM error")
check(bind("LLVMParseIRInContext",I,P,P,C.POINTER(P),C.POINTER(P))(ctx,buf,C.byref(mod),C.byref(err)))
target=P()
check(bind("LLVMGetTargetFromTriple",I,S,C.POINTER(P),C.POINTER(P))(triple,C.byref(target),C.byref(err)))
tm=bind("LLVMCreateTargetMachine",P,P,S,S,S,I,I,I)(target,triple,b"generic",b"",2,0,0)
if not tm: raise RuntimeError("target machine creation failed")
bind("LLVMSetTarget",None,P,S)(mod,triple)
dl=bind("LLVMCreateTargetDataLayout",P,P)(tm)
layout=bind("LLVMCopyStringRepOfTargetData",P,P)(dl)
bind("LLVMSetDataLayout",None,P,S)(mod,C.cast(layout,S))
out=P()
check(bind("LLVMTargetMachineEmitToMemoryBuffer",I,P,P,I,C.POINTER(P),C.POINTER(P))(tm,mod,0,C.byref(err),C.byref(out)))
start=bind("LLVMGetBufferStart",P,P)(out)
size=bind("LLVMGetBufferSize",C.c_size_t,P)(out)
sys.stdout.buffer.write(C.string_at(start,size))
