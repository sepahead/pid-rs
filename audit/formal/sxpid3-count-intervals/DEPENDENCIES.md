# How the 41 checked statements depend on one another

An arrow points from a prerequisite to a result that uses it. The graph omits paths through earlier projects and hides an arrow when a longer displayed path already connects the same nodes. Use the [full types](STATEMENTS.txt) to check each premise.

```mermaid
flowchart TD
  n_sharp["sharp"]
  n_first_omitted["first_omitted"]
  n_scheduled_power["scheduled_power"]
  n_scaled_tail["scaled_tail"]
  n_partial_value["partial_value"]
  n_inner["inner"]
  n_peak["peak"]
  n_shift["shift"]
  n_reduced["reduced"]
  n_mantissa["mantissa"]
  n_signed_sum["signed_sum"]
  n_raw_correct["raw_correct"]
  n_round_out["round_out"]
  n_contained["contained"]
  n_power_gap["power_gap"]
  n_inner_width["inner_width"]
  n_limits["limits"]
  n_lower["lower"]
  n_positive["positive"]
  n_unique["unique"]
  n_mask_product["mask_product"]
  n_seven["seven"]
  n_log_solve["log_solve"]
  n_independent_formula["independent_formula"]
  n_two_means["two_means"]
  n_all_coordinates["all_coordinates"]
  n_event_bound["event_bound"]
  n_point_bound["point_bound"]
  n_magnitude["magnitude"]
  n_exp_bound["exp_bound"]
  n_raw_gap["raw_gap"]
  n_grid_width["grid_width"]
  n_decoded_width["decoded_width"]
  n_scaled_bounds["scaled_bounds"]
  n_padded["padded"]
  n_decoded_padding["decoded_padding"]
  n_signs["signs"]
  n_report_sound["report_sound"]
  n_example_report["example_report"]
  n_bad_input["bad_input"]
  n_wrong_product["wrong_product"]
  n_sharp --> n_first_omitted
  n_scheduled_power --> n_scaled_tail
  n_sharp --> n_scaled_tail
  n_partial_value --> n_inner
  n_scaled_tail --> n_inner
  n_first_omitted --> n_peak
  n_scheduled_power --> n_peak
  n_shift --> n_reduced
  n_inner --> n_mantissa
  n_mantissa --> n_raw_correct
  n_reduced --> n_raw_correct
  n_signed_sum --> n_raw_correct
  n_raw_correct --> n_contained
  n_round_out --> n_contained
  n_power_gap --> n_inner_width
  n_limits --> n_unique
  n_lower --> n_unique
  n_mask_product --> n_seven
  n_unique --> n_seven
  n_positive --> n_log_solve
  n_log_solve --> n_independent_formula
  n_seven --> n_independent_formula
  n_independent_formula --> n_two_means
  n_contained --> n_all_coordinates
  n_two_means --> n_all_coordinates
  n_event_bound --> n_point_bound
  n_point_bound --> n_magnitude
  n_reduced --> n_exp_bound
  n_exp_bound --> n_raw_gap
  n_inner_width --> n_raw_gap
  n_raw_correct --> n_raw_gap
  n_raw_gap --> n_grid_width
  n_grid_width --> n_decoded_width
  n_magnitude --> n_decoded_width
  n_raw_gap --> n_padded
  n_scaled_bounds --> n_padded
  n_all_coordinates --> n_decoded_padding
  n_magnitude --> n_decoded_padding
  n_padded --> n_decoded_padding
  n_all_coordinates --> n_report_sound
  n_signs --> n_report_sound
  n_decoded_width --> n_example_report
  n_report_sound --> n_wrong_product
```

**Reading key.** The node names omit the namespace. The module column identifies the source. OddProof is assembled from the original template and [the new body](attempt-03.txt).

| Full declaration | Module |
|---|---|
| `PIDRealTail.sharp` | OddProof |
| `CountEnclosure.first_omitted` | [Inner](Inner.lean) |
| `CountEnclosure.scheduled_power` | [Inner](Inner.lean) |
| `CountEnclosure.scaled_tail` | [Inner](Inner.lean) |
| `CountEnclosure.partial_value` | [Inner](Inner.lean) |
| `CountEnclosure.inner` | [Inner](Inner.lean) |
| `CountEnclosure.peak` | [Peak](Peak.lean) |
| `CountEnclosure.shift` | [Reduction](Reduction.lean) |
| `CountEnclosure.reduced` | [Reduction](Reduction.lean) |
| `CountEnclosure.mantissa` | [Raw](Raw.lean) |
| `CountEnclosure.signed_sum` | [Raw](Raw.lean) |
| `CountEnclosure.raw_correct` | [Raw](Raw.lean) |
| `CountEnclosure.round_out` | [Intervals](Intervals.lean) |
| `CountEnclosure.contained` | [Intervals](Intervals.lean) |
| `CountEnclosure.power_gap` | [PowerGap](PowerGap.lean) |
| `CountEnclosure.inner_width` | [PowerGap](PowerGap.lean) |
| `OrderOnly.limits` | [Layers](Layers.lean) |
| `OrderOnly.lower` | [Layers](Layers.lean) |
| `OrderOnly.positive` | [Layers](Layers.lean) |
| `OrderOnly.unique` | [Layers](Layers.lean) |
| `OrderOnly.mask_product` | [Word](Word.lean) |
| `OrderOnly.seven` | [Word](Word.lean) |
| `OrderOnly.log_solve` | [Additive](Additive.lean) |
| `CountEnclosure.independent_formula` | [Decoded](Decoded.lean) |
| `CountEnclosure.two_means` | [Decoded](Decoded.lean) |
| `CountEnclosure.all_coordinates` | [Decoded](Decoded.lean) |
| `CountEnclosure.event_bound` | [EventBound](EventBound.lean) |
| `CountEnclosure.point_bound` | [EventBound](EventBound.lean) |
| `CountEnclosure.magnitude` | [Magnitude](Magnitude.lean) |
| `CountEnclosure.exp_bound` | [Magnitude](Magnitude.lean) |
| `CountEnclosure.raw_gap` | [Width](Width.lean) |
| `CountEnclosure.grid_width` | [Width](Width.lean) |
| `CountEnclosure.decoded_width` | [Width](Width.lean) |
| `CountEnclosure.scaled_bounds` | [Padding](Padding.lean) |
| `CountEnclosure.padded` | [Padding](Padding.lean) |
| `CountEnclosure.decoded_padding` | [Padding](Padding.lean) |
| `CountEnclosure.signs` | [Report](Report.lean) |
| `CountEnclosure.report_sound` | [Report](Report.lean) |
| `CountEnclosure.example_report` | [Complete](Complete.lean) |
| `CountEnclosure.bad_input` | [Complete](Complete.lean) |
| `CountEnclosure.wrong_product` | [Complete](Complete.lean) |
