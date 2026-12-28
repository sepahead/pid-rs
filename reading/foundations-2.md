[Previous · 1](foundations-1.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 3](foundations-3.md)

# 2. Result map

`stable` is a catalog family status. The status does not claim estimator consistency, calibration,
application validity, scientific novelty, or complete formal verification.

| Family | Status and evidence | Detailed source |
|---|---|---|
| 1. What does a signed contribution mean? | The categorical definition **[P]** permits negative contributions. The project tests interpretations **[R,X,B,E]**. Their meaning in a particular system needs evidence **[O]**. | [Study](../FOUNDATIONAL_SHARED_EXCLUSIONS_PID_AUDIT.md) · [PDF](../output/pdf/foundational-shared-exclusions-pid-audit.pdf) |
| 2. When do empirical values converge? | Published limit laws **[P]** apply under stated sampling assumptions. See the finite-law argument and checks **[R,X,B,E]**. Machine rounding needs separate work **[O]**. | [Study](../FINITE_ALPHABET_PLUGIN_CONVERGENCE.md) · [PDF](../output/pdf/finite-alphabet-plugin-convergence.pdf) |
| 3. What if a new combination occurs? | The bounds control averages when the set of occupied cells changes **[R,X]**. Calculations and formal checks cover parts **[B,E]**. The full program link is open **[O]**. | [Study](../SUPPORT_CHANGE_TOLERANT_AVERAGED_SXPID_CONTINUITY.md) · [PDF](../output/pdf/support-change-tolerant-averaged-sxpid-continuity.pdf) |
| 4. Which rows can share inputs? | Group independent rows before observing the outcomes. The bound combines earlier inequalities **[P]** with project estimates **[R,X,B,E]**. The program does not infer the groups **[O]**. | [Study](../DEPENDENCY_COLORED_SXPID_CONCENTRATION.md) · [PDF](../output/pdf/dependency-colored-sxpid-concentration.pdf) |
| 5. What proves a two-input sign? | The proof starts with counts **[R]**. Nonempty products can equal one **[X]**. Separate program checks have additional conditions **[B,E,O]**. | [count-to-atom proof](../audit/formal/TWO_SOURCE_SXPID_COUNT_ATOM_BRIDGE.md) · [exact-product report](../audit/formal/EXACT_LOG_PRODUCT_SXPID2_ASSURANCE.md) · [certifier decision v3](../claims/SX-CERTIFIED-AVERAGED-PID2-001/decision-v3.md) |
| 6. Which three-input terms can the target change? | The input distribution fixes the informative part **[P,R,X]**. A finite check **[B,E]** and later proofs about decoded counts leave the full file-to-program check open **[O]**. | [Study](../SXPID3_SOURCE_MARGINAL_AND_BOUNDED_AUDIT.md) · [PDF](../output/pdf/sxpid3-source-marginal-and-bounded-audit.pdf) |
| 7. What can be added exactly? | The sum of the stored values is exact before the last rounding **[R,B,E]**. The computations that made these values can still be approximate **[O]**. | [Study](../NUMERICAL_ASSURANCE.md) · [PDF](../output/pdf/numerical-assurance.pdf) |
| 8. What can a harmonic sum check? | A published identity **[P]** gives an arithmetic test **[R,X,B,E]**. The release procedure failed **[O]**. | [Study](../claims/KSG-INTEGER-HARMONIC-001/claim-v4.md) · [Decision](../claims/KSG-INTEGER-HARMONIC-001/integration-disposition-v4.md) |
| 9. What survives a change of geometry? | The published density expression **[P]** occurs in a conditional limit **[R]**. Overlaps matter **[X]**. An estimator for these spaces remains open **[O]**. | Section 6.1 |

### Companion result packages

The earlier map lists nine questions. The [current map](../audit/research/result-map/README.md) lists 103 selected statements. The project gives a derivation for 99 of them. Twelve of these also credit earlier results. Of the other four, three give prior results and one gives a counterexample. There is no verified count of all distinct results across reports. The six studies below supplement the nine questions. A **prefix** is the initial part of a list of observations. **Bias** here measures the gap between a population value and the mean of a calculation on a finite sample. A **gradient** lists changes per unit change of a parameter. A **cusp** is a point where the left and right derivatives differ. A **target copy** is a label copied without error to the target or part of it. Section 7 states which label is copied in each example.

| Study | Useful result and current evidence | Standalone source and PDF |
|---|---|---|
| Prefix mean | The mean of a statistic of finitely many observations approaches the specified MGW atom. Three locally accepted Lean targets **[R]**. Hosted proof replay open **[O]** | [Mean exposition](../audit/formal/lean-prefix-mgw-mean/EXPOSITION.current.md) · [PDF](../output/pdf/prefix-mgw-mean.pdf) |
| Prefix bias | Explicit finite-horizon error bounds under population premises. Five locally accepted Lean targets **[R]**. Coverage remains open **[O]** | [Bias paper](../audit/formal/lean-prefix-mgw-bias/EXPOSITION.md) · [PDF](../output/pdf/prefix-mgw-bias.pdf) |
| Prefix gradient | Score contributions from all observations, derivative error and second moments. Eleven locally accepted Lean targets **[R]**. Useful training remains unproved **[O]** | [Gradient paper](../audit/research/finite-prefix-mgw-gradient/EXPOSITION.md) · [PDF](../output/pdf/finite-prefix-mgw-gradient.pdf) |
| Support-change cusp | All cell probabilities can have zero derivatives while mutual information has different left and right derivatives. Handwritten negative example **[R,X]**. Formalization open **[O]** | [Cusp argument](../audit/research/support-change-mi-cusp/EXPOSITION.md) · [PDF](../output/pdf/support-change-mi-cusp.pdf) |
| Target-copy synergy | Exact identity, same-source-law invariance and entropy bounds. Eleven locally accepted Lean targets **[R]**. Complete replay acceptance open **[O]** | [Target-copy note](../audit/evidence/finite-target-copy-mgw-synergy.md) · [PDF](../output/pdf/finite-target-copy-mgw-synergy.pdf) |
| Fixed-world comparison | Equal synergy can accompany different added Shannon information. Twenty-one locally checked Lean targets **[R,X]**. Public replay remains open **[O]** | [Fixed-world note](../audit/evidence/mgw-fixed-world-added-information-2026-09-09.md) · [PDF](../output/pdf/mgw-fixed-world-added-information.pdf) |

[Previous · 1](foundations-1.md) · [Foundations](../MATHEMATICAL_FOUNDATIONS_2026_11.md) · [Full PDF](../output/pdf/mathematical-foundations-reader.pdf) · [Next · 3](foundations-3.md)
