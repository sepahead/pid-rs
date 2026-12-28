# Can we choose a rule from imitation errors alone?

Sepehr Mahmoudian · 28 December 2026. Cite the exact project revision and [software](../../../CITATION.cff).

**No, even in this simulation.** A teacher supplies requested accelerations. A readout turns eight counts of neural firing events into one acceleration. Picking a readout that agrees more often with the teacher can increase the position error when the readout controls the body. Under sensor loss, one rule made 28 fewer errors across 3,240 teacher decisions. It had a larger position error at each of the 12 starts. [Counts and calculations](RESULTS.md) · [Study design](PLAN.md) · [Reproduction and dependencies](REPLAY.md)

## Which claim was tested?

Two categorical variables label the same steps. One labels them by teacher command, the other by the readout symbol. The fit permits a one-to-one assignment of symbols to commands. Each step has equal mass within its table. A label denotes one of three values. A value can be absent. Zero cells have weight zero. Use natural logarithms and report information in nats.

[The prior source review](../partition-agreement/REVIEW.md) identifies the inspected papers by version and byte digest. [Makkeh, Gutknecht and Wibral, version 5, equations 6–8, 13 and 15](https://arxiv.org/abs/2002.03356v5) supply categorical shared exclusions. [Varley and colleagues, published equations 3, 4 and 20](https://doi.org/10.1073/pnas.2300888120) use the same union for entropy. [Meilă, equations 5 and 13](https://doi.org/10.1145/1102351.1102424) give variation of information and classification error. [The pid-rs result G2](../partition-agreement/README.md) bounds disagreement after assigning labels. Its input is the sum of the two unique **informative** terms. The simulation requires neither a continuous estimator nor a population model.

The published definition gives a number for each pair of partitions. G2 explains why it can serve as an upper bound after scaling. This study tests a further idea. Minimize the quantity over the permitted settings to train a readout. Use direct error for the same settings to judge this choice. The two procedures select the same setting here. They disagree on the order of many other pairs. A constructed ten-case example proves that their best choices can even differ. The measurements, classification by error type, price inequalities and feedback comparison are pid-rs work. They add no priority claim for the published quantities or for imitation learning.

### Source to outcome

| Step | Check performed | What that check leaves open |
|---|---|---|
| Paper to formula | Derive the informative terms from row, column and union counts. Use the paired observations as the target for the Rust calculation. | This formula alone does not relate the logarithms to command error. G2 requires a matching argument. |
| Formula to assignment | The [derivation](RESULTS.md#what-changes-when-g2-is-available) gives the bound. Check each positive cell and all six assignments. | The generic matching proof and the meaning of the symbols are separate obligations. An arbitrary permutation of actions on the body is invalid. |
| Formula to software | [Training](train.py) orders reduced positive fractions. [Audit](audit.py) and [cross-check](crosscheck.py) compare the counts, ordering and results. The [compiled client](compiled.py) compares displayed terms on 236 inputs. | Binary floating-point comparisons do not give exact ranks. Rust has no public learner for this experiment. |
| Counts to formal statements | Inspect [the nine cases and unit prices](ReadoutChecks.lean) and [general price comparisons](loss/LossChecks.lean). Fix the count data explicitly. | No formal derivation of the counts from messages, exact logarithm comparison in the kernel or formal proof of the physical model. |
| Requested action to observation | [Protocol reader](recording.py), [direct neural run](direct.py), [motion check](audit.py) and [scalar filter](filter_check.py). [Source versions](packet.json) and [binaries](revision.json) are separate. | Several checks use the same simulator, processor, model, input currents and code. |
| Observation to application | Recompute the means on every declared start, including those with no movement or poor tracking. Compare predictions and feedback separately. | No evidence about a robot, random starts, unmodelled disturbances, actuator wear or safety. |

## Three review passes

1. **Derive and specify.** Read the objective, code paths, neuron update and recording contract. The [initial specification](packet.json) and its [amendment](revision.json) precede fitting. The [test specification](evaluation.json) binds the fitted choices before the test runs. A one-step startup at 0.25 metres and zero speed belongs to neither set. The execution uses the sources of [the replication](REPLAY.md#set-up-the-simulators) with the pid-rs library at `ffb2168bca9fc6683349d9621639403dee51800f`.
2. **Challenge the argument.** Separate written critiques examined design, training, formal scope, price comparisons and evidence before comparing conclusions. Two recalculations used the observation tables and their own programs to examine all 224 settings and the six assignments in each runtime. One also decoded the three recordings for the first training start on each runtime. The price reviews derived the weighted comparison on the same error counts. A later review reconstructed all 24,976 training pairs, per-start scores and the first gap example. Another challenged the record readers. The critiques led to the corrections below.
3. **Check the integrated result.** [The supplementary tests](supplement.json) use a separate scalar filter calculation, timing tests and direct replay. [The final calculation](verification.json) checks the finite example and the polynomial coefficients. Compare each recording with its own inputs and each numerical result with its counterpart on the other runtime. Require a second build in two directories and a separate campaign under [one fixed plan](repeat.json). [Replay](REPLAY.md) separates reading retained evidence, compiling, checking proofs and running new sessions.

Artificial intelligence assistants proposed, reviewed, implemented and explained the work. Software checked specific outputs. The critics were given separate questions before their conclusions were shared. An independent calculation here means a different derivation or program. The input data, project, computing site, authority over the files and model assumptions were shared. The reviewers did not repeat every solver, simulator or literature check. There is no independent human judgement, institution, data collection or inaccessible test set. Training exposure of the assistants is unknown. We give these comparisons exploratory status. A correct identity remains conditional on its stated premises.

### Failures and changes

| Finding | What failed or could mislead | Correction and remaining limit |
|---|---|---|
| R1 | A first design did not distinguish a sensor loss from a controller that cannot see the data. A fresh track receives the true velocity. | Add a controller-only gap before fitting. Check the first ten missing inputs and every subsequent gap. An artificial mask is a comparison on this simulator. |
| R2 | A one-step recording check expected integer height 10. The launch record used the floating-point value 10.0. The typed comparison rejected it. | Compare the numeric height at the declared conversion to floating point and check the actual records. Both startup tests then passed. No startup enters training. |
| R3 | An optimum common to two objectives can hide a disagreement elsewhere. | Check all pairs, including ties. Keep settings 84 and 45 as a **retrospective** example. Use a separate table to test whether equality of optima is a theorem. |
| R4 | An initial price proof stopped on an unused reversal-price argument. The comparison rule has zero reversals. | The [revised inputs](loss/plan.json) keep the first warning and make the zero coefficient explicit. Warnings still stop the run. The altered solver case changes several answers, including the boundary for a possible win. Require all answers. |
| R5 | The first public assembly compared tuples in memory with lists read from a file and failed on the example. | Compare their canonical serialized values. Check that changing an actual score still fails. The underlying counts and numerical files did not change. |
| R6 | Changing directory names still changed executable bytes after a first path substitution. The two builds passed their tests but failed the identity check. | [Record both outcomes](workspace.json). Put the two local crates in one temporary workspace for the separate build. Check the lock and features. No session used either failed build. This gives no guarantee on other platforms. |
| R7 | A draft reader accepted empty rejection entries and placeholder counts. A standalone check could accept a change of interpreter and repeated zero file identifiers. | [Failure and test inputs](receipt-controls.json). Verify every named test and both runtime files. Require distinct recording identities. [Recreate the comparison](REPLAY.md#why-the-names-of-the-tests-matter). The corrected reader reproduced the first numerical and recording files without changes. |
| R8 | A draft explanation treated signed displacement as distance, and could imply that the Rust program required all cases by itself. | The first displacement is −0.0096 metres. Distance travelled is positive. Rust rejects empty and duplicate cases. Python checks the full list and order. The calculations used the signed coordinate and complete set throughout. |
| R9 | A proposed example of a strict win lost to the lookup by six units. The first calculation did not compare all three totals correctly. | Keep the wrong example in the [extension](mix/extension.json), the [exact table](mix/calculation.json) and a [false Lean control](mix/controls.json). The corrected example has different prices. Using equal weights on condition means reverses even that result. |
| R10 | The first complete replay of the conditional price proofs exceeded the 180 second limit on the fresh kernel step. A separate Z3 launcher treated a filename starting with a minus sign as an option and exited 109. | Give neither run credit. Retry the identical proof inputs under the same time limit. Fix the filename before both solvers. Check every answer again, including a change to the controller error count. |
| R11 | A final file comparison failed after the first combined proof replay because [the averaging plan](mix/units.json) and [program](mix/units.py) had been added during the run. | Preserve that failure. Both proof streams agreed before the file check. Verify that only those two new files differed. Repeat with the whole directory fixed. The two complete streams and the repeated streams matched. The first run remains a failed assembly. |

No test input chosen after inspecting the recorded outcomes changes the planned primary comparison. The additional claims about prices, order reversals and coverage of the formal statements are analyses of known tables. Preserving the observed tests does not establish a historical absence of other faults.

### Why the prices required another check

The [first comparison](loss/plan.json) asks whether an opposite acceleration costs at least as much as a miss. Seven parts variation and eleven parts lookup suffice to show that at least one of the two alternatives is cheaper, under that assumption. It does not locate the exact boundary. In particular, its sensor contribution before imposing the restriction is −102 times the price of a miss, plus 42 times the extra-command price and 106 times the price of an opposite sign. That comparison alone cannot establish the smaller threshold in [the new calculation](RESULTS.md#how-expensive-can-reversal-be).

Two separate written critiques examined [the plan](mix/plan.json). One read the nine error matrices from [the fitted scores](results/metrics.json). The other reconstructed the three predictions and teacher actions on all 36 teacher paths from [the retained observations](results/evaluation.jsonl.xz) and [the fitted lookup](results/frozen311.json). Both recovered the six coefficients for a common price vector, the cancellation with weights 19 and 30 and the exceptional tie. Both checked zero prices and zero weights. Their calculations share the same simulated measurements. Neither reran the simulator or established the correctness of the proof programs.

One critique varied all nine prices near the boundary. The other kept the two sensor prices fixed. Both perturbations work. We give the second because it keeps the ratio exact. We checked the proposed numerical examples separately, including the failure in R9. The two critiques also motivated the [additional tests](mix/extension.json). We had already seen the data. The [fixed formulas and controls](mix/protocol.json) preceded the proof attempts. The real arithmetic argument is in [the article](RESULTS.md#which-sensor-prices-allow-a-strict-win).

The [calculation of totals and means](mix/units.json) followed the discovery of a change in rank. It checks the original example using one price per matrix cell. The two endpoints are exact. The controls exchange two totals and change a denominator. The conclusion depends on the way the application samples a decision. A comparison on forced actions, on individual starts or on a selected time interval would need another calculation.

The comparisons assume fixed alternatives, equal prices for a given error across methods and additive costs. The calculation with advance knowledge allows a different choice between the two alternatives for the whole sensor test. This changes their available inputs. The best choice after seeing the test is a comparison value. There was no prior signal or fitted detector in the experiment. No physical interpretation selects a price here. The rule trained on the actual number of mistakes remained identical to the one selected by the bound across the entire comparison.

**Execution record for the additional price comparison.** On 28 December 2026, the first proof trial stopped on the kernel replay (R10). The second passed with the same model, proof text, consumer and challenge statements. The proof terms, axiom reports and rejection diagnostics match across those trials. The first solver trial used the filename `-IBScosts.smt2`. A leading minus sign caused an option error before a solver answer. Changing the name to `costs-IBS.smt2` left the file unchanged. The next solver trial passed. The first assembly failed as in R11. The second passed. The [commands](REPLAY.md#repeat-the-conditional-price-comparison) use Python 3.11.15 with and without optimization. Both modes also rejected the two changes in the first averaging check. These tests gave the same prices and orderings as the displayed calculations.

## Which approach is worth using?

Use **direct counting for imitation** if all labels are available. Measure **feedback on each policy's own trajectories** if the question is control. Use **G2 to bound the error** when the informative terms are available and the one-to-one condition is justified. The bound by itself neither gives a better policy nor supplies the assignment to use. The following comparison keeps the different inputs and costs explicit.

| Alternative | Inputs and cost | Outcome and reason to reconsider |
|---|---|---|
| Keep the teacher | Current position, velocity and fixed thresholds | Perfect agreement by construction. Prefer this if these inputs are available and imitation is the only goal. A readout can be relevant when only spikes reach the decision. |
| Request zero throughout | No sensing or storage | Mean position error 4.661 metres in each test. A baseline for coasting. Revisit only for a different loss or different initial velocities. |
| Most frequent command | Count the three actions once | Gives zero every time here. An uneven frequency can reward inaction. Check the errors for each action. |
| Use the sign of the sum | Two count differences and additions | Mean position error 2.217 metres without gaps but 2,488 imitation errors. Consider if frequent command changes carry little cost. |
| Train on direct error | Nine counts and six possible assignments for each setting | Selects setting 85. Prefer for the specified equal-cost imitation goal. A different loss requires a new comparison. |
| Train on the G2 quantity | Same table plus exact powers and products | Also selects 85. The smaller bound is useful as a certificate on a fixed table. A ten-case example defeats a general claim about the best fit. |
| Maximize mutual information | Same nine counts, different product | Also selects 85. A shared best choice in one search gives no reduction of matching error in general. |
| Minimize variation of information | Same nine counts, includes conditional uncertainty in both directions | Selects setting 46. Worse on training, smaller position error in each test mean. Consider only after testing the intended loss. |
| Allow repeated output actions | Count each row's largest cell. There are 27 possible action maps. | Same fitted output here. Use this larger class if unused actions are acceptable. A one-to-one matching guarantee answers a different question. |
| Memorize two differences | Store 299 training keys and a default | Fewer test errors than 85 in each pooled condition. A larger table costs memory and needs a rule on unseen inputs. Measure memory for an actual device. |
| Memorize eight counts | Store 918 keys and a default | Fewer training errors, more errors than 85 on every pooled test. Revisit with new combinations covered, without tuning on these tests. |
| Propagate the initial estimate | The initial state, known equations, previous actions, no fresh feedback | Repeated gap tests give the same physical path. This depends on the exact initial velocity and absence of disturbances. |
| Allow intermediate accelerations | Full state and a larger action set | Lowest mean position error here. A useful comparison for motion, ineligible for the three-symbol comparison. |
| Optimize motion directly | A dynamics model or repeated runs per candidate | A different training goal and budget. We did not tune trajectories on the test starts. The present comparison measures what imitation achieved. |

## Questions used to challenge the conclusions

Each cell identifies a check and its disposition. The questions overlap. They do not constitute independent evidence.

| Scope | First question | Second question | Third question |
|---|---|---|---|
| 1. Definition | **Why PID?** It supplies a compact informative sum for the bound. | **Which PID?** Only the categorical shared exclusions of Makkeh, Gutknecht and Wibral. | **Another PID?** A change of shared event would need a new proof. |
| 2. Signs | **What is unique?** Subtract the union surprisal from each single-source surprisal. | **Signed atom?** The bound uses the informative parts only. | **Copied target?** Copy the observed pair in the Rust check. A constant target would cancel the net terms. |
| 3. Counts | **Which mass?** Equal weight per retained step of the stated table. | **Union counted twice?** Subtract the intersection once. | **Zero count?** Skip a zero cell. Every occupied cell has positive margins. |
| 4. Labels | **Do symbols move?** Assign once on training. | **Who can rename?** The readout designer before use. The body interprets fixed physical commands. | **Missing symbol?** Keep a three-symbol alphabet and count tied assignments. |
| 5. Formula | **Exact minimum?** Compare all six permutations. | **Cap?** The mean over the six assignments matches one third of the cases. | **Tighter bound?** Compare with variation of information and retain the direct error. |
| 6. Selection | **Search space?** All 224 settings, including equal prediction sequences. | **Order preservation?** Reject from the 546 strict reversals. | **Same optimum?** On this grid yes. The finite counterexample rules out necessity. |
| 7. Other objectives | **Conditional mutual information?** No additional context is fixed in the two-label task. | **Fixed versus refitted?** Fit once. Reassigned test labels give a diagnostic only. | **Bayesian or Fisher design?** No prior on starts, parametric likelihood or sensor placement decision. |
| 8. Splits | **Leaked starts?** Training and test positions and velocities are disjoint. | **Seen features?** Many repeat. Report new keys and steps with those keys. | **Default?** An unseen key gives zero. Include it in the error. |
| 9. Dependence | **Independent observations?** No. Earlier commands affect future states. | **Mirror starts?** Keep both for the declared symmetric grid. They are paired. | **Two runtimes?** A compatibility check of the same experiment. |
| 10. Inference | **Coverage?** Exact counts on the finite design only. | **Stopping?** The agenda fixes all starts and steps in advance. | **Multiple comparisons?** The complete ranking is descriptive. No significance claim. |
| 11. Baselines | **Target leakage?** Compare the teacher with itself only as an explicit reference. | **Equal input?** The two count rules share features. Teacher and observer have different state access. | **Hardware budget?** Three integers and a map differ from a lookup with hundreds of entries. |
| 12. Costs | **Class bias?** Separate misses, extra commands and opposite signs. | **Error price?** State all three nonnegative prices. Do not silently normalize a zero miss price. | **Mixture?** Keep weights nonnegative. At least one included term must incur a nontrivial price for a strict result. |
| 13. Exceptions | **Reversal dearer?** A common weighted comparison rules out a strict win for the bound in that regime. | **Cheap reversal?** Give a strict win and the boundary tie. | **Every start?** No. Show an individual counterexample to the pooled conclusion. |
| 14. Neural timing | **Which spikes?** Received events. Account for the pending recorder interval. | **Final events?** Record the last unread spikes separately. | **Forced gap?** Verify zero input and action without resetting the neural state. |
| 15. Motion | **Acceleration or speed?** Zero command preserves velocity. | **Endpoint or path?** Compute a root mean square within each path first. | **Effort?** Changes of command alone give no energy estimate. |
| 16. Filtering | **True velocity?** At track creation only. | **Noisy observations?** The filter variance weights the update. The simulator adds no sampled offset here. | **Track identity?** Inspect the internal track number on the next ordinary update. |
| 17. Precision | **Log rounding?** Rank using exact rational products. | **Clipping?** Check the cut points and immediate neighbours. | **Residuals?** Compare motion and filter values to an absolute tolerance. Keep a separate numerical discrepancy for the Rust calculations. |
| 18. Records | **Ended normally?** Require terminal replies, return codes and complete step sequences. | **Duplicated evidence?** Require distinct session and file identifiers. | **Different compiler path?** Reject a different build under the original identity. |
| 19. Proofs | **Assumptions?** Check exact types, imports and axiom lists. | **Wrong result?** Reject the paired false statements for the expected reason. | **Different solvers?** Two solvers read the same generated assertions. A common formula error is possible. |
| 20. Transfer | **Biological learning?** Only a readout is fitted. | **Causal claim?** The two loss experiments change access to velocity as well as history. | **Real-time or hardware?** No timing, safety or physical conclusion follows. |

## Execution and publication checks

The [input record](campaign-inputs.txt) lists the software and original outputs bound to the second campaign. The earlier reader can be identified with [the changes](reader-changes.txt). A reverse application of those changes in an isolated copy reproduced both prior scripts byte for byte. The original acquisition and replication rules stayed fixed. Only the public acceptance checks changed. We kept each failed attempt separate from its successor.

| Evidence | Observed scope | Remaining boundary |
|---|---|---|
| Original sessions | For each of NEST 3.11.0 and 3.10.0, 12 training episodes and 468 evaluation episodes. Three recordings per episode. The two versions gave the same compressed observations, training ranks, test results and displayed Rust values. | The fitted files include a different version field. Repeated starts and the same controller chosen by several criteria do not supply independent tests. |
| Additional checks | Direct spike comparisons, 19 deliberate input changes and a separate failed close on each runtime. Filter controls reject 7, 31 and 7 changes in the three test conditions. The [corrected reader](receipt_checks.py) and [package test](packages.py) passed under ordinary and optimized Python. | The filter comparison shares the measurements. The direct neural run uses the same neuron implementation. Installation checks cannot reconstruct the original running process. |
| Proofs and solvers | [First study](formal-plan.json) with six named Lean terms and eight false examples. [Additional study](loss/plan.json) with four terms and seven false examples. [Variable prices](mix/protocol.json) with eleven terms and eleven false examples. The scripts use 19 integer, 19 real and 25 further real arithmetic questions per solver. Each one applies the same questions in Z3 and cvc5. Require the exact diagnostics and changed solver answers. | Read the [replay limits](REPLAY.md#what-the-kernel-replay-means). Counts of terms, examples and solver questions are not counts of new mathematical statements. |
| Portability | Two fresh builds gave the same pair of executables under the second specification. The two original executables are different. The first pair is not allowed as a substitute for the second pair. | No claim about another platform, elapsed decision time or operating under deadlines. |

### What the second run added

On 28 December 2026 the original training campaign began at 06:21:17 Coordinated Universal Time. The second complete pass used the two executables from the second specification. It began at 11:45:58 and finished at 12:56:28. This interval from first training to final repetition includes waiting. It is below the ten-hour simulation limit. The retained working directory occupied about 4.3 gibibytes at the check, below the 40 gibibyte budget. These are development observations on one machine. They are unsuitable for latency or throughput comparisons.

The [original records](results/recordings.json) and [the repetition](results/replication.json) agree on the numerical results and disagree on the identities of the sessions and recordings, as required. The numerical files matched byte for byte. Each of four passes through 480 episodes used the same start grids. We counted 576,000 steps. Repeating the same inputs checks reproducibility, without increasing the number of distinct trials. The 12 evaluation starts remain the basis for the paired comparisons. Repeated direct neural checks are separate from the feedback runs.

A separate calculation read the raw files in both Python modes. It found 5,760 distinct recordings and verified all their digests, the session identifier versions, uniqueness and the request counts. The [smaller calculation for readers](REPLAY.md#count-the-files-separately-from-the-tests) reproduced the public counts. With the new files it also read 1,559,180,464 bytes for the second build in each mode. The installation checks covered the two recorded environments. The package record distinguishes archive identity, installed content after local substitutions, links and files whose existence alone was checked. Installation today does not establish past execution.

The first complete rerun with the [new driver](check.py) finished at 13:02:49. The ordinary and optimized runs gave identical text. Both modes checked the 100 bound inputs and individual changes, the 24 and 14 altered recording cases, the 236 Rust rows and the seven vector drawings. They rebuilt the Rust client. The largest absolute difference across the compared Rust quantities was about $`3.33\times10^{-16}`$ nats. All three groups of Lean checks and both solvers ran again. The [additional formal work](../result-map/decisions/REPLAY.md) has its own driver and evidence boundary. These checks reuse the same inputs. They cannot establish a performance advantage over a different learning method.

### Which revision restores the earlier readers?

Git reported spaces at the ends of 16 lines in the saved difference
between two versions of the readers. Each was an unchanged blank line
marked by one space in a unified difference. We stored those 16
context lines as empty lines. No addition, removal, program line or
result changed. In a separate directory with `projection.py` and
`comparison.py`, use `git apply --reverse reader-changes.txt`.
Both formats restored the two earlier digests in [the correction plan](receipt-controls.json).
Applying the difference forward reproduced both current source files.

The run ending at 13:02:49 used the first format. Its three SHA-256
digests are listed below. To reconstruct that version, replace each
empty line of [the patch](reader-changes.txt) by one space before the
line break. Replace its digest in [the input list](files.sha256).
Then replace the input list digest in [the driver](check.py).

| File | First format |
|---|---|
| Patch | `0e337b2b78d91e1825fc373b032f4015f41a52cd86a9f0c1a9fee0fa7ca72521` |
| Input list | `a90ab6457c793c85dc0639ff7774c4733386a4dab4dfa1b1a0077aa760ab4127` |
| Driver | `7f2ad9b0054eb61e9a86deffe2df8746b8a854a2c3b80eae222738b46f872a0d` |

The second format uses input list
`0046f1cfdd0dde333fa617c1bb7ffcfe625ca0abfc3f373804c9bccb5da5e225`.
Use the [complete checks](REPLAY.md) to compare the results. A repeat
on the same recordings supplies no new observations.

### How to check the seven drawings

1. **Hierarchy, typography, grid and spacing.** Check the first current table and the transition from spike counts to acceleration. Its two signs per measurement and two current scales are separate. Check the minus signs in the motion plot and both rows of initial conditions below the position error bars.
2. **Narrative order, motif source, motif consistency and restraint.** Follow one command, all training choices, the filter restart, error prices, advance knowledge, paired results and one trajectory. The shared [drawing code](figures/draw.py) reads the numerical results. The dots in the first table show counts without asserting a firing time.
3. **Palette, pattern meaning, redundant labels and grayscale.** Read the values without colour. The price diagram also uses letters, boundary lines and two marked points. The motion curves use line styles. In the gap diagram open points indicate hidden predictions. The lines stop when the track ends.
4. **Text search, print fidelity, page profile and link safety.** The text in the vector files identifies both inputs and units. Each online caption links to a larger image of that drawing. The price diagram shows a selected interval of both axes. The second price diagram uses different axes. Its dot uses the cost of a miss during the sensor test as one unit. The table uses unscaled prices. Neither area measures a proportion of actual prices. The order plot has overlapping points. Use the complete counts in the text.
5. **Deterministic output, source separation, portable dependencies and rendered inspection.** Compare all seven [source drawings](figures) to the regenerated files. Inspect them at normal and increased size with the [specified fonts](../../../reading/reproduction.md). Keep the drawing instructions, data, web images and print rendering separate. The open circle in the first price diagram uses the price of one miss as the unit. Multiplying its three prices by eight recovers the integer example. The comparison plot uses the mean of the per-episode errors, with a different denominator for imitation.

[Return to the study](RESULTS.md)
