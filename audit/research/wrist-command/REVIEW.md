# How far does the recovery evidence reach?

Sepehr Mahmoudian · 29 December 2026. Cite the exact project commit. [Results with definitions](RESULTS.md) · [Executable checks](REPLAY.md) · [Software citation](../../../CITATION.cff)

The decision is whether to accept, reject or recover a requested acceleration in an **offline table**. For the available simulator, keep the full recording and compare the export with it. When only a reduced report remains, ask which original commands could have produced it. Use the complete set of possibilities if it is justified. Return no answer when the report has zero or several possible commands. If every legal report must have one answer, a label computed before a fault can help under the conditions in [the proof](RESULTS.md#the-pair-test-and-its-proof). No live intervention or physical measurement follows.

## Sources and scope

The [input record](packet.json) fixes the library, two NEST neural simulator builds, CREBAIN simulation and Neuro-Cybernetic Protocol software development kit. The [later reader](https://github.com/sepahead/crebain/tree/9e72281f0f6dd298504c757b8b61243d8f93b325/integrations/ncp2-routes) was tested separately. The [reader repeat](repeat.json) specifies the expected values. The [file list](files.sha256) binds the study data, scripts, proofs and vector diagrams. The following source hashes identify the copies inspected. They do not authenticate the publishers.

| Source and specific use | SHA-256 |
|---|---|
| [Makkeh, Gutknecht and Wibral, Introducing a differentiable measure of pointwise shared information, version 5](https://arxiv.org/pdf/2002.03356v5), equations 6–8, 13, 15a–b and 17 | `5939ce0f4c727f1998040421c07a1689af1b8d9a35a0ee3c83fe25cd85263dc6` |
| [Wu, Li, Zhan and Guan, Modeling and Analysis of the LatestTime Message Synchronization Policy in ROS](https://doi.org/10.1109/TCAD.2024.3446709), 2024, mechanism only | `ba73f60208da0e426b345b788b2ae8f1b9e7fdcfe2b868fc8e6934e81d7162d2` |
| [Robot Operating System 2 implementation, revision 954ae02](https://github.com/ros2/message_filters/blob/954ae02c9e100b42a33c9313f638179f0428a135/include/message_filters/sync_policies/latest_time.hpp), lines 28–38 and update policy | `19d725c3dee760d3c1336d5b18eb47eeec1557fec05dde5317fb30a74afb0645` |
| [NEST 3.10 model update](https://github.com/nest/nest-simulator/blob/v3.10/models/iaf_psc_alpha.cpp#L247-L357) | `8bbce9465f288bd9bc710ddc432a86a3b9d9d2ed42fe92569a662ea3318f90a6` |
| [NEST 3.11 model update](https://github.com/nest/nest-simulator/blob/v3.11/models/iaf_psc_alpha.cpp#L247-L359) | `cbce95c855dbedcfe78752aaecbd1b9113a5ab845caa51e858981e904b7a83d3` |

The prior input was the 27 December design *Which wrist command survived an export error?*, revision R1. Its plan, sources, proof, recordings and projection have separate digests under `prior_material`. It supplied the four error groups, command-only label, wider integer range, example with a 6.4 difference and the 52-label construction. We replayed its six named Lean declarations with its own 4.35.0 tools and examined its four example pairs. We rechecked its stored recordings, direct calculation and Rust comparison. Its time measurements are outside the current comparison. The present derivations, code and measurements can be tested without access to that earlier work. We reproduce the assumptions and decisive calculations in full. An unpublished design is evidence of prior exposure, not a claim of publication or scientific priority.

The [project recovery test at the source revision](https://github.com/sepahead/pid-rs/blob/ffb2168bca9fc6683349d9621639403dee51800f/reading/decisions.md#when-can-the-target-survive-a-false-reading) connects partial information decomposition (PID) with compatibility of reports. The categorical shared-exclusion definition supplies the clean matching event. The project compares **intersections** of surviving groups to decide exact recovery. The result transfers through the proof for this particular projection, command and allowed replacements. The alternative graph calculation follows standard [zero-error coding](https://doi.org/10.1109/TIT.1976.1055607). The new study restricts the older example to a justified range for these cells. It constructs every normalized pair, tests older values, compares partial recovery rules and checks an actual export reader. The simpler method can settle the same finite decision without calculating information.

## Three review passes

1. **Derive.** Read the ordered additions and limits, individual and population routes, input feedback, observation windows, event sender records and body requests. Derive the projection from the units and order. Derive a conditional upper bound from the cell equations. Check the first window at six currents and cross the allowed input pairs. Use the four-group intersection test and look for indistinguishable states. The [study plan](packet.json) records the proposals before the new runs, with the older material already exposed.
2. **Challenge.** Enumerate replacements, count conflicts directly, construct the actual alternatives from raw schedules and compute loss from matched row indices. Separately compute the graph, prove upper and lower bounds, try a lower modulus, change endpoint conventions and omit the west reading. The [lag](lag.json), [graph](scope.json), [policy](practice.json) and [boundary](boundaries.json) plans describe successive questions. The same outcomes informed later questions. Test the present application with a changed response and a revised journal. Recount each exported contribution by sender. Include negative evidence below.
3. **Integrate.** Compare the figures, article, formulas and command examples to the accepted tables and formal assumptions. Compare the rebuilt release client against exact counts and high-precision logarithms. Recheck all 392 records with the published reader. Rebuild both neural environments and repeat the controls specified in [the repeat plan](repeat.json). See [the reproduction record](REPLAY.md) for what ran and how to repeat it. The public reader and print checks concern presentation, not additional data.

### What the reviews changed

The artificial intelligence assistant proposed and revised arguments, implemented experiments, inspected outputs and incorporated separate written critiques. These are review roles, not names of human referees. Their sources overlap. The critiques were requested separately before their conclusions were combined.

- **Decoding and reachability reviews.** The gap of 64 between integer commands requires an excluded value in this configuration. A trusted plan or step lookup can remove the need for any label. We retained the wider case as an explicit counterexample to transfer and tested the narrower support separately.
- **Export contract and range reviews.** Agreement between a journal and a table can miss a shared change. Bind the input bytes as well as decoded values. Check every axis against the limited duration and attainable speed of these runs. This check is specific to the tested plan type.
- **Application review.** For the article with digest `1619087ebe23a0504ddf1225fab81a9a7c4a84c92c68f9a114475599888d019d`, the reviewer compared all steps and identified the stronger no-label decision rule. The simple disagreement test wasted information. The revised article identifies which west report survives, how the other channels enter and how much the stronger rule adds. It includes a comparison against the easier rule that uses unequal counts.
- **Mathematical review.** A separate reviewer derived the 51-label two-input alternative, checked the numerical claims and distinguished command encoding from arbitrary changes to stored bits. We kept both 51 and 52 with separate hypotheses. The article explains when a cumulative value is also an atom. The [additional checks](BoundaryChecks.lean) and [enumeration](boundary.py) test the two reviews' proposals. These are retrospective extensions. Agreement on the earlier models gave no automatic credit to the new ones.

The last two reviews used the same archived recordings and sources. They did not supply additional NEST, Rust, Lean, solver or timing trials. The author-side runs below executed the tools. There is partial implementation independence from the separately written count and interval calculations. The source definitions, observations, machine, research process and custody are shared. There is no independent institution, blind selection test or recorded external human adjudication. An independent reviewer should start from the input traces and allowed changes before reading the choices of labels.

## Which route should an application use?

| Route | What it costs and when it works | Decision and reason to reconsider |
|---|---|---|
| Leave a complete recording intact | Storage for the whole run and a working reader | Preferred. Revisit only if the consumer must use less information. |
| Keep only the recorded request | A single value is enough if the field is correct | A change to that field defeats it. Suitable with trusted retrieval. |
| Recompute from the two east inputs | Two values and ordered limits | A wrong input can change the answer. Suitable if inputs are protected. |
| Use an erasure marker | A reliable indication of absence and no other change | Sufficient for a missing group. Fill-before-check can destroy the evidence. |
| Reject any input disagreement with the request | One integer calculation | Always correct on acceptance here but often discards a recoverable answer. |
| Check whether the duplicated counts disagree | Compare two existing fields as well | Recovers most of the additional previous-step cases. Use only if the one-group premise holds. |
| Enumerate all permitted explanations | Store the input domain and two pair tables | Fewest necessary refusals for that model. A smaller unjustified table can give a wrong answer. |
| Restrict to old values of known trajectories | Save the recorded sets and donor rules | Helps on the exposed schedules. New trajectories break the premise. |
| Store only a sign | Three labels | Does not separate same-sign commands. Reconsider if the actual target is direction alone. |
| Keep a subset of command bits | A mask and the selected bits | Six suffice for these cells. Five do not. Useful if ranking has a real cost. |
| Rank the admissible commands | A small integer calculation and five bits | Minimal length for the cell model. A sixth drive spike can invalidate it. |
| Use the wide command code | Six bits plus a special case for the maximum | Works on all 561 pairs for this transfer rule. No protection from joint damage. |
| Use a label of the input pair | Six bits and both exact inputs at the writer | One fewer label on the wider model. No reduction in bit width. |
| Copy every distinct command | Six or seven bits and a separately protected field | Necessary without the west count under these group assumptions. A common failure can corrupt both. |
| Minimize expected cost using probabilities | Needs a distribution of clean inputs, error likelihoods and costs | No such field study is available. The tested objective is worst-case exactness. |
| Change live transport or the controller | Requires new compatibility, timing and prevention evidence | The ambiguity occurs after verified recording. No case for this change in the tested system. |

## Scientific checks

Each row names five challenges and their disposition. Questions using the same evidence do not supply separate replications.

| Questions | What was challenged and what remains |
|---|---|
| 1. Decision. 2. Target. 3. Unit. 4. Time. 5. Authority. | Recover the requested acceleration of one named channel for one completed interval. Differentiate east and west, request and body response, current and completed window. No action or actuation is authorized by the table. |
| 6. Measurement. 7. Source identity. 8. Duplicate reading. 9. Order. 10. Saturation. | Check cell identifiers before summing. The two drive copies share the sender. Limit after every addition. Reducer clipping does not imply body saturation. The short-run speed bound applies only to initial rest and no scheduled actuator fault. |
| 11. Alphabet. 12. Positive support. 13. Zero rows. 14. Attainability. 15. Endpoints. | Separate possible symbols from used ones. Enumerate the cell and wider supports separately. Include endpoints 0 and 100. Verify each cell-model input pair by construction. A time window including both endpoints would invalidate the spike-count proof. |
| 16. Cell identity. 17. Current bound. 18. Voltage units. 19. Update error. 20. Reset. | Compare the two source updates, defaults, grid and event times. Check ceilings in microvolts. The error allowance is conditional. No incoming synaptic spikes are present. An earlier reset rule, changed delay or different cell requires a new argument. |
| 21. Single change. 22. Known location. 23. Missing field. 24. Shared failure. 25. Donor restriction. | Include unchanged values as possible replacements. A visible omission is easier. Joint failure defeats the copy. A previous value is a special replacement and need not realize the unrestricted counterexample. |
| 26. Necessity. 27. Sufficiency. 28. Ties. 29. Impossible report. 30. Encoder access. | Construct both explanations in the reverse implication. Test all assignments, not just distinct outputs. Refuse ambiguous and impossible rows. The minimum of 52 uses a function of one command. With both inputs the minimum changes to 51. |
| 31. Why PID. 32. Which definition. 33. Which groups. 34. Cumulative or atom. 35. Other PID measures. | Test what the clean shared value misses. Use the categorical union of matches. Explain the bottom node in the two-source calculation. No use of a continuous estimator, minimum-information measure or optimization-based decomposition. None is needed for this zero-error test. |
| 36. Mutual information. 37. Conditional information. 38. Direct loss. 39. Failure utility. 40. Fisher or Bayesian design. | Knowing each intact group determines the target is too weak. Conditional entropy zero on each intersection gives an alternative test. Count wrong and rejected answers directly. No prior, likelihood, differentiable parameter model or application costs support statistical design here. |
| 41. Learning. 42. Fixed-model removal. 43. Retrained removal. 44. Calibration. 45. Causality. | Nothing is learned on the cell supports. Omit the west field with the rule fixed. Re-optimize code assignments on exposed trajectories and label that dependence. Neither exercise establishes a calibrated forecast, a physical intervention effect or a performance record. |
| 46. Sampling. 47. Serial dependence. 48. Selection. 49. Multiple looks. 50. Generalization. | Count each schedule, interval and substitution with stated multiplicity. Neighbouring steps and paired releases share inputs. Later questions used exposed outputs. No significance tests, stopping-time inference, error rates or future-recording guarantees follow. |
| 51. Rounding. 52. Rejection diagnostics. 53. Proof dependencies. 54. Solver translation. 55. Code refinement. | Compare integer decisions and decimal log sums with a fresh Rust client. Demand the intended failures and the exact theorem consumers. Review each solver encoding against the equations. No proof covers compilation, binary64 rounding or the parser. |
| 56. Coverage. 57. File identity. 58. Independent implementation. 59. Human review. 60. Deployment. | Check rosters before and after runs and match computed outputs. Require all steps and both versions. Distinguish reuse from new data. No claim of independent custody, human review, production reliability or real-time scheduling. |

## Negative record and execution history

The following is a condensed attempt record. The names identify the stages of this study. Internal logs include machine paths and transient session identifiers. Those paths, large temporary build trees, the prior unpublished bundle and full model conversations are outside the public record. The current [source list](files.sha256), [commands](REPLAY.md), [plan](packet.json), [controls](controls.json) and resulting data preserve what a reader needs to test the present claims. There was no held-out judge or best-of-several empirical selection.

| Attempt or comparison | Result and action |
|---|---|
| Historical command example | The 52-label case is correct on its own support. The interpretation that the two inputs in its six-bit collision occurred in this circuit failed. Retain the former and reject the latter. |
| Initial run 1 | NEST informational output preceded the default-parameter record. The parser stopped. Suppress the informational output before initialization and still require the whole record, version and defaults. |
| Run 2 and recount | Both versions returned 186 single steps and ten 64-step series each. Rechecking the 20 prior long schedules agreed. Both current projections match. The [event calculation](trains.py) checks timestamps, left and right endpoints and counts separately. |
| Unordered reduction | Limiting only the final acceleration failed in 256 steps per release. The prior clean table used the ordered rule and remains correct. |
| Initial projection proof | An unavailable tactic and unresolved arithmetic obligations stopped compilation. Reworked the argument with integer inequalities and explicit substitutions. Rebuilt the same consumer types. No first-run credit. |
| Initial complete proof driver | A missing executable path interrupted fresh replay. Use the selected Lean directory and require the complete command roster. A read-only check never substitutes for this run. |
| Decision comparison 1 | A prior comparison used a different key for the low six bits. A key lookup failed. Map the keys explicitly and compare **values**. No inference from the failed run. |
| Decision comparisons 2 and 3 | The independent classifications agreed. Limit decimal caching to one fixed-precision calculation and test a different caller precision. The saved table did not change. |
| Approximate search | No matching past-value pair for the five-bit collision in the selected grid. Both the approximate development check and the repeated control runs passed. The approximation cannot exclude other schedules or implementations. |
| Timing comparison 1 | Splitting a schedule identifier at every hyphen failed on a single-step name. Split only at the first hyphen. The failure occurred before the timed comparison. |
| Timing comparison 2 | Recounted all recordings, checked the five repetitions and retained raw times, per-file identities and operation orders. No estimate of worst-case latency. |
| Early reader test | In a development reader, agreement between two edited outputs missed an artificial joint change. Raw file identity also needed to distinguish a whitespace edit. The published CREBAIN reader adds the source roster and the no-saturation and applied-value checks. It does not authenticate sources. |
| Environment repeat | Recreated both installations and repeated the whole clean campaign. Different recording identifier bytes and the same observation table are consistent. The published reader gave the same counts, including 1,494 limited additions. |
| Additional proof attempts 1–3 | A reserved keyword in the Boolean argument led to a parser error. The second version renames that argument. A missing model import then prevented elaboration. After adding it, automation did not instantiate the required uniqueness premise. These were failed proof attempts, without evidence credit. |
| Additional proof 4 and its replay | Instantiate that premise at each possible answer. All seven additional consumers, printed terms and axiom lists passed. Negative cases fail by explicit false judgments. The first 17 results and their original proof driver remain separately checkable. |
| Two-input comparison and partial recovery | Recomputed by generating allowed reports, grouping by their originating command and checking all eligible answers. Ordinary and optimized runs on Python 3.11 and 3.14 agreed. The sum of both inputs modulo 51 always recovers on the wider set. Modulo 50 admits the specific conflicting pair in the article. |

**Open boundaries.** There is no proof that an arbitrary physical system or compiled NEST build meets the voltage premise. We have no observations of a real dashboard corrupting this table or of an operational need to store just five bits. The prior work, arithmetic checks, figure checks and repeat runs do not establish adoption outside the named export. Reopen deployment only for a concrete consumer with documented storage, timing, metadata, fault and cost constraints.

## When the program lost an explanation

Two separate advisory reviews examined the initial program with [input list](reader-attempts.json) digest starting `5c7bea19` before sharing conclusions. Both found that a Python iterator could change a valid refusal to a wrong acceptance. They used the same archived sources and machine. One compared the complete received domain under both supports. The other checked the 27 combinations of support and label rule, the losses under copying and the final function calls. Their calculations do not supply independent data or a formal program proof.

| Finding | Earliest failed check | Change and limit |
|---|---|---|
| R1 | The first scan consumed the input. In the 186-pair example the low five bits leave commands 18 and 50 possible. Both readers lost 18 and returned 50. | Save each finite input row on arrival. Build every index from the saved data. Require an attainable report before applying either shortcut. Reject a missing explanation. A complete design remains the caller's responsibility. |
| R2 | A group iterator also lost entries. The loss of a two-row example rose from zero to 0.346573590279973 nats. The arithmetic identity still held for the wrong event. | Save every group. Preserve repeated observations in a score. Require a nonempty set of tests. Check a single empty intersection separately. |
| R3 | An invalid clean command, a label outside its alphabet, a Boolean used as a count and several invalid reports passed an earlier reader. Empty designs and empty comparisons sometimes succeeded. | Check types, ranges, drive copies, the request and a deterministic label per clean pair. Check support membership rather than only the size. Require all named decoders. |
| R4 | An empty Rust comparison passed if the reference tables were also empty. A displacement of 0.000000000100001 nats passed when subtraction used four significant digits. | Require all 17 code and support combinations for both group families. Compare the finite decimal **strings** as exact rational numbers. The absolute tolerance remains 0.0000000001 nats. Test both boundaries and both sides in three decimal contexts. This check compares printed values. |
| R5 | On 151,404 assignments of the 31-label code, a wrong final return on a clean row survived the earlier sweep. It called the candidate calculation but never called the function that returns a command. | Test every final return or refusal in the same sweep. A deliberate substitution of 49 for 50 must fail. A guess on a two-answer report must fail too. |

The initial callers in [the calculation](decision.py), [the support comparison](boundary.py) and [the copying test](scope.py) used lists or tuples. Their 27 label and support comparisons used 1,535,988 assignments on the smaller support, 3,245,385 on the wider support and 198,192 on the observed pairs. Their results remained byte-identical after the repair in both Python modes. The separate [whole-domain check](REPLAY.md#check-the-recovery-code) uses a constant label and includes impossible reports. In the smaller model the 12,510 ambiguous assignments arise from 5,580 east changes, 930 drive changes and 6,000 request changes. The wider model gives 22,400, 5,180 and 23,255 respectively. The three counts overlap in terms of **reports**. A change to a constant label alone contributes no ambiguity.

The first repair trial stopped during import. The source edit had not applied to one file. No checks from that trial counted. The second trial ran the report comparison, decision tables, partial reader and label assignments in full. [The previous checks, inputs, outputs and revisions](reader-attempts.json) preserve the earlier failure. The [new controls](report_tests.py) are independent of the study's replacement generator. Both use the same specification. The same process can make a mistake in both. The corrections concern offline study code. They change no recording, underlying theorem, simulation, controller, transport, CREBAIN export or public Rust operation.

### Complete repeat after the reader repairs

On 28 December 2026 the full check ran from 16:58:39 to 17:16:57
in Coordinated Universal Time. The two Python modes gave the same
output. Each verified all 61 inputs in [the earlier list](https://github.com/sepahead/pid-rs/blob/c03972a37d57e4793e75eb251c0c9c32673d981b/audit/research/wrist-command/files.sha256),
whose SHA-256 digest was
`39f6a9e47573874d55b6b5eef7684be46482dbdc078c717f1c42cda8840e72cb`.
Each compared the two readers with the possible answers on all
623,271 reports for each of the two domains. Each ran the compiled
client, the proof checks and both solvers. The calculations gave the
same result tables as before the repairs. They do not prove that the
program works on every representation of its inputs. Use the
[commands and exact scope](REPLAY.md) to repeat these checks.

## Publication checks

The original three scientific diagrams use [generated values](figures/draw.py). The review considered these twenty properties.

1. **Hierarchy, typography, grid and spacing.** Check the title, units, labels, numerical alignment, long minus signs and column boundaries at reading size and at increased size.
2. **Narrative order, motif source, motif consistency and restraint.** The figures proceed from one collision to the minimum labels and then to rejection. They use the shared project drawing code. No decorative marks represent unmeasured signals.
3. **Palette, pattern meaning, redundant labels and grayscale.** The white background is opaque. Numbers, row names and marked changes carry the message without color. Both bar charts start at zero. Rejection bars use the same zero-to-50-percent scale in both columns.
4. **Text search, print fidelity, page profile and link safety.** The diagrams have real text and an accessible description. Check vector labels and captions in the installed report. The online version links directly to the large image. The enlargement is not a second dataset.
5. **Deterministic output, source separation, portable dependencies and rendered inspection.** The standard-library program reads the saved results. It compares all drawings in both Python modes. The drawing source, data and rendered views are distinct. Inspect the geometry of the rendered file with the specified fonts. See [the common rendering procedure](../../../reading/reproduction.md).

[Return to the calculation](RESULTS.md)

## Two worlds

29 December 2026. [What the decision means](FEEDBACK.md) · [Run the comparison](REPLAY.md#repeat-the-two-world-comparison). Earlier dated records above retain their original scope.

**Object and custody.** The claim concerns exact signed requests after every addition and limit. The setting task concerns equality of **ordered sequences**, with the input known. The finite distribution gives equal weight to all four settings within each of ten schedules, then averages over those schedules. Use the complete case list for each simulator release separately. See [the address question](WORLDS.md), [controlled comparison](feedback-plan.md), [prior checks](feedback-checks.md), [history analysis](history-plan.md), [field subsets](field-plan.md), [Rust comparison](rust-history-plan.md) and [drawing plan](figure-plan.md). The hash table in [worlds.json](worlds.json) identifies the first five. There is no claim that selection of the question or use of the records was blind.

* **Setup.** Local program at CREBAIN `89ef72fe93ef155a39794dee6f580e0a23848308`, Neuro-Cybernetic Protocol software `52716db0f7448b1caf7ddc1bb9ddd788d34f69a0`, body and model digests in [the earlier packet](packet.json), dependency lists in [the repeat plan](repeat.json). The pinned [route](https://github.com/sepahead/crebain/blob/89ef72fe93ef155a39794dee6f580e0a23848308/integrations/ncp2-routes/examples/many-to-many.json) has its own plan version 1. This number does not select a wire protocol. East receives three coordinates and west receives six. Four of the nine coordinates across the two worlds are unused.
* **Attribution.** [Makkeh, Gutknecht and Wibral, revision 5](https://arxiv.org/abs/2002.03356v5) supply the categorical functional. [The target-copy note](../../evidence/finite-target-copy-mgw-synergy.md) supplies the signed synergy formula G8. [The recovery argument](../../../reading/decisions.md#when-can-the-target-survive-a-false-reading) supplies the intersection test J6. The intervention, logged support, missing-field analysis and finite examples are project work. The original paper also suffices to compute each PID value directly. Neither G8 nor J6 is a prerequisite for direct enumeration. G8 explains what zero rules out. J6 tests when a clean match still fails under substitution.
* **Alternatives and exposure.** The design compares twelve strategies. The full paired control output was visible in the earlier campaign. We analysed all settings and all inputs. After seeing the command differences we asked about PID and the best choice of side. The choices use the same cases for selection and description. A reviewer proposed a mixed pair of fields before the complete subset test. The additional search uses all 32 fixed subsets of the same data. The tests retain all outcomes. These results have no holdout credit.
* **Scope of assistance.** An artificial intelligence assistant developed the programs and documentation, proposed checks, executed commands and reviewed the evidence. Separate runs of that assistant provided written advisory criticism. All shared the project context and input files. Computations that use different code paths can share conceptual errors. There is no independent institution, separate data collection, candidate-inaccessible judge or new human disposition. Source versions and selected diagnostics are retained. The model's training exposure, complete internal state, deterministic replay of its responses and private execution environments are not available in this record.

### Pass one, trace the inputs

The earlier twenty recordings, initial 392 runs and repeated 392 runs were read with `runs.py` under normal and optimized Python. Verified all three file inventories, simulation summaries and projected observations. In the 392-run sets only twenty long runs enter the address comparison. Single-step cases are controls. The new reader independently selected the world requests, adjustment fields, cell times and applied accelerations from the recorded message bodies. The old and both newer sets of twenty long runs gave the same projection. They provide no extra trials. The four settings study has its own 80 runs with 480 transcript files. It uses no earlier run to replace a failed new one.

**Intervention.** Build a fresh plan for each setting. A disabled link is absent. An enabled link sending zero still includes the previous response identity. For enabled returns the program checks that identity and recomputes the addition from the previous observation. It compares all cell events through the exact time before an adjustment first differs. The first millisecond in a later recording window belongs to the preceding period. The controlled difference includes subsequent feedback in both loops. It does not isolate a particular synapse. No modified command was sent to a real device.

**Sources outside the program.** The discussion takes a separate question from each paper. The following SHA-256 values refer to the copies consulted for this review. A new copy of an online page can differ. These papers neither specify the CREBAIN setup nor verify its outputs.

| Source and question | Inspected bytes |
|---|---|
| [Rudin and colleagues](https://proceedings.mlr.press/v164/rudin22a.html), parallel simulation and physical transfer | PDF `420fc2ac08a7b3d04894e4ad36266e3c7cfc66f6fdc5662e5fcc2931715fdb10` |
| [Ha and Schmidhuber](https://papers.neurips.cc/paper_files/paper/2018/hash/2de5d16682c3c35007e4e92982f1a2ba-Abstract.html), learning inside a model | Web page `b243992e81189a8daf6664370a2340837eb052af922eaeae5bbd9a2e3f042b0f` |
| [Hafner and colleagues, PlaNet](https://proceedings.mlr.press/v97/hafner19a.html), action choice by planning | PDF `1c3aee51ab99649e970815a7f8bccae8c7711addbfc8d50c4853a0d2e742f26a` |
| [Hafner and colleagues, Dreamer](https://pmc.ncbi.nlm.nih.gov/articles/PMC12003158/), policy learning with imagined sequences | Web page `b279b528ddfb0c7ff51a73d331fd5b5dcbd849f93bf47480c312fecb670964c3` |

### Pass two, challenge the assumptions

Two advisory reviews of the world example preceded comparison of their conclusions. One compared 1,280 steps in the earlier twenty journals with extracted message bodies and checked all requested axes. It selected bodies by internal message headers. That test omitted the outer recording checks. The main replay verified the full transcripts separately. The second review examined the body update, first counts and research references. It found an overstatement in a draft. Putting vehicles in one world here does not add collision or aerodynamic coupling. The new account identifies the feedback path and limits causal claims to that intervention.

**A calculation that failed.** A first explanation of the west wrist at step one used brake cell zero instead of one and gave 2,500. The route and the actual recording both give 2,000. The checked reader rejects 2,500 in the request, in the answer and in the drawing. No original command changed. Another adverse example renames the first west drone. Names must be unique within a world. The same name can occur in two worlds. The reader that assumes global drone uniqueness would then fail. Test the scope again on any new plan.

Two separate critiques of the switch design both predicted the silent-cell control before these runs. Their timing and actuator checks are in [the pre-run notes](feedback-checks.md). Prior interrupted review requests supplied no evidence. The test kept the zero effects. For example input 09 can change the spike times without changing any of the named requests. Do not interpret equal final actions as evidence of equal currents, events or settings.

**A delay that a final score missed.** Two further readers used their own counts of the projected records in both Python modes. Both obtained the local factors and the 16 timing-preserving choices. One reader claimed either world separated the four settings at step 49 on input 04. That calculation looked at one pair. The other reader reported the west delay. The first nonmatching step of 10 and 00 is 49 on east and 54 on west. Check all six pairs and reject the earlier claim. This correction leaves the final losses and the constructed substitution at step 64 unchanged. We tested the proposed two-field and three-field choices directly against all subsets. The input identifier would be recoverable from either first request vector on these recordings. The constructed failure from missing context concerns a different table.

**Review questions.** The following ten groups name the checks for this application. The two original uses of a command and the new switch question have different targets. These questions are coverage prompts. Counting them gives no extra evidence.

| Area | Lenses and disposition |
|---|---|
| Definition | Why PID, which functional, target identity, source order, conditioning, logarithmic unit. The categorical value answers a question about local matches. Conditional on input, setting determines both histories. No continuous density or fitted estimator. |
| Support | Prefix equality, impossible combinations, positive query mass, repeated targets, zero commands, silent cells. Use every measured setting once. A missing combination has no invented weight. |
| Baselines | No PID, direct loss, ordinary mutual information, conditional mutual information, other PID, recording settings. Direct matching gives all minima. Ordinary entropy measures total uncertainty. The local overlap formula needs the selected definition. No evidence that this PID beats another. |
| Decision | Equal weights, switch ties, wrong-answer loss, cost of refusal, alternative fault utility, identification. Count forced errors and required refusals separately. No price for a fault or refusal is inferred. |
| Design | All input schedules, duplicate builds, paired starts, serial dependence, data reuse, generalization. Neither 640 steps nor two releases supply independent replications. No population error rate, stopping interval or significance claim. |
| Intervention | Control run, damaged export, one link off, both links off, unchanged direct inputs, later common causes. Keep every loop internal to its own run. No causal inference from an observational PID. |
| Computation | Time boundary, sender roster, route order, clipping, tie rounding, numerical products. Check exact integers before comparing the program's floating-point logs. |
| Method choice | Fixed-model removal, retraining, coverage design, Bayesian design, Fisher information, resource budget. Removing a recording is different from removing feedback. No fitted policy, prior for faults, smooth parameter family or training budget. |
| Failure | Known survivor, unknown survivor, absence versus zero, destination reuse, command versus motion, label preservation. Keep explicit metadata. Failure examples concern constructed changes to an export. |
| Research limits | Selection after exposure, independent custody, version drift, proof scope, field realism, physical transfer. The earlier criterion informs recording practice. No proof covers the complete experimental system. |

### Pass three, integrate and replay

The first campaign launcher supplied an invalid input form to the local file checksum utility and exited before any simulation. The corrected launcher supplied a named file and checked the same four inputs before starting. The complete execution, normal readback and optimized readback returned zero, the same observation digest and the same recording inventory. The independent recount used raw journal intents, all nine positions, direct comparisons of the six pairs and exact loss counts. The [supplementary tests](test_worlds.py) include a moved boundary spike, a swapped input, negative sign, limits, wrong name, changed loss, delay and coverage. Both modes rejected all 38 alterations at their expected checks. The figure reader separately rejected four changed labels.

The expanded checker used all 78 registered inputs, including the 61 earlier ones. It repeated every earlier result line apart from the input total. Both full local runs with `--compiled` and `--formal` returned zero. The checker and roster used on 29 December had SHA-256 values `1d763d055f00ffa499b1e395736eba6e3ad54ad6826c0907d334d1af1b7aaab9` and `2d68e88f905b93be25a78e9befa6fdc921e70b2335abbc5ea95a0e49673b80df`. The standard output of each check had SHA-256 `bbe4a7ab3656b0783e0c35d97ffa32f5c060acec5058c568e9d367052b74bc05`. See [the replay directions](REPLAY.md#repeat-the-two-world-comparison) for the numerical test. Retain the earlier proof scopes. The theorem and solver checks concern the command problems stated above. No new formal proof of the recordings, numerical implementation, controller or simulation follows from these checks.

The new drawings use the same twenty visual review questions as the earlier diagrams. The first drafts could suggest a physical path from the trim cell to east or access to the plan in a guessing problem. We changed the diagram to show only the cells on the path to the opposite world. We named the hidden settings and the known input separately. Labels, letters and left-to-right order carry the comparisons without depending on colour. The drawing code checks both sets of measured values and regenerates the same three files under ordinary and optimized Python. Check the installed guide and the two web themes separately.
