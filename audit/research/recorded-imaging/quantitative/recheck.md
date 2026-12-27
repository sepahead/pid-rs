## Recheck of the fixed release

26 December 2026. Appendix to plan 1, written after seeing the results.
The inputs did give two different masks at every visit. The first
direct reader required all three band counts for every distinct mask
and between 75 and 150 tables in total. It ran 150. For this release
also require exactly 150 and pin the table bytes. Rerun the same data.
No change to the measurements, estimands or choices in plan 1.

Reconstruct the 50 stored members from the tail and range responses.
Check agreement with the 50 original hashes. Also check the saved
header fields and verify rejection of changes to bytes, shape, axes,
position, calibration, visit, mask, rank, error, assignment, numerator,
tolerance and result count. Keep the diagnostics specific. Test the
raw-value cutoff against every nondecreasing list with entries 0 to 3
and length 1 through 9 and its reversal for all three label counts.
Require the correct higher band at an exact cut. Verify exact row
and column majorities and unique reversal on all measured tables.
Compare the same calculations before and after the reader change.
This is development evidence. No new sample or isolated judge.
