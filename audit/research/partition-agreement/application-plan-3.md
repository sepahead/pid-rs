# Application plan N3. Keep the default refusal

The Rust call in [N2](application-plan-2.md) stopped on the second table.
Keep the [original reader](development/N2.rs.txt), [input](development/N2.in)
and [diagnostic](development/N2.out). The first table had 1,000 channels.
Each activity table has two million rows but at most four positive cells.
The library estimates memory for distinct states before it counts them.
On the 64-bit study host this estimate exceeds the default one gibibyte.

Keep every hypothesis, row, count, comparison, tolerance and negative
test in [N1](application-plan.md) and N2. Do not treat the first run as
complete. In the revised study client require the original refusal and
both byte counts for each activity table. Only for a binary pair, constant
target and exactly two million rows, run the budgeted API with the byte
ceiling set to the observed estimate, 2,256,004,800. Leave the other
limits and library unchanged. This host has 128 gibibytes of memory.
If a requested resource is unavailable, do not report a passed comparison.
Use one table at a time. Stop on any other failure. Repeat the small
grid and the full comparison in both modes. Keep the same time limit
of 900 seconds for each Rust subprocess.

No data reduction by subsampling, fitting, stopping early or dropping
pointwise terms. Repeating the refusal tests the intended resource policy.
The estimate is a guard. It does not measure the memory used or prove
that all allocations will succeed.
