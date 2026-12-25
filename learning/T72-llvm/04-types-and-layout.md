# 04 · Types and data layout

**Stage** — C · Foundation

LLVM types describe the representation of values. An integer type specifies a width, while a floating-point type specifies a floating-point format. A pointer type represents an address in an address space. Modern LLVM IR generally uses opaque pointers written as `ptr`, so the type of a load or store supplies the accessed type.

## Width and interpretation

The bit pattern `11111111` can represent 255 as an unsigned 8-bit integer or -1 as a signed two's-complement integer. LLVM's `i8` type does not choose between those interpretations. Operations do. For example, `icmp ult` and `icmp slt` compare the same bits using different interpretations.

```llvm
define i16 @signed_widen(i8 %x) {
entry:
  %wide = sext i8 %x to i16
  ret i16 %wide
}
```

For the bit pattern 255, sign extension produces the 16-bit pattern for -1. Zero extension instead produces 255. A compiler selects the conversion according to the source language's rules.

## Memory layout

An aggregate can contain padding between fields. Its size and alignment depend on the target data layout. A struct containing an 8-bit field followed by a 32-bit field may require padding before the second field. The exact offsets should come from the target layout, not a guess based on source order.

LLVM's data layout describes properties such as pointer sizes and alignment. A frontend that computes field addresses must use the layout appropriate to its target. The same abstract computation can require different memory offsets on different targets.

## Worked layout example

Suppose a target uses four-byte alignment for `i32` and one-byte alignment for `i8`. For a nonpacked structure containing an `i8` followed by an `i32`, the first field begins at offset 0. The second begins at offset 4. Three padding bytes separate them. The structure occupies eight bytes under these assumptions.

A packed structure changes the layout rules and may place the second field at offset 1. Accessing it can then require a lower alignment than an ordinary four-byte-aligned load. The target layout and the actual address determine which alignment claims are valid.

## Walking a target layout

Take a structure with fields `i8`, `i32` and `i16`. Assume the target gives them alignments of 1, 4 and 2 bytes and the structure alignment is 4. Place the first field at offset 0. The next available offset is 1, so round it up to 4 for the second field. That field ends at offset 8. The third begins at 8 and ends at 10. The complete structure rounds up to 12 bytes so that elements in an array remain correctly aligned.

| Field | Offset | Size |
| --- | ---: | ---: |
| i8 | 0 | 1 |
| padding | 1 | 3 |
| i32 | 4 | 4 |
| i16 | 8 | 2 |
| trailing padding | 10 | 2 |

The stride between array elements is the allocation size of the structure, including trailing padding. A frontend that assumes a stride of seven bytes would address the wrong elements. LLVM's DataLayout facilities provide target-specific sizes and offsets.

[Course index](README.md)
