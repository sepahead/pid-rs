# Can a second measurement help separate face images from scrambled images?

**Development plan 1, 22 December 2026.** This project application is
exploratory. The paper, proposed questions, data layout and the first few
event labels of the first participant were visible. No signal values or
derived scores were examined to choose this plan. There is no claim of
hidden data, independent review, population inference or clinical use.

## Decision and data

Given a response recorded after a stimulus, assign probability to an
intact image instead of its scrambled control. Do not infer identity,
familiarity, a decision by the participant or a diagnosis.
[Wakeman and Henson, 2015](https://doi.org/10.1038/sdata.2015.1) describe
the task. Use [OpenNeuro ds000117 version 2.0.0](https://doi.org/10.18112/openneuro.ds000117.v2.0.0),
CC0, [source](https://github.com/OpenNeuroDatasets/ds000117/tree/74fb8db3352f0cf425f11ebeba6c7a2aa1974c0e).
Check the conversion notes, file sizes and payloads against the named
revision. Confirm both the annex identities and SHA-256 on replay.
Do not publish faces, head surfaces, raw subject data or personal paths.

Use the first five participant identifiers 01 to 05 in this release.
The selection fixes the workload of a small replication across people.
It is not a probability sample. Use all six simultaneous electrical and
magnetic runs and all nine functional magnetic resonance runs for each.
Check one structural T1-weighted image per person. Do not combine trials
between visits. The stimuli and order can differ. The aim is to examine
two pairs of signals with the same question, with results shown separately.
A trained system with more features may do better. No claim concerns the
best decoding method, localization, independence of sessions or causation.

Use the release event labels with initial (Ini), immediate repeat (Imm)
and delayed repeat (Del) presentations. Both familiar (FF) and unfamiliar
(UF) faces count as intact. Scrambled faces (SF) are the other class.
Exclude unrelated events such as button presses. Give each eligible
presentation the same weight within a participant and session. Include a
second analysis of initial presentations only with its own training and
evaluation counts. Trial order, repeated stimuli, eye movements, movement
of the head and responses to nearby stimuli may all matter. No transfer
to unfamiliar identities or people follows.

## Recorded features

1. **Electroencephalography (EEG) and magnetoencephalography (MEG).**
   Use the simultaneous runs. Source 1 uses the channels marked EEG and
   source 2 uses the magnetometers marked MEGMAG, with status good.
   Exclude other types and check the names against the data. Use volts
   and tesla respectively. Verify sample rate 1100 Hz. Check every
   selected event sample against the onset time, file bounds and stimulus
   channel STI101. Record any mismatch before deciding whether it can be
   used. Times below are relative to the stored trigger, not a measured
   optical onset. The paper reports a delay of 34 ms and a response around
   170 ms. Use the fixed interval [164,244) ms after trigger and subtract
   the mean in [-100,0) ms for each channel. Average the samples in each
   interval. Compute the root mean square across channels of their
   differences from the mean channel difference. This gives one scalar
   per modality. A second pair uses [-200,-120) ms versus [-300,-200)
   ms to check for pre-existing differences. No reorientation, source
   localization, additional temporal filtering or fitted artifact removal.
   Use the first four runs for training and the last two for evaluation.
2. **Functional magnetic resonance imaging (fMRI).** Use the released
   blood-oxygen-level dependent (BOLD) images with repetition time two
   seconds. Use the volume start nearest to six seconds after the event
   and subtract the volume at or immediately before its onset. Resolve
   exact half-step ties toward the earlier volume. Use a pre-event
   comparison from the last start strictly before the onset minus the
   volume three steps earlier. Require all four volumes in range for the
   same comparison rows. Report excluded labels and times by run.
   No borrowing from a different run. Reorient by the image header
   to increasing right, anterior and superior index axes. Use voxel
   centre fractions (index plus one half divided by the axis length).
   Use the two fixed boxes with first coordinate in [0.20,0.50) or
   [0.50,0.80), second in [0.10,0.35), third in [0.25,0.75).
   In each box compute the difference of the mean recorded intensities.
   These are image coordinates and scanner units. They do not label
   functional areas or guarantee that a voxel contains brain tissue.
   Report the orientation, voxel count and intensity scale. Do not correct
   head motion, model a response curve or interpret the result as an
   isolated response. Overlapping responses are expected. Train on the
   first six runs and evaluate on the last three.
3. **Structural magnetic resonance imaging (MRI).** Verify dimensions,
   orientation and voxel spacing of the released defaced T1 scan. Check
   whether each functional grid coincides with it before any voxel
   correspondence is claimed. Test the negative control of appending one
   structural descriptor fixed within each person, using their voxel
   count. The corresponding column must have zero entropy and cannot
   increase mutual information within that person. This statement does
   not test image registration, anatomical masks, regularization or an
   across-person model. It is not a prediction experiment with structural
   anatomy.

## Analysis and rejection

For each participant, pairing, window and inclusion rule, threshold each
input strictly above its own training median. Use the midpoint for even
sizes. Check the same training maps on validation rows. Report all ties
at the cutoff. With $h$ intact faces among $m$ matching presentations
predict $(h+1)/(m+2)$. Compare the overall, either single bit, exact pair
and the union that matches one or both bits. Score mean log loss in nats
and mean squared probability error. Count both kinds of error at
probability one half, testing both directions of equality. Identify
unseen pairs. Count probability collisions and check if any merges
different evaluation frequencies. The primary comparison is exact pair
minus each single source on the same evaluation rows. Report all
participants and the unweighted mean of participant scores. A gain in
log loss means the baseline loss minus the pair loss. Count wins, ties
and losses against both sources. These calculations are descriptive.

For each part use its own empirical table for the categorical
Makkeh–Gutknecht–Wibral (MGW) terms. The evaluation table is only for
interpretation after fitting. Check both components and the signed terms,
the mutual information of each subset, the project identity linking
pooled loss to shared information and the extra information beyond each
single reading. Determine signs by exact integer products, independently
recompute the contingency tables and decisions and check against the
locked pid-rs Rust implementation. Refuse missing cases, altered inputs,
split overlap, wrong order, invalid samples, failed builds or disagreement
above $10^{-11}$ nats on this finite Rust comparison. Save the original
plan, code, environment, exclusions, tables, results and any amendments.
The principal alternative is direct scoring without PID. No probability
model for independent trials, population tests, clinical decision, or
comparison with a state-of-the-art method is proposed.
