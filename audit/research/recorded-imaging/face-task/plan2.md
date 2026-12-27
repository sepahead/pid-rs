# Can a second measurement help separate face images from scrambled images?

## Plan 2, 22 December 2026. Timing, channels and comparisons

Keep [plan 1](plan1.md), SHA-256
`6ecdd9b09fc31cef3db3e2b02bc4b7f409ddc040455a4b4e77de750d76c8c378`.
This amendment precedes signal inspection. The download has started.
Metadata and some event records were visible. Two advisory model
reviews used the same design and overlapping source information.
Both identified the timing problem below. Neither is an independent
replication. This is exploratory work. Use the same people and no search
for parameters. Keep every failure. Stop on failed input checks. Record
any later change before using it. Do not select successful people or runs.

1. Use the release `meg.fif` recordings. No extra spatial or temporal
   filter. Check the names and units in the file and channels table.
   Match channel names without spaces. Keep all good EEG channels and
   all good magnetometers, in table order. Report counts for every run.
   Exclude eye and heart channels 061 to 063 and miscellaneous 064.
   Do not assume that every run has 70 and 102 good channels.
2. Check event times on the stored 1,100 Hz grid. The first stored
   sample is index zero. Index into the recording from zero. Add the
   FIFF first sample once only for comparison with absolute indices.
   Require agreement of onset and sample to at most half a sample.
   Use the low eight bits of the digital channel STI101 so button codes
   256 and 4096 cannot erase a stimulus. Require every transition into
   a stimulus code to match the event table in both directions. Count
   overlaps. A sustained code gives only one onset. In the order initial,
   immediate and delayed, use codes 5, 6, 7 for familiar, 13, 14, 15 for
   unfamiliar and 17, 18, 19 for scrambled. Confirm the type against the
   code in both modalities. Exclude button rows. Retain the file name
   to count within-session overlap across the training boundary.
3. For the main EEG and MEG response use sample indices from the trigger
   plus [181,269) and [-110,0). For the control use [-220,-132) and
   [-330,-220). A right endpoint is excluded. The 34 ms delay already
   entered the choice of window. Do not shift again. The statistic tests
   spatial variation of average changes. It does not isolate a component,
   neuron, frequency band or anatomical source.
4. The fMRI release removed two volumes. Use stored indices from zero.
   Let `s` denote onset in seconds divided by two. Use index
   `ceil(s+3-1/2)` minus index `floor(s)` in the sense of differences
   of the two box means across time. Use exact decimal onset times.
   The onset volume can include activity after the start of the stimulus.
   For the control use the last full two-second interval completed by
   onset, index `floor(s)-1`, minus the volume three indices earlier.
   **This replaces the control in plan 1.** At seven seconds the volume
   starting at six seconds is still in progress. Use index 2 for the
   latest completed volume. This example has no eligible earlier
   control volume. Count out-of-range events by time and label. Count
   reused volumes and note the adjacent stimuli. Check the slice timing
   and repetition time of each run. Reorder and reverse axes without
   interpolation. Retain the obliquity of the image. No registration.
5. The release retained 16 of 19 people, partly on data quality.
   The five IDs correspond to original subjects 02, 03, 05, 14 and 08.
   Count duplicate stimulus files and overlap across runs. File names
   do not establish independence of identities. Different views can
   belong to the same person. Initial-only analysis keeps those limits.
   Report both constant actions and the fitted rate. The participant
   responded to symmetry. The analysis target is intact versus scrambled.
   Use the task description in the paper and release README.
6. Score each pairing, inclusion rule and time window separately.
   Calculate a gain as the specified baseline loss minus the exact
   pair loss. Count people for whom the pair improves on both single
   readings for the same person. Resolve ties exactly. A win over a
   single reading can still lose against the overall rate. Keep
   exact fitted probabilities before comparing the codes. Use the
   unmodified empirical law within each part for the information terms.
   Never substitute fitted probabilities into an empirical identity.
   The computational comparison uses the default categorical method at
   `9ccb3580bcafa63f6982a08f8669efddb6b0585a`.
7. For MRI, take the total voxel count of the person's structural grid.
   Check the constant-source result with each primary input on both
   parts. The exact pair and the single feature must agree on every
   prediction. Matching either includes the whole sample in this case.
   Constant anatomical information cannot separate trials of one person.
   Anatomy could still be useful in other roles.

The budget is 300 files excluding the index, five people, 75 runs,
40 fit and evaluation comparisons and the constant controls. Inspect
all results equally. Require the complete roster. No independent draws,
statistical tests, model selection or confirmatory credit.
