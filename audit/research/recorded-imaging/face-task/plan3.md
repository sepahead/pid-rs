# Plan 3. Use the transition in the recording as the time origin

**22 December 2026.** This amendment follows a failed metadata check in
[plan 2](plan2.md), SHA-256
`ac59519193f6e865c45190a238ca8ea9a2b899070cd9d2f2b878609022f7490e`.
Keep all other rules and the [original plan](plan1.md). No EEG, MEG
or MRI response was examined for this decision.

In participant 01 run 01, the first trial in the table has code 13
at sample 26,627. The corresponding change in the low eight bits of
STI101 is at 26,590. Direct alignment fails. In the first three runs
all 146, 148 and 150 stimuli match in order and code, with this same
difference of 37 samples on all 444 stimuli. These three runs suggested
the check. The other 27 remain to test it. Two separate advisory model
reviews checked the source and table convention. They did not read
STI101 independently. We retain this failure as a timing correction.

[Wakeman and Henson, acquisition description](https://doi.org/10.1038/sdata.2015.1)
give a 34 millisecond delay from trigger to display. At 1,100 samples
per second this is 37.4 samples. The observed offset of 37 samples
is consistent with rounding. The event metadata does not establish
how it arose. We have no measurement of optical delay or jitter here.

Require an ordered one-to-one match between **all** stored stimulus
samples minus 37 and the transitions into stimulus codes in STI101.
Check both directions before response extraction. Use indices relative
to the first recorded point. Mask before detecting transitions. Check
overlapping buttons separately. Never shift a button by assumption.
Reject missing, additional, reversed, repeated or shifted events.
Require the same difference in all 30 runs. Stop on any exception.

Retain the sample offsets of plan 2, using the electrical trigger as
origin. Equivalently, relative to the table event, the four intervals
are [144,232), [-147,-37), [-257,-169) and [-367,-257). Verify both
calculations. No further correction. Include negative tests at 36 and
38 samples. The later window is about 130 to 210 milliseconds after
nominal display onset. All observed signals come from the same
released files. This is exploratory analysis without independent
calibration, replication or hidden data.
