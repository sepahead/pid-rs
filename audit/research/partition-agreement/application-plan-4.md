# Application plan N4. Check both resource guards

The [N3 reader](development/N3.rs.txt) required the original memory
refusal. It then hit [the operation ceiling](development/N3.out) in
both builds on [the first activity table](development/N2.in). It
produced no activity comparison. Keep N3 as failed. Its small-table
comparison completed before this refusal.

At the fixed revision the estimate in [sxpid.rs](../../../crates/pid-core/src/sxpid.rs)
charges event scans for all pairs of input rows. The actual loop runs
on pairs of distinct positive cells after counting. With exactly two
million rows, two bits and a constant target there are at most four
such cells. Check these limits before the call. Require both refusals
and the exact estimates in every such case. Use the fixed byte limit
from [N3](application-plan-3.md) and 128,001,498,001,088 operation units
only in this offline test. The operation count includes 32 times the
square of the row count for scans. It is not a time estimate. Do not
change any control, threshold, arithmetic or library. No unbounded
budget. Do not apply these ceilings to general input.

The public API materialises three columns and several histograms, even
for two bits. To bound the duration of a subprocess use one seed at a
time, with all four thread counts and both connection forms together.
Keep 900 seconds per process, one process at a time, one attempt in each
mode. Require all 128 tables per mode and the full small grid. Preserve
any failure. Use the same records and checks as [N1](application-plan.md)
and [N2](application-plan-2.md). Input and protocol are visible.
No performance, production or independent confirmation claim.
