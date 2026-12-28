# Can a controller trust a shared-exclusions probability?

**Sepehr Mahmoudian · 14 December 2026**

A controller reads two sensors. It can store one number per observation. Should
it store the probability of contact among cases that match either reading?
A recording scientist faces a related choice. Can a calculation on groups
of sensors replace the calculation on each sensor? Both questions require
us to specify what survives the change.

The [derivations](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#how-many-readings-must-match)
and [printed pages 68–86](../../../output/pdf/mathematical-results-guide-current.pdf)
give the results. This record identifies the sources, attempts, checks and limits.
Cite the guide and this record with their containing commit. The input revision was
`0bac3cd9defb22b41a77a8042d791a23f8fcbdc0`. The [software citation](../../../CITATION.cff)
and the citations for the mathematics have different purposes.

## What the mathematics adds

1. **A known table.** Count the errors for each allowed action. The best
   action depends on the costs and the available fields. No decomposition
   is needed. The [102 cases](README.md#which-number-should-the-controller-keep)
   show why a lower forecast loss can give a worse decision after storage.
   There is a second comparison. The two tables have equal subset entropies,
   equal optimal risks with all inputs, and equal allocations by two earlier
   decompositions. The signed shared-exclusions means have opposite signs.
   Thus those summaries cannot determine whether this particular pooling
   rule beats the prior in mean logarithmic score. Direct scoring can.
2. **All tables under an independence assumption.** A new conditional
   probability identity turns an earlier integer coefficient into a sign
   rule. It applies when every proper input vector is independent of the
   target. It permits dependence among the inputs. A coefficient of two
   guarantees a nonnegative mean logarithmic gain. Yet in 84 cases the
   corresponding forecast actions cost 967 units against 966 for ignoring
   the readings. At three or above even the sign of the mean can change
   with the law, for each fixed grouping. A finite list of parity examples
   alone cannot settle these universal statements.
3. **Storage.** The [two 24-case models](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#two-controllers-with-identical-signed-information)
   agree even on the distribution of the input and the local atom values
   together, if the realized target label is omitted. A local score refers
   to the label that occurred. The controller needs the probability of
   one specified label before it occurs. Acting separately at each exact
   report costs 10 and 8 units at one unit per miss and four per false alarm.
   The full input costs 8 in both models. A flag that separates the two
   inputs at report 7/16 removes the extra cost. One action bit suffices
   when the costs are fixed before storage.
4. **Grouped recordings.** A different loss of detail occurs when a
   scientist keeps each block as a tuple but computes only the grouped
   decomposition. The signed weighted mean from 2023 can fall below or
   above the proposed limits. The new proof gives bounds from separate
   nonnegative components. In the copy example the bounds coincide. In
   both counterexamples they are wide. In that case compute the original
   quantity if it is needed. A complexity value alone cannot specify a
   minimum sensor count or accuracy.
5. **Finite samples.** A proved identity for a distribution does not say
   that a recording satisfies its premises. The [30,000 observations](README.md#can-30000-observations-settle-the-sign)
   illustrate the additional role of a concentration argument, a dependence
   model and a continuity bound. The rounded intervals enclose the calculated
   endpoints. Repeating each trial three times removes the sign guarantee in
   this comparison. The exact proofs here do not certify a fitted decoder.

## Which mathematical objects were checked?

Partial information decomposition (PID) assigns information about a target to
groups of inputs. Use categorical variables on finite alphabets. The support
consists of the states with positive probability. The examples below specify
entire distributions by counts of equally probable cases. No sample is fitted,
resampled or held out. Natural logarithms give information in nats.

In the notation of Makkeh, Gutknecht and Wibral (MGW), a matching event requires
agreement with the observed input on every coordinate of at least one group.
Count each matching case once. The logarithm compares the probability of the
observed target label after the match with its prior probability. A cumulative
value includes the contributions at lower nodes. Subtract them to obtain an
atom. The informative and misinformative parts are nonnegative. Subtract the
latter to obtain a signed value. The average uses the original joint law.
In particular, changing the weight to the frequency of a pool changes the
question.

For the next calculation write $p$ for the probability of label one given
the exact pair, $q$ for its probability given the match, and $\pi$ for the
prior. Let $w$ be the pair probability and $u$ the probability of its pool.
Only pairs with $w>0$ receive scores. A stored probability $r$ can differ
from $q$. An action can also differ from the prediction that would be
optimal if $r$ were the true posterior. No rounding is implicit.

### Why the empty cells matter

For each row subtract $\pi$ times its probability from its joint probability
with label one. Do likewise for every column. Let $D$ at a pair be the sum of
these row and column differences. Counting the shared cell once gives
$w(p-\pi)=D-u(q-\pi)$. The sum of $D$ over the whole rectangle is zero.
It can be nonzero over the occupied pairs alone.

Here are all 30 cases. A cell gives its count followed by its number of ones.

| First reading | Second reading 0 | Second reading 1 | Second reading 2 |
|---|---|---|---|
| 0 | 0, 0 | 2, 2 | 0, 0 |
| 1 | 2, 2 | 7, 3 | 3, 0 |
| 2 | 0, 0 | 3, 0 | 13, 8 |

There are 15 ones. In count units the row differences are 1, −1, 0.
The column differences are the same. The positive entries of $30D$ are
2, 1, 1, all at empty pairs. In row order the six occupied pairs give
$q=5/12,5/12,7/17,13/25,13/25,8/19$. A switch at $29/70$ rejects only
the middle cell. Its seven cases give three misses and four correct
rejections. The other cases give eleven false alarms. The rule saves one
error over either constant decision at equal costs.

Normalize the two error costs to sum to one. The saving is $1/60$ per case.
Summing only positive differences at occupied pairs would give the false
upper bound zero. The proved bound is $4/30$ at exact precision. The
calculation on [page 75](../../../output/pdf/mathematical-results-guide-current.pdf)
also allows uniform report error. The zero sum permits the addition of the
same constant to every multiplier of $D$ only on the whole rectangle.
[Literal counts and rejection case](pooling.py)

## Source comparisons

The symbols in the [guide](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
are local to each calculation. The following table distinguishes the external
definitions from the project arguments. SHA-256 values identify the consulted
PDFs. They do not authenticate the content.

| Source and passages | Use and limits | SHA-256 |
|---|---|---|
| [Makkeh, Gutknecht and Wibral, v5](https://arxiv.org/abs/2002.03356v5), equations (4), (6)–(8), (13), (15), (17), Theorem IV.3 | Categorical events, scoring, inversion, parts and weights. Figure 3 and Table IV already give parity examples. Figure 4 uses two specified pairs. Section V.B discusses a recipient. Our device keeps a deterministic probability. The paper uses bits. | `5939ce0f4c727f1998040421c07a1689af1b8d9a35a0ee3c83fe25cd85263dc6` |
| [Marichal, v2](https://arxiv.org/abs/1401.0803v2), Theorem 1 and equation (8) | The coefficient of the product of all input indicators in a Boolean rule. The groups are the minimal sets of agreements that suffice for a match. | `cec9e3136630455352a40cba2fa5b277a24b7722abffe02b32a27ae6d04fc962` |
| [Pascual-Ortigosa and Sáenz-de-Cabezón, v1](https://arxiv.org/abs/2611.35845v1), definitions 2.1 and 2.3, proposition 7.3 | Signed domination counts odd covers minus even covers. The threshold coefficient is earlier work. We use its combinatorics, without assuming independent component lifetimes. | `b8967da2132d0d0215226dd35635a3c8d81fcf2493e67021c8b53308efdf1cae` |
| [Williams and Beer, v1](https://arxiv.org/abs/1004.2515v1), equations (2)–(3) | Minimum target-specific information. Its zero redundancy on the 24-case models follows from the individual margins. | `5654e8083b45f1c4fc92669996f647712322a3563a56252dbeb1d0ec46b24678` |
| [Bertschinger, Rauh, Olbrich, Jost and Ay](https://doi.org/10.3390/e16042161), definition of unique information | Minimize conditional mutual information over laws with both source–target margins fixed. Independence of the source vector and target gives an admissible zero here. | `c7c7014a247535b0681b36dc08f2dc2170c234736d805a73c0a200a330de81f8` |
| [Rauh and colleagues](https://arxiv.org/abs/1701.07602), Theorem 1, and [Bröcker, v2](https://arxiv.org/abs/0806.0813v2), equations (9)–(13) | Prior work on comparison by random conversion, resolution and reliability. The 102-case conversion preserves both target columns. A monotone switch cannot perform it. | `a579651de81559377c2286649191fa335d43af13cf45a95b9feea208bfc9cb75` and `a7e25e53c5192e432fac3d27613803256975bca9b2ec271e29e985ba4e887e0e` |
| [Ehrlich and colleagues, v2](https://arxiv.org/abs/2209.10438v2) and the [2023 journal article](https://pure.mpg.de/rest/items/item_3530335_1/component/file_3530515/content), sections 3.1–3.2 and appendix A.2 | Equations (4)–(6) and Theorems A.2 and A.3 concern a dimensionless degree-weighted mean. The degree comparison is valid. Multiplying it by a negative atom reverses the inequality. The two counterexamples and replacement interval are project results. | `8e283ee909b689f39a982da7170ac861993c871f7d312c9c079e8f962f00533b` and `b13239d3f36839488fe51cc464317fc70369c98382e7b95bf4b7b9c239e9c2fd` |

The last comparison concerns signed mean categorical MGW atoms, positive
total mutual information and blocks that keep every coordinate. It leaves
open the numerical effect on the published network experiments. It also
leaves intact the implication for nonnegative weights with the required
aggregation property. This is a version-specific assessment without author
or publisher confirmation. It has no implication for the continuous
density-based quantity or estimator of Ehrlich and colleagues (2024), the
measure-theoretic construction of Schick-Poland and colleagues or a measured
neuron. These are different [scientific objects](../../../METHODS.md).
No scientific priority claim is made.

## How were the examples selected?

This was retrospective development. Models proposed arguments, wrote checks
and read the sources. The same system had access to the proposed conclusions,
code, examples and test outcomes. Two advisory roles, Mathematics and
Applications, wrote separate critiques before comparing conclusions. They
shared the host, sources, task and underlying model family. The integrating
review compared the primary definitions, recounted cases, ran both sets of
checks and inspected the pages. There was no independent human, institutional,
data, custody or model confirmation. The separate calculations reduce some
implementation risks. They do not establish independence of the reasoning.

The [attempt record](extension-attempts.txt) contains 91 length-delimited
records. It preserves the fifteen task descriptions in order of scope, the
publication options, searches, intermediate failures, alternative programs,
ordinary output and three lists of execution results. File names inside the
record are labels. Some historical programs deliberately fail. The local directory is omitted
from the tracebacks. Each program for a failed check needs its specified
input and caller. The source of `groups.py` belongs beside the first
complexity attempt. The earlier reader probes use a disposable source copy
at the input revision. The final supported route is the
[reproduction sequence](README.md#repeat-the-comparisons).

| Scope | Candidate pool and disposition | Reason and test for reconsideration |
|---|---|---|
| 1. Two readings | Retain the identity and increasing-switch bound. Reject a sum of positive parts restricted to occupied cells. | Two separate sparse examples challenge this restriction. The 30-case table above suffices. The sum over all pairs restores the proof. |
| 2. More readings | Retain the result for matching any input. The deterministic truth tables on two, three and four fair bits number 16, 256 and 65,536. Four per size meet the deletion premise. | Independence of single inputs alone fails on three bits. A noisy two-bit parity check gives a positive local value against a negative conditional mean. |
| 3. Matched decisions | The integer search stopped after 6,307 assignments through table 862. It reached four columns. The two 24-case distributions give a loss difference at the same full posterior frequencies. | Neither a minimality search nor an empirical comparison. The first proposed error split of 10 and 10 failed. Calling the original function on both inputs gives 11 and 9. Executing its file of definitions alone exits zero without checking anything. The current program invokes the cases. |
| 4. More actions | Keep linearity for arbitrary nonempty finite action sets with finite target-based costs. | A tie at the prior requires a fixed convention when the forecast is constant. A randomized rule must use randomness independent of the case. A different information set changes the question. |
| 5. More groupings | Check 4, 18 and 166 nonempty antichains of nonempty sets. A cover of the input positions can still have coefficient zero. | An advisory test assumed all ten four-bit families with coefficient two accepted twelve cases. Six accept ten and four accept twelve. The rejected program and corrected calculation are retained. |
| 6. Sharp limits | Keep the convexity proof at two and both constructions for every fixed family with coefficient at least three. | A probability beyond the full posterior does not by itself imply a negative logarithmic gain. At two the action guarantee can fail. The exact product at three can be less than one. |
| 7. Signed complexity | Keep the four-case lower and fourteen-case upper violations. A five-case example fails the lower comparison with two blocks. | A transcription of that last example failed the rational product check. We returned to the five rows in the search log. The required inequality stayed fixed. |
| 8. Replacement interval | Check 37 partitions across four fixtures. Retain the proof by grouping the two components separately. | Reversing either negative weight bound gives a failing test. The interval can be wide. No sharpness over all MGW laws is claimed. |
| 9. Evidence readers | Preserve the proof statements, terms, graph and prior outcomes. Reject the obsolete standalone acceptance rules described below. | Inspect diagnostics and every command. Rerun the whole proof after a reader change. |
| 10. Publication | Refresh the two fields of the current sensor note record. Keep the report bytes, earlier version and controls fixed. | Any other unexplained change requires a new comparison. The portable check cannot replace a registered native replay. |

The two-input complexity screen visited 65,535 nonempty tables with each
count at most three. It did not supply the upper violation. Each of the
three- and four-input screens generated 40,960 arrays in four families
with seed 591. These are counts of attempts, possibly repeated. NumPy
2.4.6 was used for screening. The screen omits small information denominators
and uses a numerical floor. It receives no proof credit. Subset removal from
a twelve-case candidate examined 4,083 subsets of size at least two. Ten
mixtures explored positive support. A structured search then considered 16,
72, 240, 660, 1,584 and 3,432 choices with one through six balanced pairs.
There were 3, 44 and 235 numerical violations at four, five and six pairs.
We chose the symmetric fourteen-case example for its simple count table and
large gap. The final rational check revisited the selected rows without the
screen's numerical thresholds. No extremal value is claimed.

The scopes use earlier observations, with no sealed holdout, external judge
or resource-matched contest. No complete prompt history, hidden state, service
identifiers, allocation ledger or comparable model-use measurements are
available here. Earlier and intermediate opinions have no selection credit.
The ledger omits repeated identical output, bulk proof streams, caches and
local paths. The operating system, stock tools and review of the definitions
remain common dependencies. A new performance study needs a fresh design.

## Why these checks?

| Route | Cost, assumption and decision |
|---|---|
| Leave the conclusions unchanged | No computation. Leaves the source and decision gaps open. Keep only statements with adequate premises. |
| Count errors from the full table | One pass per action. Preferred for a fixed decision if the input is available. It cannot infer an unobserved table. |
| Store one action | One bit in the binary task. Adequate for a fixed loss. Change the loss and this may fail. |
| Store the full posterior | Five symbols in each 24-case model. Sufficient for all target-based finite costs. Requires knowledge or estimation of that posterior. |
| Recompute information of the stored report | Count report–target cells. Detects lost information. It does not impose an increasing order or specify an error cost. |
| Use subset entropies or the two alternative PIDs | Cheap on the paired fixtures. The 102-case separation rules them out for the sign of this pooling gain. |
| Compare arbitrary decoders by simulation | A finite conversion matrix tests whether one report can imitate another without the target. It can change order. Use only if this is allowed. |
| Enumerate increasing thresholds | Sort the reports, keep ties together and compare affine costs at every change of optimum. Exact on the fixtures. It gives no universal law. |
| Use the full probability identity | An alternating sum over covering subfamilies. The deletion premise cancels all proper terms. If it fails, keep the residual or count directly. |
| Lift the published inequalities unchanged | Cheap, but requires nonnegative weights or a separate cancellation argument. Both directions fail for the signed examples. |
| Aggregate each part and reverse the negative bound | Two component sums on the grouped nodes. Use when the resulting interval settles the question. Otherwise compute the original sum. |
| Reconstruct all atoms and check the degree sum another way | Greater cost. Required here to test sign, indexing and grouping against direct event counts. |
| Fit a decoder and test it on later recordings | Needs separate episodes and an explicit acquisition and calibration plan. Required to claim predictive benefit. No such claim here. |
| Rely on reader exits alone | Fast, but the old probes passed malformed inputs. Keep typed and byte comparisons, causal rejection tests and full proof replay. |
| Depend on a PDF hash alone | Misses stale inputs. Check inputs first, then repeat registered production. Changing old evidence or weakening an exact comparison is inadmissible. |

### Review questions and outcomes

The following checklist combines the advisory questions and the integration
review. The count gives no statistical confidence. Each row gives the
disposition of related objections.

| Questions reviewed | Disposition |
|---|---|
| 1 PID necessity, 2 functional identity, 3 role of target, 4 source order, 5 alphabet, 6 positive support | Direct scoring is the baseline. Use the MGW event only for the stated categorical question. The complete input is ordered. Empty cells receive no query weight. |
| 7 match inside a group, 8 union across groups, 9 double counts, 10 proper vectors, 11 irrelevant inputs, 12 zero coefficient | Count a union once. Check every deletion. A redundant input can defeat the premise. Even full coverage can cancel. |
| 13 signed domination, 14 coefficient bounds, 15 logarithm domain, 16 endpoints, 17 equality, 18 counterexample size | Credit earlier Boolean theory. Check the coefficient-two proof, full-match exception and the explicit larger table. Reject a claim of minimality. |
| 19 cumulative versus atom, 20 signed parts, 21 local versus mean, 22 target labels, 23 grouping map, 24 negative multipliers | Recover the cumulative value before comparison. The unlabelled local equality has a label-sensitive rejection control. Prove the block mapping in each direction and change the sign of the subtracted bound. |
| 25 information denominator, 26 loss normalization, 27 constant action, 28 ties, 29 monotone order, 30 randomization | Require positive information for the ratio. If both costs vanish all rules tie. Otherwise normalize. Compare two constant choices. A monotone switch cannot use a reversed ordering. |
| 31 decoder freedom, 32 report collision, 33 precision, 34 storage budget, 35 miss count, 36 false-alarm count | Compare a table of actions with a single threshold. Recount both columns. Check exact probabilities, rounding and the one-bit action alternative. |
| 37 mutual information, 38 conditional mutual information, 39 Williams–Beer, 40 fixed-margin optimization, 41 transfer by simulation, 42 direct utility | Equal summaries cannot decide the paired question. A joint report–target table can. A conversion must preserve both labels. |
| 43 frozen-model ablation, 44 retrained ablation, 45 failure utility, 46 Bayesian design, 47 Fisher information, 48 intervention | No trained model, fault mechanism, design prior, differentiable parameter model or intervention. Each needs new evidence. |
| 49 independence, 50 effective sample size, 51 coverage, 52 candidate selection, 53 repeated looks, 54 calibration | Synthetic laws have no sampling uncertainty. The separate sampling example fixes its design. No post-selection interval or fitted-forecast guarantee follows. |
| 55 arithmetic, 56 floating-point transfer, 57 resource limits, 58 optimized execution, 59 negative controls, 60 common inputs | Require exact rational signs and separate compiled checks. Count executed cases. Detect wrong errors and empty rosters. Shared tools and cases limit independence. |
| 61 definition correspondence, 62 kernel trust, 63 source custody, 64 publication inputs, 65 old failures, 66 priority | Keep the named theorem boundaries and old failures. Inspect versioned sources and actual report inputs. Neither a digest nor a workflow establishes novelty. |

## Rust implementation and computational cost

The [stable Rust route](../../../crates/pid-core/src/sxpid.rs) is
`pid_core::stable::categorical::discrete_sxpid_n_averaged`. It has no
optional feature requirement. It accepts two through four aligned categorical
sources and a target. Each example uses one column of integer labels per
variable. A block gets a separate integer for each tuple value. No binning
or fitted transformation is required. [Costs and resource policies](../../../RUST_IMPLEMENTATION_AND_COST.md)

Let $N$ count rows and $s$ count occupied joint states, including the target.
Let $L$ count nodes. The original cases have binary inputs except for the
four-level reading and the stated tests of larger alphabets. The 24-case
tables have eight input pairs. The fourteen-case table has eight input
patterns and fourteen occupied states. Each comparison gives its own law.
No data from a second table enter its decomposition.

Reading rows costs at least $N$ operations. Sort and count before evaluating
events. Sorting takes order $N\log N$ comparisons. For a direct check of
each pair of states at each node, at most six groups of at most four indices
are tested here. This takes order $Ls^2$ tests for these dimensions.
There are 4, 18 and 166 nodes at two, three and four inputs. A stored
order relation needs at most $L^2$ entries. Exact products require integers
of increasing bit length. Arithmetic on them does not have constant cost.
Computing the new interval from grouped components needs only a scan of
the listed groups and a sum over grouped nodes. Enumeration of all original
nodes is useful for testing the result, unnecessary for applying the bounds.

The comparison uses stable Python bindings built from the locked Rust sources
in release mode. The [finite checks](README.md#repeat-the-comparisons) used
CPython 3.13.7 in ordinary and optimized modes. For the new programs they
include 31 compiled pooling comparisons, both matched models, four grouped
event tables and seven complexity comparisons. The small binary count test
visits all 6,560 nonempty tables with each of eight joint counts at most two.
Of these, 352 meet the premise and 82 of those have informative pairs. The
test made 144,560 comparisons at cutoffs and cost endpoints. The separate
[challenge program](challenge.py) checks fifteen specific wrong computations.
The ten earlier alternative programs and four rounding programs were run in both modes. Each pair of
outputs agreed. Counts from different programs overlap.

All new calculations are offline. There is no production interface for
the general sign theorem, the controller, the grouped bounds or choosing
a model. No estimator runtime or training time is reported. A resource
refusal, cancellation or incomplete execution gives no complete report.
The exact products settle the selected signs. Agreement to floating-point
tolerances gives an implementation check on those inputs. No formal proof
connects these programs to the new written arguments. A kernel proof of
another claim cannot fill that gap.

### Equal counts and price changes

**Can one cell have zero gain when another has a strict gain?** Yes.
For this check use binary targets with equal total counts. Suppose
deleting any input leaves the target independent of all remaining
inputs together. Fix one family of matching groups. At one observed
input, let `a` and `b` count outcomes zero and one. Let `c` and `d`
count these outcomes in the pool. Let `k` be the signed count of
covers in [G10](../result-map/SCOPE.md#g10). Inclusion and exclusion
give `d − c = k(b − a)`. If `a = b`, the pool has equal counts
too. Both forecasts then assign probability one half to each outcome.
The log score change is zero even when `k` is nonzero.

The [old check](https://github.com/sepahead/pid-rs/blob/51b6029b5db0611a3a50f72113d496141ba24ceb/audit/research/sensor-decisions/groups.py#L145-L151)
required the sign of `k` for every occupied cell in its test for
`k ≤ 2`. Give all four binary input pairs one count of each outcome.
The full match has `k = 1`. The old check rejected this valid table.
It also missed the distinction between an informative pair and one
cell whose forecast never changes. [The repair](groups.py) tests
the constant table, a mixture of equal and unequal cells, changed
names, doubled counts and one input. It rejects empty data, failure
of the deletion condition and an unbalanced prior for this particular
calculation. G10 itself allows more general priors.

**Do the cost formulas hold between the printed prices?** Use a miss
price of one minus `u` and a false alarm price of `u`, with `u`
from zero through one. For a report group with `a` contacts and `b`
noncontacts, the two costs are `a(1 − u)` and `bu`. They meet at
`a/(a + b)`. For increasing cutoffs, two rules with respective error
counts `(m,f)` and `(r,s)` meet when
`(f − m − s + r)u = r − m`. Equal slopes give either no crossing or
identical costs. The [earlier grid](https://github.com/sepahead/pid-rs/blob/51b6029b5db0611a3a50f72113d496141ba24ceb/audit/research/sensor-decisions/matched.py#L97-L108)
covered only some of these prices. [The revised comparison](matched.py)
uses every group frequency for each encoding, every relevant crossing
of cutoffs, both endpoints and the breakpoints of the formulas being
tested. On each interval the two sides are linear. Agreement at both
ends gives agreement throughout. The test also checks the midpoint.
This covers the two specified models. Prices and the count conventions
in this paragraph apply to that cost test only.

The two Python modes reproduced the published numbers. Removing the
case of equal counts and altering the two hundredth-precision formulas
separately each caused its intended failure. These three extra controls
bring [the challenge program](challenge.py) from twelve to fifteen tests.
See the [application review](../result-map/APPLICATIONS.md) for scope.

## Which checks could pass incorrectly?

The [count-report record](../../formal/sxpid3-count-intervals/README.md#checking-the-evidence-readers)
gives the exact theorem and replay boundary. At the input revision an extra
matrix column numbered 18, a numerical sign in place of a Boolean and
cancelling entries could pass the standalone matrix calculation. A duplicate
field left the old graph unchanged. The parsed comparison accepted 852.0
in place of 852. The last probe exercises the comparison. The hosted
byte comparison already rejects a changed file. No invalid kernel proof
or changed published term was found.

The replacement requires signed rows with the expected order, exact types,
unique keys, unchanged record bytes, valid dependency order, full diagnostic
messages and the complete command list. It keeps both the source checks
and the byte comparison. The ordinary and optimized reader tests rejected
14 matrix, 21 graph and 32 replay mutations. The two maps matched the
published bytes. The 43 arrows reproduce the 242 prerequisite pairs among
41 selected declarations. The six-round difference at row 6, column 16
remains −48. Seven rounds reproduce all entries.

An initial local replay stopped because a compiled dependency was missing.
It earned no proof credit. A separate library checkout at
`d13f23b723b8a846827a245b89c10fc7d3f11612` with its full required cache
passed the 10,823 input checks. The input revision and both revised modes
then completed the [stock 4.34.1 procedure](../../formal/sxpid3-count-intervals/README.md).
The 97 command exits and standard-output hashes agree in all three runs
and with the two earlier [Linux records](https://github.com/sepahead/pid-rs/actions/runs/49070749256).
The two rejection files returned 1 for the intended five false conclusions.
The other commands returned zero. Summing command durations gives about
309, 310 and 313 seconds on this local arm64 host. Those sums are not
estimator timings. The record includes exit, output digest and seconds
for each invocation. The 41 proof records match the original bytes.

The fresh checker starts at trust level zero. It admits axioms and skips
unsafe and partial declarations. The term reader uses compiled imports
at a different trust level. The toolchain, kernel, source correspondence,
report decoding, resource limits and compiled estimator require separate
evidence. The new reader tests give no credit toward those open questions.

## Publication checks and remaining work

At the input revision the two sensor reports had the correct installed
PDF bytes. However, the builder rejected the note that describes their
publication. Both kinds failed the same input test in both Python modes.
Of 23 entries only `PUBLICATION.md` differed. The old 13,617 bytes came
from `36bcddf224565163aec0ca8592d1928b52ec694a`. The [subsequent change](https://github.com/sepahead/pid-rs/commit/5925e4dbe870995124500f269ee856181319206c)
distinguished the current selection and earlier evidence. The revised note
has 13,843 bytes. We compared the two paragraphs, kept the source texts
and output requirements intact and changed only this size and digest in
the [active input list](../../formal/latex/embodied-sensor-utility/publication-inputs-v2.json).
The [input check](../../../scripts/check-native-report-inputs.py) at `14df0c4` verified
61 entries in three lists and all six installed PDFs. Its four rejection
cases cover the earlier record, a one-bit change, a floating-point length
and a duplicate key. This check is separate from fresh registered builds.

On 18 December the [successor check](../../evidence/verification-readers-2026-12-18.md)
added a separate PDF reader record to the bias inputs. The lists now contain
62 entries. The original sensor decision tables and comparisons are unchanged.

The [November guide](../../../output/pdf/mathematical-results-guide-current.pdf)
retains its series title. The 14 December revision adds pages 56–74 and
updates the opening page. Its print review used the following twenty questions.

| Check | Disposition |
|---|---|
| 1 hierarchy, 2 typography, 3 grid, 4 spacing, 5 narrative | The decision precedes the proofs. Tables and equations fit. Each page keeps a question or step together. |
| 6 motif source, 7 consistency, 8 restraint, 9 palette, 10 separation from data | Use the existing local style and running heads. No decorative rule or ornament represents a value. |
| 11 redundant labels, 12 grayscale, 13 search and order, 14 print, 15 profile | Text and signs identify the results without color. Check column order against the displayed tables. The 74 A4 pages use searchable type and 52 embedded font entries. Ghostscript rendered the document without diagnostics. |
| 16 links, 17 reproduction, 18 source separation, 19 local dependencies, 20 inspection | Check the Markdown destinations against the PDF and the staged publication graph. Use the existing local renderer and repeated byte comparison. Inspect pages 1 and 56–74 at normal size and the formulas and tables on 59, 63, 64, 71 and 72 at higher resolution. The final edits changed only pages 59 and 63 relative to the preceding complete visual pass. |

An earlier summary, an installed file and a new build answer different
questions. Retain the [earlier guide](https://github.com/sepahead/pid-rs/blob/0bac3cd9defb22b41a77a8042d791a23f8fcbdc0/MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
and all historical proof and publication records. Current checks do not
alter a past failure.

Next test whether a less conservative interval can be proved from the
grouped law, and whether comparable decisions persist on fresh independent
recordings. Specify the coding, storage, threshold, treatment of ties,
losses, training split and stopping rule before observing the test episodes.
Compare both kinds of error, forecast loss and both component bounds.
A model law cannot establish device reliability or a biological mechanism.

## What does exact mean for a signed average?

A scientist reads a small negative synergy. Should this sign affect the
decision to combine two sensors? First check a target that never changes.
The mathematical information is zero. This test also distinguishes two
ways to round the calculation which the original example could not separate.

### From the distribution to a reference answer

Take two binary sources, in order, and a binary target. Give state
$(x,y,t)$ index $4x+2y+t$ for observed values $x,y,t$ in $\{0,1\}$.
The counts in index order are $(0,1,1,1,2,1,5,1)$. Their sum is 12.
Use the categorical definition of Makkeh, Gutknecht and Wibral cited above.
Read each occupied row as a query, once per copy. Write $X$ and $Y$ for
matches on the first and second sources. Put $J=X\cap Y$ and $U=X\cup Y$.
For any of these events $E$, let $r_E$ be the fraction of its rows with the
query target. Write $r$ for the target fraction in the entire table.
All these fractions are positive because the query itself qualifies.

The pointwise signed synergy in nats is the joint information less the two
single-source terms plus the shared term. Substituting their logarithms gives

$$
\log(r_J/r)-\log(r_X/r)-\log(r_Y/r)+\log(r_U/r)
=\log\frac{r_J r_U}{r_X r_Y}.
$$

For example, query 001 has $r_J=1$, $r_X=2/3$, $r_Y=1/2$ and $r_U=1/2$.
Its factor is $3/2$. Multiply the factors for all twelve queries.
If $s$ is their average signed synergy, the rational product is
$Q=\exp(12s)=76441190400/29774625727$ in either source order.

Which binary64 number is nearest to $s$? Put $z=(Q-1)/(Q+1)$.
Here $0<z<1$. Integrate the geometric series for $2/(1-u^2)$
from $u=0$ to $z$. Its integral is $\log((1+z)/(1-z))=\log Q$.
For the first 28 terms write

$$
L=\frac{2}{12}\sum_{j=0}^{27}\frac{z^{2j+1}}{2j+1}.
\qquad
0<s-L\leq\frac{2z^{57}}{12\cdot57(1-z^2)}.
$$

Every omitted denominator is at least 57. Replacing it by 57 and summing
the geometric tail gives the stated bound. Both interval endpoints lie
strictly within $2^{-57}$ of the value with hexadecimal bits
`3fb41d4d04f468e6`. This is half the spacing in $(1/16,1/8)$.
[The rational check](exchange.py) rejects the adjacent value ending in
`e5`. The reference result applies to this empirical law.

### From the represented products to the reported number

Call rounding to the nearest binary64 value, with ties to even, $R$.
For each of the seven occupied cells the program has two already rounded
products. Each is a represented frequency times a pointwise component,
rounded again at multiplication. Let $A$ and $B$ be the exact sums of
those products for the informative and misinformative parts respectively.
The [production calculation](../../../crates/pid-core/src/sxpid.rs) is
$R(R(A)-R(B))$. The two integer arrays for the signs **inside** one exact
accumulator serve a different purpose. A computed product can itself have
a tiny negative value when its mathematical value is zero.

| Calculation on the twelve rows | Hexadecimal bits |
|---|---|
| Historical compensated sums, then subtraction | `3fb41d4d04f468e3`, or `3fb41d4d04f468e4` after source exchange |
| Current component results $R(A)$ and $R(B)$ | `3fc8ef0ddf2c10fb` and `3fbdc0ceb963b913` |
| Current subtraction, either order | `3fb41d4d04f468e3` |
| One rounding of $A-B$, either order | `3fb41d4d04f468e3` |
| Round each difference of weighted products first, then sum exactly and round | `3fb41d4d04f468e2` |
| Nearest number to the mathematical result from counts | `3fb41d4d04f468e6` |

The exact errors $R(A)-A$ and $R(B)-B$ in units of $2^{-56}$ are
$15/16$ and $1/2-2^{-54}$. The final subtraction is exact here.
Its difference from $A-B$ in those units is $7/16+2^{-54}$, less than
one half. Thus the two middle routes agree on this example. The test of
the original defect alone cannot specify which arithmetic took place.

### A table that separates the two routes

We tested all 255 nonempty subsets of the eight states, one count per
state. Number a subset by the sum of $2^i$ over its state indices $i$.
The two calculations differed 84 times on this build. Subsets of size
3, 5, 6 and 7 gave 8, 48, 20 and 8 differences respectively. The first
case by size and then number is 21. It has rows 000, 010 and 100.
Every target is zero. Every fraction in the log formula is one, so
the exact signed synergy is zero. In fact every signed atom is zero.

The rounded component sums are `3fb88c82c19bcf6a` and `3fb88c82c19bcf70`.
Their difference is `bc98000000000000`, or $-6\cdot 2^{-56}$ nats.
Rounding $A-B$ once gives `bc96aaaaaaaaaaaa`. Neither sign gives evidence
that two sensors mislead a controller. Both residuals must remain visible.
The screen does not imply a minimum over other counts or builds.

### Rust implementation and computational cost

The [reproduction steps](README.md#which-rounding-should-the-report-use)
use the stable categorical `discrete_sxpid2` with three one-column integer
matrices. No experimental feature is required. The [small Rust caller](exchange.rs)
visits each subset and then the original twelve rows in both source orders.
The underlying two-source computation has four nodes. For a table of $n$
rows and $m$ occupied states, this caller adds linear work and storage in
$n$ for the inputs and linear output in $m$ for the observed products.
Here $n\leq12$ and $m\leq8$. The audit also recounts each event by a scan
per query for the two twelve-row cases and the constant-target case. This
uses at most quadratic work in the row count apart from rational arithmetic.
The audit reads all 257 records. No fitting, resampling, production timing
or latency claim is involved. A rejected or incomplete run has no result.

The selected source revision above used Rust 1.99.1 on Apple silicon and
CPython 3.13.7. Debug and release gave the same [records](exchange-records.txt).
The first external release link failed. Using the compiler's thin link-time
optimization for that build fixed the link. Both Python modes checked all
three fields against the stable binding and all four printed input blocks.
The seven rejection tests cover a shifted reference result, altered printed
operand, incorrect subtraction, changed component, wrong table, missing
state and empty input. The [production tests](../../../crates/pid-core/tests/sxpid_nsource.rs)
passed all nine tests in both builds. The separate 561-case summation
fixture reproduced in both Python modes. The order guarantee requires
unchanged product multisets. We have no general proof of this condition
for every source exchange, platform or sequence of upstream logarithms.

### Disposition of the review

Plans S11, S11b and S11c in the attempt record distinguish the retrospective
question, the complete subset search and the later rational bound. Both
advisory reviews proposed specifying the final subtraction. They separately
reconstructed the first counterexample. One estimated the real logarithm
with decimals. The other gave an interval argument. We retained the latter
after checking the tail, both source orders and the adjacent rounding cell.
The four advisory programs and outputs are under `exchange-advisory`.
The same limits on shared inputs and exposure apply. We did not change
the estimator, any tolerance, the four-coordinate Williams–Beer or continuous
PID2 reductions, or the pointwise inversion.

The [revised numerical report](../../../NUMERICAL_ASSURANCE.md) keeps the
twelve arithmetic alternatives and fifty review questions in section 8.
The new checks apply to its categorical rows. Full counting answers the
constant-target question. Compensated summation fails on the historical case.
A single signed sum and a sum of rounded differences each change the
calculation. A tolerance can hide both. The new three-row case replaces
a proposed abstract rounding example because it reaches the actual program.
A universal implementation proof and bounds on the preceding operations
remain open. Reopen this assessment if the arithmetic, build or evidence changes.

We applied the same twenty visual questions listed above to the
[23-page report](../../../output/pdf/numerical-assurance.pdf). The hierarchy,
tables, caption order and spacing keep the earlier design. The existing
motifs and palette carry no data. The labels, signs and table order are
readable without color. The A4 paper retains 25 embedded font entries
and searchable operands. We inspected every page at normal size and
physical pages 7 and 10 at higher resolution. Ghostscript gave no diagnostic.
An attempted relative PDF link failed the report's link policy. The paper
now gives the local script path as text. Both exact and cross-toolchain
checks passed on the local installation along with all 48 checker controls.
These checks do not constitute a build on another system.

## What do the examples print?

Suppose a reader adds the four printed atom estimates. Should that sum
equal the printed joint information? Before this revision the
[continuous example](../../../crates/pid-core/examples/ksg_and_pid.rs)
printed the sum with an equality sign and the name of the joint information.
It did not print the joint estimate. At the input revision these two values
already differed on the example itself.

The ideal model uses two independent standard normal sources and an
independent standard normal noise variable. The target is the sum of the
sources plus 0.2 times that noise. The 500 simulated rows use the two
original source scales. The full-dimensional model is a premise. The
pseudorandom rows cannot verify it. This example uses the **continuous**
redundancy estimator of [Ehrlich and colleagues (2024)](https://arxiv.org/abs/2311.06373v3)
and three mutual information estimates of [Kraskov, Stögbauer and
Grassberger](https://doi.org/10.1103/PhysRevE.69.066138). The third
neighbour is used throughout. These estimates share rows. Their errors
can be dependent. No categorical sign theorem applies.

Let $x,y,j$ be the two single-source estimates and the joint estimate.
Let $a$ be estimated redundancy. With exact arithmetic the remaining
coordinates are $x-a$, $y-a$ and $j-x-y+a$. Adding all four gives $j$
by cancellation. The program rounds the two differences and rounds the
exact sum of the four represented synergy inputs. It keeps the signed
marginals. Signed inputs alone cannot ensure exact reconstruction after
rounding.

The following numbers are in nats. The joint estimate had bits
`3ffde99b264795d9` on the local build. Its spacing is $2^{-52}$.

| Calculation | Result |
|---|---|
| Add the displayed values 0.1662, 0.2547, 0.2137 and 1.2350 | 1.8696 |
| Display the joint estimate to four decimal places | 1.8695 |
| Add the four stored atoms as exact rational numbers | $j+2^{-53}$ |
| Round that exact sum, with ties to even | `3ffde99b264795da` |
| Add the four stored atoms in the order shown, in binary64 | `3ffde99b264795da`, also displayed as 1.8695 |

The exact sum lies halfway between adjacent values. The last bit of
the higher value is even. This explains the result of rounding the sum
once. Ordinary successive additions happen to give the same answer here.
The [constructor](../../../crates/pid-core/src/pid2.rs) checks reconstructions
with its own reducer and an inclusive allowance of 32 ordered positions.
It does not test the printed decimals or the result of every addition order.

Both runnable examples now print the joint quantity, the sum before
display rounding and the signed difference. The [categorical gates](../../../crates/pid-core/examples/discrete_sxpid.rs)
gave differences of $-2^{-53}$, zero and $-2^{-52}$ for exclusive or,
AND and the two-bit copy respectively in this run. The two-bit copy
keeps both independent bits in the target. It differs from copying a
single bit into both sources. These observations concern the stated builds.
A different last digit is a reason to compare inputs and operations.
It is insufficient evidence of a change in the underlying information.

**Review and costs.** Plans S11d and S11e cover the examples and their
consumers. The two separate critiques identified the untested equality
and the generator labels. One reconstructed the last-bit difference.
The integration review compared the actual Rust fields. With
`experimental-continuous` the example calls `pid2_isx_estimate` once
and `Pid2Result::from_estimate` once. This avoids repeating the two
marginal estimates. It keeps the three one-column inputs and the same
estimators as `pid2_isx`. Displaying the sum and difference adds constant
work and storage. The existing neighbourhood searches still determine
the cost. No timing or predictive benefit is claimed.

The `examples` records in the attempt file include the two transcripts,
a separate caller, its eight binary64 fields after the short display,
and the rational comparison. The caller uses the seeded input of the
runnable example to supply the three missing columns of the
[crate documentation](../../../crates/pid-core/README.md). It checks
the old scalar and PID calls against the new calls at bit level.
The two Rust builds agreed. The two Python modes agreed.

The benchmark and the example use plain shifts by 13, 7 and 17 bits.
Neither multiplies the output word. The example retries a zero first
uniform draw for Box–Muller. The benchmark uses a floor. A separate
[projection test](../../../crates/pid-core/tests/preprocess.rs) feeds
a multiplied word back into the state. We corrected the descriptions
and kept all three sequences. The benchmark is a link destination in
the sensor report. It is absent from the 23 input records, so this
comment change requires no new input digest there.

The leading five principal directions span a unique subspace when the
fifth singular value exceeds the sixth. Rank above five alone permits
a tie. The test now checks the computed gap on its centred 40 by 15
fixture. A separate reconstruction with SciPy 1.17.1 gave about 2.1840
and 1.8936. This is a numerical check on those rows. No general error
bound for the singular values follows.
