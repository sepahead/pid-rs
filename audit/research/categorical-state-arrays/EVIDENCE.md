# Evidence for the bounded state-array reader

Sepehr Mahmoudian, 2026. The checked mathematical object is the literal state field of the project's three-source categorical count-table input. A finite positive-count table defines an empirical distribution. The field theorem concerns its bytes. It is independent of the design of an estimator. A later stock proof covers the complete mathematical input word, the positive integer count at each occupied key and the suffix. The numerical output coordinates, logarithms and complete executable correspondence require separate evidence. [Whole-input theorem](../categorical-whole-count-input/README.md) · [Study](README.md) · [Original input specification](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/bindings.md) · [Original topical paper](https://doi.org/10.1103/PhysRevE.103.032149)

## Acquisition, selection and scope

The field specification and previous input reader were read at commit `927e5138d23e0bd24b70f8df0fd38e610456a244`. The specification is Git blob `7b422f57e9bedf9e7cd1117aa2aba2bce07b3a5d`. The original Python reader is blob `a1af87ddf06d1be1c3de9b3363491cb3efcd579a`. The exact earlier token proof has SHA-256 digest `5071098c7809b77c9cedc8ae21307a32e935668382056c7272dd4dd179867598`. SHA-256 is a 256-bit file digest. The actual token language, previously published informal whole-input proof and examples were known when the candidate was prepared. The result is a project formalization of that part of the existing grammar. The canonical complete-input reader checks reserialization after JSON parsing. The new model reads delimiters and returns a suffix. The finite bridge tests those two representations at the original four field positions. [Earlier token proof](stock/contract/Proof.lean) · [Original whole-input reader](stock/original/wire.py) · [Test input generation](stock/contract/whole_input.py)

The 15 source and judge inputs were fixed before the proof candidate. Their manifest has digest `c38396008e0353317fbb7a4ae2537604fb93df8a09b1ee9f527610f1994da74b`. The first registered candidate passed. The same candidate, digest `2bfc2243f9b60b48776d439e6d652b5157284b0eed7356b503889616ed4763a2`, was checked with ordinary and optimized Python. The two tests use the same host, mathematical specification, software supplier and examples. Model-assisted drafting and review do not establish independent human or institutional review. [Protected acceptance map](stock/contract/FROZEN.json) · [Actual proof payload](stock/payload.json) · [Both execution records](stock/observed/two-native-modes.json)

## Nine checked statements

In the table, P means `propext`, which equates propositions when each implies the other. Q means `Quot.sound`, which equates the images of related representatives of a quotient. C means `Classical.choice`, which selects a value from a nonempty type. The final column gives the actual transitive logical axioms of each proof.

| Name in the stock output | Meaning | Axioms |
|---|---|---|
| `tail_complete` | Emitted remaining elements and their closing bracket recover all elements and suffix. | P |
| `tail_sound` | Every successful tail read yields permitted elements within capacity and the exact consumed bytes. | P, Q |
| `array_iff` | The full generic nonempty array word has the two inverse properties when each element does. | P, Q |
| `state_iff` | The original token law discharges the premise at 64 elements. | P, Q |
| `state_prefix_free` | One legal state encoding can be a prefix of another only when they are equal. | P, Q |
| `tail_length` | Exact length after the first element, including the closing bracket. | P, Q |
| `state_length` | Exact full encoded length for a nonempty state. | P, Q |
| `token_mass_bounds` | The sum of token lengths lies between the token count and 128 times that count. | C, P, Q |
| `consumed_size` | Every successful read consumes 5 to 8,385 bytes, followed by its full suffix. | C, P, Q |

Each of the nine raw statements and proof terms was read back together with its true module, imported trust level, transitive constants and axiom list. The two Python modes produced identical raw output with 15,239,352 bytes, digest `69be3a92c16e1c2563d490ba83cfcbd7b19aa357bc8a03c14e4c140018e5b1e3`. The compressed file expands to that exact output. The named module is `StateProof`. An additional pass used the stock axiom collector and checked equality with the dependency traversal. The parts of the logical closure reached by every named proof were required to contain no unsafe or partial declarations. [Complete compiler display](stock/observed/printed-proof.txt) · [Compressed original raw terms](stock/observed/kernel-records.jsonl.gz) · [Dependency and owner reader](stock/contract/Records.lean)

## Executable evidence and resources

The original complete-input Python decoder and encoder were tested on eight legal state spellings and 17 altered spellings in each of four positions. The 100 complete input words are generated in memory. Each is a single positive-count row. The 32 legal cases must decode to the independently specified labeled key and count, then encode to the same word. Each of the 68 others must raise the designated exception. Examples with empty arrays or escaped otherwise permitted letters distinguish the project grammar from ordinary JSON. The false Lean controls ask the kernel to accept an empty state, 65 tokens or a consumed suffix comma. Each was rejected with a concrete false proposition. [Complete-input record](stock/observed/whole-input.json) · [Empty state](stock/observed/BadEmpty.txt) · [Overflow](stock/observed/BadLimit.txt) · [Incorrect suffix](stock/observed/BadSuffix.txt)

Two fresh end-to-end source checks used the Darwin arm64 Lean 4.34.1 distribution at stock commit `5045d0056413266e57c625dcd7c365b10e377c52`. The stock package has digest `65f22a4f047738ec742667b3247e836a86ebf06eabc12655c3dee00637e37866`. A separate stream comparison matched 12,611 executable and library/cache files encompassing 2,461,191,791 bytes against the acquired archive. Each proof check checked the projected supplier files again. The filtered roster and archive are distinct from platform libraries and hardware. Compiled imported declarations retain the original stock loading policy. Five specified modules received separate fresh checks. No fresh verification of every stock declaration is inferred. [Supplier roster](stock/contract/SUPPLIER.json) · [Stock Lean v4.34.1](https://github.com/leanprover/lean4/releases/tag/v4.34.1)

Run the following command from the study directory with a fresh output path. Use the corresponding stock arm64 macOS installation for the protected reproduction. The additional self-test rejects ten malformed proof payloads. The result compares the source, compiled artifacts, every original command exit and stream digest, and the complete raw term records. An additional local retrieval in each Python mode performed this test. The official source proof, resource grade and finite Python checks are stated separately. [Reproduction program](stock/replay.py) · [Measured outcomes](stock/observed/scientific-return.json)

```text
python3 -I -S -B stock/replay.py --toolchain PATH --output NEW-OUTPUT --self-test
python3 -O -I -S -B stock/replay.py --toolchain PATH --output ANOTHER-NEW-OUTPUT --self-test
```

The public Rust routine for categorical information is documented separately. The proof uses bounded token fuel. The formal length bound states the bytes consumed by a successful parse. Runtime on malformed words has to account for an unsuccessful original token scan. No throughput or deployment benchmark is claimed. [Rust source and cost](../../../RUST_IMPLEMENTATION_AND_COST.md)

Cite Sepehr Mahmoudian, *Where does a categorical state end?* (2026), with the exact repository commit or release. [Software citation](../../../CITATION.cff)
