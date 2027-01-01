**[LLVM · Formal academic edition](README.md) / 04 · Types and data layout / Entry 5 of 35**

**[← Previous](03-checking-and-transforming-ir.md) · [Index](README.md) · [Next →](05-addressing-and-memory.md)**

---

# 04 · Types and data layout

**Stage** — C · Foundation

The representation of a source value must be settled before the operations upon it can be interpreted. LLVM provides types for describing values and operations, while a target data layout describes how those values occupy memory. This distinction explains why an arithmetic instruction can be portable even when the address of a structure field is target dependent.

## Bits and interpretation

The type iN denotes an integer of N bits, without itself specifying a signed or unsigned interpretation. The type does not specify whether those bits represent a signed or unsigned number. For example, `i8 255` and `i8 -1` denote the same eight bits. An unsigned comparison interprets them as 255, whereas a signed comparison interprets them as −1.

```llvm
define i1 @negative(i8 %x) {
entry:
  %result = icmp slt i8 %x, 0
  ret i1 %result
}

define i16 @signed_widen(i8 %x) {
entry:
  %result = sext i8 %x to i16
  ret i16 %result
}

define i16 @unsigned_widen(i8 %x) {
entry:
  %result = zext i8 %x to i16
  ret i16 %result
}
```

For the input byte FF in hexadecimal, sign extension produces FFFF and zero extension produces 00FF. Truncation removes high bits. A frontend must choose conversions according to its source language, including its rules for integer promotion. Ordinary integer addition wraps modulo 2^N. Flags such as `nsw` and `nuw` introduce additional conditions whose violation produces poison. Chapter 18 develops the consequences.

Floating-point types carry a format, such as `float` or `double`. Floating-point operations have their own rules for rounding, NaNs and signed zero. Replacing a floating-point expression with an algebraically equivalent real-number expression can change its result. Fast-math flags grant particular permissions and should reflect the language's numerical contract.

## Values and storage

Arrays contain a fixed number of elements of one type. Structures contain an ordered sequence of fields. A pointer in modern LLVM IR is generally written `ptr`, optionally with an address space. A load states the type of the value read from memory. The pointer alone does not tell the reader whether the bytes hold an integer, a float or part of a larger object.

```llvm
%Record = type { i8, i32, i16 }
@sample = global %Record { i8 1, i32 42, i16 7 }
```

The initializer describes field values. It does not specify that the fields occupy exactly seven consecutive bytes. Alignment requirements may leave gaps. The target data layout determines these requirements and the allocation size used when placing consecutive objects in an array.

## Deriving a layout

Suppose that the target aligns i8 to one byte, i16 to two and i32 to four, and that the structure has four-byte alignment. Start at offset zero. Place each field at the first offset satisfying its alignment. After the last field, round the total size up to the structure alignment.

| Region | Byte offsets | Explanation |
| --- | --- | --- |
| First field | 0 | One byte |
| Padding | 1–3 | Align the next field to four |
| Second field | 4–7 | Four bytes |
| Third field | 8–9 | Already aligned to two |
| Tail padding | 10–11 | Round size to twelve |

An array of these records has a stride of twelve bytes under these assumptions. The second record's i32 is at offset 12 + 4 = 16. Using the sum of field sizes would yield the wrong address. Tail padding matters even when the final field of an individual record has already been accessed.

A packed structure, written `<{ i8, i32, i16 }>`, suppresses the ordinary padding between these fields. Its i32 begins at offset one. This can make a load less efficiently implemented on some targets and requires care with alignment claims. The alignment attached to a load is a promise about the actual address.

## Consulting LLVM

In LLVM's C++ API, a module's `DataLayout` can answer questions about allocation sizes and field offsets. A frontend should obtain the layout from its target machine and attach it to the module before making target-dependent decisions.

```cpp
const llvm::DataLayout &DL = M.getDataLayout();
const llvm::StructLayout *SL = DL.getStructLayout(RecordTy);
uint64_t offset = SL->getElementOffset(1);
llvm::TypeSize stride = DL.getTypeAllocSize(RecordTy);
```

This fragment assumes an existing module and a sized structure type. The allocation size is represented by TypeSize, which can also represent scalable sizes. Code that needs a plain integer must establish that the size is fixed. Pointer widths can vary by address space, so even a seemingly harmless assumption that every pointer is eight bytes can be wrong.

## Why the layout belongs to the target

Hard-coded field offsets already embody a choice of representation, even when a module is inspected without execution. Retargeting such a module requires revisiting those choices. Prefer typed address calculations where possible and use the target's layout API where concrete sizes are necessary. Chapter 05 connects these rules to the instructions that calculate and access addresses.


## Reading a data-layout string

A module's data-layout string encodes target representation choices. Consider this deliberately small illustrative layout.

```llvm
target datalayout = "e-p:64:64-i32:32-i64:64"
%Record = type { i8, i32, i64 }
```

The initial e denotes little endian. The p entry describes a 64-bit pointer with 64-bit ABI alignment in the default address space. The integer entries give ABI alignment in bits. Real target layouts contain more entries and should be obtained from the target machine.

With one-byte alignment for i8 and the indicated integer alignments, the fields begin at offsets 0, 4 and 8. The structure occupies 16 bytes when its alignment is eight bytes. A second element in an array begins 16 bytes after the first. These offsets follow the stated layout assumptions.

Endianness affects how a multi-byte integer is represented in memory. For example, the i32 bit pattern 0x01020304 has bytes 04 03 02 01 in increasing address order on a little-endian target. Its arithmetic value remains 0x01020304 when loaded with the corresponding type. Interpreting individual bytes requires the target's byte order.

A frontend must keep the source language's layout rules consistent with the selected ABI. LLVM's layout API computes the IR type's layout. It cannot determine which source-language fields should have been included in that type.

## Analytical synthesis

The width of an IR type does not by itself determine its allocation size, alignment or the offsets of aggregate fields. These questions belong to the target data layout, which must accompany any argument that depends upon the arrangement of storage.

---

**[← Previous](03-checking-and-transforming-ir.md) · [Index](README.md) · [Next →](05-addressing-and-memory.md)**
