# The finite-alphabet proof register

Sepehr Mahmoudian · December 2026

**What did Lean check?** Start with a question. Does a positive limiting probability eventually give a positive input to a logarithm? Follow the first theorem below. It assumes convergence and a positive limit. The analyst must justify convergence for the sampling scheme. This distinction recurs throughout the register.

The eight modules use the namespace `PidFiniteConvergence`. Each link gives the line where the declaration starts. The table counts only declarations written in those modules. Compiler-generated helpers, imports, repeated checks and two files that compare intended statements with formal ones contribute no extra names.

| Module | Theorems | Definitions | Other | Total |
|---|---:|---:|---:|---:|
| Deterministic | 13 | 0 | 0 | 13 |
| Dependence | 19 | 1 | 0 | 20 |
| SxEventBridge | 22 | 13 | 2 | 37 |
| FractionalCover | 20 | 3 | 0 | 23 |
| LocalContinuity | 66 | 19 | 3 | 88 |
| SupportChangeContinuity | 37 | 7 | 0 | 44 |
| TwoSourceCountEventBridge | 24 | 13 | 1 | 38 |
| TwoSourceMobiusAtomBridge | 45 | 28 | 3 | 76 |
| **Total** | **246** | **84** | **9** | **339** |

The nine other declarations are seven inductive types, a structure and an abbreviation. The 246 theorems include supporting lemmas. They do not measure the number of original contributions.

**Axioms in a theorem.** “Three” means propositional extensionality, classical choice and soundness of quotient types. “One” means propositional extensionality only. “None” means no axioms in the reported dependencies. A dash marks a declaration outside the theorem query. The [246 exact replies](../symmetric-response/FiniteAxioms.txt) give 231, 7 and 8 theorems in the three groups.

This is the [supplementary stock Lean 4.34.1 replay](../symmetric-response/README.md) of unchanged sources. The [historical baseline](../../formal/LEAN_4_33_FREEZE_AND_REPLAY.md) is separate. The imported definitions, the proof assistant and its environment still matter. The register excludes the four declarations about the symmetric-response formula. For the selected mathematical results, see the [topic register](README.md).

## Deterministic

| Kind | Declaration | Axioms |
|---|---|---|
| theorem | [`eventually_positive_of_tendsto`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L39) | Three |
| theorem | [`tendsto_event_mass`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L45) | Three |
| theorem | [`event_mass_positive_of_mem`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L56) | Three |
| theorem | [`event_mass_eventually_positive_of_mem`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L66) | Three |
| theorem | [`tendsto_log_of_positive`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L76) | Three |
| theorem | [`tendsto_neg_log_of_positive`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L82) | Three |
| theorem | [`tendsto_neg_mul_log`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L89) | Three |
| theorem | [`tendsto_neg_mul_log_zero`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L96) | Three |
| theorem | [`tendsto_log_ratio_of_positive`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L102) | Three |
| theorem | [`tendsto_finite_linear_combination`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L113) | Three |
| theorem | [`tendsto_finite_weighted_sum`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L125) | Three |
| theorem | [`tendsto_finite_minimum`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L138) | Three |
| theorem | [`tendsto_finite_weighted_log_ratio_linear_combination`](../../formal/lean/PidFiniteConvergence/Deterministic.lean#L152) | Three |

## Dependence

| Kind | Declaration | Axioms |
|---|---|---|
| theorem | [`abs_event_sum_le_half_l1`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L40) | Three |
| def | [`positiveCoordinateEvent`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L77) | — |
| theorem | [`sum_positive_coordinate_event_eq_half_l1`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L84) | Three |
| theorem | [`positive_cell_of_half_l1_control`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L118) | Three |
| theorem | [`abs_log_ratio_le_neg_log_one_sub`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L129) | Three |
| theorem | [`abs_log_change_le_local_modulus`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L152) | Three |
| theorem | [`local_log_modulus_mono`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L190) | Three |
| theorem | [`neg_log_one_sub_le_ratio`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L213) | Three |
| theorem | [`neg_log_one_sub_le_four_thirds`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L223) | Three |
| theorem | [`refined_log_modulus_linearized_chain`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L238) | Three |
| theorem | [`sum_le_effective_color_numerator`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L296) | Three |
| theorem | [`effective_color_numerator_le_card_mul_sum`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L310) | Three |
| theorem | [`effective_color_factor_bounds`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L327) | Three |
| theorem | [`abs_linear_row_le_abs_row_sum`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L342) | Three |
| theorem | [`abs_weighted_average_change_le`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L364) | Three |
| theorem | [`abs_weight_change_against_bounded_values_le_half_range`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L434) | Three |
| theorem | [`abs_weighted_average_change_le_pointwise_plus_half_range`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L531) | Three |
| theorem | [`telescoping_anytime_spending`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L588) | Three |
| theorem | [`telescoping_anytime_spending_le_one`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L603) | Three |
| theorem | [`concentration_radius_exponent_cancels`](../../formal/lean/PidFiniteConvergence/Dependence.lean#L612) | Three |

## SxEventBridge

| Kind | Declaration | Axioms |
|---|---|---|
| abbrev | [`CategoricalKey`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L40) | — |
| def | [`sourceCollectionEquivalent`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L45) | — |
| def | [`targetEquivalent`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L52) | — |
| def | [`sourceTargetCollectionEquivalent`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L58) | — |
| theorem | [`source_collection_equivalence`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L65) | Three |
| theorem | [`target_equivalence`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L80) | None |
| theorem | [`source_target_collection_equivalence`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L95) | Three |
| def | [`sourceBranchEvent`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L121) | — |
| def | [`targetBranchEvent`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L134) | — |
| def | [`sourceTargetBranchEvent`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L144) | — |
| def | [`IsEquivalenceClassNeighborhood`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L158) | — |
| def | [`IsFiniteEquivalenceUnion`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L166) | — |
| theorem | [`equivalence_class_neighborhood_anchor_mem`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L178) | Three |
| theorem | [`finite_equivalence_union_anchor_mem`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L188) | Three |
| theorem | [`source_branch_is_equivalence_class`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L209) | Three |
| theorem | [`target_branch_is_equivalence_class`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L224) | Three |
| theorem | [`source_target_branch_is_equivalence_class`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L239) | Three |
| theorem | [`source_branch_anchor_mem`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L254) | Three |
| theorem | [`target_branch_anchor_mem`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L267) | Three |
| theorem | [`source_target_branch_anchor_mem`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L279) | Three |
| def | [`sxSourceEvent`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L293) | — |
| def | [`sxTargetRestrictedEvent`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L303) | — |
| theorem | [`sx_source_event_equivalence_union`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L314) | Three |
| theorem | [`sx_target_restricted_event_equivalence_union`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L334) | Three |
| theorem | [`sx_target_event_equivalence_union`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L353) | Three |
| theorem | [`sx_source_event_anchor_mem`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L372) | Three |
| theorem | [`sx_target_restricted_event_anchor_mem`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L385) | Three |
| theorem | [`source_target_branch_event_eq_inter`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L398) | Three |
| theorem | [`sx_target_restricted_event_eq_inter`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L423) | Three |
| structure | [`SxKeyedEvents`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L454) | — |
| def | [`sxKeyedEvents`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L461) | — |
| def | [`sxKeyedEventsUnderLaw`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L474) | — |
| theorem | [`sx_keyed_events_fixed_across_laws`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L485) | Three |
| def | [`finiteEventMass`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L497) | — |
| theorem | [`sx_source_event_mass_positive`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L502) | Three |
| theorem | [`sx_target_event_mass_positive`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L520) | Three |
| theorem | [`sx_target_restricted_event_mass_positive`](../../formal/lean/PidFiniteConvergence/SxEventBridge.lean#L536) | Three |

## FractionalCover

| Kind | Declaration | Axioms |
|---|---|---|
| def | [`positiveMassSupport`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L40) | — |
| def | [`equivalenceClassCoverWeight`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L45) | — |
| def | [`equivalenceNeighborhoodOverlapLoad`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L55) | — |
| theorem | [`equivalence_class_neighborhood_eq_of_related`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L64) | Three |
| theorem | [`equivalence_class_event_mass_positive_on_support`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L79) | Three |
| theorem | [`positive_support_filter_event_sum_eq_event_mass`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L93) | Three |
| theorem | [`equivalence_class_cover_weight_le_one`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L107) | Three |
| theorem | [`equivalence_neighborhood_overlap_load_eq_cover_sum`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L163) | Three |
| theorem | [`equivalence_class_overlap_load_le_total`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L211) | Three |
| theorem | [`finite_event_mass_nonnegative`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L236) | Three |
| theorem | [`equivalence_neighborhood_overlap_load_nonnegative`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L245) | Three |
| theorem | [`finite_event_mass_mono`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L263) | Three |
| theorem | [`finite_event_mass_union_le`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L274) | Three |
| theorem | [`finite_event_mass_biUnion_le_sum`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L293) | Three |
| theorem | [`finite_equivalence_union_event_mass_positive_on_support`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L314) | Three |
| theorem | [`finite_equivalence_union_ratio_le_branch_sum`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L334) | Three |
| theorem | [`finite_equivalence_union_overlap_load_le_of_nonempty`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L411) | Three |
| theorem | [`finite_equivalence_union_overlap_load_le`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L464) | Three |
| theorem | [`finite_equivalence_union_fractional_cover_bound`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L493) | Three |
| theorem | [`finite_equivalence_union_fractional_cover_bounds`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L514) | Three |
| theorem | [`sx_source_fractional_cover_bound`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L537) | Three |
| theorem | [`sx_target_restricted_fractional_cover_bound`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L558) | Three |
| theorem | [`sx_target_fractional_cover_bound`](../../formal/lean/PidFiniteConvergence/FractionalCover.lean#L579) | Three |

## LocalContinuity

| Kind | Declaration | Axioms |
|---|---|---|
| theorem | [`abs_zero_sum_weighted_sum_le_half_oscillation`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L46) | Three |
| def | [`negativeLogEventGradient`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L121) | — |
| theorem | [`negative_log_event_gradient_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L128) | Three |
| def | [`nestedLogRatioGradient`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L143) | — |
| theorem | [`nested_log_ratio_gradient_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L153) | Three |
| theorem | [`nested_log_ratio_gradient_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L185) | Three |
| def | [`intersectionPmiGradient`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L202) | — |
| theorem | [`intersection_pmi_gradient_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L214) | Three |
| inductive | [`DiamondCoordinate`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L246) | — |
| def | [`ordinaryDiamondGradientFromReciprocals`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L254) | — |
| theorem | [`ordinary_diamond_gradient_exact_diameter_of_reciprocal_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L266) | Three |
| theorem | [`ordinary_diamond_gradient_refined_diameter_of_reciprocal_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L290) | Three |
| theorem | [`ordinary_diamond_gradient_diameter_of_reciprocal_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L309) | Three |
| theorem | [`ordinary_diamond_gradient_signs_of_reciprocal_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L328) | Three |
| theorem | [`ordinary_diamond_reciprocal_supermodular`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L353) | Three |
| def | [`ordinaryDiamondGradient`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L380) | — |
| theorem | [`ordinary_diamond_gradient_exact_coordinate_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L387) | Three |
| theorem | [`ordinary_diamond_gradient_exact_coordinate_diameter_attained_of_left_le_right`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L420) | Three |
| theorem | [`ordinary_diamond_gradient_exact_coordinate_diameter_attained_of_right_le_left`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L440) | Three |
| theorem | [`ordinary_diamond_gradient_exact_coordinate_diameter_attained`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L459) | Three |
| theorem | [`ordinary_diamond_gradient_refined_coordinate_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L475) | Three |
| theorem | [`ordinary_diamond_gradient_coordinate_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L499) | Three |
| def | [`ordinaryDiamondRatio`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L512) | — |
| theorem | [`ordinary_diamond_ratio_cross_multiplication_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L517) | Three |
| theorem | [`ordinary_diamond_ratio_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L571) | Three |
| def | [`ordinaryDiamondPhi`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L598) | — |
| theorem | [`ordinary_diamond_phi_nonnegative`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L602) | Three |
| theorem | [`ordinary_diamond_phi_le_floor_log_ceiling`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L615) | Three |
| theorem | [`ordinary_diamond_floor_log_ceiling_eq`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L630) | Three |
| theorem | [`ordinary_diamond_phi_le_floor_radius_sub_twice_correction`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L655) | Three |
| theorem | [`ordinary_diamond_phi_floor_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L669) | Three |
| theorem | [`ordinary_diamond_floor_radius_sub_twice_correction_nonnegative`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L686) | Three |
| inductive | [`ConditionedNestedCoordinate`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L700) | — |
| def | [`conditionedNestedLiftedGradientFromReciprocals`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L710) | — |
| def | [`conditionedNestedLiftedGradientLowerFromReciprocals`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L723) | — |
| def | [`conditionedNestedLiftedGradientUpperFromReciprocals`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L733) | — |
| theorem | [`conditioned_nested_lifted_gradient_candidate_diameter_eq_of_reciprocals`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L743) | Three |
| theorem | [`conditioned_nested_lifted_gradient_between_candidate_extrema_of_reciprocal_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L861) | Three |
| theorem | [`conditioned_nested_lifted_gradient_diameter_of_reciprocal_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L911) | Three |
| def | [`conditionedNestedLiftedGradient`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L930) | — |
| def | [`conditionedNestedLiftedGradientLower`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L941) | — |
| def | [`conditionedNestedLiftedGradientUpper`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L949) | — |
| theorem | [`conditioned_nested_lifted_gradient_between_candidate_extrema`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L957) | Three |
| theorem | [`conditioned_nested_lifted_gradient_lower_attained`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L984) | Three |
| theorem | [`conditioned_nested_lifted_gradient_upper_attained`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1003) | Three |
| theorem | [`conditioned_nested_lifted_gradient_exact_coordinate_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1022) | Three |
| theorem | [`conditioned_nested_lifted_gradient_exact_coordinate_diameter_attained`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1041) | Three |
| theorem | [`conditioned_nested_lifted_gradient_candidate_diameter_eq`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1072) | Three |
| theorem | [`conditioned_nested_lifted_gradient_closed_form_coordinate_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1095) | Three |
| theorem | [`conditioned_nested_lifted_gradient_closed_form_coordinate_diameter_attained`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1111) | Three |
| theorem | [`conditioned_nested_lifted_gradient_coordinate_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1129) | Three |
| theorem | [`conditioned_nested_lifted_gradient_zero_side_mass_witness`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1148) | Three |
| theorem | [`conditioned_nested_lifted_gradient_zero_side_mass_exact_diameter`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1164) | Three |
| theorem | [`conditioned_nested_lifted_gradient_no_positive_uniform_subtraction`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1183) | Three |
| inductive | [`ConditionedDiamondCoordinate`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1202) | — |
| def | [`conditionedDiamondLiftedGradientFromReciprocals`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1214) | — |
| def | [`conditionedDiamondLiftedGradientLowerFromReciprocals`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1254) | — |
| def | [`conditionedDiamondLiftedGradientUpperFromReciprocals`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1271) | — |
| theorem | [`conditioned_diamond_lifted_gradient_between_candidate_extrema_of_reciprocal_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1288) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_refined_diameter_of_reciprocal_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1378) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_diameter_of_reciprocal_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1414) | Three |
| def | [`conditionedDiamondLiftedGradient`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1449) | — |
| def | [`conditionedDiamondLiftedGradientLower`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1463) | — |
| def | [`conditionedDiamondLiftedGradientUpper`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1474) | — |
| theorem | [`conditioned_diamond_lifted_gradient_between_candidate_extrema`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1484) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_lower_attained`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1525) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_upper_attained`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1573) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_exact_coordinate_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1622) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_exact_coordinate_diameter_attained`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1643) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_refined_coordinate_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1678) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_refined_bound_attained_ordered`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1709) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_refined_bound_attained`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1730) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_probability_domain_coordinate_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1748) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_probability_domain_absolute_coordinate_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1771) | Three |
| theorem | [`conditioned_diamond_lifted_gradient_coordinate_diameter_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1790) | Three |
| theorem | [`component_coordinate_bounds_of_nonnegative_top_sum`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1807) | Three |
| theorem | [`abs_mobius_row_change_le_abs_row_sum`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1825) | Three |
| theorem | [`net_value_bounds_of_component_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1847) | Three |
| theorem | [`component_weighted_average_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1857) | Three |
| theorem | [`net_weighted_average_bounds`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1880) | Three |
| theorem | [`abs_component_weight_change_le_half_range`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1924) | Three |
| theorem | [`abs_net_weight_change_le_range`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1944) | Three |
| theorem | [`abs_component_average_change_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L1979) | Three |
| theorem | [`abs_net_average_change_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L2006) | Three |
| theorem | [`abs_component_linear_row_average_change_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L2047) | Three |
| theorem | [`abs_net_linear_row_average_change_le`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L2100) | Three |
| theorem | [`segment_event_mass_lower_bound_factorized`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L2169) | Three |
| theorem | [`segment_event_mass_positive_of_floor`](../../formal/lean/PidFiniteConvergence/LocalContinuity.lean#L2194) | Three |

## SupportChangeContinuity

| Kind | Declaration | Axioms |
|---|---|---|
| def | [`overlapMass`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L40) | — |
| def | [`leftResidual`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L44) | — |
| def | [`rightResidual`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L48) | — |
| theorem | [`overlap_add_left_residual`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L52) | Three |
| theorem | [`overlap_add_right_residual`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L57) | Three |
| theorem | [`left_residual_nonnegative`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L62) | Three |
| theorem | [`right_residual_nonnegative`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L67) | Three |
| theorem | [`left_or_right_residual_eq_zero`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L72) | Three |
| theorem | [`left_residual_sub_right_residual`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L81) | Three |
| theorem | [`abs_sub_eq_left_add_right_residual`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L86) | Three |
| theorem | [`sum_left_residual_eq_sum_right_residual`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L94) | Three |
| theorem | [`sum_abs_sub_eq_two_mul_sum_left_residual`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L102) | Three |
| theorem | [`sum_overlap_eq_one_sub_sum_left_residual`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L121) | Three |
| theorem | [`left_residual_le_of_nonnegative`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L135) | Three |
| theorem | [`right_residual_le_of_nonnegative`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L145) | Three |
| def | [`residualEntropy`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L155) | — |
| def | [`residualPositiveSupport`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L159) | — |
| theorem | [`residual_eq_zero_outside_positive_support`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L164) | Three |
| theorem | [`positive_support_card_positive_of_sum_positive`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L176) | Three |
| theorem | [`sum_positive_support_eq_sum`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L191) | Three |
| theorem | [`left_right_positive_support_disjoint`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L202) | Three |
| theorem | [`residual_entropy_nonnegative`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L219) | Three |
| theorem | [`sum_neg_mul_log_le_card_mul_neg_mul_log_average`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L230) | Three |
| theorem | [`residual_entropy_le_card_mul_neg_mul_log_average`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L277) | Three |
| theorem | [`card_mul_neg_mul_log_average_eq_mass_mul_log_card_div_mass`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L301) | Three |
| theorem | [`residual_entropy_le_mass_mul_log_card_div_mass`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L317) | Three |
| theorem | [`card_mul_card_le_balanced_ambient`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L344) | Three |
| theorem | [`add_residual_entropy_le_mass_mul_log_card_product_div_mass_sq`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L374) | Three |
| theorem | [`add_residual_entropy_le_balanced_ambient_bound`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L434) | Three |
| theorem | [`overlap_residual_entropy_sum_le_balanced_ambient_bound`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L490) | Three |
| theorem | [`residual_weighted_component_between_zero_and_entropy`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L556) | Three |
| theorem | [`abs_residual_weighted_signed_value_le_entropy`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L590) | Three |
| theorem | [`abs_component_residual_sub_le_max_entropy`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L614) | Three |
| theorem | [`abs_signed_residual_sub_le_add_entropy`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L631) | Three |
| theorem | [`abs_overlap_component_residual_sub_le_max_entropy`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L642) | Three |
| theorem | [`abs_overlap_signed_residual_sub_le_add_entropy`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L678) | Three |
| def | [`downSetZetaMatrix`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L709) | — |
| theorem | [`mobius_row_sum_eq_ite_bot`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L715) | Three |
| def | [`equivalenceUnionCommonModulus`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L726) | — |
| theorem | [`equivalence_union_common_modulus_zero`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L732) | Three |
| theorem | [`equivalence_union_common_modulus_one`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L737) | Three |
| theorem | [`equivalence_union_common_modulus_nonnegative`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L743) | Three |
| theorem | [`equivalence_union_common_modulus_le_linear`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L757) | Three |
| theorem | [`equivalence_union_common_modulus_closed_interval_bounds`](../../formal/lean/PidFiniteConvergence/SupportChangeContinuity.lean#L787) | Three |

## TwoSourceCountEventBridge

| Kind | Declaration | Axioms |
|---|---|---|
| inductive | [`SxPid2Node`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L28) | — |
| def | [`sxPid2Collections`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L39) | — |
| theorem | [`sx_pid2_node_collection_semantics`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L45) | Three |
| theorem | [`sx_pid2_collections_nonempty`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L52) | Three |
| def | [`totalCount`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L57) | — |
| def | [`positiveSupport`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L64) | — |
| def | [`eventCount`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L72) | — |
| def | [`empiricalLaw`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L76) | — |
| theorem | [`empirical_law_nonnegative`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L83) | Three |
| theorem | [`sum_empirical_law_eq_one`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L92) | Three |
| def | [`sxPid2SourceEvent`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L105) | — |
| def | [`sxPid2TargetRestrictedEvent`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L115) | — |
| def | [`probabilityNetArgument`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L125) | — |
| def | [`countNetArgument`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L137) | — |
| def | [`localCumulativeInformative`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L150) | — |
| def | [`localCumulativeMisinformative`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L160) | — |
| def | [`localCumulativeNet`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L172) | — |
| def | [`averagedCumulativeNet`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L183) | — |
| theorem | [`event_mass_empirical_law_eq_count_ratio`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L192) | Three |
| theorem | [`positive_mass_support_empirical_law`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L202) | Three |
| theorem | [`local_cumulative_net_eq_log_probability_argument`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L212) | Three |
| theorem | [`sx_pid2_redundancy_source_event_eq_union`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L231) | Three |
| theorem | [`sx_pid2_redundancy_target_restricted_event_eq_union`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L240) | Three |
| theorem | [`source_singleton_branch_inter_eq_joint`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L249) | Three |
| theorem | [`source_target_singleton_branch_inter_eq_joint`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L259) | Three |
| theorem | [`joint_source_target_branch_eq_singleton`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L271) | Three |
| theorem | [`redundancy_source_event_count_inclusion_exclusion`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L292) | Three |
| theorem | [`redundancy_target_restricted_event_count_inclusion_exclusion`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L306) | Three |
| theorem | [`redundancy_source_event_count_eq_add_sub_joint`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L320) | Three |
| theorem | [`redundancy_target_restricted_event_count_eq_add_sub_joint`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L333) | Three |
| theorem | [`joint_source_target_restricted_event_count_eq_anchor`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L346) | Three |
| theorem | [`event_count_positive_of_mem`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L359) | Three |
| theorem | [`sx_pid2_event_counts_positive_on_support`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L368) | Three |
| theorem | [`count_net_argument_positive_on_support`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L388) | Three |
| theorem | [`probability_net_argument_empirical_eq_count_net_argument`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L403) | Three |
| theorem | [`sx_pid2_empirical_event_masses_positive_on_support`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L420) | Three |
| theorem | [`local_cumulative_net_empirical_eq_log_count_net_argument`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L438) | Three |
| theorem | [`sxpid2_averaged_cumulative_net_count_expression`](../../formal/lean/PidFiniteConvergence/TwoSourceCountEventBridge.lean#L458) | Three |

## TwoSourceMobiusAtomBridge

| Kind | Declaration | Axioms |
|---|---|---|
| inductive | [`SxPid2Component`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L31) | — |
| inductive | [`SxPid2Atom`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L41) | — |
| inductive | [`SxPid2Coordinate`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L52) | — |
| def | [`sxPid2NodeOrder`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L58) | — |
| def | [`sxPid2AtomOrder`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L62) | — |
| def | [`sxPid2ComponentOrder`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L66) | — |
| def | [`sxPid2CoordinateOrder`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L70) | — |
| theorem | [`sx_pid2_node_order_length`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L98) | None |
| theorem | [`sx_pid2_atom_order_length`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L101) | None |
| theorem | [`sx_pid2_component_order_length`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L104) | None |
| theorem | [`sx_pid2_coordinate_order_length`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L107) | None |
| theorem | [`sx_pid2_coordinate_order_nodup`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L110) | None |
| theorem | [`sx_pid2_coordinate_order_complete`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L113) | Three |
| theorem | [`sx_pid2_coordinate_card`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L117) | Three |
| def | [`sxPid2MobiusCoefficient`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L121) | — |
| def | [`sxPid2ZetaCoefficient`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L134) | — |
| def | [`sxPid2MobiusTransform`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L144) | — |
| def | [`sxPid2ZetaTransform`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L154) | — |
| theorem | [`sx_pid2_mobius_transform_eq_integer_row_sum`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L162) | Three |
| theorem | [`sx_pid2_zeta_transform_eq_integer_row_sum`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L174) | Three |
| theorem | [`sx_pid2_zeta_after_mobius`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L186) | One |
| theorem | [`sx_pid2_mobius_after_zeta`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L193) | One |
| theorem | [`sx_pid2_joint_cumulative_eq_sum_atoms`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L200) | One |
| theorem | [`sx_pid2_source_one_cumulative_eq_unique_one_add_redundancy`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L211) | One |
| theorem | [`sx_pid2_source_two_cumulative_eq_unique_two_add_redundancy`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L220) | One |
| theorem | [`sx_pid2_mobius_row_sum`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L229) | Three |
| def | [`sxPid2SwapNode`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L236) | — |
| def | [`sxPid2SwapAtom`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L243) | — |
| theorem | [`sx_pid2_swap_node_involution`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L249) | None |
| theorem | [`sx_pid2_swap_atom_involution`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L253) | None |
| theorem | [`sx_pid2_mobius_coordinate_swap_equivariant`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L257) | One |
| theorem | [`sx_pid2_mobius_sub`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L265) | One |
| def | [`localCumulativeComponent`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L273) | — |
| def | [`averagedCumulativeComponent`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L289) | — |
| def | [`localAtomComponent`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L299) | — |
| def | [`averagedPointwiseAtomComponent`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L313) | — |
| def | [`averagedAtomComponent`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L323) | — |
| theorem | [`local_cumulative_net_component_eq_sub`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L331) | Three |
| theorem | [`averaged_cumulative_net_component_eq_sub`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L343) | Three |
| theorem | [`averaged_pointwise_atom_eq_mobius_of_averaged_cumulatives`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L355) | Three |
| theorem | [`averaged_atom_net_component_eq_sub`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L368) | Three |
| def | [`averagedSxPid2Coordinate`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L384) | — |
| def | [`countInformativeArgument`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L394) | — |
| def | [`countMisinformativeArgument`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L405) | — |
| def | [`countComponentArgument`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L416) | — |
| theorem | [`count_component_argument_positive_on_support`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L428) | Three |
| theorem | [`count_net_argument_eq_informative_div_misinformative`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L448) | Three |
| theorem | [`local_cumulative_informative_empirical_eq_log_count_argument`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L466) | Three |
| theorem | [`local_cumulative_misinformative_empirical_eq_log_count_argument`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L491) | Three |
| theorem | [`local_cumulative_component_empirical_eq_log_count_argument`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L514) | Three |
| def | [`averagedCumulativeCountExpression`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L534) | — |
| def | [`averagedAtomCountExpression`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L545) | — |
| def | [`sxPid2CountCoordinateExpression`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L554) | — |
| theorem | [`averaged_cumulative_component_empirical_eq_count_expression`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L563) | Three |
| theorem | [`averaged_atom_component_empirical_eq_count_expression`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L580) | Three |
| theorem | [`all_24_averaged_coordinates_empirical_eq_count_expression`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L595) | Three |
| def | [`countCumulativeRealProduct`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L613) | — |
| def | [`countCumulativeRationalProduct`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L623) | — |
| def | [`countAtomRealProduct`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L633) | — |
| def | [`countAtomRationalProduct`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L653) | — |
| def | [`countCoordinateRealProduct`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L672) | — |
| def | [`countCoordinateRationalProduct`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L681) | — |
| theorem | [`count_cumulative_real_product_positive`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L690) | Three |
| theorem | [`count_atom_real_product_positive`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L705) | Three |
| theorem | [`count_coordinate_real_product_positive`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L732) | Three |
| theorem | [`count_cumulative_real_product_eq_rational_cast`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L746) | Three |
| theorem | [`count_atom_real_product_eq_rational_cast`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L756) | Three |
| theorem | [`count_coordinate_real_product_eq_rational_cast`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L768) | Three |
| theorem | [`log_count_cumulative_real_product`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L782) | Three |
| theorem | [`averaged_cumulative_count_expression_eq_scaled_log_product`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L814) | Three |
| theorem | [`averaged_atom_count_expression_eq_scaled_log_product`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L831) | Three |
| theorem | [`all_24_count_expressions_eq_scaled_log_product`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L882) | Three |
| theorem | [`all_24_averaged_coordinates_eq_scaled_log_product`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L900) | Three |
| theorem | [`all_24_averaged_coordinates_positive_iff_product_gt_one`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L914) | Three |
| theorem | [`all_24_averaged_coordinates_negative_iff_product_lt_one`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L930) | Three |
| theorem | [`all_24_averaged_coordinates_zero_iff_product_eq_one`](../../formal/lean/PidFiniteConvergence/TwoSourceMobiusAtomBridge.lean#L956) | Three |
