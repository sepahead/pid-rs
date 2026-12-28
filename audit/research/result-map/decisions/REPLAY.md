# Can we verify the decisions at the two difficult steps?

Sepehr Mahmoudian · 28 December 2026. Cite the exact project revision and [software](../../../../CITATION.cff).

A command reader should return an answer only when the evidence determines it. A designer choosing a rule needs to know which error measure the rule minimizes. The first proofs for the two studies left some of the steps between the definitions and these decisions implicit. Here we state the additional checks. Their [plan](plan.json) covers a retrospective formal calculation. The examples, definitions and earlier results were known. The project controlled both code and tests. An artificial intelligence assistant developed these checks. No independent human review, research priority or new observations follow from the replay.

## Which step does each result cover?

Read [the command example](../../wrist-command/RESULTS.md) and [the control example](../../spiking-readout/RESULTS.md) for all assumptions, calculations, figures, alternatives, limitations and the origin of the definitions. The identifiers in the table locate questions in the [reading map](../README.md). Each name in the last column belongs to the `Application` namespace in [the proof](DecisionProof.lean). Compare [the exact types](DecisionChecks.lean) with [the definitions](DecisionModel.lean).

| Decision | Premise and deduction | Additional Lean statements |
|---|---|---|
| J7. Does access to both inputs reduce storage on the restricted support? | There are 31 possible first inputs and six drive counts. Fix the drive count at zero. Each first input gives a different command. If two labels agree, a change to the east inputs in one row and a change to the request in the other can give the same report. An existing command-only code uses 31. Giving the encoder both inputs does not reduce this minimum. | `needDistinct` and `rankSuffices` |
| J8. When is a command certain without a label? | Give the reader the complete list of possible clean input pairs. Include the received request if some original pair could supply it with the first input or west drive count intact. Include the recomputed request if the copies of the drive count agree and the received pair is possible. Only one distinct possible answer permits acceptance. | `sentTest`, `recomputeTest`, `onlyOne` and `sharpRetention` |
| G14. Can the two best choices disagree? | On the constructed ten observations the second feature is zero and the first is −1 or 1. Of 224 settings, 198 give the same label and 26 give distinct labels. The former minimize the exact product that orders the disagreement bounds. The latter minimize errors after the best change of names. | `gridSize`, `threshold`, `differentOptima`, `earlier` and `later` |
| G15. Can averaging change the choice? | Use one fixed rule, the nine error tables and the prices below. The two gap conditions get the same weight. The strict comparison has two exact endpoints. The total and an average of condition means favor different rules. | `weightInterval`, `ties` and `changeOfOrder` |

J6 is the earlier [equivalence for intersections](../../wrist-command/ProjectionProof.lean). It allows arbitrary filling of the fields that can change. Restricting replacements to earlier steps requires another check. For J7 the earlier proofs already covered the command-only case and the wider support. The labels here are formed **before** the group replacement. A support of clean rows is an assumption. Proving the lower bound does not establish that the real device obeys this assumption.

For J8, the earlier [conditional result](../../wrist-command/BoundaryProof.lean) required two true or false tests to have the intended meanings. The new list computation proves both meanings. It uses the two drive entries separately and a constant fifth entry. If both tests succeed and the values agree, there is **one** answer. The empty list has none. A repeated pair supplies no new value. The Lean function returns `none` on both impossibility and ambiguity. The [Python reader](../../wrist-command/boundary.py) requires a nonempty design, raises an error on an impossible report and returns `None` on ambiguity. The [finite comparison](../../wrist-command/report_tests.py) checks those different outcomes. A proof about a complete list would not detect a Python iterator exhausted after one pass.

For G14, let $`i`$ and $`j`$ be the nonnegative integer weights of the two features and $`h`$ the nonnegative integer threshold. At the two inputs the weighted sums are $`-i`$ and $`i`$. They have the same label exactly when $`i\le h`$. There are three possible labels. The [earlier table proof](../../spiking-readout/ReadoutProof.lean) evaluates all nine ordered pairs of labels and the best assignment of distinct names. The constant rule makes at least four errors. Splitting the observations gives three. The integer upper limits are four and five respectively. The smaller upper limit is correct but selects the rule with more errors. This check covers the grid counts and the classes of settings. It does not formalize the logarithm, the order in which the software sorts candidates, or any claim that a simulated cell has these inputs.

### Check the averaging example by hand

A is the small rule fitted with the disagreement bound. B uses variation of information. L is the lookup using the same two features. Compare these fixed rules on the teacher's observations only. A miss replaces a nonzero request by zero. An extra command replaces zero by a nonzero request. A reversal changes the sign of a nonzero request. In that order the prices are (1, 22, 1) without a gap, (15, 1, 5) with sensor loss and (1, 1, 1) with controller loss. They are illustrative. In the first condition A has 542 misses, 60 extra commands and 26 reversals. Thus its price is $`542+22\cdot60+26=1888`$. See the [original counts](../../spiking-readout/mix/calculation.json) and [direct rational calculation](../../spiking-readout/mix/units.py).

| Rule | No gap | Sensor loss | Controller loss | Total | Equal condition mean times 97,200 |
|---|---:|---:|---:|---:|---:|
| A | 1,888 | 7,348 | 576 | 9,812 | 96,232 |
| B | 626 | 8,588 | 618 | 9,832 | 97,694 |
| L | 2,652 | 6,646 | 530 | 9,828 | 95,628 |

Let $`x`$ weight the first total and $`y`$ weight **each** of the other two. They are nonnegative. Subtract the weighted price of B from that of A. This gives $`1262x-1282y`$. Against L the difference is $`748y-764x`$. For A to cost strictly less than both alternatives each difference must be negative. Division by two and four respectively gives $`631x<641y`$ and $`187y<191x`$. When $`y=0`$ no strict win is possible. Otherwise the ratio $`x/y`$ must be strictly between $`187/191`$ and $`641/631`$. Equality at the lower end ties A with L. At the upper end it ties A with B.

For totals use $`x=y=1`$. To give the three condition means equal weight divide each price by its own number of scored commands and then average the three results. Multiplication by $`3\cdot32400=97200`$ removes the fractions. This gives weights $`32400/3600=9`$ and $`32400/3240=10`$. Thus A wins on totals and L wins on equal condition means. Lean checks the inequalities on natural numbers. The [linear constraints](cost.smt2) use real weights. The wider price comparisons and the separate alternative with advance knowledge are in [the study](../../spiking-readout/RESULTS.md#can-the-choice-change-if-an-outage-changes-the-price-of-an-error).

## Reproduce the checks

Use the directory containing [this driver](replay.py). Set `PY` to CPython 3.11.15. Set `LEAN_BIN` to the directory of Lean and leanchecker 4.33.0 from commit `d8b18978322de05a8f3dba51ef03cf5461676c17`. Set `Z3` and `CVC5` to the executables for Z3 4.16.0 and cvc5 1.4.2 (build `282d5e0`). Use absolute paths. The [command replay](../../wrist-command/REPLAY.md#rebuild-the-clients-and-execute-the-formal-checks) identifies the tools. The repository must include the two adjacent studies at the same revision.

```sh
set -eu
for flags in -IBS -OIBS
do
    "$PY" "$flags" replay.py --read-only
    "$PY" "$flags" replay.py --execute "$LEAN_BIN" "$Z3" "$CVC5"
done
```

The first command reads 23 inputs and tests changes to each file separately. It does not run Lean or a solver. The second also builds from source in a fresh directory, rejects warnings, checks the exact [printed terms](Terms.txt) and [axioms](Axioms.txt), and runs [17 pairs of examples](controls.json). Each positive example must compile. Each false one must give the [specified diagnostic](Rejected.txt) on its own line. The proof files keep the normal recursion limit. The two example files use 4,096 to evaluate the grid. A timeout, unknown solver status, missing output, unexpected warning or unrelated error fails the check.

The command `leanchecker --fresh --verbose Combined` starts again from an empty environment to check declarations from the imports. The [Lean source](https://github.com/leanprover/lean4/blob/d8b18978322de05a8f3dba51ef03cf5461676c17/src/Lean/Replay.lean) distinguishes safe declarations, axioms, and unsafe or partial definitions. It skips unsafe and partial definitions. Axioms enter as axioms. The [trust discussion](../../spiking-readout/REPLAY.md#what-the-kernel-replay-means) applies here too. The system trusts the kernel, tool installation, compiler and import loader. Two of the 14 named theorems use no axioms. Six use only propositional extensionality and quotient soundness. Six also use classical choice. The checks do not prove the translation to Python, Rust, the physical system or the information measure.

Both solvers answer 15 questions about linear real arithmetic. A satisfiable formula has an example. An unsatisfiable search for a counterexample supports the encoded implication. [The generator](prices.py) multiplies the observed integer counts by their fixed prices before introducing weights. Increase the controller-gap reversals for A from ten to eleven. The answers to questions 3, 4 and 6 through 12 must change. Compare the [original answers](cost.txt) and the [changed answers](change.txt). The solvers use the same formulas. Neither validates the measurements.

**Development record.** On 28 December both Python modes passed all 25 required process checks per execution. The [earlier attempts](development.json) retain the failed routes. A text filter rejected the name of an earlier theorem containing the word “partial”. That theorem is total. The next attempt failed on an ambiguous name and redundant simplification. The third exceeded the example recursion limit. The fourth required a different spelling of the printed list expression. The fifth matched the exact diagnostics. The first solver trial produced errors because Z3 rejected the form of the products under linear arithmetic. We discarded its answers. The second used integer coefficients computed before attaching the weights. These are development checks. They use the same definitions, examples and installation.

## Rust implementation and computational cost

These checks are offline. There is no new Rust or Python package operation. The study drivers [for recovery](../../wrist-command/RESULTS.md#rust-implementation-and-computational-cost) and [for learning](../../spiking-readout/RESULTS.md#rust-implementation-and-computational-cost) identify the separate Rust calculations. The Lean list reader can traverse all original pairs twice per report. Its work is linear in list length for fixed-size counts. No distribution or sorting is needed. The grid calculation tests 224 settings at two inputs. The price example uses nine fixed tables. The verification driver allows two Lean threads and 240 seconds per subprocess. The solvers also have 60-second limits. No controller timing, package implementation proof or real-time assurance is claimed.
