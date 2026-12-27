# Can Lean check that the coefficient cannot be increased?

P2, 22 December 2026. A separate development check. Retain the
[original plan](formal-plan.md) and its proof attempts. The original
theorem statement stays fixed. The same account can write and read
the tests. No independent judge, hidden target or priority claim.
The proposed extremal example and the coefficient are known.

Keep the five P1 source files at SHA-256 digests in file order.

| File | SHA-256 |
|---|---|
| PartitionModel.lean | `57304fe2a71bf9a1f94b69abdd88fb8cc9ca9ade8eddea42311c68fdbff3a48c` |
| PartitionCell.lean | `eedbe780a7c39d266ecef886023b1a6726cbd01f9e7551b3877acafa8572fb38` |
| PartitionLine.lean | `2c24a3b4615ddd8a5fff939df0b3cbfca9eac1be110dee6124e417ebff5ec6d1` |
| PartitionMatching.lean | `839db44b24cf3fbf66014400c0e7e228a387a31e24bfd3a4493747f02c3a1771` |
| PartitionProof.lean | `0427139b8235a1d1c4a0a9dffa5e0cb96e9e33b4d97b2ec80aaa119d6cbc6e70` |

Use the same Lean, mathlib, stock tools, prebuilt imports, restrictions
and limits on trust as in P1. Use only PartitionProof as the additional
module's import. P2 may add the proof file PartitionLimit.lean. Check
the following two statements with the definitions of P1.

1. For the table on Unit by Bool with mass one half in each cell,
   all weights are nonnegative and sum to one. For every real number
   larger than the natural logarithm of four, every permutation leaves
   mass whose product with that number exceeds the value of `means`.
2. On the zero table on Unit by Unit, the inequality fails for every
   permutation, despite nonnegative entries. This checks why the
   normalisation premise is necessary in the formula with one.

Permit at most 25 attempts of five minutes each. Keep all diagnostics
and the first complete result. Check types, terms, axiom lists and
the fresh kernel replay together with P1. Apply the same 12-run budget
for complete checks. Require the rejected substitution of a larger
coefficient and the missing normalisation. A failed proof of a false
statement does not prove its negation. The two positive proofs above
are the separate checks of falsity. Do not treat this as a check of
the description of every equality case.
