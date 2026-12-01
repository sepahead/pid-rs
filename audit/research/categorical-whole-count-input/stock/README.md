# Reproduce the complete positive count-table grammar

Sepehr Mahmoudian, 2026. This source package accompanies *When do two count tables have the same bytes?* Cite the report and the exact project commit or release. The four-field key, record punctuation and file limits come from the existing [input binding](../../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/bindings.md). The stock proof assistant is [Lean version 4.34.1](https://github.com/leanprover/lean4/releases/tag/v4.34.1).

A word is a finite list of bytes. A row has a positive natural multiplicity and four categorical states. The first three states denote sources and the fourth denotes the target. Each state contains one through 64 ordered ASCII tokens. A legal complete word has one final line feed and no following byte. If the caller asks for a prefix, every byte after that line feed belongs to the caller. An admissible table gives weight zero to all omitted keys. The accepted word length is at least 239 and at most 4,194,304 bytes. Exact equalities concern this mathematical byte parser and its count functions on represented tables. Sorting an arbitrary external finite map and implementing this grammar in any particular production executable are separate tasks. The output certificate has other premises.

From this directory, inspect every saved proof graph and run the source and graph mutations.

```sh
python3 -I -S -B replay.py --self-test
python3 -O -I -S -B replay.py --self-test
```

For the complete native reproof, set `LEAN_DIR` to the official extracted Apple Silicon distribution of Lean 4.34.1. Choose a new output directory for each invocation. Run the commands one at a time. Each checks the complete registered stock distribution, compiles and freshly rechecks the local mathematical modules, inspects all 28 named types and bodies, checks the stock axioms and dependencies, and compares 57 original input results. Native replay requires Python 3.11 or later and an available Apple Silicon host with sufficient free memory. The original recorded run used one worker and monitored total group memory. A precompiled stock dependency has its own trust boundary. The original six-case research application has a different input budget.

```sh
python3 -I -S -B replay.py --toolchain "$LEAN_DIR" --output first-run --self-test
python3 -O -I -S -B replay.py --toolchain "$LEAN_DIR" --output second-run --self-test
```

The original 28-theorem field failed on the size of the expanded proof display. A second observation field stopped on memory during recorder compilation. Their predicates, proof attempts, diagnostics and outcomes are available under `history`. Each historical source manifest resolves first against its own folder and then against `contract`. The final field pinned the already compiled fifth science payload. It required every earlier mathematical object to have the same bytes. It saved actual received JSON expressions with edges to earlier nodes, then reconstructed each expression under stock Lean. Compiler and proof-assistant checks, finite byte examples, and the analytical correspondence to the published grammar have distinct scopes. The recorded group peaks were close to one gibibyte. Running the historical expanded-tree reporter can exceed that budget.

The [whole model](contract/WholeModel.lean) defines state layout, parsing, multiplicities, semantic order, size and the complete-file gate. The [complete proof](WholeProof.lean) contains all 28 declarations. The [typed sample tables](contract/Fixtures.lean) and [concrete checks](contract/Observer.lean) exercise two different legal tables, exact suffixes, scale and refusal. The [finite input check](contract/reference.py) runs against a preserved byte-for-byte copy of the [original Python reader](original/wire.py). The [recorded source and command outcomes](observed/scientific.json), [native use](observed/two-modes.json) and [complete types and terms](observed/complete-types-and-proofs.jsonl.gz) identify the exact evidence and the resources used.
