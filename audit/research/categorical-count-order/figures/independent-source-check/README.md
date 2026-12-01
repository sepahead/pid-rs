# Two counterexamples for the source check on the count-order chart

The selected numeric-target count file contains nine keys of count one and has 807 bytes. A figure shows the three target counts for two rules. Its alternative text also describes all 324 ordered rule comparisons on that file. The two displayed triples alone do not establish the full claim.

In the first changed file, source 101 becomes 110 at target 2. It removes the agreement pattern matching only source 2. Fourteen of 324 comparisons now disagree with set inclusion. This input was chosen separately after the general weakness had been reported, before the other changed input was revealed. In the second file, source 010 becomes 011 at target 3. It removes the pattern matching sources 1 and 3. Nineteen comparisons disagree. Both inputs are canonical, and the original encoder recovers their exact bytes. Both keep the displayed triples (2,1,1) and (3,1,2).

The original figure program at 58f93253 emits its 324-comparison description on all three inputs. The source-bound successor at a77d9173 reads only the exact selected count file. Both actual native modes reproduce the original selected SVG and vector PDF. Each refuses both changed inputs before writing either image. The observed disagreements concern changed test inputs. The original selected chart and its theorem remain supported on the specified input.

Run the following from this directory. Give the corresponding source paths in your checkout. The first argument names the original count contract with original/wire.py and reference.py. Each output directory must be new. Repeat with Python's -O flag to compare the second mode. The original and corrected JSON files contain every wrong ordered pair and the original source and image digests.

```text
python3 -I -S -B check.py --contract COUNT_CONTRACT --selected NUMERIC_WORD --generator EARLIER_GENERATOR --work original-new-directory
python3 -I -S -B check.py --contract COUNT_CONTRACT --selected NUMERIC_WORD --generator CORRECTED_GENERATOR --work corrected-new-directory --fixed
```

The renderer requires rsvg-convert and the source-selected fonts. The independent input choice, shared earlier count reader, original chart program and common output files limit the scope of the comparison.
