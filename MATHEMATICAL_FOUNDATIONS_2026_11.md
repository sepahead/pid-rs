# Mathematical foundations of shared exclusions

**Sepehr Mahmoudian · Revised 28 December 2026**

A sensor already reads one of two switches. Should a second sensor read the other switch? Suppose the two switches are independent and equally likely to be on or off. We want their two values in order. Take a third fair switch independent of the pair. It cannot tell us the missing value. Reading the other switch tells us exactly. Yet one measure of what the sensors contribute together gives the same answer for both choices.

**What changes the decision?** Compare the uncertainty left after each reading. From the first switch alone, each of two remaining answers has probability one half. With the unrelated switch these chances stay equal. With the missing switch, one answer has probability one. If a mistake costs one unit, the first two options give a minimum expected cost of one half. The last gives zero. Section 7.6 shows why a single information term cannot rank the options.

**What did pid-rs add?** Makkeh, Gutknecht and Wibral gave the categorical definition. They also showed how contributions with opposite signs can cancel. The project keeps the target and the eight equally likely cases fixed, substitutes just one reading and checks each term. Direct counting already answers the purchase question in this example. The additional result concerns what one can infer if only a summary of the table survives.

[Read the updated results and applications](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [Reproduce the figures](reading/reproduction.md) · [Software citation](CITATION.cff)

This guide revises the November study of nine mathematical questions and six related experiments or derivations. When citing it, give the exact release or commit. For each method, cite the original definition separately. Historical evidence stays attached to the version that was checked. The current [catalog](method-catalog.json) and [method descriptions](METHODS.md) identify available software. Formal conclusions have narrower statements in their linked records.

[Complete foundations in print](output/pdf/mathematical-foundations-reader.pdf) · [All figures](reading/figures.md) · [Earlier edition and corrections](MATHEMATICAL_RESULTS_GUIDE.md)

## 1. Reading conventions and semantic firewall

**[Read section 1](reading/foundations-1.md)**

[From readings to probabilities](reading/foundations-1.md#from-readings-to-probabilities)

[A contribution is a remainder](reading/foundations-1.md#a-contribution-is-a-remainder)

[How to read the evidence](reading/foundations-1.md#how-to-read-the-evidence)

[Evidence labels](reading/foundations-1.md#evidence-labels)

### Five distinct lanes

[Read the calculation](reading/foundations-1.md#five-distinct-lanes)

### Lattice positions versus audit coordinates

[Read the calculation](reading/foundations-1.md#lattice-positions-versus-audit-coordinates)

## 2. Result map

**[Read section 2](reading/foundations-2.md)**

[Companion result packages](reading/foundations-2.md#companion-result-packages)

## 3. Categorical-Sx theory

**[Read section 3](reading/foundations-3.md)**

[3.1 Foundational semantic audit](reading/foundations-3.md#31-foundational-semantic-audit)

### 3.2 Fixed finite-alphabet plug-in convergence

[Read the calculation](reading/foundations-3.md#32-fixed-finite-alphabet-plug-in-convergence)

### 3.3 Support-change-tolerant averaged-Sx continuity

[Read the calculation](reading/foundations-3.md#33-support-change-tolerant-averaged-sx-continuity)

## 4. Sampling and exact finite-table assurance

**[Read section 4](reading/foundations-4.md)**

### 4.1 Dependency-color concentration

[Read the calculation](reading/foundations-4.md#41-dependency-color-concentration)

[4.2 Exact two-source categorical-Sx assurance](reading/foundations-4.md#42-exact-two-source-categorical-sx-assurance)

## 5. Higher-source, numerical, and continuous-estimator assurance

**[Read section 5](reading/foundations-5.md)**

[5.1 SxPID3 source-marginal factorization and bounded audit](reading/foundations-5.md#51-sxpid3-source-marginal-factorization-and-bounded-audit)

### 5.2 Represented-binary64 and quantizer assurance

[Read the calculation](reading/foundations-5.md#52-represented-binary64-and-quantizer-assurance)

[5.3 KSG positive-integer harmonic arithmetic](reading/foundations-5.md#53-ksg-positive-integer-harmonic-arithmetic)

## 6. Choosing an estimator and checking its limits

**[Read section 6](reading/foundations-6.md)**

[6.1 Can distances replace exact matches?](reading/foundations-6.md#61-can-distances-replace-exact-matches)

### A proved population-level transfer, and why it stops there

[Read the calculation](reading/foundations-6.md#a-proved-population-level-transfer-and-why-it-stops-there)

[Ranked research program](reading/foundations-6.md#ranked-research-program)

[What would count as a sound new estimator](reading/foundations-6.md#what-would-count-as-a-sound-new-estimator)

[Concrete ecosystem meaning](reading/foundations-6.md#concrete-ecosystem-meaning)

## 7. Six questions about finite categorical data

**[Read section 7](reading/foundations-7.md)**

### 7.1 A row experiment whose mean approaches an MGW atom

[Read the calculation](reading/foundations-7.md#71-a-row-experiment-whose-mean-approaches-an-mgw-atom)

[7.2 Finite-horizon error before sampling uncertainty](reading/foundations-7.md#72-finite-horizon-error-before-sampling-uncertainty)

[7.3 Prefix derivatives and the score of every row](reading/foundations-7.md#73-prefix-derivatives-and-the-score-of-every-row)

[7.4 A support-changing MI cusp with zero cell tangents](reading/foundations-7.md#74-a-support-changing-mi-cusp-with-zero-cell-tangents)

[7.5 Target-copy identities and conditional-entropy bounds](reading/foundations-7.md#75-target-copy-identities-and-conditional-entropy-bounds)

[7.6 Equal synergy, different added Shannon information](reading/foundations-7.md#76-equal-synergy-different-added-shannon-information)
