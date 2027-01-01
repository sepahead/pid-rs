# Which changes did the two workflow checks detect?

Sepehr Mahmoudian · 2 January 2027. This record concerns two checks
of the [mathematical workflow](../../MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md).
Cite the revision that contains the repair and the [software](../../CITATION.cff).

A course of research can borrow a way of checking work without
borrowing a theorem. The PrimeGaps example concerns how to record
and check a search. The example about the Riemann zeta function asks
whether a matrix argument can apply to partial information decomposition
(PID). The local conclusion stays the same. The project has no map from the argument
to the PID quantity in question. Neither check supplies a rule for a neuron or a new estimate
of shared information. The second example concerns the Riemann zeta
function, which differs from the zeta transform on a finite order.

## Two different errors

1. **The program accepted incomplete tables.** At `9ccb3580bcaf`
   the [PrimeGaps checker](../../scripts/check-primegaps-to-pid-transfer-ledger.py)
   read numbers and names from rows that matched a text pattern. A
   name could survive when the table lost its header. A row outside
   the pattern could disappear from the check. Four separate edits to
   the source all gave the original successful output in ordinary and
   optimized Python. The edits removed the first header, added
   `|21. Extra | Other |` after the last row, added a third cell to
   row 20, or replaced question 16 with “Allow incorrect statements?”.
   The older check compared names. It gave no basis for a claim that
   the complete table or the questions had passed review.
2. **A correct input could stop the check.** At `1b8faa3af089` on
   27 December 2026 the text after the tables changed. The new text
   correctly distinguished a strict sign at each input from a fixed
   positive lower bound over all inputs. For example, each number in
   the interval `(0, 1]` is positive, but the interval contains numbers
   arbitrarily close to zero. The checker still looked for the old
   sentence and stopped at `WORKFLOW.section_end`. It stopped there
   again at `4cc41ba44808`. At `53663ba8d0c1` the heading also lost
   its section number. The same program stopped earlier at
   `WORKFLOW.section_start`. The [zeta checker](../../scripts/check-zeta-pid-transfer-firewall.py)
   stopped at `WORKFLOW.section_sha256` because its source description
   had changed. The [hosted job](https://github.com/sepahead/pid-rs/actions/runs/53206986235/job/164766865293)
   stopped at that step. The PrimeGaps commands were absent from
   that job. Both local self-tests at this revision stopped on the
   original input, before their changed examples could run.

The comparisons used separate archives of all four commits. Both programs
and both self-tests ran in ordinary and optimized isolated Python at
each revision. The zeta check and its self-test passed on the first
three. The two PrimeGaps commands passed only on the first. A successful
PDF build at the fourth revision could coexist with these failures.

## What the corrected checks require

**The 20 questions.** The current source has two tables, ten questions
in each. The checker locates their headings under one audit heading.
It checks both headers, the column separators, the order, the number
of cells and the question in each row. It compares all 20 numbered
names with the [dated record](primegaps-to-pid-transfer-ledger-v1.json).
It separately checks the exact text of the two current tables. They
include the new wording of question 16. The question still asks for
tests of incorrect premises, changed definitions, changed proof checks
and paired changes to status records. It now asks whether the cases
failed for the intended reasons in both modes.

The 20 names agreed at all four revisions. Other tables use the same
names. A search for the names in the whole file would miss a missing
table. One review recommended allowing any nonempty question. The
substitution in row 16 explains why the final check also requires the
reviewed wording. A change to a question needs a new comparison of
the two versions. The next paragraph can change independently. No
question in the current text can change an answer recorded in 2026.
The additional questions required for an individual study depend on
that study.

**The source description.** The change from `4cc41ba44808` to
`53663ba8d0c1` described the image and the source files in shorter
sentences. It put the common date and time offset above the table.
The image shows the first page of the informal note. It supplies
no second derivation. The two transcript files retain different byte
counts and digests. The local retrieval times, file identities,
mathematical controls and conditions for applying the result agree.
The external work and its proof software were not run again.

The zeta checker compares the embedded Markdown in the TeX file with
the whole Markdown file, then checks the reviewed section and its
claims. The self-test also requires the exact output. Replacing only
the section digest in the successful output at `4cc41ba44808` gave
the new output byte for byte. The local decision remains
`ABSTAIN_NO_PID_MAPPING_SUBMITTED`. In particular, changing the time
for file B from 08:58:44 to 08:58:45 in both sources must fail the
section check. Changing it only in Markdown must fail the comparison
with TeX. A test of agreement between two copies alone misses the
first error.

## How to repeat and interpret the comparison

Run the [PrimeGaps commands](../../scripts/README.md#primegaps-to-pid-research-blueprint)
and the [zeta commands](../../scripts/README.md#checking-the-zeta-source-record)
from the root of each archive. For example, `git archive 53663ba8d0c1`
writes a tar archive to standard output. Extract each archive in its
own empty directory. Use the scripts from the same commit as the
inputs. For the four earlier changes, copy the Markdown, apply one
edit at a time after the heading for questions 1 to 10 and pass
`--workflow FILE` to the PrimeGaps checker. Replace `FILE` with that
copy. Start from the unchanged file for each edit. Compare the output,
error text and exit status with the unaltered case.

The current [PrimeGaps self-test](../../scripts/check-primegaps-to-pid-transfer-ledger-self-test.py)
keeps 36 checks and adds 15 changed tables or headings. A separate
positive case replaces the paragraph that follows the tables. The
[zeta self-test](../../scripts/check-zeta-pid-transfer-firewall-self-test.py)
checks five incorrect claims and 13 changes to the sources. Both
require each rejected case to give the specified reason and no
successful output. Both run their cases in both Python modes.

The repaired checks and the adjoining citation example passed locally
with CPython 3.11.6, 3.12.16, 3.13.7, 3.14.9 and 3.15.0. The output
of each command was identical across the five versions and both modes.
The scope covers the inputs to these programs. Two separate model
reviews used the same repository. They supply no evidence of an
independent measurement.

An additional local comparison changed the name, removed the row,
duplicated it or left the question blank at each of the 20 positions.
All 80 changes failed. Seven other changes failed, including the four
earlier edits, a leading zero, a swap and a duplicate heading.
The replacement paragraph passed. Separate changes to four retrieval
times failed in Markdown alone and in both copies together. This second
calculation used the same saved files and executables. It checks the
behavior on these cases. It supplies no independent scientific review.

The [hosted instructions](../../.github/workflows/ci.yml) now put both
checks before the long proof and publication steps. The earlier failed
run retains its status. The new checks apply to source text. They
cannot establish that a real review took place, that a reader can see
the table, or that a mathematical assertion is true. The
[printed workflow](../../output/pdf/mathematical-problem-solving-workflow.pdf)
has its own [publication checks](workflow-review-2027-01-01.md).
The workflow Markdown, TeX, figures, printed pages, historical decisions
and theorem statements retain their content at `53663ba8d0c1`.
