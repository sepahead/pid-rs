# Plan 4. Distinguish a pulse from changes at its edges

**22 December 2026.** [Plan 3](plan3.md) has SHA-256
`140e101ada3eb4cee1fe9b40d7d5fbec5321f7283e003f231f0d727b2bc6b8b7`.
The check of every low-byte change failed on two of the first nine runs.
We inspected only the event records, headers and timing channel.
The two advisory model critiques share this information. No response
data from this task have been used for the decision.

- Participant 02, run 02. At index 181,830 we saw 16 for one sample
  between 0 and 17. At 483,000 we saw 2 for one sample between 18 and
  0, after masking the button. All 147 expected codes matched.
- Participant 02, run 03. At 490,011 we saw 5 for one sample between
  13 and 0, 933 samples after 13 began. All 146 expected codes matched.
  A 5 is itself a valid code. Ignoring unfamiliar codes would not
  correct the extra event.

These samples could arise from a change of only some of the bits at one
time. We cannot distinguish a genuine extra one-sample message from that
effect. The release gives no electrical pulse-width guarantee. A
stimulus lasts 0.8 to 1 second in the [task](https://doi.org/10.1038/sdata.2015.1).
The first nine runs have nonzero pulses of 897 to 1,120 samples.
Neither observation proves the mechanism or the physical display time.

Use this rule before comparison with the event table. Allow only the
two button bits above the low byte. Require an actual zero in the low
byte before and after each maximal nonzero run. Require a single constant
stimulus code lasting at least two samples. At either edge allow at most
one other sample. All its set bits must occur in the sustained code and
it must differ from that code. Reject every other transition, including
an interior change or a second stable code. Report every edge, including
legal codes. Require a plateau duration from 825 to 1,210 samples and
at least 2,750 samples between starts. These broad study checks reject
short and stuck pulses. They are not instrument specifications.

Require exactly the table rows in order at the first **full** code sample
plus 37. Retain the trigger-relative windows fixed earlier. Also check
what would change if each window started at the first nonzero sample.
Keep that sensitivity analysis separate, with the same fitting rule.
Retain all exclusions and failures. The new comparison must accept
unchanged examples, reject a second sustained code, a clipped pulse,
a wrong bit, an interior change or an offset error, and account for
every sample of every pulse. Keep the earlier failed criterion in the
test suite. The 21 other runs can challenge the rule. No fitting of
per-run timing. Require a full alignment pass before analysing responses.
