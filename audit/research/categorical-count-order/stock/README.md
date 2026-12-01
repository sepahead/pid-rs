# Reproduce the 16 finite count-order declarations

The checked formal language is Lean 4.34.1. The exact stock revision is `5045d0056413266e57c625dcd7c365b10e377c52` on Darwin for Apple Silicon. The fixed procedure checks 12,611 selected installed files totalling 2,461,191,791 bytes and 13 compiled modules from the prior complete-input and counted-event proof. It checks the bound inputs before and after a native proof run. The distribution manifest describes its selected coverage. It is not a build of the compiler from source. [Distribution manifest](contract/SUPPLIER.json) · [Previous object identities](contract/PRIOR-OBJECTS.json)

## Checked statements

A node index is an integer from 0 to 17. A chain index is an integer from 0 to 2. A query key gives three source states and one target state. Each positive multiplicity contributes its number of observations. The source-count component is called `u` in the Lean record. The target-restricted component is called `v`. Every full expression, its named declaration, owner, type, proof body and transitive axiom set are retained. The published source gives the exact quantifiers. [Source](OrderProof.lean) · [Full native print](observed/compile-OrderAudit.txt)

| Names in the `CountOrder` namespace | Scope |
|---|---|
| `lookup_node`, `source_identities` | The 18 protected positions return their actual counted-event mask lists. The order-preserving integer lists and family-code literals match the two stored source representations. |
| `row_bits`, `three_counts` | A matrix entry is true exactly when acceptance implies acceptance on all eight patterns. It is also true exactly when the three observed counts compare in that direction. |
| `pattern_bound`, `mask_at` | All three-source agreement patterns lie below eight. The bit test agrees with the counted source event. |
| `probe_admission`, `combined_admission`, `probes_joint` | The three small emitted files and the single nine-row file decode to their original tables. Their queried keys are occupied. The separate and joint counts agree in the specified positions. |
| `read_node`, `table_mono` | Successful decoding gives the count record for the named node. Source-event inclusion orders both integer counts, even for a general row list in the latter statement. |
| `universal_u`, `universal_v` | An entry is true if and only if every admitted byte word and every occupied query yield successful ordered counts of the stated kind. |
| `one_table`, `opposed_pairs`, `two_measurements_impossible` | The one designated table yields the full matrix. The three opposed pairs require more than two natural-number coordinates under componentwise comparison. |

The written general lower bound for arbitrary totally ordered scalar coordinates and the nine-key, seven-vector and 807-byte minima use further arguments. The original finite-set carrier proof was not directly imported into the new stock theorem. Its function bodies and values have a distinct source check. The program for two and four sources and the signed-profile consequences are separate. [Full mathematical report](../README.md)

## Source and terms

From this directory run `python3 -I -S -B replay.py`. It checks all protected project sources, reconstructs the selected 16 proof texts, and reads the complete original type and proof expressions. The 1,874,252 uncompressed bytes contain 20,539 expression nodes across 16 named records. Node sharing is local to each record. Each type root and body root addresses the corresponding graph, whose original reader also checked reconstruction by structural equality. [Compressed expression records](observed/complete-types-and-proofs.jsonl.gz) · [Scientific return](observed/scientific.json)

To execute the full native judge, start from this directory on the documented toolchain. Use an empty destination. The first command runs the preceding 21-declaration study to obtain its original 13 objects. The second command checks the 16 new declarations against those objects. The environment variable `LEAN_ROOT` must name the root of the exact official distribution, and `COUNT_BUILD` must name a writable directory for the outputs.

```sh
python3 -I -S -B ../../categorical-counted-events/stock/replay.py --lean-root "$LEAN_ROOT" --output "$COUNT_BUILD/event"
python3 -I -S -B replay.py --lean-root "$LEAN_ROOT" --event-objects "$COUNT_BUILD/event/objects" --output "$COUNT_BUILD/order"
```

Add `--history` to the second command to rerun all three original negative proof proposals before checking the selected one. Use `-O` after `-B` and use a different empty destination for an optimized replay. Standard output and error for every native process are preserved in the output directory. The printed positive report stores the nonempty command streams or their lossless expression records and binds the empty streams by hash. Each failed proposal records its actual compiler output, its submitted tactics, and its separate result. [First failed proof](history/01/compiler.txt) · [Second failed proof](history/02/compiler.txt) · [Third failed proof](history/03/compiler.txt)

## Trust boundary

The new judge runs the stock compiler on five named module roots and invokes `leanchecker --fresh` on each one. The latter passes the loaded constant map, including imported declarations, to a new environment at trust level zero. Stock replay skips unsafe or partial declarations and constants already present. It admits declared axioms and rechecks the supplied theorem bodies, as well as generated constructors and recursors where applicable. It does not recompile every original library source. [Stock checker](https://github.com/leanprover/lean4/blob/5045d0056413266e57c625dcd7c365b10e377c52/src/LeanChecker.lean) · [Stock replay](https://github.com/leanprover/lean4/blob/5045d0056413266e57c625dcd7c365b10e377c52/src/Lean/Replay.lean)

The separate named expression read observes the compiled project environment at reported trust level 1025. It obtains the stored type and body, refuses open terms, checks the owner, compares two transitive axiom scans, and refuses missing, unsafe or partial declarations in its specific dependency traversal. It uses the preceding exact expression-graph encoder. Those reads do not substitute for the fresh kernel runs.

The exact axiom groups are in the native print. `propext` identifies equivalent propositions. `Quot.sound` identifies quotient images of related representatives. `Classical.choice` selects a witness from a nonempty type. Eleven statements use all three axioms, one uses the first two, three use only `propext` and one uses none. The judge refuses a named declaration outside the roster. No new logical axiom, unfinished proof or native decision procedure is permitted in the selected proof. [Proof expressions and dependencies](observed/scientific.json) · [Rejected name](observed/unknown-name.txt)

The source verification, stock verification and observed resource limits have different scopes. Repeated checks use a shared toolchain, source and model. No human scientific disposition is recorded. [Native run measurements](observed/two-modes.json)
