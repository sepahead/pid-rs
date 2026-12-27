# Where does a categorical state end?

**Sepehr Mahmoudian · 2026**

[Standalone PDF](../../../output/pdf/categorical-state-arrays.pdf) · [Exact Lean source](stock/StateProof.lean) · [Reproduction and evidence](EVIDENCE.md)

<!-- body -->

## The question

A three-source count table records which combinations of source and target values occurred. A value can itself contain several labels. A reader must recover all labels of one value, in order, and leave the start of the next field untouched. If it merges two labels or consumes the next field's comma, it can change the joint outcomes that the table represents. This report proves where one such value ends. It also tests the original complete-input reader on 100 complete input byte strings. [Count-table specification](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/bindings.md) · [Earlier input proof](../categorical-count-table-encoding/README.md)

A **byte** is an integer from 0 to 255. A **word** is a finite, ordered list of bytes. **ASCII**, the American Standard Code for Information Interchange, assigns a number to each character used here. A **token** contains 1 to 128 ASCII bytes. It can use the letters A–Z and a–z, the digits 0–9, the period, underscore, colon and hyphen. A **state** is an ordered list of 1 to 64 tokens. The same token can occur twice. A **prefix** starts a word. The **suffix** contains all bytes after that prefix. An empty suffix is legal. [Original state and token limits](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/bindings.md) · [Quoted token proof](../categorical-state-token/README.md)

The state uses an array in JavaScript Object Notation (JSON). In the project's spelling, a left square bracket opens the array. Each token has a double quote at each end. A comma separates each pair of consecutive tokens. The right square bracket closes the array. No spaces occur inside that spelling. Generic JSON accepts additional spellings and permits empty arrays. [JSON standard, §§2 and 5](https://www.rfc-editor.org/rfc/rfc8259#section-5)

For example, `["A","A"]` and `["AA"]` name different states. The first has two identical tokens. The second has a single token of two bytes. Three source states and a target state form a complete joint key. Equal keys in successive records are a different matter. Each occupied key occurs once with a positive integer count. Dividing that count by the total gives its empirical probability. The published categorical shared-exclusions measure of Makkeh, Gutknecht and Wibral uses such a distribution. The byte format and this proof are project contributions. [Defining paper](https://doi.org/10.1103/PhysRevE.103.032149) · [Coordinate and input requirements](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/bindings.md)

<!-- page -->

## Recovering a state and its suffix

Let $w$ be a byte word, $s$ any list of candidate tokens, and $r$ any byte suffix. Write $E(s)$ for the bytes that the encoder writes, $u\mathbin{+\!\!+}v$ for concatenation, and $D(w)$ for the reader's result. The reader returns either a state and suffix or a failure. Write $V(s)$ when $s$ has 1 to 64 tokens and each token meets the character and length rules. The next equivalence is the project theorem for this field. [Formal statement and proof](stock/StateProof.lean) · [Reader definition](stock/contract/StateModel.lean)

$$
D(w)=(s,r)
\quad\Longleftrightarrow\quad
V(s)\ \text{and}\ w=E(s)\mathbin{+\!\!+}r.
$$

This includes both directions. Every legal state returns with its exact suffix, even if the suffix contains an unmatched bracket, a quote or byte 255. Every successful return reconstructs the original prefix exactly and gives a legal state. Hence the reader fails precisely when no legal state starts the input. The enclosing reader decides whether it permits the returned suffix.

**Worked example.** Read the byte word $91,34,65,34,44,34,65,34,93,44,255$. The first 91 is `[`. The two copies of 65 are the character A. Each pair of 34s marks one token. The first 44, between the two quoted tokens, separates them. Byte 93 closes the state. The reader returns the two tokens A and A. It leaves the final bytes $44,255$ untouched. A full table may reject those bytes at this position. This example concerns one field.

![The first nine bytes form a state with two tokens. A comma and byte 255 remain in the suffix. The second graph shows minimum and maximum state length for each token count.](figures/state-array-bytes.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/state-array-bytes.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

<!-- page -->

## Why the reader and encoder agree

The original token reader starts at an opening quote. It consumes permitted characters, tests their length and requires a closing quote. Its earlier proof shows that every accepted word starts with exactly the token encoding followed by the returned suffix. It also shows that prepending a legal quoted token to any suffix recovers both. The new proof uses this established prefix property. [Earlier token model and proof](stock/contract/Proof.lean)

To read an array with capacity $n$, reject a zero capacity and check for a left bracket. Read one token. Then allow at most $n-1$ further tokens. At each step the reader treats the next byte as follows.

1. A right bracket finishes the array. The reader returns all later bytes as its suffix.
2. A comma requires another token. If the remaining capacity is zero, the reader fails. Otherwise it reads one token, decreases the remaining capacity by one and repeats.
3. An empty input or any other byte fails at this step. In particular a comma followed by a closing bracket cannot supply the required next token.

For the forward construction, use induction on the number of remaining tokens. With no further tokens, the encoded tail consists of the closing bracket. With a first remaining token, its preceding comma is forced. The token inverse recovers that value and leaves the rest of the encoding. Induction recovers the rest and its arbitrary suffix.

For the converse, use induction on the remaining capacity. A successful stop must have seen a closing bracket. The empty remaining list then meets the capacity bound. A successful continuation must have seen a comma and a legal token. The token inverse reconstructs its precise spelling. Induction reconstructs what follows and bounds its length. Joining the comma, token and reconstructed tail gives the original bytes. The leading bracket and required first token then give the full equivalence. These arguments also hold for a different element type if its own reader has the stated prefix property. The specialization uses the original token theorem. [Nine checked results](stock/observed/printed-proof.txt)

One legal state encoding cannot be a proper prefix of another. Suppose $E(a)\mathbin{+\!\!+}e=E(b)$ for legal states $a,b$. Reading the same word gives both $(a,e)$ and $(b,[])$, where $[]$ is the empty suffix. A deterministic reader has one result. Thus $a=b$ and $e=[]$.

<!-- page -->

## Successful length and the complete-input tests

Suppose a state has $m$ tokens, with $1\le m\le64$. Let $t_i$ be the length of token $i$ in bytes. The state uses two brackets, two quotes per token, and $m-1$ commas. Its byte length is therefore

$$
2+2m+(m-1)+\sum_{i=1}^{m} t_i
=1+3m+\sum_{i=1}^{m}t_i.
$$

Each $t_i$ lies between 1 and 128. At a fixed $m$, the two bounds are $1+4m$ and $1+131m$. Repeating a one-byte token attains the first. Repeating a token of 128 Z characters attains the second. Over all allowed $m$, the least length is 5 for `["A"]`. The greatest is 8,385 for 64 tokens with 128 bytes each. The complete input permits 1 to 1,024 distinct occupied keys, in increasing order. The count for each key is a quoted positive decimal string with at most 4,096 digits. Their positive integer total has at most 8,192 binary digits. The complete word ends with one line feed and has at most 4 mebibytes, equal to $4\times2^{20}$ bytes. The state theorem also applies to words that fail an enclosing rule. [Program limits](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/bindings.md)

The executable comparison substituted each test word into each of the three source positions and the target position of a valid one-row table, with count one. It then ran the original complete-input Python reader. It read all 32 legal inputs, recovered the expected key and count, and serialized each table to its original bytes. This included both length extremes. It rejected all 68 altered inputs. The 17 changes tested empty or oversized arrays, empty or oversized tokens, missing or repeated delimiters, spaces, escapes, a numeric element and illegal character bytes. These are 25 distinct field words tested at four positions. [Actual 100 outcomes](stock/observed/whole-input.json) · [Original executable reference](stock/original/wire.py)

Three false statements were also sent to the stock proof checker. One said an empty array succeeds. Another said the reader can discard a comma after the closing bracket. The third claimed success on 65 otherwise legal tokens. All three produced an error at their false mathematical assertions. The original nine statements and their proofs passed. [Exact evidence and rules](EVIDENCE.md)

<!-- page -->

## Rust implementation and computational cost

The public Rust function `discrete_sxpid3_averaged` calculates categorical information from categorical observations. The array theorem concerns the project’s research count-table input. This field has no separate public Rust parsing function or feature gate. It supplies no sampling, training, resampling or inference procedure. A generic JSON parser plus canonical reserialization is a useful direct check on available files. The new theorem supplies a universal statement about a prefix reader in its explicit formal model. Connecting either executable parser to that model for all inputs remains an open obligation. [Rust API source](../../../crates/pid-core/src/sxpid.rs) · [Cost reference](../../../RUST_IMPLEMENTATION_AND_COST.md)

The model permits at most 64 token-reader calls per state. On success the token scans and delimiter tests take work proportional to the consumed bytes for this representation. A malformed token can contain a long run of permitted bytes before its first illegal character. The successful 8,385-byte limit alone gives no maximum scanning cost for such a word. The complete-input reference checks its own byte cap before JSON decoding. No online estimator latency is reported.

Lean is a proof assistant. The checks used unmodified Lean 4.34.1 on an arm64 macOS host. For each of five modules a new process compiled the source and a separate stock `leanchecker --fresh` command rechecked its eligible declarations. The recorded trust level for reading compiled imports was 1025. The named proof terms and their full lists of mathematical dependencies were read from the resulting modules. Three logical principles appear. `propext` equates logically equivalent propositions. `Quot.sound` equates quotient images of related representatives. `Classical.choice` selects an element of a nonempty type. The concrete inverse and prefix theorems use the first two. The proof of the final byte bounds also uses choice. [Per-theorem dependency table and native inputs](EVIDENCE.md)

The ordinary and optimized Python runs each gave the same 16 native command outcomes, five compiled objects and nine named proof terms. The first complete run took 20.53 seconds and used up to 666,615,808 sampled group bytes. The second took 18.54 seconds and used up to 170,246,144 sampled group bytes. A single process group ran at a time under a 1-gibibyte cap, or $2^{30}$ bytes. These are proof-and-test measurements for this host. The nine theorems cover the state field. A later stock proof checks the complete positive input, the integer count at every key and the exact suffix. The output certificate, probability calculations and a production parser require separate evidence. [Whole-input theorem](../categorical-whole-count-input/README.md) · [Whole-input PDF](../../../output/pdf/categorical-whole-count-input.pdf)

**Citation.** Sepehr Mahmoudian, *Where does a categorical state end?* (2026). Include the exact repository commit or release. The project proof and its tests used model-assisted drafting and review with shared sources. [Software citation](../../../CITATION.cff) · [Reproducible evidence](EVIDENCE.md)
