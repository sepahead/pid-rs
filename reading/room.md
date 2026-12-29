[Previous · Which simulation changed the command?](worlds.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 326–330](../output/pdf/mathematical-results-guide-current.pdf)

# Can we tell whether the room is occupied?

Count matches for one light and motion reading. Compare a change in probability, an action and the cost of a mistake.

[Definitions and a worked example](start.md)

---

## Can we tell whether the room is occupied?

Sepehr Mahmoudian · 29 December 2026. Cite the exact project commit. [Software](../CITATION.cff) · [Constructed counts](../audit/research/result-map/room-match.json) · [Calculation](../audit/research/result-map/room.py)

![Four input pairs in a constructed room example. Matching light or motion keeps fourteen cases. Matching the pair keeps three. The two decisions depend on the cost of a miss.](../assets/figures/room-match.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/room-match.png) Four input pairs in a constructed room example. Matching light or motion keeps fourteen cases. Matching the pair keeps three. The two decisions depend on the cost of a miss. [Original figure](../audit/research/result-map/figures/room-match.svg)

Each mark is one equally weighted case. Compare the light first and motion second. The target is occupancy. A dot means occupied. A dash means empty. Quiet means no motion was detected. In the first row the light is on and the motion sensor is quiet. The last two columns above show whether each group matches that query. The lower table shows the actions for two queries. This is a constructed illustration in pid-rs. It contains no office measurements.

---

## Why keep fourteen cases or only three?

**Two questions.** The light is on and the motion sensor is quiet. If we have both readings, how often is the room occupied for that pair? Two times in three. How often is it occupied among the cases that agree with at least one of the readings? That is a different probability.

There are six cases with the light on, five occupied. Eleven have no motion detected, two occupied. Three cases meet both conditions, two occupied. Count these only once. There are $`6+11-3=14`$ matches and $`5+2-2=5`$ occupied matches. Thus matching either reading gives $`5/14`$. Without any readings the probability of occupancy is $`6/16`$.

**Where partial information decomposition enters.** [Makkeh, Gutknecht and Wibral (MGW), equations 6–8 and 17](https://arxiv.org/abs/2002.03356v5), define categorical shared exclusions. Here the two groups are the two single readings. Their match is the union above. Compare the probability of the actual outcome among these matches with its probability before seeing the readings. Take the natural logarithm, written $`\ln`$, of this ratio. The resulting local shared information is in nats.

For an occupied observation the value is $`\ln[(5/14)/(6/16)]=\ln(20/21)<0`$. For an empty observation with the same readings it is $`\ln[(9/14)/(10/16)]=\ln(36/35)>0`$. The signs say how the assigned probability of the actual outcome changed. For two inputs this shared term is also the bottom atom, the contribution with no smaller terms to subtract. Neither value is an average or a causal effect of the light.

---

## When does a changed probability change the action?

Answer occupied or empty. A false alarm costs one. A missed occupant costs $`c`$, either one or two. Correct answers cost zero. For an occupancy probability $`p`$ between zero and one, the expected cost of answering occupied is $`1-p`$. Answering empty costs $`cp`$ in expectation. Choose empty on equality. Answer occupied only if $`1-p<cp`$, equivalently $`p>1/(1+c)`$.

Apply that rule to each stated probability. Score every answer on the original pair and its outcomes. The rule using both readings minimizes cost at each pair. The rule that inserts the union probability into the same calculation need not do so.

| Light, motion | Occupied among all matching either | Occupied among those matching both |
|---|---|---|
| On, quiet | 5 of 14 | 2 of 3 |
| On, detected | 6 of 8 | 3 of 3 |
| Off, quiet | 3 of 13 | 0 of 8 |
| Off, detected | 4 of 13 | 1 of 2 |

**Equal prices.** The union fraction 5/14 is below one half. The pair fraction 2/3 exceeds it. With the union fraction we answer occupied only if the light is on and the sensor detects motion. We miss two cases with a quiet sensor and one with the light off. There are no false alarms. With the pair fraction we also answer occupied if the light is on and the sensor is quiet. That leaves one miss and one false alarm. The total costs are three and two. Always answering empty costs six.

**Double the miss price.** With the light on and no motion both rules now answer occupied. With the light off and motion detected they differ. Only the pair fraction exceeds one third for off and detected. The rule using either reading gives one false alarm and one miss at a total cost of three. The pair rule gives two false alarms at a cost of two. Always answering occupied costs ten. The same totals hide a different disagreement.

---

## What survives if we store only one number?

**As a code.** All four union fractions differ. A reader who knows the table can recover the original pair from any exact fraction. It can replace that fraction with the probability at the pair. Even a threshold suffices here. For equal prices use a strict cutoff of one third on the union fraction. For double the miss price use one quarter. Sorting the four fractions gives $`3/13<4/13<5/14<6/8`$. These cutoffs recover the pair rule with its chosen tie convention. Other tables or rounding can change the order or create equal codes.

**As one bit.** Answer occupied whenever the light is on or the motion sensor detects movement. This gives two false alarms and no misses. Its cost is two at either price, the minimum on this table. At equal prices it disagrees with the pair rule when the light is off and the sensor detects motion. One of these two cases has an occupant. The other has none. Answering occupied for both gives a false alarm. Answering empty for both gives a miss at the same cost. A tie permits the same minimum cost with different actions. One bit does not identify all four probabilities.

**What did the project add?** Direct counting answers the room question. The project examples on [decision costs and storage](../reading/decisions.md) test when changing a forecast, restricting a decision and losing information differ. The published definition supplies a matching event. It does not specify the price of an error or require a controller to use a union fraction as a calibrated probability.

---

## Rust implementation and computational cost

This example uses [exact Python counts](../audit/research/result-map/room.py) and rational comparisons. It checks all sixteen binary answer rules on four observed input pairs, with two costs. From the repository root, enter `audit/research/result-map`. Run `python3 -IBS room.py` and `python3 -OIBS room.py`. Both read the retained drawing and table and test thirteen changes. There is no training or timing claim. The Rust operation `discrete_sxpid2` in `pid_core::stable::categorical` can compute the atoms from three single-column arrays of sixteen rows without optional features. It does not choose the decision prices. The exact calculation needs only the eight input and outcome counts. One pass over a longer file with binary readings and outcomes would suffice to collect them. The work per row is one counter update. Counter widths must accommodate the total. The checks reject any change to the expected counts, decision prices or rendered values. No result here gives a time bound for a running controller.

**Scope.** These frequencies were chosen to teach the calculation. An artificial intelligence assistant developed the example and the checks. The answer depends on the specified costs and counts. We cannot use it to predict performance in another room or on a future day. See [the recorded light and motion study](../audit/research/recorded-light-and-motion/README.md) for a separate experiment.

---

[Previous · Which simulation changed the command?](worlds.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 326–330](../output/pdf/mathematical-results-guide-current.pdf)
