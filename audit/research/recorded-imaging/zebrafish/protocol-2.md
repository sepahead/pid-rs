# Plan 2. Define what the stored number must preserve

This revision retains [Plan 1](protocol.md), SHA-256
`453dcbe27ea4704ddef489ff8aa366e76827c464940024a400484ad50bf4b99d`.
It resolves ambiguities before a trace download. Both first reviews used
only the metadata, paper, source and plan. They identified two common
risks. The standard loader can borrow training frames as context. A
poor probability score can also occur with a completely reversible code.
Model review is advisory and shares these sources.

1. Choose zero added context for the upstream split boundaries. Then
   drop the first eight target times in each part, including validation.
   This differs from using eight steps of training context on validation.
   Ordered numbers of training windows by condition are
   446, 1232, 451, 909, 406, 681, 451, 412 per group. Validation counts
   are 56, 169, 57, 123, 50, 90, 57, 51. With eight groups these give
   39,904 and 5,224 windows but only 4,988 and 653 time indices.
   Download all 16 initial column chunks even though chunk 6 supplies
   no eligible time. Exclude all out-of-scope times from calculation.
   Check the source files against the pinned tree. Take one image to
   mean one volume of 914 milliseconds. The alignment filter uses
   128 steps. Do not assume one-sided filtering.
2. Use all training images in that condition and group only for the
   cutoff. All fits including overall and bin medians for absolute
   error use eligible training target rows. The target is the following
   image mean or the bit for that mean, as appropriate. For a fixed
   sensitivity check use the last of the eight input images instead of
   their recent four-image mean. Fit its own one-bit forecast. Retain the
   same target, cutoff, windows and older bit. Report loss of that
   one-bit forecast, without using it to choose the main model.
3. On each empirical law compare loss for recent alone minus loss for
   the exact pair and minus loss for either match. The former difference
   is conditional information. The latter is signed shared information
   minus recent mutual information. The shared term alone instead scores
   the either-match forecast relative to the overall rate. Check all
   signs before rounding. Give the pointwise component and average
   comparisons on all observed rows with the default Rust function
   `discrete_sxpid2`. A finite comparison supplies no implementation proof.
4. The primary forecast comparison concerns validation log loss from
   training fits only. A gain lost under pooling means pair loss is
   strictly below recent loss and either-match loss is at least recent
   loss. Compare probabilities as exact fractions. For the fitted
   either-match probability count distinct reports among occupied pairs
   on each validation table. Check whether a collision merges different
   empirical target frequencies by cross multiplication. On that table
   this is precisely when an optimal lookup of the report incurs higher
   log loss than an optimal lookup of the full pair. A lookup fitted
   on the evaluation data is descriptive only. Storing one probability
   can require more bits than storing two binary inputs.
5. Give all scores, class counts, unseen cells, ties and means. Compare
   models by exact products on each table. Average the reported real
   scores with equal table weights at high precision. Present differences
   as descriptive estimates of these finite means. Never infer a sign at
   an unresolved numerical precision. No testing of population effects.
   Stimulus repetition, overlapping windows, shared times, slow calcium
   dynamics, optical mixing and segmentation error all limit inference.
   Test whether direct counts give the same answer before attributing
   value to a decomposition. Distinguish physical recordings from
   interventions, neural memory, forecasts from raw signals and control.

### Why use this example?

We considered the following designs before inspecting measurements.

| Design | Assumption or cost | Decision |
|---|---|---|
| Keep the proposal | No data or calculation | Retain it for the original regional and full benchmark questions. |
| Use a human imaging data set | Requires separate stimuli, participant and preprocessing checks | Defer. It cannot answer this single-recording question. |
| Use the full forecasting benchmark | Requires 71,721 outputs and 32 future steps | Defer. Those losses measure a different task. |
| Look for the best cell subset | Needs selection-aware evaluation | Reject. Fix the groups by stored index. |
| Use a constant | Needs only a training rate or median | Include as a simple reference. |
| Use recent activity or the last image | May already capture persistence | Include both. They set the cost of the restriction. |
| Use only older activity | No recent signal available | Include as a one-bit comparison. |
| Fit the exact pair | Four bin counts per target value | Include. This directly tests extra predictive value. |
| Pool by either match | Fewer distinct probabilities only if values coincide | Compare both direct scores and the information retained. |
| Compare signed terms | Requires the target and empirical table | Use the project identity to account for the difference between pooling and exact prediction. |
| Fit a continuous estimator | Needs a support model, dependence checks and scale choices | Avoid. The binary question has exact counts. Also assess real-valued errors. |
| Infer a population benefit | Needs independent recordings or a justified time-series model | Refuse on this input. |
