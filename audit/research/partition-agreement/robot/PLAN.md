# Do two descriptions of a transfer separate the same cases?

Sepehr Mahmoudian · 26 December 2026

**Version 1, retrospective.** The inputs, class totals, duplicate
locations and published overlap are already known. The comparison
is descriptive. Use no held-out, confirmatory, independent replication
or performance-record language. Two read-only critiques covered
renaming before the new calculation. The examples, primary papers
and earlier data analyses were visible. No candidate isolation,
selection or custody independence. Use all observations.

## Question and sources

A robot transfers a part. One description records the type of transfer
event. Another records the position of the part afterwards. Could one
fixed translation make the two partitions of these records agree?
How much is lost if an archive keeps just one field? This is a
comparison of the labels after observation. Do not propose either as
a sensor reading available before the transfer.

- Use [Robot Execution Failures](https://doi.org/10.24432/C5M89N),
  [donor notes](https://archive.ics.uci.edu/ml/machine-learning-databases/robotfailure-mld/robotfailure.data.html)
  and [the original chapter](https://sweet.ua.pt/lsl/pubs/CLI-1998-a-kluwer.pdf),
  sections 23.5 and 23.7, printed pages 380–381, 386. The authors
  report the same 47 cases. A [later study, section 3.6.1](https://www.mdpi.com/2076-3417/16/21/10719)
  also reports equal measurement arrays. This identity is previous work.
- Use the categorical [Makkeh, Gutknecht and Wibral definition](https://arxiv.org/abs/2002.03356v5),
  equations 6–8, 13 and 15, with two inputs and only the informative
  parts. Use [Meilă, equation 13](https://icml.cc/Conferences/2005/proceedings/papers/073_ComparingClustering_Meila.pdf)
  for one-to-one error. The [project proof](../PartitionProof.lean)
  bounds this error from the average of each informative unique part.
  A direct label comparison does not require the project proof.
- Use the [source manifest](../../robot-wrist-slope-signs/sources.json)
  from `9ccb3580bcafa63f6982a08f8669efddb6b0585a` for class order.
  Keep all 15 samples in donor order, each with six integer readings.
  LP2 gives the rows, LP3 the columns. Use each problem only once.

| Input | SHA-256 |
|---|---|
| Original chapter PDF | `418c35877a6e3f0d9f8c202ee02fff08fb8710adf601c27fec46e3800c4996cf` |
| Source manifest | `34e112b870fc01f6c45857924f79d3e351504e64a3f46711a411899aa7d5b9a8` |
| [Archive](https://archive.ics.uci.edu/static/public/138/robot+execution+failures.zip) | `cdfbe0b260f4a21c5249fe0da4b1baf4041959663a9182253885ee1f41a4568e` |
| `lp2.data` | `565096a67cc8b9e4cef299316b3ab769054215a6342636e208611eafa780f950` |
| `lp3.data` | `38e5cb0b22477772a03edee82599591375790cb945cf1256ed0a4b516cc30e1a` |
| `../PartitionModel.lean` | `57304fe2a71bf9a1f94b69abdd88fb8cc9ca9ade8eddea42311c68fdbff3a48c` |
| `../PartitionProof.lean` | `0427139b8235a1d1c4a0a9dffa5e0cb96e9e33b4d97b2ec80aaa119d6cbc6e70` |

## Tests fixed before the new joint calculation

1. Read the two named data members only. Check archive and member
   identities, uncompressed sizes, unique names, labels and shape.
   Never open or run the archived executable. Keep repetitions.
   Check ordered equality of all 4,230 readings. Stop if pairing by
   row disagrees. Also match by equality of the entire trace without
   using a class label. Expect 46 different traces, only rows 45 and
   46 repeated in both, numbering from one. Evaluate both assignments
   of the two repeated copies. Report any difference. Do not treat
   records as independent or infer that the repeated trace is a mistake.
2. Count the paired labels, unit loss for each unmatched case. Try
   all assignments of the four column labels to four different rows
   among five. A partial matching can extend to this size without
   losing successes. Check all partial matchings separately. Report
   the maximum count, all full optima and the next distinct total.
   Give the number correct for a free lookup in each direction and
   for the best constant in each direction. Compare row and column
   majorities, treating ties as alternative optimal choices.
3. For each positive cell use integer cell, row, column and union
   counts. Multiply the ratio of union to row and of union to column
   once per occurrence to obtain two rational products. Take natural
   logarithms and divide by 47 for nats. Sum these averages to get
   the input to the sharp project bound. Compare to the sum of
   conditional entropies, a lower bound using only sorted margins,
   and an upper bound by allocating a fraction of each label pair
   equal to cell count divided by the greater margin. Compare every
   possible integer error tolerance. Avoid a selected threshold.
   Clip counts only to the trivial maximum of 47 mistakes. Use exact
   integer powers of four for logarithmic threshold decisions.
4. Illustrate what can change with a fixed set of four cases. Use
   AABC against 7789, 7799 and 7894. Also use ABCD against DABC
   and EFGH. For the last two compare exact identities with free
   renaming. Check both lookup directions. Check the two informative
   terms separately as well as their sum. For four distinct originals
   and received group sizes 2, 1, 1 check that the exponential bound
   exceeds the linear one. This last observation came from review.
   It was already known before these tests.
5. Use two implementations, one with separate trace parsing and full
   enumeration of partial matches. Recompute the entropies by summing
   cell terms in a different order with a different formula. Require
   exact agreement of counts and products, and agreement within
   $10^{-14}$ nats for displayed numerical checks. Check deliberate
   changes to a reading, class name, row pairing, duplicate,
   directional lookup count, non-injective assignment, array shape,
   term and decision. Require specific rejections and the correct
   unmodified result in ordinary and optimized Python.
6. Use CPython 3.14.6 with `-IBS` and `-OIBS`, standard library only.
   No project binary is the judge. Allow ten minutes per invocation.
   Reject missing outputs, timeouts, empty loops and unexpected changes.
   Retain failed versions. Re-run any repaired implementation under
   an explicit new identifier. There is one descriptive analysis, no
   candidate ranking and no empirical promotion.

## Why these alternatives?

Leaving the two columns in place retains meaning without a translation.
Literal equality is relevant only when names share a meaning.
Renaming compares partitions symmetrically. A free lookup can merge
labels. It asks a different question in each direction. A constant
uses no information. Sorted margins give a cheap necessary condition.
Direct matching supplies the optimal dictionary and error from the
whole table. The project bound gives a sufficient condition if just
the informative parts remain. A conditional entropy bound tests the
gain over a familiar summary. Fractional allocation uses the full
table but need not find a dictionary. Storing the error count itself
is simplest for this one question. Keeping the dictionary is necessary
to apply a chosen translation later if the table is gone. Predicting
from wrist measurements would need new examples, timing and a loss
for the physical task. No assumption here says a factory keeps only
information summaries. Report that narrower premise separately.
