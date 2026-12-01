# What was checked

**Sepehr Mahmoudian · 2026.** The report derives a population count comparison and two finite sampling probabilities. The calculation uses the finite categorical events of Makkeh, Gutknecht and Wibral. The original nine records were designed to test event counts. They contain no field measurements. Cite the report title, year and repository revision. [Report](README.md) · [Defining paper, version 5](https://arxiv.org/abs/2002.03356v5) · [Software citation](../../../CITATION.cff)

## Choice of calculation

| Route considered | Assumption, test and disposition |
|---|---|
| Keep the original count result | The original nine fixed pairs have correct counts. That result gives no error threshold when labels change. |
| Compare the source rules directly | Check all eight possible match patterns. This supplies the Boolean ground truth for every calculation and needs no PID estimator. |
| Evaluate a completely independent target only | This checks the endpoint at one. Intermediate values need their own calculation. |
| Mix the two exact laws | The replacement decision and the new label are independent of the original pair. This gives the population formula and its endpoint conditions. |
| Enumerate minimal branch sets | Exact integer differences give the first equality for each ordered pair. Compare the complete output with a second enumeration. |
| Enumerate increasing truth tables | Redraw labels directly and compare the target intersections on the original records. Include both endpoints and an interior point of each interval. |
| Compare target probabilities within an accepted event | This gives the separate statement for each signed local information value, subject to a positive event mass. The order of atoms needs another argument. |
| Permute labels without replacement | Such a design preserves the observed label totals. It would require a distinct finite sample space. |
| Approximate probabilities by simulation | Simulation can expose errors. It cannot decide equality at an exact boundary with a finite run. |
| Count complete finite samples | Specify whether independent draws are labels for fixed rows or complete records. Direct enumeration, matched chains, and the distinct-key recurrence test these two experiments. |
| Model a measured sensor fault | A time shift or failure can depend on motion, source and label. A field application needs records and evidence for its mechanism. |
| Infer order from matrix rank or a single independence check | A rank restriction can rule out one endpoint's design. It does not determine the intermediate probabilities. |

The initial exact-law calculation used one candidate and one separately written truth-table procedure. The operator knew the three proposed change points before executing the pair. The sampling extension likewise used an exposed nine-record design. Two additional programs reproduce the bound outputs for the two original labelings. Their earlier written arguments and input commitments remain available. The records share the original law, the project conventions and computing infrastructure. No candidate-inaccessible data, separate institution or human scientific disposition was available. The underlying arguments and tests can be repeated by a reader. [Original joint-law procedure](independent-readings/joint-law/check.py) · [Original fixed-record procedure](independent-readings/random-records/sample_designs.py)

## Assumptions examined

The following groups name the points examined during model-assisted review. The formula, counterexamples and exact executions are the mathematical evidence.

- **Object and source.** Defining paper revision, rule versus atom, local versus average value, signed versus informative component, implication direction, finite alphabet, natural logarithm, information unit, exact input identity and source-label order.
- **Support and counts.** Common query, occupied full key, total count, distinct joint keys, multiplicities, event positivity, target positivity, joint positivity at an occupied query, empirical law, prescribed population law, source marginal, target marginal and row roles.
- **Sampling.** Independent replacement decision, independent new target, original-target redraws, unchanged rows, independent complete samples, independent target choices on fixed rows, sampling with replacement, exchangeability alone, preserved label totals, unequal prevalence, selective missingness and serial dependence.
- **Mathematics.** Weak versus strict comparison, exact equality, both outer endpoints, interior change points, orientation, scaling, upper and lower margins, all 324 ordered pairs, all 195 failed implications, inverse feasibility, the singular inverse at one and known versus unknown replacement rate.
- **Computation.** Branch enumeration, truth-table enumeration, original literals, source identity, rational arithmetic, a changed input, a missing rule, reversed order, mean versus realization, the independent recurrence, resource limits, numerical runtime boundaries and lack of binary64 refinement.
- **Interpretation.** Direct Boolean comparison, direct timestamp matching, categorical versus continuous constructions, data independence, semantic dependence of reviewers, tool custody, finite-test scope, absence of external calibration, causal interpretation, term definitions and source attribution.

The independent fixed-record reading also obtained the first-order failure rate. Let $e$ be the common replacement probability. Near zero, the success probability is $1-6e+O(e^2)$. Here the remainder divided by the square of the rate stays bounded near zero. This follows by expanding the two factors in the report. The full fixed-record success probability decreases strictly until complete replacement. Put $t=e/(3-2e)$. Those factors then have positive denominators $(1+2t)^3$ and $(1+2t)^6$. Their derivatives have numerators $6(t-1)$ and $6(t-1)(3t^4+t^2(1-t)+2t+2)$ over positive denominators. Both are negative for $0\le t<1$. The variable $t$ increases strictly with $e$. This result concerns one set of randomly changed labels. [First fixed-record argument](independent-readings/random-records/FIRST.md) · [Exact derivative calculation](independent-readings/check-decrease.py)

## Printed evidence

The native report has eight A4 pages. The title, byline, glossary and symbol key precede the calculation. The worked counts precede the complete comparison, the inverse and the two sampling designs. The plotting program reads the original data and exact result. The paper builder regenerates both vector formats and requires agreement with the supplied figure bytes. Two complete native builds returned the same 117,617-byte PDF. Its SHA-256 is `dd0e551d8661218837da2675c2144ac7bd15acff3aa163e6bac7a79c15695f88`. [Vector source](figures/generate.py) · [Printed report](../../../output/pdf/categorical-target-replacement.pdf)

The visual review examined hierarchy, typography, grid, spacing, reading order, motif origin, motif consistency, ornamental restraint, palette identity and separation of decoration from data. It also examined color-independent endpoint symbols, grayscale legibility, searchable text and extraction order, print fidelity, A4 geometry and embedded fonts, link actions, reproducibility, source versus derived files, repository-local dependencies, and page images at normal and enlarged sizes. All eight pages were rendered. Pages 3, 4, 6, 7 and 8 were enlarged for inspection. The final font change affected the raster of page 3 alone. That page uses a filled dot for a value included at a threshold and an open dot for the value just below it. All 11 final font entries are embedded and have Unicode maps. The 17 source-link actions use HTTPS. [Figure input refusals](publication-controls.py) · [Exact computations and limits](EVIDENCE.md)

The two earlier readers are available in their original bytes in the attached archive. Five displayed source or note files omit a final empty line. The displayed programs reproduce the original results. [Original reader files](independent-readings/original-readings.tar.gz) · [Original and displayed file digests](independent-readings/original-digests.json)
