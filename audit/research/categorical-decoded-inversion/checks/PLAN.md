# Can we recover the right contribution at the right rule?

Sepehr Mahmoudian · 26 December 2026

**Question.** Does the example in the results guide agree with the
published definition and the code? Do the counts 18, 108, 166 and 168
describe one object? Test the rule names as well as the numbers.
The labels on the rows of two implementations can differ even when
their sets of rules coincide.

**Reason for checking.** On page 49 of the guide at
`9ccb3580bcafa63f6982a08f8669efddb6b0585a` the last sentence of
“A check by hand” misleads. The cumulative value and the atom are
different mathematical objects. For the chosen rule their numerical
values coincide. The example uses two copies of 000 and one of 010,
with the middle source as target. All strict predecessors of the
middle-source rule include a group that always matches. Their signed
values vanish. Requiring both the first and middle sources gives the
same cumulative value and a zero atom. Check these predictions and the
negative example in the same chapter.

**Attribution and exposure.** The rules and inversion are from
[Williams and Beer](https://arxiv.org/abs/1004.2515) and
[Gutknecht, Wibral and Makkeh](https://arxiv.org/abs/2008.09535).
Use the categorical definition of
[Makkeh, Gutknecht and Wibral](https://arxiv.org/pdf/2002.03356v5),
equations 6, 13–15 and 17. Keep the two nonnegative components and
their signed difference. Each displayed logarithm uses base e.
The new work tests this specific correspondence. It proposes no new
measure. The reference evidence, compact enumerations, example answers
and two separate model critiques were visible before this plan.
Both critiques flagged the guide example. They used shared sources.
This is retrospective verification. It gives no preregistration,
selection, independent custody or human review credit.

## Fixed inputs and decisions

Use the Git revision above. The SHA-256 values bind file identity only.

| File | SHA-256 |
|---|---|
| `Cargo.lock` | `ff973ec4209d35419b6d65de20b78c8c5ca01c5ef9954300d4dbfa9c186562d4` |
| `crates/pid-core/src/discrete_pid.rs` | `fa6a0e11145b64af473b7910c604f5451facb42353b73dbc3abbb770ce7f7550` |
| `crates/pid-core/src/sxpid.rs` | `cc50978bac52e15c1895e69bf9a2ac471b3aefb5b7edcbe4459f33c1cded9a22` |
| `../stock/prerequisite/RegistryData.lean` | `8be251ddd8fc6ac3706f174dae53203990308fe6e7480fa3d961da99dd19a79a` |
| `../stock/prerequisite/A2Rows.lean` | `d77f3d917228dd151d0129200fdff00c69add2172fbd34c4e22104c86f0408ea` |
| `../examples/checked.json` | `ed77061160bf1c33825aad4d8307b9b7579cb9f8b151e82de00ff97d5d11d5f3` |

1. For each of two, three and four ordered sources, list every Boolean
   table on all match patterns. Count all monotone tables. Remove both
   constants. Recover the inclusion-minimal matching groups. Compare with
   independent enumeration of nonempty incomparable families of nonempty
   subsets. Split tables by the final bit. Count ordered comparable pairs
   on one fewer input as another check. Expect 4, 18 and 166 positions.
   Match source 1 to bit zero. Validate nonempty, range, uniqueness, order
   within a list and full coverage before permuting labels. Padding is
   specific to the fixed-size three-source representation.
2. Check both definitions of the order on every ordered pair. For each
   cumulative basis vector, compare subtraction of all strict lower
   atoms with inclusion and exclusion over the maximal rejected
   patterns. Multiply both matrices in both orders. Check every
   coefficient exactly, the previous-pass update and the limit on
   passes. Expect 9, 129 and 7,246 ones in the respective forward
   matrices, and 9, 65 and 1,417 nonzeros in their inverses. Check
   the actual three-source Lean family, forward and inverse literals
   and the six- versus seven-pass witness. Rerunning the Lean proofs
   has a separate procedure and separate evidence.
3. For each Rust registry, compare its labelled outputs for all
   basis vectors and one signed non-symmetric vector of small integers
   with the integer reference. Exercise the specialized two- and
   three-source paths and the general paths at two to four sources.
   Inspect the actual keys and the results together. A permutation
   applied to inputs and outputs preserves a matrix identity.
4. For one, two and three observations enumerate every equality
   pattern independently in each source and the target. For each
   column assign the first observed label zero. Each following label
   can repeat one seen before or use the next unused integer.
   There are 1, 2 and 5 possibilities per column. For $n$ sources
   the total is $1+2^{n+1}+5^{n+1}$. Require 134, 642 and 3,158
   ordered tables. This tests each equality pattern up to renaming
   within each column. It does not test all machine integers, larger
   files or arbitrary distributions. Include the two written examples
   explicitly with their original labels.
5. For every occupied row compute the source, target and joint counts
   by the match pattern. Represent each positive rational factor by
   its exponents of 2 and 3. These suffice since positive counts are
   at most three. Invert with integer arithmetic. Rebuild cumulative
   entries and compare the stored example products in their declared
   order, including their signs by comparison with one. Check averages
   using multiplicities, even when whole rows repeat.
6. Compare the public Rust calculations at all occupied rows and
   in the averages. For each atom compare all three components, also
   reconstruct the cumulatives. Require the exact row keys and counts
   and finite numbers. Use decimal natural logarithms with at least
   60 significant digits as numerical references and an absolute
   tolerance of $10^{-12}$ nats for each comparison. Record the
   largest errors. Count exact signed zeros that appear nonzero on
   the machine separately. Compare the signs of mathematically
   nonzero signed atoms. Retain all discrepancies. Never clamp.
   A tolerance test cannot certify a zero or an arbitrary sign.
7. Test deliberate changes including missing, duplicate and wrong
   labels, transposed order, reversed coefficient, a missing basis
   vector, a wrong numerical sign, nonfinite output, a dropped table
   and confusing the two example atoms. Require the intended failure
   reason. Require successful unaltered runs with counts, in ordinary
   and optimized Python. A timeout, empty output, unrelated error or
   altered premise cannot satisfy a test.

## Execution and limits

Freeze this plan before new test implementations. Use a separate source
export. Add test-only observers to that export so private functions
can be called, leaving every production definition unchanged. Record
edits, hashes, tools, exit status, outputs or their digests, and failed
attempts. Use Rust 1.99.1, the default features and locked dependencies.
Run debug and release. Use CPython 3.14 with the standard library,
both `-IBS` and `-OIBS`. Limit a single invocation to four hours.
Stop at the first discrepancy in each invocation and preserve its
cause. Do not select among outputs. Repair an implementation error in
a separate version and repeat the affected tests with the original
thresholds. A change to a mathematical criterion requires a new plan.
The same maintainer can see all tests and sources. This is a finite
software check with shared dependencies. It cannot confer formal
refinement, statistical or external validity.

## Why these checks

Leaving the example unchanged preserves an error. Text alone shows
the issue but cannot test row labels. Direct counts settle a given
case. Mutual information checks a sum and can hide exchanged labels.
A different PID changes the question. A total of rules can hide a
duplicate. The round trip can hide a consistent relabelling. An
individual coefficient can miss an omitted basis column. Comparing
files by index fails when the orders differ. Random inputs can miss
ties and repeats. Binary examples omit the all-distinct column on
three rows. Full equality patterns remove that omission at this size.
The pair count, the separate inverse formula, keyed Rust probes
and exact count examples address different risks. Use all four.
A formal proof of the compiled code or exhaustive tests for inputs
above this size would require a separate study.
