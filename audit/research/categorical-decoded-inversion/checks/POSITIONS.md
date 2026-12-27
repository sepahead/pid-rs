# Which quantity is in each of the five positions?

Sepehr Mahmoudian · 26 December 2026

This supplement to the [plan](PLAN.md) checks two known examples.
It cannot give independent research or priority credit. Keep all earlier
proofs, statuses and checkers unchanged. Use their exact 24 prerequisites,
from `../stock/replay.py prepare`, with Lean 4.34.1 for Apple silicon,
commit 5045d0056413266e57c625dcd7c365b10e377c52. Use one compiler
thread. Limit an invocation to 690 MiB by Lean's memory setting and
300 seconds by a separate timeout. Record both streams and status.
The stock checker for a fresh module has the same time limit.

| Input | SHA-256 |
|---|---|
| `../stock/prerequisite/A1Fixtures.lean` | `5cd1a925611652bcb8c0a4c4e38b6f3cdb264a4ca5cf99342c56ddf17aa716b2` |
| `../stock/prerequisite/A2Model.lean` | `af0ad7681ddcc53f275a465d1c7d263c34f0869e033f11c9dd092449823fb7a9` |
| `../stock/prerequisite/A2Fixtures.lean` | `911f7fd201ff7258fd5636288d412f12484c5b2c8975b343bc3980cf21229a86` |
| `../examples/A2Controls.lean` | `92992d2f34f86f33f55fe4c247beae0cf8af1adf4e4991d706de6c677249ac4c` |
| `matrices.json` | `f644a85655cb6afa514cca9cedff7ffabe69ef7efdbc72e3d0bab017ac24d0fe` |
| `lean` | `1b370cfcbf44e80d1b004ab1b1ab9a4c73951f9f7c242140bcff9bc577576554` |
| `leanchecker` | `cfde41cb11dde58c84e9c60c551fd104bb2fc1104ad44dca932a923120272a35` |

Check all four original lists of 108 products with the original
`#guard` commands. Require the exact list lengths and comparison
with `checked.json`. For a negative control set the revealing product
at zero-based index 91 to one. Require an error on the changed line
that says the guard failed. These are execution checks.

As a separate test, ask the kernel to decide these five closed equations
for `A2.coord`, including the layer, component, mask list and product.
Use only `prelude` and `import A2Fixtures`. Write only the five
instances and their axiom queries in the test module. Permit only
`decide +kernel` with no added axiom, admit, native evaluation, unsafe
code or assumption. Require compilation, printed axiom reports without
extra dependencies outside `propext`, `Classical.choice` and `Quot.sound`,
and stock fresh checking. On a counterfactual change of the product
at index 91 to one and separately index 92 to 27/4 require rejection
by the decision procedure at the expected line for a false equality.
There is one intended solution. Stop at any defect, keep that attempt,
and label any new route or changed criterion separately. No proof
or guard credit for missing outputs, timeouts or unrelated errors.

| Table | Position | Layer | Component | Required groups | Product |
|---|---:|---|---|---|---:|
| `revealing` | 37 | cumulative | net | 2 | 27/4 |
| `revealing` | 38 | cumulative | net | 1 and 2 | 27/4 |
| `revealing` | 91 | atom | net | 2 | 27/4 |
| `revealing` | 92 | atom | net | 1 and 2 | 1 |
| `negative` | 100 | atom | net | 2 or 3 | 9/16 |

Repeat the Python driver in ordinary and optimized modes. Use separate
output directories and the fixed input hashes. Preserve launch failures
and diagnostic errors too. This is a retrospective, same-workspace
check. The plan, inputs and judge are visible to the implementer.
Sources and compiled imports remain shared dependencies. The equations
start at a table. They do not prove file decoding, real logarithms,
floating-point rounding, implementation refinement, or the absence of
all errors. The universal claims have their own proof records.
