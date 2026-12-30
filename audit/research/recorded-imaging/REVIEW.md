# Review of recorded imaging and the use of a probability as a code

**Execution record of 30 December 2026.** From `1b8faa3a` through `8f1f9b6c`,
the combined study check stopped before running the calculations.
The [reproduction and correction](../../evidence/verification-and-packages-2026-12-30.md#study-results-and-the-missing-workflow-check)
separate the failed jobs from the archived-library and current-source repeats.
Use the combined command in the corrected checkout.

**Sepehr Mahmoudian · 22 December 2026**

[Study](README.md) · [Calculations and figures](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#does-a-second-reading-improve-a-forecast) · [Software citation](../../../CITATION.cff). Cite the exact study revision, the named methods and each recording separately. This is a review of the declared comparisons. There is no clinical or field-performance conclusion.

## Decision and scope

Would two readings justify a second input to a forecast? Would the same choice follow if the output must be a decision, a reusable measurement or an estimate of the original signal? The most useful negative result is the distinction between an expensive observation, an informative code and a suitable probability. The same four input pairs gave counterexamples in both directions. A probability that preserves the inputs can lose a forecast gain. Losing a distinction between the inputs need not lose a particular action.

### What the records mean

1. **Scientific definition.** [Makkeh, Gutknecht and Wibral, arXiv:2002.03356v5](https://arxiv.org/abs/2002.03356v5), equations 6–8, 13 and 15, SHA-256 `5939ce0f4c727f1998040421c07a1689af1b8d9a35a0ee3c83fe25cd85263dc6`. Use a probability mass function on binary inputs and a binary target. The observation identifies the two matching sets. Their union counts the intersection once. Use natural logarithms for nats. The informative part uses event masses, the misinformative part uses masses conditional on the observed target, and subtraction gives the signed term. Count only occupied triples. A formula from a continuous measure, a redundancy minimum or a decision loss is not substituted.
2. **Project mapping.** The log of the ratio of the target frequency within that union to its overall frequency equals the improvement in log score at the very same outcome. Averaging proves the identity on the table. The other comparison subtracts the single loss from the pair loss or its reverse, always specifying the order. The [project extension](../sensor-decisions/EXTENSION.md) concerns fixed distributions. It does not imply gains on future rows. The [worked comparison](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#which-part-of-the-comparison-comes-from-pid) gives the substitutions. The receiver that can relabel a probability is distinct from a receiver that must use it literally.
3. **Recordings.** The sources below supply the measurements. The study selected binary questions, time windows, cutoffs, training and comparison rules. The two signal pairs in people come from different visits. No fMRI trial is matched to an EEG trial. The controls reuse observations. No population effect, signal source localization, causal dependence, structural predictor or biological memory is identified.
4. **From specification to implementation.** [The count program](compare.py) evaluates fraction products and decimal values. [Direct recount](direct.py) expands the same rows, identifies sets by testing individual trials, computes cumulative terms and subtracts them, and checks signs by products from event masses. A separate [Rust client](read.rs) exercises the default `discrete_sxpid2` at `9ccb3580bcafa63f6982a08f8669efddb6b0585a` with binary categorical inputs. The [data flow and time and space costs](README.md#rust-implementation-and-computational-cost) give the shapes and limits. Agreement on the observed triples and test cases is finite evidence. It does not prove a refinement of the paper definition for all inputs or any executable error bound.
5. **Status.** The calculations use no new kernel proof. They do not inherit formal verification from a different result. Empirical equality and inequality signs in the count comparison are exact for the stored tables. Computed means over tables are descriptive. A replay of stored values cannot confirm the physical time of an event. No independent code review by a human, new observation, external certification or hidden holdout is claimed.

### Sources and data custody

- [Lueckmann and colleagues, ZAPBench, first preprint](https://arxiv.org/abs/2503.02618v1). The PDF read had SHA-256 `5268b52ac5613c6f421ffd943c08f28d0704ec4fe480e025df3a79b8ff54feff`. Sections 2–3 and appendices B.2–B.3 give acquisition, motion handling, baseline and normalization. The analysis uses the [traces](https://zapbench-release.storage.googleapis.com/volumes/README.html) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The study groups, windows, thresholds, changes to the task and outputs are identified in the [data note](README.md#repeat-from-recorded-data). At [source revision 7347b3b](https://github.com/google-research/zapbench/tree/7347b3b21a3f332e281b774c945f1505dd966abf) we checked the condition and split code against its Git objects. SHA-256 of `zapbench/constants.py` was `433830cc9bc204ba8fb4ea2f671f39fcf1b54a81d7a4d3fc7afe1d478baa5ab7`. SHA-256 of `zapbench/data_utils.py` was `3bedc6a63c7e935434efa45ef0c13942e4ed73bf93bad639886fb233ebea0d8a`. The [input list](zebrafish/INPUTS.sha256) binds a header and 16 chunks. Its digest is `a125e24c460890e3d1880697b6dd486915b1664df57359f961ffa6c1e6047e47`. Two retrievals agreed. A later repeat used the same release. The copies are not independent biological evidence.
- [Wakeman and Henson, 2015](https://doi.org/10.1038/sdata.2015.1). SHA-256 of the [article XML](https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4412149/fullTextXML) was `3730fef5155bacd2485102f177d13ac25b0855cc231fbc77a0a1d94792a0cb05`. Compare task, photograph sets, timing and conversion with the [version 2.0.0 files](https://github.com/OpenNeuroDatasets/ds000117/tree/74fb8db3352f0cf425f11ebeba6c7a2aa1974c0e), CC0. The release README had SHA-256 `4f23150fbbd52ad7011470f1a9e8200efe67b4b6f03e962735459f2990bbade9`. Use the released identifiers and files. Earlier reports of 19 people do not describe the 16 in this conversion. The [input list](face-task/INPUTS.sha256), digest `9afe95b25fd26f703b176f245369929d18c39104411c7154bc824c5e8a17adec`, binds 300 files. A separate Git tree and annex reference check locates the payloads. The recorded SHA-256 list governs content comparison. Raw human images and recordings are excluded.
- Repeating the human study requires the release, a working file mirror, the [environment lock](face-task/lock1.txt) and compatible reading libraries. Its SHA-256 is `7e1fb13490476507b1a97e96e38a9b0216f1f2d2ba84ebf5291e5f32c76480b6`. CPython 3.13.7, NumPy 2.4.6, SciPy 1.17.1, MNE 1.13.2, NiBabel 5.4.2 and uv 0.11.28 were used on 64-bit Apple silicon. The hash list and release identifiers help compare bytes. They are not third-party attestations. No claim concerns changing data at the same web address.

## How the choices were made

These are exploratory plans. The question, source, versions, split and alternatives were available to advisory model reviewers. They supplied separate first critiques before comparison. The first pair examined the fish split and task from the study design and release description before downloading traces. One emphasized time leakage and unequal time counts. The other emphasized the danger of calling a different forecasting task a benchmark and of equating log loss with lost inputs. Both issues changed the study. A second pair reviewed timing and analysis for the face task. They identified the ambiguity of an MRI volume in progress and the need to compare both single forecasts in each person. A further pair reviewed sender and receiver information and the storage test. Checks of the trigger alignment received separate first critiques of the timing evidence before either amendment. They did not supply new trigger traces.

The proposing and reviewing models could share training, arguments and errors. The exposure of the models before this work is unknown. The same project controlled inputs, code, tests, amendments and the decision to report. Test access permits adaptation. The two implementations share derived tables and the published method. There is no separation of custody, institution or data. No result has strict confirmatory credit, including those computed after a plan was written. Review scope and alternative arguments are retained below. Full generation transcripts, an authenticated external time service, equal-compute treatment arms and independent scientific adjudication are unavailable.

| Route considered | Assumption, cost or failure | Decision and reason to reconsider |
|---|---|---|
| Keep the proposal alone | No measurement or download, no evidence | Retain only for the larger unanswered application. |
| Repeat the official fish benchmark | Predict 71,721 outputs for 32 steps with common evaluation | Out of scope for one bit and one volume. Required for a benchmark ranking. |
| Search groups or optimal windows | Many adaptations to one animal or five people | Use fixed indices and timing. Require a separate evaluation after any search. |
| Always predict the common class | No sensor. Can win on skewed labels. | Count both mistakes and both constant actions. Revisit for a new cost. |
| Use a fitted rate | One training number. Ignores all inputs. | Include for probability losses and check against both constants. |
| Score a single input | One bit, two conditional rates | Include every single reading. Compare the last value too for persistence. |
| Score the exact pair | Two bits and four conditional rates. Sparse bins can hurt. | Main test of the second reading. Keep smoothing and each failure. |
| Use a pooled probability | Requires both inputs and an agreed codebook. Can distort a probability. | Test its literal, lookup and threshold uses separately. |
| Retain one learned bit | Eight possible assignments up to complements. Gains can come from training fit. | Compare every assignment. Fix ties before evaluation. |
| Use mutual and conditional information | Requires labels. Evaluation fit is too late for forecasting. | Good descriptive comparison. It does not identify which shared term the either rule uses. |
| Use another PID | Requires another definition and reference comparison | No other functional supplies this specific union simply by sharing a name or an author. Evaluate another rule if it gives a specified forecast. |
| Fit a continuous estimator | Requires dimensions, units, support and estimation conditions | A different estimand. Keep a direct real-valued comparison for calcium instead. |
| Register anatomy across subjects | Spatial model, motion correction and separate evaluation subjects | No such claim. The structural control tests a constant within a person. |
| Estimate clinical or population benefit | New people, repeated independent recordings or defended dependence model | Withhold. No random split, standard error or significance test can manufacture new animals. |
| Send only an action | One bit for a fixed decision. Cannot generally change costs later. | Appropriate when this is the only task. Reopen for flexible costs or posterior use. |

## Development record and rejected conclusions

Use the linked sources at this study revision as the fixed outputs for replay. Entries preserve the rejected criteria. No unsuccessful plan below is retroactively relabelled as successful.

| Attempt and prior exposure | Terminal result | Consequence |
|---|---|---|
| [Fish 1](zebrafish/protocol.md), metadata and code only | Ambiguous added history | [Fish 2](zebrafish/protocol-2.md) fixes zero borrowed context and the eligible counts before signal use. Require matching dates, ranges and byte checks to reuse. |
| Fish 2, all eight training conditions and eight predetermined groups | Complete on these released traces | The official holdout condition, test intervals, other groups and real-time availability remain outside the calculation. |
| [Face 1](face-task/plan1.md), task, files and initial labels visible | A previous start need not be a completed volume | [Face 2](face-task/plan2.md) uses the last completed volume, the formula and a common eligibility check. |
| Face 2, headers, events and timing visible | Direct matching failed by 37 samples at the first event | [Face 3](face-task/plan3.md) fixes the full event-to-trigger offset observed on 444 trials. The other runs challenge that offset. |
| Face 3, first nine timing records | An edge value 5 is legal and can be mistaken for an additional pulse. See the [earlier check](development/plan3.py.txt). | [Face 4](face-task/plan4.md) fixes the duration and subset rules before response analysis. Check both edge interpretations and keep the original rejection. |
| Face 4, every event required | All 4,425 presentations matched. The earlier criterion rejects 12 runs. | No inference about the electronics. Revisit with photodiode data or a documented hardware rule. |
| [Storage 1](storage-plan.md) and [storage 2](storage-plan-2.md), before response scoring | Ambiguity about whether the decoder knows the table | Bind the table, both tie rules and all four queries. No ranking by total code length. |
| Fitted score comparison before canonical grouping | The [original decimal check](development/structural-comparison.txt) failed for the second input of person 01 with a constant added. Equal products and squared errors had been computed on the same rows. | Count each distinct outcome probability before multiplying by its logarithm. Now require exact fractions for the forecasts, likelihoods, squared errors, decisions and ties as well as equality of decimal losses. |
| Corrected scoring, all 104 primary and secondary comparisons | Complete on the two data sets in this version. All earlier scores are development outputs. | Do not promote selected examples as tests. Keep all cases. New instruments or preprocessing require another comparison. |

**Small witnesses.** The first human event was at sample 26,627 with code 13 starting at 26,590. In person 02, run 3, the single 5 between 13 and 0 broke the count even with correct timing and legal codes. The [timing control](face-task/check.py) reads the actual channel again. It reproduces both original failures on the first nine runs and counts all 15 exceptional samples. The modified timing moved one binary trial label in the response comparison for 04. It moved three in the earlier all-picture comparison and two in the earlier initial-only comparison for 05. These are counts of changed **encoded observations** after refitting, not additional recordings.

The decimal problem concerned adding rounded logarithms in a different order. The corrected [test](check.py) also runs the earlier calculation with 60 decimal digits. Seven of the twenty primary constant comparisons differed, by $3$ or $4$ times $10^{-60}$ in absolute value. The exact product agrees without tolerance. The difference is irrelevant to the displayed precision. Removing the comparison or allowing an unrestricted tolerance would hide an actual mismatch on the next change.

The two loss tables and the code examples were chosen after scoring to illustrate contrasting outcomes. This was not a search for a new predictor. All first, second, rate, pair, either and bit forecasts and the fish last-bit forecasts remain in the result files. Complete individual fitted outputs make selection of informative cases visible.

## Scientific review with fifty explicit questions

Each row names two different checks. Where two checks share inputs they provide no independent replication. This is coverage of possible errors, not a count of confirmations.

| Checks | Observation and limit |
|---|---|
| 1. Decision and 2. cost | Identify the recipient's task. The sign of a loss gain cannot settle mistake counts. The 791 to 795 change shows why. |
| 3. Need for PID and 4. choice of measure | Counting decides which forecast won. Categorical shared exclusions identify the exact descriptive comparison made by the union. |
| 5. Matched groups and 6. target identity | The pair and single models use the same presentation or time and target. The last fish bit changes one input only. Behavioural symmetry judgements are excluded. |
| 7. Alphabet and 8. support | Two bits give four queries. Zero cells remain in the table. The likelihood omits unobserved outcomes. A decoder test can still require all four queries. |
| 9. Direction of implication and 10. alternative derivation | Expand the mean log ratio. Separately compare the two exact probability products. The equality applies to an unsmoothed single law. |
| 11. Joint term and 12. overlap | Check every occupied cell. An observation matching both enters the union once. Repeating the addition gives a different result, as direct selection of the rows shows. |
| 13. Signed terms and 14. cancellation | The cellwise ratios for components are at least one. The signed older unique term in turning, group 0, is negative. Its sum with synergy is positive. |
| 15. Conditional information and 16. forecast | A constant later input has zero information yet can have a better forecast. A positive conditional value can also occur with a loss. |
| 17. Loss from encoding and 18. loss from using a probability literally | A lookup can undo all 32 cases marked P. Open loop, group 5, loses a pair distinction while the literal pooled loss beats the pair. |
| 19. Exact action and 20. monotone action | Test all equal-value classes. Then test all increasing cuts, including both constants. Person 04 separates these actions on EEG and MEG. |
| 21. Rounding and 22. half ties | Compare division of integer fractions with a high-precision decimal calculation. Test 1/4 and 3/4 at one decimal place. Rounding one output twice is not this rule. |
| 23. One-bit selection and 24. changing costs | Fit on training only. Verify eight partitions up to complements, all maximizing masks and the first maximizing index. A fixed direct action cannot ensure a future decision under new costs. |
| 25. Units and 26. source order | Volts and tesla are never added. Use the electrical input first, first box first, or recent input first. MI and log loss are in nats. The original fish signal is dimensionless. |
| 27. Trace selection and 28. preprocessing | Check the first 512 columns without a score search. Baseline estimation and registration may reuse original measurements. A split of derived traces cannot eliminate this risk. |
| 29. Time split and 30. fixed leads | Use published condition boundaries, remove padding, select zero upstream context, drop eight initial targets in each part. Within each set the histories overlap. |
| 31. Missed observations and 32. file integrity | Check 17 fish source digests and 300 human file digests. Account separately for all stimulus events, exclusions and the eligible trial roster. Missing or changed inputs cause refusal. |
| 33. Clock and 34. onset ambiguity | Check order, sample and low byte. Count both button bits and every exceptional edge. Repeat the analysis with the alternative onset. No observation here verifies optical onset. |
| 35. Channel status and 36. feature scale | Check names without spaces, status and units against the headers. Use centred changes across channels with denominator the channel count. A common shift of all channels leaves the statistic unchanged. |
| 37. MRI axes and 38. physical coordinates | Compare reordered box masks with slices of the original array. Count 5,168 samples per box. Header spacing differs. There is no common anatomical frame. |
| 39. In-progress volumes and 40. overlapping responses | Use the last completed interval for the earlier control. Count 16,276 references but only 7,747 different run-volume pairs. No isolated hemodynamic effect is inferred. |
| 41. Exchangeability and 42. effective sample | There is no randomization of fish, people, groups or time. Retain the single animal and five people as such. Equal table weights do not make group traces independent. |
| 43. Multiple comparisons and 44. optional stopping | Report all fitted comparisons. No selection-adjusted test was attempted. Stop on incomplete data. Repeated evaluation and model exposure rule out confirmatory credit. |
| 45. Bayesian design and 46. Fisher information | There is no prior over fault states or calibrated parameterized likelihood for instrument placement. A posterior or local sensitivity objective cannot be deduced from these trials. |
| 47. Deletion versus refit and 48. failures | Fit the one-input baseline from its own counts. A missing physical sensor after installation is a different task. Neither clean-data comparison ranks recovery rules for failed hardware. |
| 49. Numerical accuracy and 50. reproduction | Use exact products for signs and count changes. Check finite floating outputs and the earlier order error. Repeat the raw-to-table and table-to-score routes separately in both Python modes. They share the original files and some dependencies. |

## Three checks of the integrated result

1. **Derive.** Match each original event definition to the program. For the first fish group in gain the two middle fitted pair probabilities are 13/48 and 8/11. Pooling yields 27/58 and 104/201. A whole number separates the actions. At one decimal place both reports give 0.5. This is a counterexample to the assumption that one extra decimal place always preserves the action.
2. **Try to disprove.** Test the signed terms with an expanded row calculation, exact signs and the Rust implementation. Compare bounds and both tie choices with direct mistakes. Change the count roster, direction of a gain, a sign, an occupied cell, a precision, a comparison total, a time offset and an error count. A refusal must name the intended error. It cannot be an unrelated crash. Opposite outcomes in the recorded examples remain visible.
3. **Repeat and compare.** Run the [documented commands](README.md#repeat-the-comparisons-without-downloading-scans) with each compiled profile. The study run used separate working directories and the local verified human mirror for the repeat download command. It repeated the fish downloads, the locked environment setup, raw extraction and the exact file comparisons. A second reader and both Python modes repeated all 104 comparisons, the 20 timing variants and the constant checks. The seven earlier decimal differences were then made permanent tests and checked again with the same compiled readers. That version of `check.py` required 77 refusals. The [additional checks below](#what-a-successful-comparison-missed) bring the current count to 105. The extraction tests require 42 and 8,450 boundary comparisons. All counts are per mode.

| Output | SHA-256 |
|---|---|
| Fish counts | `990c423e689bcf8d18e891f45f3e34bc95f60615c666da0e08a88f7016271a0b` |
| Fish comparisons | `24d91d67016505a5ad5cdff23405bdff7c67706a65abc9774cc76006decd3d41` |
| Human timing | `3ede8b2235275d3f3ce85f6eeb1d2cdf52aff399cf859ba6f0575948f9a582ef` |
| Human image geometry | `17fa9aa758c8c47c4b3befc8922dba262b76412197c2126213fe8f6cf9b78b54` |
| Human counts | `a092d55f9756134e4a24518f3a5e91c762e956a311878389c6f4b3e50f3dd459` |
| Human comparisons | `79354735eae9117ea26412678bb8fda22e5e151f02534d71a33f33e213227f17` |

**What would change the conclusion?** A more useful forecast needs lower loss than a predeclared simple rule with the available measurements in separately collected data. Test new animals and people. Fix processing and the split before access. If the intended use is online, require all upstream processing to be available at the time of the decision. For an anatomical use, predefine landmarks or registration, quantify placement error and include participant-level comparisons. None of these experiments is counted here.

## What a successful comparison missed

A second review of the proposed publication checks found two ways to accept an incomplete record. The observations used the same recordings as the main study. They are tests of checking software. Both failures were reproduced with Python 3.13.7 in normal and optimized mode. See the [outputs and program digests](development/coverage.txt).

1. **Equal numbers with different meanings.** The [first recount](development/before-coverage-direct.py.txt) checked values with Python equality. Thus the number one could stand for a true flag. For the first fish comparison and the first person's primary electrical and magnetic comparison, [five individual substitutions](development/changed-types.py.txt) each passed. A whole study still passed after two changes together. For example, an integer support of eight became a floating-point 8.0 and the flag for probability recovery became 1. The separate comparison against the exact saved bytes would detect such a change in the *file*. The second reader now checks the field names, types and array lengths. It rejects duplicate keys, including a duplicate inside another object. It checks the input digest too.
2. **Results with an incomplete Rust comparison.** The [first analysis](development/before-coverage-compare.py.txt) compared the Rust reply with the very list it had sent. Remove the training table for the first input paired with a constant on the alternative timing of case `e1ra`. The [omission test](development/omitted-table.py.txt) left 179 tables and 1,195 occupied cells. The actual debug and release executables each answered the shortened request correctly. The check succeeded. The saved scores and their digest stayed unchanged because the omission affected only the comparison. This result rules out using that digest alone to establish the scope of the comparison.

[The revised request check](compare.py) rereads the pinned counts. For each timing, split and retained input, it decodes the first source, second source and target from the three bits of each index. It sums over the omitted input and fixes the second bit of the control at zero. It checks the complete key set, each count, every positive cell, 15 mean terms and 12 local terms per such cell before launching Rust. Each reply must then cover each expected record once. The same omission now fails with `requested tables`. This check also compares the totals with 128 fish tables and 897 occupied cells and with 180 human tables and 1,199 occupied cells. In both modes both complete results files were unchanged. There was no missing table in the unaltered comparison.

The [control program](check.py) retains the [earlier 77 tests](development/before-coverage-check.py.txt) and adds 28. Ten change individual types. Four change group types. Five test duplicate keys or invalid numbers. Two change a field set or length. Seven change request coverage, counts or terms. Each rejection must give its specified reason. To reproduce the earlier failures, copy the study with its counts and results to a new directory. There copy the three `before-coverage-*.py.txt` files to their original names `direct.py`, `compare.py` and `check.py`. Run `python3 -IBS development/changed-types.py.txt` and `python3 -IBS development/omitted-table.py.txt PATH_TO_READER` from that copy. Repeat with `-OIBS` and the release reader. Use the same commands in an unmodified current copy to see the corrected responses. The second probe must exit with the named error. These two deliberate changes are controls. They must never supply study outputs.

## Checking the printed wins

**Current location.** The corrected comparison on page 137 of the
240-page edition appears on page 142 of the
[expanded guide](../../../output/pdf/mathematical-results-guide-current.pdf).
The [print review](../../evidence/web-and-print-2026-12-27.md) covers
the new reading. The original observation and plan below keep their
own page numbers.

**IM-PRINT-1, 27 December 2026.** A separate reader compared the
[frequency tables](face-task/counts.json) with the guide and flagged the
zero in the last column of the final row on physical page 137. The
[plan](printed-plan.md) identifies the draft and the evidence available
before the second calculation. The results files were unchanged. The
first observed error is the transcription of one person as zero in the
guide. The reason for that transcription is unknown.

For person 02, earlier time and first presentations (`f2pi`), read pairs
in the order 00, 01, 10, 11. Within a pair list target zero then one.
Training counts were (40, 89), (1, 7), (3, 5), (45, 84).
Evaluation counts were (20, 50), (1, 5), (1, 3), (24, 34).
Add one to each target count after combining matching training groups.
For input 00, the fitted probabilities of target one are
90/131 for the pair, 97/139 for the first reading and 95/139 for the
second. The contribution to the product for the pair is
$(41/131)^{20}(90/131)^{50}$. Multiply by the corresponding factors for
the three other inputs. Each forecast has one product on the same 138
presentations. A larger product gives a smaller negative log divided by
138. The pair product divided by each single product is about 1.071492
and 1.700260 respectively. Both exceed one by exact fraction comparison.
Only this person qualifies in this column. The response count stays zero.

**IM-PRINT-2.** There were 42 wins over the recent reading in the fish
comparison. The number 32 counts those 42 cases in which the pooled
forecast did not also win. The other ten had two wins. Eight comparisons
favoured only pooling. In 14, neither forecast improved on the recent
reading. These are groups and conditions within a recording.

The first version of the [independent calculation](printed.py) assumed
consecutive condition identifiers. It stopped before scoring the guide.
The retained labels omit condition 3. Checking the full set of eight
identifiers and eight groups per condition next rejected the incorrect
human entry in both execution modes. After correction, normal and
optimized CPython 3.15.0 reconstructed the 40 human and 64 fish comparisons,
all eight means for each forecast, both timing conventions for EEG and
MEG, and the win counts. The seven rejection tests include the original
incorrect zero. Decimal logarithms use 60 significant digits only for
display. No new recordings were extracted. The counts, group definitions
and observed study results are shared. This checks arithmetic and the
guide text. It cannot verify the recording process or estimate a
population effect.
