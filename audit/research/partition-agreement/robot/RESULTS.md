# Which transfer labels can the robot keep?

**Execution record of 30 December 2026.** From `1b8faa3a` through `8f1f9b6c`,
the combined study check stopped before running the calculations.
The [reproduction and correction](../../../evidence/verification-and-packages-2026-12-30.md#study-results-and-the-missing-workflow-check)
separate the failed jobs from the archived-library and current-source repeats.
Use the combined command in the corrected checkout.

Sepehr Mahmoudian · 26 December 2026. Cite the study at its exact commit.

**Keep both descriptions if both are needed.** The two files describe
the same 47 transfers. Each event type may have one position as its
answer. If each position may serve only one event type, at least
16 transfers fail. If several event types can use the same answer, at
least 11 still fail. We choose the answers and count the errors on the
same records. Direct counting suffices. The project theorem below gives
a limit on the first error from two information averages when the table
is unavailable. It does not improve the count or predict new trials.

## Can one robot record replace the other?

A robot transfers a part. Does the type of collision identify where the part ended up? [Seabra Lopes and Camarinha-Matos](https://sweet.ua.pt/lsl/pubs/CLI-1998-a-kluwer.pdf) report 47 transfer cases on pages 380–381 and 386. Learning problem 2 (LP2) records the event. Problem 3 (LP3) records the position class. These labels describe different facts. A dictionary tests whether they separate the same cases. It cannot turn a collision direction into a position measurement.

![A one-to-one pairing keeps 31 transfers. Allowing several events to predict the same position keeps 36. Each dot counts one transfer.](../figures/robot-labels.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/robot-labels.png"><img src="../../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

**Check that the files describe the same transfers.** Each [file](https://doi.org/10.24432/C5M89N) contains 15 samples per record. Each sample has three force and three torque readings. All $47\times15\times6=4{,}230$ integers agree in order. Rows 45 and 46 are identical within each file. Both have a back collision and a slightly moved part. Interchanging them leaves the counts unchanged. The shared cases and equal measurements were already reported [elsewhere](https://www.mdpi.com/2076-3417/16/21/10719). There are no independent trial identifiers. Keep both records. Never use these two files as independent tests.

## Which information should the robot log?

**One-to-one dictionary.** Select at most one cell per row and column of the preceding table. All counts are nonnegative, so any partial choice can be extended to four cells without losing a success. There are $5\times4\times3\times2=120$ full choices. In column order the largest counts are $20,5,4,2$. They sum to 31, an upper limit. OK needs normal, slight movement needs left and lost needs front. Of the three rows with four moved parts, only back remains. Thus exactly one pairing reaches 31. The next best keeps 30. The minimum error count is $47-31=16$. The pairing assigns a front collision to a lost part so that a back collision can use the moved column. This is a way to maximise total agreement. It is a poor account of a front collision considered alone.

**Position from event.** Allow the same answer in several rows. Take each row maximum. This keeps $20+4+4+3+5=36$. The error count falls to 11. The front row gains four moved cases and loses two lost cases. The right row gains three. Front, back and right all use moved.

**Event from position.** Select the largest count in each column. This keeps $20+5+4+2=31$. The moved column ties at four for front, back and left. The one-to-one optimum uses back. A fixed guess without the other field keeps 20 in either direction. All these rules cost one per wrong case. A different cost for losing a part requires a different calculation.

**How much does normal operation hide?** All 20 normal transfers have position OK, and no collision has that label. In the 27 collision records alone the one-to-one rule still misses 16. Taking the largest count in each row still misses 11. This subgroup was examined after inspecting the full table. Both rules were chosen and scored on these records. These are minimum errors on the table, with no estimate of future accuracy. No sensor signal was used to predict a future transfer.

**Implication.** If both descriptions are needed, preserve both. The labels alone establish this conclusion by counting. The [new calculation](counts.json) tests a different use of the information bound below.

## Why the comparison is meaningful

A **partition** groups all records that carry the same label. We test
how similar two such groupings are, allowing one fixed translation of
names. This is the [classification error between partitions](https://icml.cc/Conferences/2005/proceedings/papers/073_ComparingClustering_Meila.pdf)
of Meilă, equation 13. A physical instrument with known names has a
different task. It must preserve them. These two robot labels answer
different questions. No claim is made that an operator confused them
or that a deployed device renames them.

For the categorical [Makkeh, Gutknecht and Wibral (MGW) definition](https://arxiv.org/abs/2002.03356v5),
the informative shared part of a paired observation is minus the
natural logarithm of the frequency of matching either label.
Subtract that value from the information of each individual label,
minus the log of its frequency. The two remainders are the **informative
unique** parts. Use both. A constant target gives zero signed terms
even when the grouping changes. A target that identifies the pair
makes the signed terms equal to their informative parts. No target is
needed for the two informative parts.

**Statement G2 in pid-rs.** Average each remainder with the frequencies
of observed pairs. Let $D$ be the sum of those two means in nats. Let
$e$ be the smallest fraction of misclassified cases under one fixed
one-to-one matching of the two label sets. The project proves
$e\le D/\ln4$ for finite alphabets. The multiplier cannot be smaller
for all tables. A [proof from counts and a matching argument](../README.md)
and [Lean proof](../PartitionProof.lean) give the guarantee.
The statement supplies an upper bound. Calling it does not produce
a dictionary. Use exact means or upper bounds on them when certifying
a decision.

## What does the new bound add on these transfers?

Write $N=47$. Let $r,s,k$ be a row, column and positive cell count. The count of cases with either label is $w=r+s-k$. For the cell with a front collision and a moved part, $r=6$, $s=15$, $k=4$ and $w=17$. Its four occurrences multiply the informative product by $(17^2/(6\cdot15))^4$. Form the product $P$ of $(w^2/(rs))^k$ over the positive cells. For the conditional entropy comparison form the product $Q$ of $(rs/k^2)^k$. Then

$$
 D=\frac{\ln P}{N}\simeq0.621096,\qquad
 V=\frac{\ln Q}{N}\simeq1.098104\quad\text{nats}.
$$

For each occupied cell $rs-wk=(r-k)(s-k)\ge0$. Since all these counts are positive, $w^2/(rs)\le rs/k^2$, hence $P\le Q$ and $D\le V$. The project bound (statement G2) gives $Ne\le\ln P/\ln4$. For an integer error count, compare the rational products to integer powers. Here $4^{21}\le P<4^{22}$ and $4^{37}\le Q<4^{38}$. Thus G2 guarantees at most **21 errors**. Here $V$ is the sum of the two conditional entropies, the average uncertainty about each label after seeing the other. It guarantees at most **37** by this comparison. For every tolerance from 21 to 36 errors, only G2 of these two guarantees suffices. Neither tells us the dictionary.

**Use counts when possible.** The sorted row totals are $20,9,7,6,5$. The column totals, padded with zero, are $20,15,9,3,0$. Each pairing keeps at most the smaller total. At each integer height the number of pairs reaching that height is at most the smaller number of margins reaching it. Pairing in sorted order attains these separate limits. Thus the margins alone allow at most $20+9+7+3+0=39$ correct. This gives a lower limit of eight errors. For an upper limit, give each cell weight $k/\max(r,s)$. Row and column sums are at most one. To see why a matching exists, append dummy rows and columns. Put each unallocated row weight on its own dummy column and each unallocated column weight on its own dummy row. Fill the remaining corner with the transpose of the original weights. Each row and column now sums to one. The Birkhoff theorem writes this array as an average of permutation matrices with nonnegative weights that sum to one. At least one permutation keeps at least the average number of original cases. The [fractional matching argument](../PartitionMatching.lean) gives a pairing that keeps at least $\sum k^2/\max(r,s)=2969/105>28$ cases. It keeps at least 29, so at most 18 errors remain. Direct enumeration gives exactly 16. Both calculations need more data than G2.

## Rust implementation and computational cost

Start with the exact two-member comparison. Use the [source manifest](../../robot-wrist-slope-signs/sources.json)
at `9ccb3580bcafa63f6982a08f8669efddb6b0585a`. It gives the archive
URL, versioned download hashes, member sizes, class names and order.
This new analysis uses the same archived observations. The two
parsers check the archive, the two names and the two member hashes.
Neither runs a program from the archive. One pairs by row number
and checks the readings. The other keys by all 90 readings and
considers both assignments for the repeated trace. No other pair
of files was selected for this question.

The [Rust client](../read.rs) passes one integer per source and target
per record to the default-feature `pid_core::stable::categorical::discrete_sxpid2`
function in [sxpid.rs](../../../../crates/pid-core/src/sxpid.rs).
The 47 rows occupy 10 of 20 possible input pairs. Give the target a
single value or a different value for each occupied pair. Its role
is to test the informative parts. Neither encoding fits a predictor.
The [client check](test.py) compares both targets on both assignments,
the 27 collision rows and the five four-case examples. The largest
observed discrepancy across four informative means per table and the
two unique means recomputed from products was about
$1.11\times10^{-16}$ nats in the first debug and release comparison.
The absolute tolerance was $10^{-11}$ nats. The exact count limits
use integer powers. No floating result determines them.

With fixed-width labels the ordered counts in this route need at
most order $N\log(N+1)$ comparisons. Let $h$ be the number of occupied
input pairs. Scanning pairs for each occupied cell costs at most
order $h^2$. Expanding rows needs order $N$ memory. Pointwise storage
needs order $h$. The Python calculation retains 90 readings per
case and enumerates 120 assignments. Its separate check includes
all 501 partial assignments. In general assigning $b$ labels to $a$
labels without repetition, $a\ge b$, has $a!/(a-b)!$ full possibilities.
Use a maximum-weight matching algorithm for large tables. The products
can need order $N\log(N+1)$ bits before cancellation. Refusals,
interruptions, incomplete outputs and timeouts give no result. There
was no training, resampling, time benchmark or online deadline.

## Repeat the checks

Use the repository revision containing this study. From the repository
root, get the [original zip](https://archive.ics.uci.edu/static/public/138/robot+execution+failures.zip)
as `original.zip` in a separate directory. Do not unpack it. Set `ZIP`
to its absolute path. Use CPython 3.14.6 with the standard library,
and Rust 1.99.1 with the root lock and default features. The two
plans give file identities and the checks fixed before each step.
[Full task](PLAN.md) · [Subset and Rust comparison](APPLICATION.md)

```sh
set -eu
d=audit/research/partition-agreement/robot
out=$(mktemp -d)
for flags in -IBS -OIBS
do
  python3 "$flags" "$d/match.py" "$ZIP" > "$out/$flags.json"
  cmp "$out/$flags.json" "$d/counts.json"
  python3 "$flags" "$d/recount.py" "$ZIP"
  python3 "$flags" "$d/test.py"
  python3 "$flags" "$d/../figures/draw.py"
  python3 "$flags" scripts/check-study-clients.py
done
```

The last command covers the retained tables and additional studies.
Only the first two Python calls read the original archive. On the
original run the [count record](counts.json) had SHA-256
`7519ab28fa5b9a6aa2903056e121bc8c210bf16c3a2b668dbf27a1747e7f96e0`
in both modes. The second reader checked 48 tolerances for each
assignment, seven altered answers and the five constructed cases.
It received the same two raw files. These are separate calculations,
with shared evidence. AI assistance was used to develop the checks
and test the reasoning. There is no independent data collection,
human review, new physical trial or finding about a fault rate.

[Return to the study](../README.md) · [Illustrated calculations](../../../../output/pdf/mathematical-results-guide-current.pdf) · [Software citation](../../../../CITATION.cff)
