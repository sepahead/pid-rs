# Storage plan 2. State what the decoder knows

This amendment follows two separate advisory model critiques of
[plan 1](storage-plan.md), SHA-256
`7e7250de9ede50792acbbbbc4098755928729010e8ad3895223d20c055c2b30f`.
The time channel was visible. We have not inspected response values for
either study. Keep the primary protocols and the same secondary comparisons.

The sender reads both bits. The decoder knows the table identity, version
and codebook for this batch. The comparison counts only the payload per
observation. It omits acquisition, identification, processing and the
lookup itself. Do not share a decoder blindly across settings. For example,
use four training cells in order 00, 01, 10, 11 with respectively one
positive, one negative, two positives and two negatives. Swap only the
first two outcomes. In both tables the 00 query pools four cases with
three positives. Its smoothed report is 2/3. Its own pair forecast changes
from 2/3 to 1/3. Both original codes are injective within their own table.

Use the exact fitted fraction as the literal probability. Apply each
rounding directly to the fraction, with ties to even. Never round an
already rounded number. The sequence need not preserve distinctions.
For instance 0.46 and 0.54 differ when rounded to integers. Both give
0.5 at one decimal place. Zero-count cells are valid. Missing table
entries are errors. Predict 1/2 for an unseen training bin. The zero
mask necessarily leaves a bin unoccupied.

On the evaluation table, subtract the optimal log loss for the pair
from the optimal log loss for the code. Each optimum is the empirical
conditional entropy in nats per row, omitting zero counts. Check the
difference by direct products and by unequal frequencies within codes.
Keep the literal loss minus the code optimum separate. In a training
table with totals (1,1,2,2) and positives (1,0,1,1), reports for 00 and
01 both equal 1/2, but the pair actions differ. If evaluation contains
only those two queries at equal rates, information loss is zero for
equal positive rates, and log 2 for opposite deterministic outcomes.

For each of the two tie conventions retain the original one-bit actions
of the pair and of either-match. Compare the direct errors and the
forecasts refitted separately to each label, using both directions of
equality on each refit. Mark the selected training mask by its integer
index. Keep the full set of tied training masks. Reject an absent model or
missing query. Unknown training cells remain explicit. No evidence here
establishes a saving in total bits or a deployment advantage.
