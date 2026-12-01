# Evidence and reproduction for categorical source-rule order

**Sepehr Mahmoudian · 26 November 2026**

The defining source is Makkeh, Gutknecht and Wibral, *Introducing a differentiable measure of pointwise shared information*, revision 5 and the 2021 version of record. Each branch requires agreement on all its named finite sources. A rule takes their union. The project study uses this event and its intersection with the target. The input rows are artificial integer multiplicities. They specify exact finite empirical distributions. The project adds a test that recovers the entire event inclusion relation from three occupied target queries. [Defining paper](https://doi.org/10.1103/PhysRevE.103.032149) · [Revision 5](https://arxiv.org/abs/2002.03356v5) · [Count-order report](README.md)

## Which evidence supports which statement?

| Result | Evidence and limits |
|---|---|
| Original 18 family codes, their valid families, source identities, positions and oriented Boolean matrix | The finite judge reads the complete original W02 input and its typed syntax tree. It checks both original source tables, all 324 entries, 129 ones, 195 zeroes, six source permutations and 12 adverse inputs. [Finite output](finite/observed.json) · [Original code](finite/contract/finite_judge.py) |
| Source and joint counts characterize the relation on every admitted three-source file and occupied query | Sixteen type-checked declarations, with a separately retained kernel dependency record for each. The code uses the original complete-input and counted-event modules. It binds the two source functions of the older finite-set registry by their exact text. [Checked proof](stock/OrderProof.lean) · [Trust and scope](stock/README.md) |
| Three scalar coordinates and nine occupied rows suffice | One nine-row file with targets 1, 2 and 3, or the separate file with targets a, b and c. Both are 807 bytes. Three 381-byte files with one target each give the same checked triples. [Numbered targets](finite/words/combined.json) · [Lettered targets](single-table/NINE-ROW.json) |
| Three targets, seven source vectors, nine occupied rows, nine observations and 807 bytes are individually minimal in the stated three-source protocol | The written proof uses three mutually incompatible failed comparisons, all six indispensable proper agreement patterns, and the byte grammar. An independent finite calculation tests all 729 minimal assignments of proper patterns to labelled targets. Twelve pass. [Proof and exact limits](single-table/SINGLE-FILE-ORDER.md) |
| Any finite number of sources at least two | A written proof uses the middle rank and a chain partition. A separate finite constructor and checker compare 27,896 ordered pairs at two, three and four sources. Its six altered constructor outputs all fail. The actual serialized format has exactly three sources. [Constructor](general/generate_candidate.py) · [Checked finite result](general/RESULT.json) |
| Signed target profiles and use of a common evaluation distribution | Finite normalization proves the profile statement in the paper. Two artificial tables compare exact rational factors. A separate measurement checks all 153 unordered pairs on six complete original files. It also tests three two-key examples with different positive weights. Removing a positive target or a required occupied query is refused by the worked example's premise checker. The log-loss decision example uses a hypothetical evaluation mixture. [Rational calculations](signed/SIGNED.json) · [All rule pairs](signed/universal/RESULT.json) |

The historical Fin-3 study proved statements about finite sets of three labels. W02 interpreted one original source formula, including its two distinct conditions. The previous 21-declaration count study proved the rows and target sums for a different formal interface. A separate 22-declaration result uses arbitrary finite row indices and arbitrary categorical labels. The new check ties the original source tables to the decoded three-source event counts. A genuine joint-import trial on the original Mathlib and decoded-event modules reached the common memory stop before the import-only check completed. A direct kernel theorem importing both historical module hierarchies remains open. Other solver fields, full 108-coordinate report refinement, numerical logarithms, Rust refinement, sampling and real-world applications retain their separate evidence. [Prior Fin-3 controls](../finite-three-source-controls/README.md) · [W02](../three-source-w02/README.md) · [Original count proof](../categorical-counted-events/README.md) · [Weighted row-index theorem](../three-source-alphabet-counts/README.md) · [Import outcome](stock/observed/joint-import-stop.json)

## Reproduce the original numerical comparisons

The original character set contains uppercase and lowercase English letters, digits, period, underscore, colon and hyphen. The first draft of the standalone paper omitted the period from its list. Both original input routines accept all 66 specified values and refuse the other 190 in the one-byte test. The check compares every direct raw byte, including the period at value 46, and the corresponding single-character input to the encoder. [Original reader](finite/contract/source/wire.py) · [Complete byte test](finite/BYTE-ALPHABET.json)

Use Python 3.11 or later. The exact package and versions used for the recorded runs are given in the native evidence. From this study directory, run the following commands. Each script writes a result to standard output. Compare the complete output, including its final line feed, with the named file.

```sh
python3 -I -S -B finite/replay.py --self-test > finite-result.json
cmp finite-result.json finite/observed.json
python3 -I -S -B finite/check_alphabet.py > alphabet-result.json
cmp alphabet-result.json finite/BYTE-ALPHABET.json
python3 -I -S -B single-table/replay.py --self-test > single-result.json
cmp single-result.json single-table/SINGLE-FILE-ORDER.json
python3 -I -S -B general/protected/judge.py general/candidate/partitions.json > general-result.json
cmp general-result.json general/RESULT.json
python3 -I -S -B signed/check.py --self-test > signed-result.json
cmp signed-result.json signed/SIGNED.json
python3 -I -S -B signed/universal/replay.py --self-test > pairs-result.json
cmp pairs-result.json signed/universal/RESULT.json
python3 -I -S -B signed/two-target/check.py --self-test > two-target-result.json
cmp two-target-result.json signed/two-target/RESULT.json
python3 -I -S -B stock/replay.py
```

Repeat with `-O` after `-B` to run optimized Python. The finite reference restores the final line feed omitted from two historically double-terminated Python source files in their printed distribution. It checks the reconstructed bytes against the original protected source hashes before executing the original judge. An attempt to pass the first, wrong-shaped submission record fails at that original predicate. All four accepted canonical words are tied back to the selected offer. [Finite input manifest](finite/contract/FROZEN.json)

Use `single-table/replay.py` for the distributed earlier count proof. The unchanged original `check_order_file.py` expects the historical basename `original/specification/conventions.md`. In the public predecessor those exact bytes are stored in `conventions.md.source`. The supplied adapter checks the five original hashes, restores those relative paths in a new temporary directory, and invokes the original client. Passing the distributed directory directly to that client fails in both tested modes before it reaches the scientific checks. The adapter also refuses a one-byte change to the conventions. [Public adapter and commands](single-table/README.md) · [Original independent checker](single-table/check_order_file.py)

The six three-row files check all distinct rule pairs against the earlier original integer counts. The separate checker reads the same 18 named rules, computes each of the four counts in two ways, and compares rational factors before taking logarithms. Its prospective finite field followed the written argument. Both original modes refused an omitted file and a file substituted for a different agreement pattern. The two example programs share the original finite model and three-source file grammar. The six files do not test atom inversion or performance on sampled data. [Source and result](signed/universal/RESULT.json) · [Runnable finite check](signed/universal/replay.py)

The native proof client sets a Lean memory option and per-command timeouts. The original elapsed and peak figures used an additional external process-group memory and pressure monitor. A bare command alone does not reproduce that system-level resource measurement.

For a one-gibibyte group limit, use the direct process-replacement entry point. In one observed attempt, an additional Python parent raised the sampled group size to 1,080,623,104 bytes and the monitor stopped it before completion. A second run of the archived package with the extra parent also stopped, at 1,080,033,280 sampled bytes after 168.42 seconds. [Second original run](stock/observed/second-extra-parent.json)

Running the same original judge directly returned all 33 outcomes in 125.70 seconds with a sampled peak of 1,048,461,312 bytes. The direct command below replaces the setup process before starting the judge. Its output directory must be new. Here `LEAN_ROOT` is the exact Lean installation and `EVENT_OBJECTS` contains the 13 earlier verified modules. Keep the operating system's group monitor in place. The next command compares 66 output streams, five compiled modules, the accepted proof source and the 16 full returned declarations. Four altered copies exercise the comparison. [Recorded measurements](stock/observed/reader-direct-resource.json) · [Direct native entry](stock/run_native.py) · [Output checker](stock/read_native.py)

```sh
python3 -I -S -B stock/run_native.py --lean-root "$LEAN_ROOT" --event-objects "$EVENT_OBJECTS" --output count-order-run
python3 -I -S -B stock/read_native.py count-order-run/accepted --self-test
```

The public Rust software uses a distinct typed observation interface. These calculations test the reader offline on artificial count tables. Training and estimation from sampled outcomes require separate inputs. See the standalone report's computational-cost section and the scoped native instructions. [Report](README.md) · [Native proof procedure](stock/README.md)

## Can two target readings identify the rule?

An independent reader asked a different question. Suppose all 18 signed profiles must be distinguishable, and a reader can compare them for equality. Keep one source query and two different targets a and b, both occupied at that source vector. Put one observation at each of the two full-match query keys. At target a also put one row for each proper, nonempty agreement mask $m$ from 1 to 6. Give that row $2^{m-1}$ observations. The eight occupied keys contain 65 observations. This example uses two states per source.

Write $A_F$ for the sum of the weights of the proper patterns accepted by rule $F$. The conditional probability of b is $1/(2+A_F)$. The weights are the successive powers of two, so each distinct set of accepted proper patterns has a different sum. All rules reject the empty pattern and accept the full one. Their accepted proper patterns therefore determine them. The 18 conditional probabilities of b, and hence the 18 signed profiles, are distinct. Across both target labels every unequal pair has opposing signs. The signed coordinates cannot decide containment by componentwise comparison. This answers the identification question with fewer target labels than the count-order procedure.

Eight occupied keys are necessary for this two-target, common-source, positive-query procedure. If any proper pattern $P$ is missing, the two rules accepting all its supersets and only its strict supersets give identical observations and signed profiles. Include all six proper patterns and the two required full-match keys. Our counts attain this support minimum. We give 65 as a sufficient total number of observations. We have no claimed minimum for that total. The two original event-count calculations agree on each positive input. The controls remove each proper row, delete either required query, or replace the six powers of two by equal weights. [Eight occupied keys](signed/two-target/word.json) · [Exact profiles and adverse checks](signed/two-target/RESULT.json)

## How the figure checks its data

The figure shows two count triples from the specified nine-row file. To test whether those triples alone could establish the full rule order, change source row 010 to 011 at target 3. Keep all other keys and every count, then sort the rows. The original encoder and decoder accept both 807-byte words. Both give the displayed triples $(2,1,1)$ and $(3,1,2)$. The change removes the agreement pattern in which sources 1 and 3 match. The two rules which require that pattern or its strict superset then coincide on the changed observations. A direct check gives **19 wrong ordered comparisons** in the changed table and zero in the selected table.

The earlier drawing program accepted the changed file and retained its claim about all 324 comparisons. The current entry checks the source digest before drawing. With the selected file, it reproduces both original vector formats byte for byte. On the altered file it reports the source mismatch. From this directory run `python3 -I -S -B figures/check_source.py` and compare its complete output with `figures/SOURCE-CHECK.json`. Use `-O` after `-B` for the other Python mode. [Actual altered file](figures/history/altered-word.json) · [Exact comparisons and render identities](figures/SOURCE-CHECK.json) · [Earlier drawing source](figures/history/generate-before-source-check.py.source)

## Separate checks of the chart, the eight-key example and the proof terms

A second reader chose a different canonical change before seeing the target-3 example. At target 2, replace source row 101 with 110. This removes the agreement pattern for source 2 alone. The original encoder and decoder accept the new file. It has 807 bytes and preserves the two drawn triples. Fourteen of its 324 ordered comparisons disagree with set inclusion. The target-3 change above gives 19 disagreements. The original drawing program generated charts for both files. The corrected program refused both and reproduced the two original vector formats from the selected file. The two readers shared the data model, earlier count reader and original chart. The two published checker sources differ in a single diagnostic label. [Three exact inputs and all wrong pairs](figures/independent-source-check/README.md) · [Earlier generated outcomes](figures/independent-source-check/original-result.json) · [Corrected outcomes](figures/independent-source-check/corrected-result.json)

A separate direct calculation enumerates the nonempty subfamilies of the seven possible branches and keeps the 18 valid rules. It reconstructs each rational signed factor from the eight occupied keys. All 153 pairs have opposite signs at the two targets. Removing any one of the six proper-pattern keys leaves exactly 13 distinct profiles. Giving every key multiplicity one leaves seven. Removing either occupied query violates the stated input condition. This arithmetic uses the same selected finite table and was checked after the first result. [Direct calculation](signed/two-target/independent/count_profiles.py) · [Exact profiles and removals](signed/two-target/independent/ordinary.json)

A further recipient ran the original native procedure twice. The two runs took 124.60 and 132.03 seconds, with sampled peaks of 1,048,002,560 and 1,048,248,320 bytes, respectively. Each included 33 commands, five fresh replay roots and seven expected nonzero statuses. All 16 complete proof records and the original scientific result agreed. These runs shared the compiler, judge and scientific model. [Native recipient record](stock/observed/additional-native-readback.json)

To repeat the two additional calculations from this study directory, use new work directories in each mode. Compare the complete outputs with the named records. Use `-O` after `-B` to select optimized Python.

```sh
python3 -I -S -B figures/independent-source-check/check.py --contract ../categorical-counted-events/stock/contract --selected finite/words/combined.json --generator figures/history/generate-before-source-check.py.source --work chart-earlier > chart-earlier-result.json
cmp chart-earlier-result.json figures/independent-source-check/original-result.json
python3 -I -S -B figures/independent-source-check/check.py --contract ../categorical-counted-events/stock/contract --selected finite/words/combined.json --generator figures/generate.py --work chart-current --fixed > chart-current-result.json
cmp chart-current-result.json figures/independent-source-check/corrected-result.json
python3 -I -S -B signed/two-target/independent/count_profiles.py signed/two-target > profile-result.json
cmp profile-result.json signed/two-target/independent/ordinary.json
```

## Evidence history and scientific provenance

Initial analytical proposals used the published rule and the known historical matrix. Model-assisted readers formed separate written arguments before comparing them. One supplied six two-row probes. A second route grouped proper patterns into three chains. A subsequent proposal combined those chains in one occupied-target file. Later readers derived the matching bounds and the signed-profile limit. The mathematical models, primary sources, software, research setting and some source code are shared. No human or institutional scientific review is recorded.

The fixed finite predicate preceded construction of its submitted data files. A name collision on a case-insensitive filesystem caused the first recorded offer to contain a custody record instead of the intended four count words. The genuine judge rejected its shape. The second offer recovered the intended bytes, and the first successful result was selected. Its inputs and expected mathematical design had already been discussed. Its finite checks do not constitute candidate-inaccessible empirical confirmation. [Actual rejected offer](finite/wrong-shaped.json) · [Selected offer](finite/selected.json)

The proof proposer could see the fixed statements and controls. The scorer compared the protected source, selected payload and official toolchain bytes with earlier stored commitments. A second storage location retained those commitments. These checks detect a changed file. The proposer knew the controls. The procedures share the same research setting.

The stock predicate fixed its 16 statements, allowed syntax, native controls and original input identities before proof proposals. The first proposal did not resolve two concrete decidability obligations and misparsed a Boolean conjunction in a proof. The second attempted to evaluate a very large power directly. The third left a proof-valued index variable in a closed decision step. The fourth used the proved input equivalence, a small power comparison and three explicit closed indices. All four original predicates and the decisive compiler outputs are retained. A defect in a proof text does not refute its target theorem. [Original stock results](stock/README.md)

Sperner's theorem and Dilworth's decomposition are classical. De Bruijn, van Ebbenhorst Tengbergen and Kruyswijk gave a symmetric-chain construction for divisors, which applies to Boolean subsets for integers with distinct prime factors. The separate finite constructor uses its reflected chain orientation. None of these papers contains the serialized inputs in this study. The scientific contribution here is the count-based realization, its precise use of occupied target queries, its matching data-size bounds, and the independent inspections of the named source representations. [Sperner, 1928](https://doi.org/10.1007/BF01171114) · [Dilworth, 1950](https://doi.org/10.2307/1969503) · [de Bruijn et al., 1951, p. 192](https://pure.tue.nl/ws/portalfiles/portal/4373475/597494.pdf)

Cite Sepehr Mahmoudian (2026), *How do 18 source rules compare on one count file?* Include the exact commit or release. [Software citation](../../../CITATION.cff)
