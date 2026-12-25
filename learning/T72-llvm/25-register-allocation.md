# 25 · Register allocation

**Stage** — A · Advanced study

Register allocation maps virtual registers to a limited set of physical registers. A value is live over the region in which its current value may still be used. Overlapping live ranges may compete for the same register class.

Consider two independent values that are both needed by a later addition. They must remain available until the addition executes. If the target has insufficient registers, the allocator may spill a value to a stack slot and reload it later.

Spilling adds memory traffic. Splitting live ranges can reduce pressure by allowing a value to occupy different locations at different points. Calls introduce further constraints because some registers may be overwritten by the callee.

The best allocation depends on the target and execution frequency. A spill inside a frequently executed loop can matter more than one on a rarely taken path.

[Course index](README.md)
