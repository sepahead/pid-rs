# What the symmetric-response checks establish

Sepehr Mahmoudian · 20 December 2026

Does changing the definition of shared information change the decision to buy a reading? The [worked comparison](README.md) and [derivation](../../../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md#does-more-synergy-mean-fewer-mistakes) answer different parts of this question. The definition changes the four reported numbers on a given distribution. The best decision depends on the conditional response distributions and prices.

## Objects, sources and transfer

The first cases are probability distributions on eight possible triples of signs. The first sign is the input, the second is the context and the third is the response. Cases with zero weight make no contribution. A source sign and its opposite have equal probability. Reversing all three signs preserves the distribution in the first comparison. For the later comparison only the three individual signs must be fair. The target label and action costs stay fixed. All reported partial information decompositions (PIDs) are averages.

The sources below were inspected separately from the computation. Each digest is the SHA-256 of the consulted PDF. The project claims an analysis in this repository. Historical priority remains unassessed.

| Source and locator | Question checked | SHA-256 |
|---|---|---|
| [Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 13, 15 and Table III](https://arxiv.org/abs/2002.03356v5) | Which event matches? Which observation is scored? How can the unique contribution cancel synergy? | `5939ce0f4c727f1998040421c07a1689af1b8d9a35a0ee3c83fe25cd85263dc6` |
| [Finn and Lizier, section 5.4 and Figure 6](https://doi.org/10.3390/e20040297) | The second input errs with probability one quarter. Their specificity and ambiguity measures differ from the MGW rule. | `181e2bc138bd84b2111f74fa686b31ff63e7a325e28b23e074817adcb467a679` |
| [Bertschinger, Rauh, Olbrich, Jost and Ay (BROJA), definition of unique information](https://arxiv.org/abs/1311.2852v2) | The coupling preserves the two input–response tables. It can change the input pair table. | `d9d90da2a964039588b1eed45458b02b197e6d5605964b14e0eb048ce557e0ac` |
| [Williams and Beer, minimum information](https://arxiv.org/abs/1004.2515v1) | Take the minimum at each response before averaging. Fair signs give the same specific information at both response values. | `5654e8083b45f1c4fc92669996f647712322a3563a56252dbeb1d0ec46b24678` |
| [Kay and Graham, Theorems 1 and 2](https://arxiv.org/abs/2610.05360v1) | The binary optimization is prior work. Page 84 of the 26 December guide gives the coupling needed here. | `7b3d3c31291c891c56667fb56c46ff57e7843a9dd912f51c42993382b3fdf261` |

The paper-to-model connection uses a written derivation. The [Lean definitions](SymmetricModel.lean) contain a function `gap` of three real arguments. The first is the probability of agreement. The other two are the absolute conditional correlations of input and response, each multiplied by the probability of its group. The correlations here are means of products. Within a group the individual signs are fair. The function measures the difference in nats. The guide divides by the positive natural logarithm of two to give bits.

The [formal proof](SymmetricProof.lean) gives symmetry under group exchange, strict increase in each coordinate and sharp bounds on the rectangle at a fixed interior agreement probability. The [type checks](SymmetricChecks.lean) specify both directions of both equality cases. The probability interpretation, optimizing over the agreement probability, the cases with an absent group, the binary coupling, the decisions and the argument without joint reversal symmetry remain written proofs. There is no formal equivalence to a paper or an executable here.

The [counting check](check.py) uses the complement of the reverse pair. The two-source Rust implementation counts matching observations. Both routes reuse the distributions and definitions. The compiled comparison includes the Williams–Beer minimum. It tests no optimizer. It compares all eight averages in nats on each table with the logarithms of integer products, allowing an absolute difference of at most `2e-14` nats. The six rounded decimals use an additional rational calculation. For a positive ratio, subtract one and divide by the ratio plus one. Call this fraction *w*. The logarithm is twice the sum of odd powers of *w*, each divided by its exponent. After exponent 31 the absolute remainder is at most twice the 33rd power of the absolute value, divided by 33 and by one minus its square. This follows by bounding the omitted denominators below by 33 and summing the geometric series. The code checks the domain before division by the logarithm of two.

## Attempts and adverse cases

This was development on known examples. The [plan](development/PLAN.txt) gives the two tasks, limits and stop conditions. Definitions and comparison types were fixed before the new proof. A single operator could change both proposed proof and reader. No inaccessible judge, independent custody, human review, blind selection or formal migration is claimed. Source and proof checks were deterministic. Model-assisted derivation, review and editing are advisory. The first complete proof was retained. No pool of valid proofs was ranked. Resource limits are caps, not measurements of thinking time. Full prompts, internal inference, provider versions and per-attempt CPU usage are unavailable. These limits prevent a claim of a controlled experiment on automated discovery.

| Step | Evidence | Outcome and disposition |
|---|---|---|
| Finite check 1 | [Reader](development/finite-1.py.txt) · [diagnostics](development/finite-1.txt) | The modules compiled. A wrapped axiom list failed the one-line parser. No replay credit for this attempt. |
| Finite check 2 | [Reader](development/finite-2.py.txt) · [diagnostics](development/finite-2.txt) · [Lean response](development/unknown-option.txt) | An unknown option prevented acceptance. The other lines of output cannot compensate for it. |
| Finite check 3 | [Reader](development/finite-3.py.txt) · [diagnostics](development/finite-3.txt) | Rejoin the continuation after a comma. The first and third raw axiom outputs agree byte for byte. Historical reader transcripts replace the local directory with `development`. |
| Analytic proof 1 | [Proof](development/rejected-1.lean.txt) · [diagnostics](development/rejected-1.log) | Tactic goals did not have the expected form. Rejected. |
| Analytic proof 2 | [Proof](development/rejected-2.lean.txt) · [diagnostics](development/rejected-2.log) | A denominator obligation and warnings remained. Rejected. |
| Analytic proof 3 | [Proof](SymmetricProof.lean) · [full terms](Terms.txt) | The substitution isolates the rational identity. The strict comparison uses the logarithm inequality. The endpoints use continuity. |
| Combined recheck | [Reader](replay.py) · [22 launches](development/stock-darwin-aarch64.txt) | Both normal and optimized Python returned the same recorded lines on macOS arm64. Each command line records a label, exit status, output length and output digest. The reader also checks standard error and the actual bytes or specified axiom replies. |

The combined reader recompiles all eight unchanged finite-alphabet modules, the import file and two comparison files. It queries the [246 original theorem names](FiniteAxioms.txt). It also rebuilds the three response files, reads all four public proof terms and replays each package separately. The eleven older files are unchanged from `5d3b1be3a9cffdd1db432c74f5cf1435ca1ea138`. The [register](../result-map/LEAN.md) gives declaration locations. The reader distinguishes four negative outcomes.

* Reversing the eventual positive sign in the convergence study gives the [expected Lean errors](controls/Wrong.out).
* Adding an axiom of falsehood makes a contradiction compile. The axiom reader must then reject the new dependency. Requiring compiler success alone would accept this control.
* [Reversing strict increase](controls/FalseDirection.lean.txt) and [putting the maximum at the wrong corner](controls/FalseCorner.lean.txt) must cause their respective [direction](controls/FalseDirection.out) and [corner](controls/FalseCorner.out) errors. An unrelated error, timeout or empty run fails the check.

The [pinned Lean checker](https://github.com/leanprover/lean4/blob/5045d0056413266e57c625dcd7c365b10e377c52/src/LeanChecker.lean) with `--fresh` starts with an empty environment and replays safe constants from the imported environment. [Lean replay](https://github.com/leanprover/lean4/blob/5045d0056413266e57c625dcd7c365b10e377c52/src/Lean/Replay.lean) can add axiom declarations and skips unsafe and partial declarations. The axiom query is a separate check. All four analytic terms depend on propositional extensionality, classical choice and quotient soundness. The interpreter, kernel, compiled imports, build tools and system are trusted. A recorded digest alone cannot authenticate them. The 4.34.1 checks supplement the earlier 4.33.0 project.

## How the proof and application were challenged

Separate written model reviews examined the mathematics and the purchase decision before seeing one another's findings. The reviewers knew the proposed question. They shared the sign model, literature and computing environment. Their suggestions were checked against the proof, counts and figures. Neither provides independent observations.

* The mathematical review showed why a positive lower bound alone cannot prove strict increase. Page 85 of the 26 December guide includes a second proof using a bound on the second derivative. It gives the same conclusion as the logarithm argument in Lean.
* The application review separated equal total loss from equal actions and proposed the two 64-case populations. I checked the three pairwise tables, reversal, all four information ratios, baseline actions, both errors and the purchase price directly. Rounding the match report can erase distinctions. The asymmetric example does not satisfy the symmetry premise.
* A counterexample limits the direction claim. Let the input signs be *r* and *c*, and the response sign *y*. In each triple give weight `8 + r y a` for agreement and `8 + r y b` otherwise. Use the two choices `(a,b) = (3,3)` and `(7,0)`. The weights sum to 64 per choice. Compute the product for the union and divide by the smaller single-input product, as in [the counting program](check.py). The ratios exceed four and fall below two, respectively. Yet the minimum errors are 20 and 18 out of 64. One magnitude rose and the other fell. In the second table, using the first sign gives nine false alarms and nine misses. Using the pair with silence at ties gives one and 17. Equal risk can conceal different errors.

### Which calculation is worth using?

These are competing ways to answer the question. The choice depends on what survives and the loss. None of the counts below rates a reviewer.

| Route | Inputs, cost and limitation | Disposition and reason to reconsider |
|---|---|---|
| Keep one reading | No further storage. May miss the alarm at unequal costs. | Sufficient for the best single sign at equal costs under symmetry. Recheck a fixed weaker sensor. |
| Keep the full table | Eight counts, direct loss minimization. | Preferred for known costs. Reconsider if the pair cannot be stored or observed. |
| Keep only single-input information | Two numbers discard the joint table. | Insufficient for the alarm. Can screen a stronger sign under the stated symmetry. |
| Add joint information | Three numbers still agree on page 88 of the 26 December guide. | Use for the ideal log-score gain. Recheck other losses separately. |
| Retain pairwise tables | Three tables determine the symmetric distribution. | Prefer this simpler comparison under symmetry. Without symmetry add the third moment. |
| Apply the raw union probability | One stored number per input pair. Shrinkage can remove an alarm. | Reject as a substitute for the actual posterior. Check it as a specified forecasting rule. |
| Decode a stored report | A lookup can undo an injective code. Costs memory and a known mapping. | Recheck every collision after rounding. |
| Compare the Williams–Beer minimum | Two binary response rows suffice for the specific minima. | Useful baseline. Recompute for nonuniform targets. |
| Optimize the BROJA coupling | Analytic for this family. Requires the correct marginal constraints. | Preferred baseline for the allocation question. Revisit for other alphabets. |
| Derive the MGW difference | Count each union once. The proof covers a continuum. | Needed for the sign and equality questions. The full forecast still settles the action. |
| Fit a classifier or change a neuron | Requires training data or an intervention and a new evaluation. | Cannot establish either effect from a synthetic table. Reopen with a defined experimental design. |

### Fifty specific review questions

| Area | Five checks and their disposition |
|---|---|
| Definition | Match event, overlap, observed response, local score, averaging. The complement count and the three-of-four case agree. |
| Comparator | Input order, fair target, minimum order, coupling constraints, feasibility. Retaining the source pair table in the optimization would change the problem. |
| Domain | Absent group, zero cell, extreme sign, independent response, joint reversal. No conditional mean is assigned to an absent group. |
| Calculus | Positive denominator, derivative domain, strict interior comparison, continuity, equality cases. The two derivative routes and the formal rectangle argument agree. |
| Interpretation | Why PID, why MGW, why the pair, why these costs, why no PID. Only the allocation question needs a decomposition. |
| Actions | False alarm, miss, tie, price, timing. Reversing labels preserves averages while the fixed error costs remain asymmetric. |
| Alternatives | Mutual information, conditional mutual information, direct risk, fixed-model ablation, retraining. The first three have exact comparisons. The last two require a fitted system. |
| Transfer | Failure utility, coverage design, Bayesian design, Fisher information, causation. No failure law, coverage objective, prior on designs, parametric likelihood or intervention is specified. |
| Computation | Signed arithmetic, rational remainder, rounding, input coding, finite grid. No uniform error bound for Rust or extrapolation from the grid follows. |
| Evidence | Exposed examples, common formulas, toolchain, dependency policy, missing execution. Both modes must finish. None establishes a separate replication. |

### Visual review

The [guide](../../../output/pdf/mathematical-results-guide-current.pdf) uses its existing hierarchy, typography, grid, spacing and narrative order. The design package supplies motif provenance, coherence, restraint and palette identity. The pattern conveys no data. Axis values, numbers and shape distinguish cases without colour. Grayscale review checks that dark type, pale fills and thresholds stay separate. Search and extraction check real text and reading order. Print inspection covers the A4 profile, embedded fonts, symbols and contrast on rendered pages. Navigation checks the allowed actions and destinations. Rebuilds compare deterministic bytes and keep source SVGs separate from the PDF. Fonts and templates are repository-local. The review covered the title, changed citation, every changed header and pages 75–86 of that edition (now 82–93) at reading size, with larger crops of figures 19–21. This is a screen inspection. No physical print or external accessibility review is claimed.
