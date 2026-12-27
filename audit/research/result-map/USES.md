# Which declarations support each statement?

Sepehr Mahmoudian · December 2026. Cite the exact revision with the [software citation](../../../CITATION.cff).

The [scope of each statement](SCOPE.md) matters. The 23 titles below use results from three proof groups. A direct use is a separate example compiled against a named result. An altered use asks whether the same proof still type-checks after a specified change. A type mismatch does not prove that the changed statement is false. Some changes produce a weaker, true claim.

The table gives lines in the source files, including the original fault model. Its replay uses the documented change of an import path. For each declaration compare its assumptions with its use. Read the stored types for [events and decisions](../statement-proofs/baseline/Types.txt), [components and availability](../statement-proofs/extensions/baseline/Types.txt) and [box integrals and bounds](../component-bounds/baseline/Types.txt). See the [replay instructions](../statement-proofs/README.md) for what the kernel checks.

## A1. Gibbs inequality

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A1 | [PidDecision.gibbs](../statement-proofs/Decision.lean#L45) | [A1](../statement-proofs/Applications.lean#L84) | [Altered](../statement-proofs/development/Changed.lean.txt#L84) | [Reason](../statement-proofs/development/Changed.txt#L71) |
| A1 | [PidOrder.excluded_prediction](../statement-proofs/extensions/MaskChecks.lean#L66) | [support](../statement-proofs/extensions/Checks.lean#L98) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L98) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L99) |

## A2. What holds for every finite distribution

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A2 | [PidOrder.difference](../statement-proofs/extensions/Components.lean#L28) | [difference](../statement-proofs/extensions/Checks.lean#L15) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L15) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L1) |
| A2 | [PidOrder.full_sum](../statement-proofs/extensions/Components.lean#L78) | [reconstruction](../statement-proofs/extensions/Checks.lean#L25) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L25) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L13) |
| A2 | [PidOrder.posterior_prior](../component-bounds/XorAtoms.lean#L14) | [posterior](../component-bounds/BoxChecks.lean#L18) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L18) | [Reason](../component-bounds/development/BoxWrong.txt#L1) |
| A2 | [PidOrder.rename_local](../component-bounds/Permutation.lean#L98) | [rename](../component-bounds/BoxChecks.lean#L23) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L23) | [Reason](../component-bounds/development/BoxWrong.txt#L7) |
| A2 | [PidOrder.rename_average](../component-bounds/Permutation.lean#L107) | [renamedMean](../component-bounds/BoxChecks.lean#L28) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L28) | [Reason](../component-bounds/development/BoxWrong.txt#L13) |
| A2 | [PidOrder.local_nonneg](../component-bounds/BoxSupport.lean#L113) | [components](../component-bounds/BoxChecks.lean#L32) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L32) | [Reason](../component-bounds/development/BoxWrong.txt#L19) |
| A2 | [PidOrder.mean_nonneg](../component-bounds/BoxSupport.lean#L141) | [mean](../component-bounds/BoxChecks.lean#L47) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L47) | [Reason](../component-bounds/development/BoxWrong.txt#L37) |
| A2 | [PidOrder.negative_local](../component-bounds/XorAtoms.lean#L91) | [parity](../component-bounds/BoxChecks.lean#L62) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L62) | [Reason](../component-bounds/development/BoxWrong.txt#L57) |
| A2 | [PidOrder.negative_mean](../component-bounds/XorAtoms.lean#L106) | [parityMean](../component-bounds/BoxChecks.lean#L66) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L66) | [Reason](../component-bounds/development/BoxWrong.txt#L63) |

## A3. Target chain rule

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A3 | [PidOrder.chain_local](../statement-proofs/extensions/TargetChain.lean#L121) | [conditional](../statement-proofs/extensions/Checks.lean#L35) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L35) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L26) |
| A3 | [PidOrder.chain](../statement-proofs/extensions/TargetChain.lean#L159) | [chain](../statement-proofs/extensions/Checks.lean#L41) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L41) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L32) |

## A4. Order reverses implication

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A4 | [PidOrder.before_iff](../statement-proofs/SourceOrder.lean#L24) | [A4](../statement-proofs/Applications.lean#L16) | [Altered](../statement-proofs/development/Changed.lean.txt#L16) | [Reason](../statement-proofs/development/Changed.txt#L1) |

## A5. Antisymmetry on antichains

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A5 | [PidOrder.before_antisymm](../statement-proofs/SourceOrder.lean#L108) | [A5](../statement-proofs/Applications.lean#L19) | [Altered](../statement-proofs/development/Changed.lean.txt#L19) | [Reason](../statement-proofs/development/Changed.txt#L7) |

## A6. Events shrink up the lattice

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A6 | [PidOrder.event_subset](../statement-proofs/SourceOrder.lean#L134) | [A6](../statement-proofs/Applications.lean#L23) | [Altered](../statement-proofs/development/Changed.lean.txt#L23) | [Reason](../statement-proofs/development/Changed.txt#L15) |

## A7. Recovering the order from events

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A7 | [PidOrder.order_on_domain](../statement-proofs/SourceOrder.lean#L150) | [A7](../statement-proofs/Applications.lean#L26) | [Altered](../statement-proofs/development/Changed.lean.txt#L26) | [Reason](../statement-proofs/development/Changed.txt#L21) |

## A8. Source-marginal factorisation

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A8 | [PidOrder.same_sources](../statement-proofs/extensions/Components.lean#L118) | [sources](../statement-proofs/extensions/Checks.lean#L29) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L29) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L19) |

## A9. Localised inverse and box integral

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A9 | [PidOrder.localized](../component-bounds/BoxOrder.lean#L168) | [inverse](../component-bounds/BoxChecks.lean#L72) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L72) | [Reason](../component-bounds/development/BoxWrong.txt#L69) |
| A9 | [PidOrder.atom_integral](../component-bounds/BoxIntegral.lean#L116) | [integral](../component-bounds/BoxChecks.lean#L78) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L78) | [Reason](../component-bounds/development/BoxWrong.txt#L75) |
| A9 | [PidOrder.component_positive](../component-bounds/BoxBounds.lean#L139) | [maxima](../component-bounds/BoxChecks.lean#L85) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L85) | [Reason](../component-bounds/development/BoxWrong.txt#L82) |

## A10. Positive misinformative atoms require positive informative atoms

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A10 | [PidOrder.local_criterion](../component-bounds/BoxSupport.lean#L120) | [vanishing](../component-bounds/BoxChecks.lean#L37) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L37) | [Reason](../component-bounds/development/BoxWrong.txt#L25) |
| A10 | [PidOrder.local_transfer](../component-bounds/BoxSupport.lean#L128) | [localDirection](../component-bounds/BoxChecks.lean#L42) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L42) | [Reason](../component-bounds/development/BoxWrong.txt#L31) |
| A10 | [PidOrder.mean_criterion](../component-bounds/BoxSupport.lean#L156) | [zeroMean](../component-bounds/BoxChecks.lean#L51) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L51) | [Reason](../component-bounds/development/BoxWrong.txt#L43) |
| A10 | [PidOrder.mean_transfer](../component-bounds/BoxSupport.lean#L169) | [meanDirection](../component-bounds/BoxChecks.lean#L56) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L56) | [Reason](../component-bounds/development/BoxWrong.txt#L51) |

## A11. Elementary bounds

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A11 | [PidOrder.one_width_bound](../component-bounds/BoxBounds.lean#L152) | [single](../component-bounds/BoxChecks.lean#L89) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L89) | [Reason](../component-bounds/development/BoxWrong.txt#L88) |
| A11 | [PidOrder.rectangle_bounds](../component-bounds/BoxBounds.lean#L159) | [rectangle](../component-bounds/BoxChecks.lean#L94) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L94) | [Reason](../component-bounds/development/BoxWrong.txt#L94) |

## A12. Choosing the upper endpoint

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A12 | [PidOrder.atom_intervals](../component-bounds/TaylorAtom.lean#L39) | [second](../component-bounds/BoxChecks.lean#L100) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L100) | [Reason](../component-bounds/development/BoxWrong.txt#L101) |
| A12 | [PidOrder.atom_envelope](../component-bounds/TaylorAtom.lean#L63) | [envelope](../component-bounds/BoxChecks.lean#L108) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L108) | [Reason](../component-bounds/development/BoxWrong.txt#L111) |
| A12 | [PidOrder.unique_threshold](../component-bounds/SwitchRate.lean#L82) | [switch](../component-bounds/BoxChecks.lean#L123) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L123) | [Reason](../component-bounds/development/BoxWrong.txt#L133) |
| A12 | [PidOrder.endpoint_comparison](../component-bounds/Switch.lean#L84) | [order](../component-bounds/BoxChecks.lean#L127) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L127) | [Reason](../component-bounds/development/BoxWrong.txt#L139) |
| A12 | [PidOrder.fourth_support](../component-bounds/Moment.lean#L46) | [moments](../component-bounds/BoxChecks.lean#L134) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L134) | [Reason](../component-bounds/development/BoxWrong.txt#L145) |
| A12 | [PidOrder.two_redundant](../component-bounds/Envelope.lean#L95) | [emptyAxis](../component-bounds/BoxChecks.lean#L251) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L251) | [Reason](../component-bounds/development/BoxWrong.txt#L273) |
| A12 | [PidOrder.unique_threshold](../component-bounds/SwitchRate.lean#L82) | [zeroScale](../component-bounds/BoxChecks.lean#L265) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L265) | [Reason](../component-bounds/development/BoxWrong.txt#L288) |

## A13. Tighter bounds from two moments

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A13 | [PidOrder.moment_atom](../component-bounds/MomentApplication.lean#L31) | [moment](../component-bounds/BoxChecks.lean#L142) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L142) | [Reason](../component-bounds/development/BoxWrong.txt#L151) |
| A13 | [PidOrder.smaller_range](../component-bounds/Nested.lean#L59) | [tighter](../component-bounds/BoxChecks.lean#L147) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L147) | [Reason](../component-bounds/development/BoxWrong.txt#L157) |
| A13 | [PidOrder.mixture_domain](../component-bounds/WidthDomain.lean#L68) | [scaledVariance](../component-bounds/BoxChecks.lean#L154) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L154) | [Reason](../component-bounds/development/BoxWrong.txt#L167) |
| A13 | [PidOrder.basic_domain](../component-bounds/WidthDomain.lean#L86) | [basic](../component-bounds/BoxChecks.lean#L159) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L159) | [Reason](../component-bounds/development/BoxWrong.txt#L173) |
| A13 | [PidOrder.upper_valid](../component-bounds/Quadratic.lean#L65) | [weights](../component-bounds/BoxChecks.lean#L164) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L164) | [Reason](../component-bounds/development/BoxWrong.txt#L179) |
| A13 | [PidOrder.lower_valid](../component-bounds/Quadratic.lean#L52) | [lower](../component-bounds/BoxChecks.lean#L169) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L169) | [Reason](../component-bounds/development/BoxWrong.txt#L185) |
| A13 | [PidOrder.basic_identity](../component-bounds/RationalPair.lean#L81) | [power](../component-bounds/BoxChecks.lean#L174) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L174) | [Reason](../component-bounds/development/BoxWrong.txt#L191) |
| A13 | [PidOrder.primitive_identity](../component-bounds/OddPrimitive.lean#L12) | [odd](../component-bounds/BoxChecks.lean#L180) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L180) | [Reason](../component-bounds/development/BoxWrong.txt#L197) |
| A13 | [PidOrder.moment_average](../component-bounds/MixtureApplication.lean#L29) | [signed](../component-bounds/BoxChecks.lean#L213) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L213) | [Reason](../component-bounds/development/BoxWrong.txt#L223) |
| A13 | [PidOrder.moment_sign](../component-bounds/MixtureApplication.lean#L35) | [endpoints](../component-bounds/BoxChecks.lean#L217) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L217) | [Reason](../component-bounds/development/BoxWrong.txt#L229) |
| A13 | [PidOrder.moment_sign](../component-bounds/MixtureApplication.lean#L35) | [zero](../component-bounds/BoxChecks.lean#L221) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L221) | [Reason](../component-bounds/development/BoxWrong.txt#L235) |
| A13 | [PidOrder.component_zero](../component-bounds/BoxBounds.lean#L127) | [absent](../component-bounds/BoxChecks.lean#L259) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L259) | [Reason](../component-bounds/development/BoxWrong.txt#L282) |

## A14. Exact ratios for up to three widths

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A14 | [PidOrder.one_exact](../component-bounds/SmallWidth.lean#L86) | [exactOne](../component-bounds/BoxChecks.lean#L186) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L186) | [Reason](../component-bounds/development/BoxWrong.txt#L203) |
| A14 | [PidOrder.two_exact](../component-bounds/SmallWidth.lean#L97) | [exactTwo](../component-bounds/BoxChecks.lean#L192) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L192) | [Reason](../component-bounds/development/BoxWrong.txt#L209) |
| A14 | [PidOrder.three_exact](../component-bounds/SmallWidth.lean#L112) | [exactThree](../component-bounds/BoxChecks.lean#L199) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L199) | [Reason](../component-bounds/development/BoxWrong.txt#L215) |

## A15. Relative error after range reduction

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| A15 | [PidOrder.odd_error](../component-bounds/LogSeries.lean#L31) | [tail](../component-bounds/BoxChecks.lean#L225) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L225) | [Reason](../component-bounds/development/BoxWrong.txt#L241) |
| A15 | [PidOrder.ppm_guarantee](../component-bounds/LogGuarantee.lean#L23) | [relative](../component-bounds/BoxChecks.lean#L230) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L230) | [Reason](../component-bounds/development/BoxWrong.txt#L247) |
| A15 | [PidOrder.one_term](../component-bounds/LogGuarantee.lean#L45) | [exactWidth](../component-bounds/BoxChecks.lean#L235) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L235) | [Reason](../component-bounds/development/BoxWrong.txt#L253) |
| A15 | [PidOrder.four_terms](../component-bounds/LogGuarantee.lean#L54) | [short](../component-bounds/BoxChecks.lean#L238) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L238) | [Reason](../component-bounds/development/BoxWrong.txt#L259) |
| A15 | [PidOrder.weighted_log](../component-bounds/RangeReduction.lean#L59) | [positiveMean](../component-bounds/BoxChecks.lean#L241) | [Altered](../component-bounds/development/BoxWrong.lean.txt#L241) | [Reason](../component-bounds/development/BoxWrong.txt#L265) |

## G3. Log-score decomposition

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| G3 | [PidDecision.decomposition](../statement-proofs/Decision.lean#L192) | [G3](../statement-proofs/Applications.lean#L92) | [Altered](../statement-proofs/development/Changed.lean.txt#L92) | [Reason](../statement-proofs/development/Changed.txt#L79) |
| G3 | [PidDecision.bayes](../statement-proofs/Decision.lean#L225) | [G3-minimum](../statement-proofs/Applications.lean#L96) | [Altered](../statement-proofs/development/Changed.lean.txt#L96) | [Reason](../statement-proofs/development/Changed.txt#L85) |
| G3 | [PidOrder.unused_symbol](../statement-proofs/extensions/MaskChecks.lean#L128) | [unused](../statement-proofs/extensions/Checks.lean#L107) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L107) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L113) |

## G4. Information equals Bayes-risk reduction

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| G4 | [PidDecision.conditional_gain](../statement-proofs/Decision.lean#L328) | [G4](../statement-proofs/Applications.lean#L100) | [Altered](../statement-proofs/development/Changed.lean.txt#L100) | [Reason](../statement-proofs/development/Changed.txt#L91) |

## G9. Ideal gain is conditional information

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| G9 | [PidDecision.deterministic](../statement-proofs/Decision.lean#L337) | [G9](../statement-proofs/Applications.lean#L106) | [Altered](../statement-proofs/development/Changed.lean.txt#L106) | [Reason](../statement-proofs/development/Changed.txt#L99) |

## J1. MGW events are fault-consistency sets

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| J1 | [FaultTolerantInformation.mgwEvent_iff_tolerates](../fault-tolerant-shared-exclusions/lean/FaultTolerantInformation.lean#L41) | [J1](../statement-proofs/Applications.lean#L38) | [Altered](../statement-proofs/development/Changed.lean.txt#L38) | [Reason](../statement-proofs/development/Changed.txt#L29) |

## J2. Threshold antichains give Hamming balls

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| J2 | [FaultTolerantInformation.mgwEvent_powersetCard_iff](../fault-tolerant-shared-exclusions/lean/FaultTolerantInformation.lean#L88) | [J2](../statement-proofs/Applications.lean#L41) | [Altered](../statement-proofs/development/Changed.lean.txt#L41) | [Reason](../statement-proofs/development/Changed.txt#L35) |

## J3. Information value and its cost

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| J3 | [PidOrder.local_gain](../statement-proofs/FaultScore.lean#L91) | [J3-local](../statement-proofs/Applications.lean#L61) | [Altered](../statement-proofs/development/Changed.lean.txt#L61) | [Reason](../statement-proofs/development/Changed.txt#L47) |
| J3 | [PidOrder.score_identity](../statement-proofs/FaultScore.lean#L105) | [J3-score](../statement-proofs/Applications.lean#L66) | [Altered](../statement-proofs/development/Changed.lean.txt#L66) | [Reason](../statement-proofs/development/Changed.txt#L53) |
| J3 | [PidOrder.no_fault](../statement-proofs/FaultScore.lean#L135) | [J3-full](../statement-proofs/Applications.lean#L69) | [Altered](../statement-proofs/development/Changed.lean.txt#L69) | [Reason](../statement-proofs/development/Changed.txt#L59) |
| J3 | [PidOrder.information_cost](../statement-proofs/FaultScore.lean#L146) | [J3-cost](../statement-proofs/Applications.lean#L72) | [Altered](../statement-proofs/development/Changed.lean.txt#L72) | [Reason](../statement-proofs/development/Changed.txt#L65) |
| J3 | [PidOrder.component_cost](../statement-proofs/extensions/Components.lean#L56) | [cost](../statement-proofs/extensions/Checks.lean#L19) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L19) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L7) |

## J4. Validity under tolerated faults

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| J4 | [FaultTolerantInformation.forecast_valid_under_tolerated_faults](../fault-tolerant-shared-exclusions/lean/FaultTolerantInformation.lean#L174) | [J4](../statement-proofs/Applications.lean#L49) | [Altered](../statement-proofs/development/Changed.lean.txt#L49) | [Reason](../statement-proofs/development/Changed.txt#L41) |

## J5. Availability-weighted gain

| Entry | Declaration | Direct use | Changed use | Diagnostic |
|---|---|---|---|---|
| J5 | [PidDecision.mask_gain](../statement-proofs/Availability.lean#L128) | [J5](../statement-proofs/Applications.lean#L111) | [Altered](../statement-proofs/development/Changed.lean.txt#L111) | [Reason](../statement-proofs/development/Changed.txt#L107) |
| J5 | [PidDecision.weighted_atoms](../statement-proofs/Availability.lean#L169) | [J5-atoms](../statement-proofs/Applications.lean#L116) | [Altered](../statement-proofs/development/Changed.lean.txt#L116) | [Reason](../statement-proofs/development/Changed.txt#L113) |
| J5 | [PidDecision.separate_gain](../statement-proofs/Availability.lean#L186) | [J5-independent](../statement-proofs/Applications.lean#L123) | [Altered](../statement-proofs/development/Changed.lean.txt#L123) | [Reason](../statement-proofs/development/Changed.txt#L123) |
| J5 | [PidOrder.subset_sum](../statement-proofs/extensions/AvailabilityOrder.lean#L98) | [subset](../statement-proofs/extensions/Checks.lean#L53) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L53) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L38) |
| J5 | [PidOrder.total_atoms](../statement-proofs/extensions/AvailabilityOrder.lean#L134) | [total](../statement-proofs/extensions/Checks.lean#L58) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L58) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L44) |
| J5 | [PidOrder.incremental_atoms](../statement-proofs/extensions/AvailabilityOrder.lean#L160) | [increment](../statement-proofs/extensions/Checks.lean#L62) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L62) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L50) |
| J5 | [PidOrder.one_more](../statement-proofs/extensions/AvailabilityOrder.lean#L170) | [removal](../statement-proofs/extensions/Checks.lean#L67) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L67) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L56) |
| J5 | [PidOrder.pair_pool](../statement-proofs/extensions/PairOrder.lean#L63) | [pool](../statement-proofs/extensions/Checks.lean#L74) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L74) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L64) |
| J5 | [PidOrder.pair_increment](../statement-proofs/extensions/PairOrder.lean#L121) | [pair](../statement-proofs/extensions/Checks.lean#L80) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L80) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L70) |
| J5 | [PidOrder.pair_separate](../statement-proofs/extensions/PairOrder.lean#L129) | [separate](../statement-proofs/extensions/Checks.lean#L86) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L86) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L80) |
| J5 | [PidOrder.always_copies](../statement-proofs/extensions/MaskChecks.lean#L33) | [copies](../statement-proofs/extensions/Checks.lean#L94) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L94) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L93) |
| J5 | [PidOrder.reveal_target](../statement-proofs/extensions/MaskChecks.lean#L105) | [reveal](../statement-proofs/extensions/Checks.lean#L103) | [Altered](../statement-proofs/extensions/development/ExtWrong.lean.txt#L103) | [Reason](../statement-proofs/extensions/development/ExtWrong.txt#L107) |

Regenerate this index with [the statement check](scope.py) and `--write-uses`. Recheck it without that option.
