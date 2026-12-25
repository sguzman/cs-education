"""Measure LLVM 19 IR pass time on generated modules. No execution-time claims."""
import ctypes as C
import json
import os
import random
import statistics
import time

lib = C.CDLL(os.environ.get("LLVM_LIBRARY", "libLLVM.so.19.1"))
P, S, I = C.c_void_p, C.c_char_p, C.c_int

def bind(name, result, *args):
    fn = getattr(lib, name)
    fn.restype, fn.argtypes = result, list(args)
    return fn

context_create = bind("LLVMContextCreate", P)
context_dispose = bind("LLVMContextDispose", None, P)
buffer_create = bind("LLVMCreateMemoryBufferWithMemoryRangeCopy", P, S, C.c_size_t, S)
parse = bind("LLVMParseIRInContext", I, P, P, C.POINTER(P), C.POINTER(P))
dispose_message = bind("LLVMDisposeMessage", None, P)
dispose_module = bind("LLVMDisposeModule", None, P)
print_module = bind("LLVMPrintModuleToString", P, P)
options_create = bind("LLVMCreatePassBuilderOptions", P)
options_dispose = bind("LLVMDisposePassBuilderOptions", None, P)
run_passes = bind("LLVMRunPasses", P, P, S, P, P)
error_message = bind("LLVMGetErrorMessage", P, P)
dispose_error = bind("LLVMDisposeErrorMessage", None, P)

def make_ir(count):
    return "\n".join(
        f"define i32 @f{i}(i32 %x) {{\n"
        f"entry:\n  %a = add i32 %x, 0\n"
        f"  %r = mul i32 %a, {3 + 2 * (i % 5)}\n"
        f"  ret i32 %r\n}}\n"
        for i in range(count)
    ).encode()

def run_once(source, pipeline):
    ctx, mod, err = context_create(), P(), P()
    buf = buffer_create(source, len(source), b"generated.ll")
    if parse(ctx, buf, C.byref(mod), C.byref(err)):
        message = C.string_at(err).decode()
        dispose_message(err)
        context_dispose(ctx)
        raise RuntimeError(message)
    opts = options_create()
    start = time.perf_counter_ns()
    failure = run_passes(mod, pipeline.encode(), None, opts)
    elapsed = time.perf_counter_ns() - start
    if failure:
        message_ptr = error_message(failure)
        message = C.string_at(message_ptr).decode()
        dispose_error(message_ptr)
        options_dispose(opts)
        dispose_module(mod)
        context_dispose(ctx)
        raise RuntimeError(message)
    ptr = print_module(mod)
    output = C.string_at(ptr).decode()
    dispose_message(ptr)
    options_dispose(opts)
    dispose_module(mod)
    context_dispose(ctx)
    return elapsed / 1_000_000, output.count("add i32 %x, 0")

def main():
    source = make_ir(500)
    pipelines = {"baseline": "verify", "candidate": "function(instcombine),verify"}
    rng = random.Random(42)
    rows = []
    for pipeline in pipelines.values():
        run_once(source, pipeline)  # warm-up, excluded
    for pair in range(7):
        order = list(pipelines)
        rng.shuffle(order)
        for position, name in enumerate(order):
            ms, remaining = run_once(source, pipelines[name])
            rows.append({"pair": pair, "position": position, "config": name,
                         "pass_ms": ms, "remaining_add_zero": remaining})
    medians = {name: statistics.median(r["pass_ms"] for r in rows if r["config"] == name)
               for name in pipelines}
    print(json.dumps({"functions": 500, "pipelines": pipelines, "runs": rows,
                      "median_pass_ms": medians}, indent=2))

if __name__ == "__main__":
    main()
