# When do two count tables have the same bytes?

**Sepehr Mahmoudian · 2026**

[Standalone report](../../../output/pdf/categorical-whole-count-input.pdf) · [Complete proof](stock/WholeProof.lean) · [Reproduce the checks](stock/README.md) · [Evidence](EVIDENCE.md)

<!-- body -->

## The question

A sensor experiment can record three categorical readings and one target label for each observation. For example, the readings can name the contact state, range class and motor state of a robot. A count table says which four labels occurred together and how often. Before two independent programs compare a result, both must attach the same counts to the same labels. This report proves exactly when a mathematical reader accepts the specified input and what it returns. The computer checks use artificial tables. They provide no evidence about a robot's performance. [Input specification](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/bindings.md)

A **byte** is an integer from 0 through 255. A **word** is a finite list of bytes. **ASCII**, the American Standard Code for Information Interchange, assigns numbers to characters. A **token** is a string of 1 to 128 ASCII letters, digits, periods, underscores, colons or hyphens. A **state** is an ordered list of 1 to 64 tokens. A **key** consists of three source states followed by one target state. An **occupied** key has a strictly positive integer count. All other keys have count zero. A **suffix** consists of the bytes that remain after a successful read. **Canonical** means that the specification assigns one exact spelling to each admissible table. The file uses a restricted form of JavaScript Object Notation (JSON). [JSON syntax](https://www.rfc-editor.org/rfc/rfc8259) · [Canonical JSON](https://www.rfc-editor.org/rfc/rfc8785)

Write $B$ for the complete input word and $T$ for the list of occupied rows in their prescribed order. Write $E(T)$ for its canonical bytes. The parser returns $T$ on $B$ exactly when $T$ satisfies all table limits and $B=E(T)$. It also recovers the exact end of the table when other bytes follow it. Two admissible tables have the same bytes exactly when their counts agree at every four-state key. The shortest complete input uses 239 bytes. The maximum is 4,194,304 bytes. The code checked both endpoint sizes. [Mathematical model](stock/contract/WholeModel.lean) · [Named proofs](stock/WholeProof.lean)

The intended count table supplies the empirical distribution for the three-source categorical shared-exclusions measure of Makkeh, Gutknecht and Wibral. The grammar and its proof are project contributions. No information estimate is computed here. [Defining method paper](https://doi.org/10.1103/PhysRevE.103.032149) · [Original input obligation D1](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/obligations.md)

<!-- page -->

## How one complete table is written

The file starts with a fixed definition identifier. Its row list contains 1 through 1,024 occupied keys. Inside each row, the count comes first, as a quoted positive decimal integer without a leading zero. A list of exactly three source states follows. One target state is last. Fixed punctuation separates these fields. After the row list, the file gives its schema identifier, source count and information unit. The unit is the nat, which uses a natural logarithm. Exactly one line feed ends the file. The protocol fixes spaces, field order and all other bytes. [Original exact byte reader](stock/original/wire.py)

![The smallest input has 86 header bytes, one opening bracket, a 70-byte row, one closing bracket and 81 final bytes. Counts one and nine at the same occupied key have equal empirical probabilities and different digit bytes.](figures/count-input-boundaries.svg)

<a href="https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/count-input-boundaries.png"><img src="../../../assets/zoom.svg" alt="Zoom in" width="100" height="28"></a>

To reproduce the upper panel, give each of the four states one token of one byte and set the count to one. The row has 47 fixed bytes outside the five fields. Its quoted count needs three bytes. Its four states each need five. Its length is $47+3+4\times5=70$ bytes. The header and ending use 86 and 81 bytes. The row brackets use two more, so the complete file uses $86+1+70+1+81=239$ bytes. Each admitted row must satisfy these lower bounds. Every admitted table contains a row. This proves the minimum. The suffix in the figure starts at offset 239 when offsets start at zero.

Changing the only count to nine preserves the probability of one at that key. It changes ASCII digit 49 to digit 57. A reader that kept only normalized probabilities would identify these two different inputs. [Exact original examples](stock/observed/true-reference.txt)

<!-- page -->

## Why the reader has an inverse

For a field, let $w$ be any finite byte word, $x$ a proposed value and $r$ any suffix. Juxtaposition below denotes concatenation. The proof uses one law. A successful read returns $(x,r)$ exactly when $x$ is admissible for that field and $w=E(x)r$. This includes suffixes with another complete table, a comma, or a byte outside ASCII. A complete-file call also requires an empty suffix. [Full declarations](stock/observed/Observer-compile.txt)

**Literals and pairs.** To read a fixed literal, compare it with the first bytes. On equality, remove exactly those bytes. Two successive fields consume the spelling of the first value and then that of the second. Applying their two laws in succession proves the law for the pair. Adding fixed punctuation before or after a field uses the same argument.

**Tokens, arrays and counts.** A token ends at its closing quote. A state starts with a bracket, reads a token, then tests the next byte. A comma requires a further token. A closing bracket ends the state. The verified nonempty array reader bounds the number of elements. For a count, the new reader processes digits in order, multiplying the previous natural number by ten before adding the next digit. It requires a positive value and a byte-for-byte match to that value's canonical decimal digits. The stock base-ten theorem proves that reading the emitted digits returns the original natural number. It rules out circular reasoning about counts. [Token proof](../categorical-state-token/README.md) · [State-array proof](../categorical-state-arrays/README.md) · [Count proof](stock/WholeProof.lean)

**Rows, keys and files.** Composition gives the law for one count and four states. Bounding the outer row array and enforcing its fixed ending gives the full grammar. The reader checks strict key order, total count and byte length. Strict order compares the nested token sequences. For example, the one-token state `["A"]` precedes `["A","A"]`. Sorting their printed bytes reverses this order because the closing bracket has byte 93 and the comma has byte 44. A second row with the same complete key also fails.

Define $m_T(k)$ to be the count at key $k$, with zero for an absent key. Strict key order prevents two different positive counts at the same key. A pair $(n,k)$ occurs in $T$ exactly when $n>0$ and $m_T(k)=n$. Equal weight functions therefore give equal row sets. Sorting by strict key order forces the rows into the same sequence. Conversely, from the same admissible bytes the reader recovers just one sequence. This proves the stated equivalence for all keys. [Finite-map graph and uniqueness](stock/WholeProof.lean)

<!-- page -->

## Limits that can change the answer

The total of the positive counts must be less than $2^{8192}$. A quoted count can contain at most 4,096 digits. The largest admissible single count, $2^{8192}-1$, has only 2,467 decimal digits. Thus the decimal-digit ceiling cannot exclude a positive count whose total already satisfies the bit ceiling. It still limits the permitted spelling before acceptance. Two positive counts can each be small enough on their own while their sum is too large. The original reader accepted counts $2^{8192}-2$ and 1 at two keys. It refused $2^{8192}-1$ and 1 at the same two keys.

The 4,194,304-byte limit equals four mebibytes. One mebibyte is $2^{20}$ bytes. This ceiling can bind even when all other requirements hold. Choose 130 sorted keys with count one. Give each state 64 legal tokens. Keep the first token of each first source state as its distinct zero-padded key, then extend other tokens one ASCII character at a time without exceeding 128 bytes. The original reader accepted the resulting complete words of 4,194,303 and 4,194,304 bytes. It refused the word of 4,194,305 bytes. The recorded generator contains all steps and the three exact hashes. [Boundary generator](stock/contract/reference.py) · [Received word sizes and outcomes](stock/observed/true-reference.txt)

**Minimum number of rows, 26 November 2026.** With at most 116 rows, even a separate maximum of 2,467 digits for each count gives at most 4,182,780 bytes. For 117 rows, use four states of 8,385 bytes in each row and give each key a distinct fixed-length first token. Give 80 rows count $10^{2256}$ and 37 rows count $10^{2257}$. Their sum has 7,504 bits. The complete input then uses exactly 4,194,304 bytes. If every count is one, the maximum with 124 rows is 4,165,452 bytes. With 125 rows the maximum before the file limit is 4,199,043. Shortening selected tokens by 4,739 bytes in total reaches the file limit and preserves key order. Thus the least possible row counts are 117 and 125 under the two respective assumptions. These sharp counts have a separate arithmetic proof and original-reader tests. [Length formula, constructions and checks](row-capacity/MINIMUM-OCCUPIED-ROWS.md)

| Original full-input check | Admitted examples | Refused examples |
|---|---|---|
| Number and order of rows | 1,024 sorted occupied keys, nested prefix keys | 1,025 rows, reversed order, duplicate key |
| Counts | 1, 9, 10, 100 and the largest admitted total | Zero, signs, leading zero, numeric JSON value, aggregate overflow |
| Tokens and key shape | Repeated tokens within a state, 64 tokens of 128 bytes | Empty state or token, 65 tokens, two or four source states |
| Exact file spelling | Shortest word, file at the byte ceiling | Duplicate members, Unicode escape, extra file or missing line feed |

The finite check used 57 distinct complete input words, of which 14 passed and 43 failed. No experimental observation is among them. These cases exercise the unchanged Python reference. The universal theorems concern the mathematical decoder. A Python exception, a time limit or an allocation failure on every possible hostile input requires its own runtime analysis. [All finite checks](stock/observed/true-reference.txt)

<!-- page -->

## What the formal checks cover

Lean is a proof assistant. Its kernel checks that a proof has its declared type. The 28 named declarations cover the field operations, actual positive decimals, nested arrays, the whole-file inverse, arbitrary suffixes, finite weight maps, length bounds and two explicit admissible tables. The official Lean 4.34.1 Apple Silicon release compiled eight mathematical and fixture modules and freshly checked each. The compact proof reader also stored and recovered the complete type and body of each theorem. Its 26,901 expression nodes use backward references for repeated terms. Stock Lean compared the recovered expressions structurally, including binder names and annotations. [Complete proof records](stock/observed/complete-types-and-proofs.jsonl.gz) · [Stock distribution](https://github.com/leanprover/lean4/releases/tag/v4.34.1)

The transitive axiom scan permits three stock principles. `propext` identifies equivalent propositions. `Quot.sound` identifies the quotient images of related representatives. `Classical.choice` selects an element of a nonempty type. The actual subsets differ by declaration and appear in the named record. The checks retain the trust used to load the existing compiled imports. They do not freshly check every declaration of the stock toolchain. Twelve concrete stock evaluations and four deliberately false assertions tested field behavior. The false assertions were refused. [Named dependency record](stock/observed/Observer-compile.txt) · [Evidence and prior failures](EVIDENCE.md)

The first full test failed while printing every shared proof term as an expanded tree. Its fifth mathematical candidate had already compiled. A second observer reached its memory limit while building the recording tool. The third used the same proof and reproduced all eight earlier compiled objects exactly. It then passed in ordinary and optimized Python. Each run made 55 native or reference calls. A later control substituted a different proof of the same proposition. The structural comparison detected the change. [Same-type proof control](verification/SameType.lean)

The checks were model-assisted. They share the definitions, study material, host and compiler. No independent human review is recorded. [Two complete returns](stock/observed/two-modes.json)

<!-- page -->

## Rust implementation and computational cost

The scientific object is the finite categorical three-source empirical distribution. This study specifies its input record. The mathematical parser uses a list of bytes. The Python reference uses JSON and canonical re-encoding. Neither implementation trains a model or uses resampling. No public Rust interface runs this verified whole-file parser and no measured estimator latency is claimed. The stable Rust function `pid_core::stable::categorical::discrete_sxpid3` accepts typed categorical observations without an optional feature. It has a separate input format. The output certificate also has its own numerical checks. [Rust method catalog](../../../METHODS.md) · [Original claim decision](../../../claims/SX-CERTIFIED-AVERAGED-PID3-001/decision-v3.md)

For $r$ occupied rows the mathematical pairwise order check can compare up to $r(r-1)/2$ pairs of keys. Each comparison can inspect many token bytes. The original Python encoder instead checks adjacent keys as it writes the rows. Arbitrary-precision decimal arithmetic also has a cost that increases with the count's digits. The reference needs the input, decoded table and canonical word in memory. No general worst-case runtime measurement is supplied. The two one-worker verification runs took 146.19 and 143.15 seconds. Each had a one-gibibyte monitored group limit, where one gibibyte equals $2^{30}$ bytes. Their largest sampled group sizes were 1,000,620,032 and 1,030,914,048 bytes. These are proof and evidence checks. [Measured verification work](stock/observed/two-modes.json)

**Counts after reading, 26 November 2026.** A later study starts with the exact table returned here. Its 21 additional checked statements connect source and target comparisons to sums of the original observation counts. Each row enters a selected event once, even if it satisfies two branches. Both local logarithms are finite exactly when the source-and-target intersection has positive count. A missing complete key can satisfy this condition and still have zero empirical weight. These event results and the 28 whole-input statements have separate proofs. [Counted source and target events](../categorical-counted-events/README.md) · [Printed event study](../../../output/pdf/categorical-counted-events.pdf)

Cite Sepehr Mahmoudian (2026), *When do two count tables have the same bytes?* Include the exact project commit or release. [Software citation](../../../CITATION.cff)
