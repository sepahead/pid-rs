# How many occupied rows can fill a four-mebibyte count file?

**Sepehr Mahmoudian, 2026.** For the canonical three-source categorical count input, the first possible number of occupied rows is **117**. If every count equals one, the first possible number is **125**. The complete file includes the final line feed. A table can therefore reach the byte limit long before it reaches the separate 1,024-row limit.

## The input and its byte length

One row names the three source states and one target state and assigns a positive integer count to this joint key. Each state is an ordered sequence of 1–64 tokens. A token contains 1–128 characters from the specified ASCII alphabet. Every allowed character has a one-byte spelling in the encoded string. The rows have distinct keys in strict semantic order. Counts have canonical decimal spelling with a lexical ceiling of 4,096 digits, and their **sum** is at most $S=2^{8192}-1$. The complete input occupies at most $C=2^{22}=4,194,304$ bytes. Four mebibytes is exactly this many bytes. These fixed field names, values, punctuation, character set and caps define the result. The underlying scientific input is a table for the finite categorical shared-exclusions construction of Makkeh, Gutknecht and Wibral. Here the measured quantity is the length of a project-defined input word. [Original wire source](https://github.com/sepahead/pid-rs/blob/89d2051396a5159feaa00569363ca72267c4ae44/audit/research/categorical-count-table-encoding/wire.py) · [Defining categorical measure](https://doi.org/10.1103/PhysRevE.103.032149)

A state with $k$ tokens and $t$ bare token bytes occupies $1+3k+t$ bytes. Add two brackets, two quotation marks per token and $k-1$ commas. A state therefore occupies from 5 to 8,385 bytes. A row uses 47 fixed bytes, two quotation marks around its count, the decimal count digits and the four state lengths. The fixed parts outside the rows use 169 bytes. With $r$ occupied rows there are also $r-1$ commas. The complete length is $168+r$ plus the sum of row lengths. For example, the row with singleton states A, B, C and T and count 1 uses $47+3+4(5)=70$ bytes. Its complete file uses 239. The longest single row uses 36,056 bytes and its complete file uses 36,225. It has four maximal states and the 2,467-digit count $S$.

## The first possible row count

Since no row can exceed 36,056 bytes, any table with at most 116 rows has length at most $168+116(1+36,056)=4,182,780<C$. This deliberately loose bound already excludes every smaller row count.

For 117 rows, choose 64 tokens of 128 bytes for every state. Prepend the three-digit, zero-padded row ordinal to the first token of the first source and pad it to the same 128 bytes. This makes 117 distinct, strictly ordered keys. Give 37 rows count $10^{2257}$ and the other 80 rows count $10^{2256}$. Their total is $450\times10^{2256}$, a 7,504-bit integer within the required limit. The complete length is

$$
168+117(33,590+2,257)+37=4,194,304.
$$

Changing one count from one group to the other gives exactly one fewer or one more byte. The original encoder and decoder both accepted the complete files of 4,194,303 and 4,194,304 bytes; both refused the 4,194,305-byte version. All the other stated constraints hold for all three.

For counts fixed at one, the maximal length for $r$ rows, before the complete-file cap, is $168+33,591r$. The 124-row maximum is 4,165,452. At 125 it is 4,199,043. Shorten 37 tokens by 127 bytes and a further token by 40 bytes, all after the first token of the first source in their rows. The order and distinctness of the keys are preserved, and the resulting file has exactly $C$ bytes. Changing the last reduction to 41 or 39 produces the two adjacent lengths. The earlier 130-row count-one example and the new 125-row minimum both reach the same endpoint.

## A sharp upper bound for a fixed row count

Let $D$ be the total number of decimal count digits over all $r$ rows. Write $D=rq+s$ with $0\le s<r$. The smallest possible sum of positive counts with this many digits is

$$
(r+9s)10^{q-1}.
$$

Indeed, for a count of length $a$ the smallest value is $10^{a-1}$. If two lengths are $a$ and $b$ with $a\ge b+2$, replacing them by $a-1$ and $b+1$ preserves their total length and decreases the sum of their smallest values by $9(10^{a-2}-10^{b-1})>0$. The minimizing lengths are therefore $q$ and $q+1$, with precisely $s$ longer counts. This also proves attainment. Under the common total limit $S$, take $q$ to be the number of decimal digits in $\lfloor S/r\rfloor$. Then $s=\lfloor(S-r10^{q-1})/(9\times10^{q-1})\rfloor$ is between 0 and $r-1$ and gives the exact largest admissible $D$.

With maximal states the sharp length before the complete-file cap is $168+33,590r+D$. The 1,024 possible values of $r$ admit distinct maximal keys, for example with a fixed four-digit ordinal at the beginning of a 128-byte first token. Before the byte cap the sharp maxima for 116 and 117 rows are 4,182,540 and 4,218,594 bytes. If every state is limited instead to one token, the maximum for any allowed row count is 3,115,183. If every token is one byte, it is 3,627,183. Neither restriction can fill the file. Using only the lexical limit of 4,096 digits per count would suggest 112 rows. This ignores the shared total constraint and supplies no admitted table.

## Reproduction and scope

Set `WIRE` to the original `audit/research/categorical-count-table-encoding/wire.py` at the revision linked above. The programs use the Python standard library. Run the following from this directory. Repeat with `-O` after `-I` to reproduce optimized execution.

```sh
HASH=de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608
python3 -I -S -B endpoint_rows.py "$WIRE" "$HASH"
python3 -I -S -B count_envelopes.py
python3 -I -S -B count_one_endpoint.py "$WIRE" "$HASH"
```

The first and third programs independently construct the intended canonical bytes, then compare the original encoder’s output and the original decoder’s returned table. On above-cap files they record both original refusal messages. The second checks both adjacent inequalities for the largest digit sum at all 1,024 possible row counts and compares its calculation with direct enumeration in 27 small positive-count cases. The test equations were recorded after exploratory derivation. These are mathematical and bounded execution results. The earlier 28 stock-checked declarations cover the formal whole-input grammar. They do not include the 117- or 125-row threshold. No formal refinement of the original Python parser, certificate-output theorem, estimator property or independently established scientific priority follows.

## Rust implementation and computational cost

The stable Rust categorical API consumes typed inputs. The canonical byte reader checked here is the separate Python mathematical reference. The maximum digit allocation for a specified row count uses integer powers, division and comparisons on integers of at most about 8,200 bits; it does not enumerate possible count tables. The endpoint tests allocate complete words of roughly four mebibytes and read their actual input tokens and digits. The sample size is the sum of counts and can be much larger than the occupied row count. No raw observations need to be expanded. These are offline size and parser checks; no estimator runtime or end-to-end resource theorem is claimed.

Cite Sepehr Mahmoudian, *How many occupied rows can fill a four-mebibyte count file?* (2026), with the exact repository commit or release. [Software citation](https://github.com/sepahead/pid-rs/blob/89d2051396a5159feaa00569363ca72267c4ae44/CITATION.cff)
