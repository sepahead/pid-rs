# Exact cumulative products from a three-source count file

Sepehr Mahmoudian, 2026. Cite this title, the author, the year and the exact repository commit or release. [Software citation](../../../../CITATION.cff)

What does the empirical row count change in a categorical shared-information calculation? It determines both the four event counts at that row and the number of times that row's factor occurs in the complete product. This package gives a proof of the two roles for all 54 cumulative entries of the three-source calculation. An admitted file determines all these products in a fixed order. The mathematical definition is the finite categorical shared-exclusions measure of Makkeh, Gutknecht and Wibral. The byte grammar, the exact integer-product implementation and this proof are project work. [Defining paper, sections II–IV](https://doi.org/10.1103/PhysRevE.103.032149) [Original research obligation A1](../../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/obligations.md)

## Data, events and weights

A *key* gives the three source states and the target state. Each state is a nonempty sequence of permitted name tokens. An *occupied* key has an integer count greater than zero. Write $z$ for a key in the table, $c_z$ for its count, and $N$ for the sum of all the counts. The empirical probability of $z$ is $c_z/N$. The accepted input has one to 1,024 occupied keys, each exactly once in the canonical order. The total has at most 8,192 binary digits. The complete file has at most 4,194,304 bytes. The file ends with a single line-feed byte. These are three-source categorical inputs. An absent combination has zero weight in an empirical mean. [Complete input grammar and proof](../../categorical-whole-count-input/README.md)

A *group* is a nonempty set of source indices. It agrees with $z$ if every source in the group takes its value from $z$. A *rule* specifies one or more alternative groups. Its source event occurs if at least one group agrees. The 18 registered rules are the nonempty families of groups in which no group strictly contains another group. A row that meets two alternative groups counts once in their union.

For a chosen rule and occupied $z$, let $U_z$ be the count of rows in this source event, with multiplicity. Let $T_z$ be the count at the observed target value, and $V_z$ the count in both events. The reference row belongs to both. Thus $0<c_z\leq V_z\leq U_z\leq N$ and $V_z\leq T_z\leq N$. An absent key can have positive matching counts. This calculation sums only the occupied rows. [Decoded source and target counts](../../categorical-counted-events/README.md)

The three positive factors at $z$ are $N/U_z$ for the informative component, $T_z/V_z$ for the misinformative component, and $NV_z/(U_zT_z)$ for their quotient. The local signed value is negative exactly when its quotient is below one. The sign of the signed mean depends on the complete product over occupied keys.

For a component $c$, write $f_{c,z}$ for its factor. The complete product and the corresponding mean in nats are

$$
Q_c=\prod_{z\text{ occupied}} f_{c,z}^{c_z},\qquad
I_c=\frac{\ln Q_c}{N}.
$$

A nat is the information unit for the natural logarithm. The second equality follows from the logarithm of a product of positive terms and the empirical probabilities above. The signed mean is negative exactly when its complete product is below one. The 19 Lean declarations check the integer-product calculation and its positivity. The displayed real-logarithm step is a written argument.

## What the statements establish

The reader stores a ratio as a pair of natural numbers. A pair represents a positive rational value when both entries are positive. Two such pairs represent the same value if their cross products agree. The stored pair can have a common factor. The proof binds these representations to the 18 literal positions in the earlier count reader. Positions start at zero. The three consecutive blocks start at 0, 18 and 36.

| Declarations | Conclusion |
|---|---|
| `terms_exact`, `terms_rows`, `term_iff`, `accepted_terms` | The original decoder and per-key count reader supply exactly the occupied rows, counts and weights in the table. |
| `factor_positive`, `fold_positive`, `decoded_positive` | Both entries of each returned pair are positive on an accepted file and registered rule. |
| `fold_scalar`, `cumulative_reference`, `decoded_product_iff` | Multiplying per-row factors raised to their counts gives the four scalar products over the mathematical events. Success is equivalent to an admitted canonical input with the registered rule and its specified result. |
| `fold_net`, `local_fold_quotient` | For every row list, the signed product equals the ordered quotient of the informative and misinformative products, as a pair before cancellation. |
| `index_components`, `every_slot`, `slot_unique`, `exact_pack_length`, `decoded_54` | Each component and rule has one position. All 54 positions contain the specified rule and positive product. |
| `bad_input`, `bad_node` | An invalid complete input or unregistered rule index yields absence in its specified reader. |

The finite list of declarations is a software evidence inventory. A declaration about how to look up a position and a new mathematical insight count as different types of contribution. In the code, `sameRatio` alone imposes no positivity condition. Use the proved numerator and denominator bounds before interpreting a cross product as rational equality. [Complete source of the 19 declarations](A1Proof.lean) [Model and types](contract/A1Model.lean)

## Worked checks

Give one source pair two observations and a second source pair one observation. Use a constant target and let the rule require agreement on sources 1 and 2. Its source counts are 2 and 1. The informative product is $(3/2)^2(3/1)=27/4$. A constant target gives the same misinformative product. The signed product has value 1 and the stored pair is $(108,108)$. Counting each key only once would give a different answer. Doubling all the multiplicities squares the complete product to $729/16$. The normalized mean stays the same. [Original positive controls](contract/A1Controls.lean)

A separate example takes the three equally weighted keys $(1,0,1,1)$, $(1,1,0,1)$ and $(1,1,1,0)$ in source, source, source, target order. Use the rule that accepts agreement on source 2 or source 3. The three source counts are 2, 2 and 3. The three target counts are 2, 2 and 1. The three joint counts are 1, 1 and 1. Hence the informative product is $9/4$, the misinformative product is 4 and the signed product is $9/16$. Inverting the signed quotient or assuming a nonnegative signed mean fails on this admitted input. These are complete fixed examples. [Original counterexample](../../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/failures/negative-net-atom.md)

## Native proof and trust

Lean is a proof assistant. Its stock kernel checked a source file whose only writable inputs were the 19 proof bodies. The protected checker fixed all definitions, statement types, permitted imports, controls and resource limits in advance. The first submission failed in the compiler. Its source and complete error messages are retained. The second submission met the original predicate. It was the first complete success in an allocation of at most eight attempts. The correction used feedback from that compiler. The seven named false assertions each failed as intended. They test unequal weights, swapped components, reciprocal signed factors, positive signed factors restricted to at least one, incorrect block positions, incorrect replication and a missing rule. A request for an unknown theorem also failed. The stock model runs 24 direct controls on valid and invalid words and coordinate values. [Exact controls](contract/A1Controls.lean) [First result](observed/failed.json) [Selected result](observed/selected.json)

The stock release is Lean 4.34.1 for Apple Silicon. Its 12,611 checked installed files occupy 2,461,191,791 bytes. The native run also verifies the exact 13 compiled modules from the preceding decoded-event study. The compiler loads imports at recorded trust level 1025 for expression inspection. A separate stock `leanchecker --fresh` call uses a new zero-trust environment. It replays eligible declarations in the loaded constant map. It accepts declared axioms and skips unsafe, partial and already present declarations. A separate traversal checks the type, proof and transitive dependencies of each selected declaration. It rejects unsafe or partial dependencies in the selected closure. It compares the recovered axioms to the stock axiom report. The recorder stores all 19 complete types and proof terms as expression graphs, with 10,132 nodes counted across the graphs.

The three permitted stock axioms have their usual meanings. `propext` identifies logically equivalent propositions. `Quot.sound` identifies the quotient images of related representatives. `Classical.choice` selects an element of a nonempty type. Two declarations have no recorded axiom, four use only `propext`, three use `propext` and `Quot.sound`, and ten use all three. Each exact list is in the selected result. The mathematical source and reference products share the local-factor definition. Independent checks of the input counts and signs address a separate source-correspondence question. Model-assisted review shares the method definition and host. No human disposition is recorded for this result. [Native term recorder](contract/A1Records.lean) [Stock Lean release](https://github.com/leanprover/lean4/releases/tag/v4.34.1)

## Rust implementation and computational cost

This proof packet has no public Rust entry point or feature gate for reading the complete file and issuing all 54 canonical exact products. The original certificate study supplies a bounded Python reference. The direct categorical Rust estimator addresses a separately defined interface and numerical result. The proof has no learner, fitting step, resampling or held-out data. The exact count products here are an offline reference for source indexing, signs and row weighting. They do not establish calibration, an atom inversion, a canonical reduced product printer, or a complete Rust certificate. [Bounded certificate reference](../../three-source-six-certificate-observations/README.md) [Engineering and cost reference](../../../../RUST_IMPLEMENTATION_AND_COST.md)

For $r$ occupied keys and one source rule, a direct row scan for each reference takes order $r^2$ event comparisons. Each rule contains at most three groups of at most three sources. Each equality test can also inspect the bytes of the named states. The present formal list implementation can repeat those scans across components. For each component, the bit lengths of unreduced numerator and denominator can reach order $N\log N$ before cancellation. The allowed count total can be enormous compared with the number of keys. The universal logical result gives an exact mathematical value even when its explicit computation would exhaust memory. For reproduction, use one worker, a 690 MiB Lean limit and a 1 GiB sampled whole-process-group limit. One mebibyte (MiB) is $2^{20}$ bytes. One gibibyte (GiB) is $2^{30}$ bytes. The original successful ordinary proof check took 93.623 seconds and reached 1,032,585,216 sampled bytes. It checked a theorem and fixed examples on the recorded machine. This is a proof-checking measurement. It is not an estimate of a general Rust API's latency.

## Reproduce the evidence

Run the following commands from this directory. The first checks all 114 retained standard-output and standard-error streams from the 13 preparation, seven rejected-submission and 37 successful-submission commands. The second exercises five separate corruptions of the delivered source or records. Use the Python standard library. Repeat with `-O` to check optimized Python execution.

```text
python3 -I -S -B replay.py
python3 -I -S -B replay.py --self-test
```

For a fresh native check, first run the preceding decoded-event stock package with its documented `--lean-root` and `--output` options. Use its resulting `objects` directory as `PRIOR`. Use the unpacked official Lean 4.34.1 Apple Silicon installation as `LEAN_ROOT`. Set `OUT` to a new directory beneath an existing parent. Complete each run before starting another. The native checker records each source, output and compiled-object identity. Cancellation or exhaustion of the resource budget leaves that run incomplete.

```text
python3 -I -S -B replay.py --lean-root "$LEAN_ROOT" --prior-objects "$PRIOR" --output "$OUT"
python3 -I -S -B replay.py --compare "$OUT"
```

Use `--case qualification` or `--case failed` with both commands to replay a different retained case in a new directory. The failed submission returns a nonzero process status and writes its original error result for comparison. The original and public research fields bind the same mathematical definitions, proof templates, controls, scoring script and toolchain. The published scope file clarifies the row-count range and count exponent, and records the local execution setting. That editorial change gives a distinct public field digest. The program verifies every native command and object against the original result after checking the appropriate field identity. [Original decoded-event reproduction](../../categorical-counted-events/stock/README.md) [Field checks](replay.py)
