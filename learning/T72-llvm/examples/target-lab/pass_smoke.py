"""Exercise an equivalent C API rewrite on the C++ plugin fixture."""
import ctypes as C
import os
from pathlib import Path
L=C.CDLL(os.environ.get("LLVM_LIBRARY", "libLLVM.so.19.1"))
P,S,I=C.c_void_p,C.c_char_p,C.c_int
def bind(n,r,*a):
 f=getattr(L,n); f.restype=r; f.argtypes=list(a); return f
context=bind("LLVMContextCreate",P)()
bufnew=bind("LLVMCreateMemoryBufferWithMemoryRangeCopy",P,S,C.c_size_t,S)
parse=bind("LLVMParseIRInContext",I,P,P,C.POINTER(P),C.POINTER(P))
verify=bind("LLVMVerifyModule",I,P,I,C.POINTER(P))
free_msg=bind("LLVMDisposeMessage",None,P)
source=(Path(__file__).resolve().parent / "../remove-add-zero/test.ll").read_bytes()
module,error=P(),P()
def checked(status):
 if status:
  msg=C.string_at(error).decode() if error.value else "LLVM error"
  if error.value: free_msg(error)
  raise RuntimeError(msg)
 if error.value:
  free_msg(error); error.value=None
checked(parse(context,bufnew(source,len(source),b"fixture.ll"),C.byref(module),C.byref(error)))
checked(verify(module,2,C.byref(error)))
firstfn=bind("LLVMGetFirstFunction",P,P)
nextfn=bind("LLVMGetNextFunction",P,P)
firstbb=bind("LLVMGetFirstBasicBlock",P,P)
nextbb=bind("LLVMGetNextBasicBlock",P,P)
firstinst=bind("LLVMGetFirstInstruction",P,P)
nextinst=bind("LLVMGetNextInstruction",P,P)
opcode=bind("LLVMGetInstructionOpcode",I,P)
operand=bind("LLVMGetOperand",P,P,C.c_uint)
constant=bind("LLVMIsAConstantInt",P,P)
isnull=bind("LLVMIsNull",I,P)
replace=bind("LLVMReplaceAllUsesWith",None,P,P)
erase=bind("LLVMInstructionEraseFromParent",None,P)
changed=0
fn=firstfn(module)
while fn:
 bb=firstbb(fn)
 while bb:
  inst=firstinst(bb)
  while inst:
   following=nextinst(inst)
   if opcode(inst)==8:
    rhs=operand(inst,1)
    if constant(rhs) and isnull(rhs):
     replace(inst,operand(inst,0)); erase(inst); changed+=1
   inst=following
  bb=nextbb(bb)
 fn=nextfn(fn)
checked(verify(module,2,C.byref(error)))
ptr=bind("LLVMPrintModuleToString",P,P)(module)
out=C.string_at(ptr).decode()
free_msg(ptr)
assert changed==2,changed
assert "ret i32 %x" in out
assert "%product = mul i32 %x, %x" in out
assert "%sum = add i32 %x, 1" in out
assert "%sum = add i32 %x, 0" not in out
print("LLVM 19.1 C API equivalent pass: 2 rewrites; fixture verified before and after")
bind("LLVMDisposeModule",None,P)(module)
bind("LLVMContextDispose",None,P)(context)
