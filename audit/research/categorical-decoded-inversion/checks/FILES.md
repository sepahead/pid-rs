# Can we check all positions directly from four byte strings?

Sepehr Mahmoudian · 26 December 2026

**Finite, retrospective check.** The five equations in
[the earlier exercise](NEGATIONS.md) start at a Lean table. The
432 execution guards use the emitter. They compare values. A permutation
between two positions with the same product can go undetected. Test a
different predicate here. Use each complete byte string directly,
including the final newline. Require both the value and the label of
every position in the output of `A2.read108`. This exact test is
more specific than counting terms or comparing floating-point means.
It gives no general proof of correspondence to Rust.

Freeze these inputs before writing the new driver. Use exactly the
toolchain, 24 freshly checked prerequisites, plans, compiled hashes,
restrictions on axioms, proof route, time and memory limits and Python
modes of [the position checks](POSITIONS.md). Use one module per file.
Pin `positions.py` by SHA-256
`cc8677f43f7608ac11294a13e22065987e77c6609732c8ded6c7d062ce2d977b`
for its checked inputs. Use only `prelude` and `import A2Fixtures`.
The [four files](../examples/checked.json) in `../examples/` have these
SHA-256 identities.

| File | Identity |
|---|---|
| `copy.json` | `caca9815edb8ca9b970d7da395ec1e779bb95df72df9f732b87672673958c0de` |
| `negative.json` | `3c3e8c1779c7f30f07dcd75fbc37aca39eb78de0f4d7fbba1d18335c3bdc5c61` |
| `revealing.json` | `ab2014014194680451daa3b7fb1dc0bc94f0a40986518c4151e642c023e15284` |
| `uneven.json` | `a2283be441dbbd8709fe1132713b8db668e21700c66826577c370749d5a42d92` |

1. Supply the left side with the input bytes as integer literals.
   Build the expected list from the separately calculated groups
   and products in `matrices.json`. Check the original product strings
   in `checked.json` for agreement. Start with cumulatives, then atoms.
   Within each layer use informative, misinformative and net components.
   Within each component use the original 18 ordered mask lists.
   A mask has bits 1, 2 and 4 for sources 1, 2 and 3.
2. Prove by `decide +kernel` the equality of the full returned value
   with the specified list inside `some`. For each file also prove
   that appending another newline gives `none`. For the revealing case
   also prove that swapping labels of positions 37 and 38 with equal
   products gives a different result. All indices start at zero.
   Require exact axiom lists within the permitted set and fresh stock
   checks of all four compiled modules. Require genuine rejection of
   using the positive equation for the swapped list, with a specific
   type mismatch. Test that changes to a label and a product cannot
   pass the driver's comparison to the declared inputs.
3. No new definitions except explicit data literals. No change to the
   reader, products, upstream sources or checkers. Preserve all sources,
   streams, status and resource failures. Stop on failure. A new
   proof route needs a new attempt. Generate the same source bytes in
   both modes. Keep these tests outside all counts of general theorems.

The proposer has seen the examples and knows the expected results.
Implementation, inputs, compiler, host, review and custody are shared.
A diagnostic failure, incomplete run or resource limit earns no credit.
