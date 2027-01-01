# Working on pid-rs

Use this guide for research, software, publications and releases. Read it in full.
[CLAUDE.md](CLAUDE.md) imports it. Start with the decision that a reader needs to
make. State what the reader can observe, what they must predict or explain and
what would count as an error.

## Start or resume a session

After each context reset, read this file in full. Recheck the live branch, jobs and evidence.
Recover the exact stage of work from the handoff. Distinguish a result you verified this
session from a result reported by a prior reviewer.

1. Read [SESSION_HANDOFF.md](SESSION_HANDOFF.md) and the local handoff in
   `.local/SESSION_HANDOFF.md` if present. Check the dates and the named commits.
   Instructions about old checkouts, unfinished jobs and branch names can expire.
2. Identify the integration checkout. Fetch the remote and inspect the repository
   root, current branch, HEAD, index, working files, untracked files, worktrees,
   remote refs and active processes. Preserve existing work. Record exact inputs
   and recovery locations before making changes.
3. Use the reading list below in order. Check the current decision for each claim.
   Read the defining paper, the proof or estimator, its failures and its tests.
   State which sources you inspected and which computations you repeated.
4. Choose one question and a bounded change. Write the expected result, its
   assumptions, the checks and the condition for rejection. Freeze the required
   claim and judge records before an attempt. Label a study of known outputs
   as retrospective. Keep prospective evaluations separate.
5. For each important decision compare at least ten materially different routes.
   Include leaving the system unchanged and the simplest relevant non-PID method.
   For each, record assumptions, cost, failure conditions, evidence and what
   could change the choice. Cosmetic changes do not create new routes.
6. Obtain separate written council critiques before reviewers see each other's
   conclusions. Use all required scientific and publication checks below.
   Inspect the evidence, record common dependencies and preserve disagreement.
7. Make one focused unsigned commit after the relevant checks pass. Use the
   publication procedure below. Verify the remote object, the applicable checks
   before integration and the hosted results on the exact main commit.
8. Update the handoff before a context reset. Record the question, current revision,
   results, commands, failed checks, remaining work and locations of evidence.
   Separate completed work from plans. Do not copy old queues as current status.

### Where to read next

| Need | Entry point | What governs the work |
|---|---|---|
| Project overview and use | [README.md](README.md) | Reading map, API boundaries, examples, and scientific cautions |
| Mathematical results | [Current results guide](MATHEMATICAL_RESULTS_GUIDE_CURRENT.md), [PDF](output/pdf/mathematical-results-guide-current.pdf), and [foundation guide](MATHEMATICAL_FOUNDATIONS_2026_11.md) | Navigation to exact statements and proofs; claim decisions retain their authority |
| Method identity and availability | [method-catalog.json](method-catalog.json), [METHODS.md](METHODS.md), and the current claim decision | Defining source, estimand, implementation status, assumptions, and accepted evidence |
| Mathematical workflow | [MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md](MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md) | Claim packets, proof routes, falsification, councils, and publication procedure |
| Discovery and preservation | [PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.md](PID_DISCOVERY_VERIFICATION_AND_DURABILITY_BLUEPRINT.md) | Source-transfer review and proposed assurance design; it does not close claims |
| Formal evidence and checks | [assurance registry](audit/evidence/assurance-registry.json), [formal baseline](audit/formal/LEAN_4_33_FREEZE_AND_REPLAY.md), [scripts guide](scripts/README.md) | Exact theorem, toolchain, execution, and custody contracts |
| Unfinished work and retirement | [SESSION_HANDOFF.md](SESSION_HANDOFF.md), then the current claim and evidence indexes it names | Current obligations; re-observe refs and bytes before integration or deletion |
| Applications and alternatives | [ecosystem matrix](ECOSYSTEM_CAPABILITIES.md), [sensor and Galadriel guide](PID_SENSOR_PLACEMENT_AND_GALADRIEL_GUIDE.md) | Consumer assumptions, simpler comparators, and qualification gaps |

### Handoff and preservation rules

Use repository-relative links in public documents. Keep machine-specific roots, process handles,
private locators, and recovery manifests in ignored local records or the appropriate restricted
store. Preserve permitted working bytes and Git objects outside temporary directories. A Git bundle
omits uncommitted files. Record each copy's coverage and verify retrieval. Local recovery and remote
publication are separate obligations.

Assess useful fragments within each branch and worktree. A stale tree can contain a current proof,
counterexample, correction, or publication asset. Give each relevant fragment a recorded disposition
and a retrievable successor. Integrate accepted fragments into current main. Preserve load-bearing
negative evidence with its assumptions, exact inputs, result, rejection reason, and conditions for
reconsideration. Correct active false claims and retain their original evidence with a clear label.

The handoff must identify unfinished code and proofs, Markdown/PDF consistency work, required
hosted checks, mainline integration, and unresolved fragment dispositions. A permanently failed
attempt keeps that result. Retire a branch or worktree only after no process owns it and every
relevant byte has a verified successor. See the full preservation procedure in the reference.

## Use this guide with the reference

The [maintainer reference](MAINTAINER_REFERENCE.md) is part of these
instructions. It holds the lists of commands, detailed contracts and
module map. Before changing an area, read its applicable sections.
All earlier requirements still apply.

| Task | Required reference |
|---|---|
| Method, proof, data or interpretation | [Object definitions and evidence classes](MAINTAINER_REFERENCE.md#scientific-objects-and-evidence-classes) and the [research contract](RESEARCH_READER_AND_VERIFICATION_CONTRACT.md) |
| Code, bindings, examples and tests | [Module map](MAINTAINER_REFERENCE.md#workspace-layout), [conventions](MAINTAINER_REFERENCE.md#conventions-to-preserve) and [test matrix](MAINTAINER_REFERENCE.md#build--test--lint-mirror-ci) |
| Report, figure or reader guide | [Publication rules](MAINTAINER_REFERENCE.md#publication-design), [README placement](MAINTAINER_REFERENCE.md#readme-iff-invariant-where-readmes-may-live-and-how-they-wire-in) and the complete affected publication checks |
| Branch, worktree, evidence, integration or cleanup | [Preservation](MAINTAINER_REFERENCE.md#preservation-and-integration-procedure), [evidence routes](MAINTAINER_REFERENCE.md#evidence-routes) and [post-commit check](MAINTAINER_REFERENCE.md#verify-the-committed-identity) |

## What to do when a claim changes

1. Record the first wrong step and its exact revision. Work back to the
   primary source or input and forward to every result that used it.
   Separate a false claim from an unsuccessful proof and a failed run.
   Preserve the old result and identify its successor.
2. Check the same question by another calculation. Challenge the
   assumptions with a boundary case. State which inputs, code and proofs
   are shared. Require the unaltered case and a specific reason for each
   rejection in normal and optimized execution. For any acceptance check,
   use an explicit failure. Python can remove an `assert` statement.
3. Search the complete tracked tree. Include Markdown, TeX, figures,
   tables, generated views, examples, reports outside `output/`,
   installed PDFs and downstream users. Check both the source and what a
   reader sees. A file digest alone cannot detect an obsolete assertion.
   Keep the exact earlier receipts. Link a correction from each active
   route and label the status and date of a historical edition.
4. Start the results guide with the decision. For each application
   identify the data, comparison, loss, sample unit, split, costs,
   tie rule and result. Show one calculation from the counts. Report
   losses, ties and negative findings as prominently as gains. Say
   what a non-PID alternative already answers. A gain from an extra
   measurement is different from a gain due to an analysis method.
   Require a matched, current comparison before claiming a performance
   record. Identify proposals and experiments separately.
5. Check the final publication without the repository open. Define all
   symbols. Include the hypotheses, derivation, example, error limits
   and meaning in the PDF. Link evidence for replay. Check every
   changed page and inspect the actual figure labels, numbers and units.
   Update the top of the README, reading index, guides, claim pointers,
   tests, changelog and handoff as applicable. List remaining gaps.

### State where the expected answer comes from

For each ranked result and application, trace the statements used in
the calculation. Distinguish prerequisites from related work. Use the
[worked test and search](audit/evidence/workflow-reference-checks-2027-01-01.md)
as an example. A test oracle supplies a reference answer on a stated
input. Show its assumptions, arithmetic or accuracy, the parts shared
with the code under test and an error the comparison can miss. Test
labels, exact types and the full shape of the data before comparing
values. Include the last case and verify that it ran.

For a complete separation oracle, define the question and allowed
inputs. Prove coverage, termination, the cost bound and both directions
of the decision. Retain the answer and check the reason independently
of which valid reason the search finds first. Record the cases that
actually ran. Test missing, extra and false reasons and a different
valid one. A mathematical counterexample can lie outside an observed
support. A search over recorded cases cannot settle future performance.
Identify the input a forecast receives when a study calls it an oracle.
Do not give a forecast the status of an exact answer.

## Commit & attribution policy (READ FIRST)

Use the human contributor's Git identity. Leave commits and tags unsigned.
Keep `commit.gpgsign=false` and `tag.gpgsign=false`. Keep both attribution
strings empty in `.claude/settings.json`. Do not add a co-author trailer,
generation credit, model name or agent marker to a commit or pull request.

Name **Sepehr Mahmoudian** on new or materially revised first-party reports.
Check the source, template, visible byline and PDF author metadata. Give the
title, year and instructions to cite an exact commit or release. Link
[CITATION.cff](CITATION.cff) for the software. Cite the original methods
separately. Preserve third-party attribution, licences and historical receipts.
Authorship records responsibility. A priority claim needs a literature review.

## What this project is

The Rust workspace computes partial information decomposition (PID), mutual
information, diagnostics and uncertainty summaries. It includes preprocessing,
Python bindings and reproducible run logs. Start with the [examples](README.md).
Keep production algorithms, numerical kernels, validation and diagnostics in
safe Rust. Resolve numerical stability and endpoint behavior before adding
bindings. Use Python for independent calculations, proof orchestration and
publication tools. Retain the existing tools unless a measured speed benefit,
specific safety improvement or demonstrated runtime reuse justifies a port.
Preserve failure modes, resource limits, provenance and scientific meaning.

## Method provenance and novelty claims

At the first result, answer four questions in order.

1. **What did the published method define?** Name the quantity, the original
   authors and the exact equation or theorem. State its domain and hypotheses.
2. **What did pid-rs add?** Identify a particular proof, bound, counterexample,
   algorithm, implementation, experiment or analysis. Quote the revision that
   contains it. “New in pid-rs” describes the contribution here. Claim priority
   only after comparing the closest published work.
3. **Which decision changes?** Show a calculation from inputs to outcome. Include
   a simpler alternative on the same inputs. If both methods answer the question,
   say so. If one fails, exhibit what its inputs conceal or where a premise fails.
4. **What remains unknown?** Separate the written argument, formal statement,
   finite calculation, compiled behavior, statistical evidence and physical
   interpretation. Give at least one adverse case and its disposition.

### Write so that a reader can repeat the work

Use simplified technical English. Keep one point per paragraph. Prefer short
sentences and established terms. Expand abbreviations on first use in each
standalone document. Define every variable before it enters a formula. Specify
its meaning, type, range, units, indexing and dimensions as needed. A finite
set of possible values is an alphabet. Its support comprises the values with
positive probability. Distinguish the two. A symbolic name never substitutes
for a definition.

State the question and assumptions before the result. Prove each implication
in its stated direction. Show substitutions, units, limiting cases and the
effect of ties. Include one fully worked example small enough to check by
hand. Repeat the required definitions in standalone captions. Recompute
figure values from the same declared inputs. Compare numerical labels with
unrounded results. Inspect the rendered figure and its surrounding argument.

### Choose the scientific object first

- **Categorical readings.** Makkeh, Gutknecht and Wibral define shared
  exclusions for categorical outcomes. Name the source groups. Count a row
  once if it matches all inputs in at least one group. Distinguish the pooled
  event from the actual observation at which the forecast is scored. Keep
  informative and misinformative contributions separate. Preserve signed atoms.
- **Continuous readings.** Identify the reference measures, dimensions, scales,
  support and regularity. Distinguish the general measure-theoretic construction
  of Schick-Poland and colleagues from the continuous functional and estimator
  of Ehrlich and colleagues. No categorical bound transfers by analogy.
- **Comparisons.** Williams–Beer, BROJA and other decompositions use different
  definitions. For each number name the quantity and unit. Compare the same
  target, data, coding, loss and admissible actions. Distinguish a published
  learning objective from an experiment that actually trained a network.

### Test the proposed use

For a sensor study, identify the available measurements, the target and how
the target was verified. Distinguish the exact input pair, a stored report,
a probability forecast and a decision. A lookup can change the order of
reports. An increasing threshold cannot. Check both kinds of error, constant
rules, precision and the treatment of equal values. To show that one report
can simulate another without the target, match the joint counts with every
target value. Equal report frequencies alone are insufficient.

For placement or fault tolerance, specify possible states, failed fields and
surviving readings. Test a shared failure as well as a single replacement.
A set of possible explanations does not assign fault probabilities or
establish intent. For neural studies, specify the stimulus, context, response,
recording resolution and independent unit. Test a changed coding, a simple
predictor and the task outcome separately.

For a proposed advantage, identify exactly what competing methods can see.
Two distributions that agree on all retained summaries and give different
answers prove that those summaries cannot decide the question. Compare
direct scoring on the full table too. A mathematical separation alone
establishes no improvement on future recordings. Keep training, calibration,
selection and evaluation separate. Show the sample unit, dependence assumptions,
error allocation, stopping rule, failures and negative results.

### State why a new result was needed

Say explicitly which question the previous definition, theorem or estimator left open.
Give the smallest observation that distinguishes the alternatives. State separately what
the mathematical proof adds, what the statistical design warrants and what the program
actually checked. If direct counting with the full table also works, say so. If a
claim concerns a restricted report, give the simplest alternative with the same storage
budget. Do not equate equal log scores with equal decisions or equal numbers of symbols
with equal information.

For a signed mean, check the sign of each multiplier before using an inequality. A
nonnegative informative atom minus a nonnegative misinformative atom can be negative.
For grouped sources, distinguish a lossless partition into tuple-valued blocks from
quantization, omission or repeated trials. Check the original definition and its
grouping identity. Compare both components and the signed result. Review a proposed
upper bound separately from a lower bound. Keep any source critique version-specific
and label the confirmation status. See the [worked audit](audit/research/sensor-decisions/EXTENSION.md).

### Keep the catalog and publications consistent

[method-catalog.json](method-catalog.json) is the machine-readable authority.
[METHODS.md](METHODS.md) gives the human version. Keep the defining source and
the project contribution explicit in the guide, report, figures, examples,
code documentation and rendered publication. Update downstream uses when
a result or limitation changes. Use these catalog terms consistently.

- **paper-defined** for a quantity or estimator defined by a cited publication;
- **paper-derived** for a repository composition of published quantities or algorithms;
- **project-defined** for a repository diagnostic, contract, report, or workflow;
- **external reference code** for a separately maintained comparison implementation; and
- **no implementation** for an explicitly unsupported request.

Do not infer paper support from the existence of code, infer implementation from a paper citation,
or call a bounded fixture comparison a general validation result. Fitted quantized SxPID is a
project composition for a quantized estimand; PID2 composes separately estimated published terms;
its atom construction is defined in Ehrlich et al., while pid-rs report/cross-fit wrappers are
project-defined. Incomplete PID3 is an availability diagnostic; the full paper-defined
mixed-dimensional PID3 remains research-only here. Heuristics are project-defined baselines;
Lorentz KSG is a paper-derived research adaptation. The two project-defined source-only
entropy ratios equal the published average degrees in exact arithmetic when the full finite
source tuple is the target and its entropy is positive. Always state the target and give the
numerical policy of the chosen API. [Formulas and worked cases](audit/research/normalized-shannon-arithmetic/README.md)

Resampling contracts and run logs add engineering without a generic calibration theorem. Python exposure is a binding status,
not a method-origin status. The software-identity envelope is project-defined infrastructure with
local Rust/Python code, no defining method paper, and no scientific-novelty or attestation claim.

When a method, estimator, diagnostic, or binding changes, update the catalog entry, its source
marker/documentation, and any audience-specific summary that becomes inaccurate, then run:

```text
python3 scripts/check-method-catalog.py
```

## Scientific-object and evidence firewall (MANDATORY)

pid-rs implements and composes objects from several distinct PID research lines, including
multiple papers co-authored by Michael Wibral. Similar notation, shared authors, shared code,
citations, passing tests, or a common repository do not identify two scientific objects. Before
changing or making a claim about a method, estimator, diagnostic, proof, wrapper, or consumer,
record a compact object card containing all of the following:

- **Source:** exact defining source. For paper-defined/derived work, give the paper title and
  immutable revision (`arXiv:<id>vN` or the DOI version of record); for project-defined work, give
  the exact local specification revision and state that no defining paper is claimed. Include the
  source locator and byte hash when a claim depends on retrieved bytes.
- **Scientific object:** construction and estimand; variable domain; population-support premises;
  information units; and whether each row set defines an empirical PMF, fits/selects/preprocesses,
  evaluates/holds out, resamples, or supplies a synthetic fixture.
- **Implementation:** exact repository source/code route, public API, feature gate, method/schema
  revision, preprocessing/metric/gauge/quantizer identity, and affected downstream consumers.
- **Evidence and reviewer:** evidence class, exact artifact/blob/scope, inputs, toolchain and
  assumptions; reviewer class; and separately stated semantic, implementation, custody,
  institutional, and data independence.
- **Correspondence:** separately status each edge
  source→repository specification→formal object→executable algorithm→Rust/Python and
  finite-precision execution→scientific estimand/application. Record every open edge; evidence
  inside one object does not close an adjacent edge or the transitive chain.
- **Boundary:** explicit nonclaims, unsupported regimes, retained negative evidence, and the exact
  scope of any comparison. Unknown or unrecorded fields stay open and fail closed.

A result transfers between [objects](MAINTAINER_REFERENCE.md#scientific-objects-and-evidence-classes) only through a premise-explicit typed mapping theorem or an
explicitly scoped empirical comparison that names both objects. A comparison is evidence about its
declared fixture, not an equivalence theorem.

For every important scientific claim, method transfer, application recommendation, or publication
decision, add a council review with at least 50 explicitly named hostile lenses beyond the ordinary
author pass. Ask, at minimum: why PID; why this named PID functional; why this source grouping,
target, alphabet, law, and estimator; and why not MI/CMI, direct task loss, fixed-model and retrained
ablation, explicit failure utility, coverage, Bayesian or Fisher design, another PID functional, or
no PID. Deduplicate correlated arguments, preserve dissent and shared failure cuts, and treat the
lens count as a coverage checklist rather than correctness evidence.

Before an important method, design, proof, estimator, integration, or repair decision, compare at
least ten materially distinct routes. Include a no-action route and the simplest applicable non-PID
route. Evaluate the routes through the hostile council, then select the best single route or a
premise-compatible combination of the best parts. Record the selected rationale, rejected routes,
failure conditions, and evidence needed to reconsider them. Do not count cosmetic variants as
distinct routes, and do not treat enumeration or council agreement as mathematical evidence.

Follow the current [research reader and verification contract](RESEARCH_READER_AND_VERIFICATION_CONTRACT.md).
This bounded extension superseded two retained-workflow wordings: explicit user pause in the
tool-lifecycle section and category-theoretic claims in the objects/morphisms section. The workflow
republication of 28 October 2026 applied both corrections to the workflow Markdown, TeX and PDF
under a new visual review; this extension grants no scientific or formal acceptance.

Scientific documents must state the exact research question, why it matters and the useful advance
sought. Before the first formula, provide a compact cited glossary and symbol key; define technical
terms, abbreviations and symbols needed for the argument before use. Use the standard terms of
[TERMINOLOGY.md](TERMINOLOGY.md) and explain local shorthand on first use. Republished
documents follow the same guidance so that a junior mathematician outside PID can follow them. Give each central equation's
local meanings, domains, index ranges, units and assumptions. Show physical-to-mathematical inputs
and outputs, include a recomputable worked example where useful, and distinguish pointwise,
averaged, empirical and population quantities. Report estimator, sampling, numerical, resource and
application bounds. Explain the actual AI role, selected strategy and nearest simpler alternatives;
report the strongest checked findings, their evidence and current application significance separately
from conditional future possibilities. Keep mechanical, semantic, formal, numerical, statistical,
visual and human evidence distinct. Cite primary sources for paper-defined and classical results;
mark project-defined derivations and novelty status.

Use ASD-STE100 Issue 9 when you write or change English text. Use its writing rules.
Select general words from its dictionary. Give the meaning of each mathematical term before the reader needs it.
After a change, compare each assumption and each conclusion with its source. Record the text that you examined. [ASD-STE100, Issue 9](https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf)

Preserve counterexamples, false positives,
unsuccessful routes and negative results with scope, rejection reasons and reopen conditions;
correct stale active claims without erasing their record.

Do not cite posts on social media, such as X (formerly Twitter), as sources. A post can be deleted
or edited after it is cited and can present an opinion as a fact, which biases readers and AI
agents and weakens scientific rigour. State the substance in your own words, say that it came
from a public post and when, cite the primary source if one exists, and neither link the post nor
name its author.

Before adopting an external research method, use the existing claim packet and route memo to state
the pid-rs problem it solves, map its premises to this context, identify broken premises and needed
adaptations, compare the simplest applicable alternative, and specify a falsifiable acceptance test.
Retain the rejection reason when it does not transfer. A source's benchmark, reviewer score or
different-domain success supplies no PID correctness, calibration, novelty or application credit.

Use the reader contract's selection and review accounting: report actual candidate pools,
test/judge reuse, allocation versus measured-use matching, named reviewers and lenses,
exposure, shared dependencies and disagreement dispositions. Counts alone grant no acceptance.

For every new or materially changed mathematical or statistical study, include a section named
**Rust implementation and computational cost** in the detailed Markdown and PDF, with a concise
summary in any overview. State the exact estimand and assumptions, current public Rust API and
feature gate, source route, and which parts are implemented, proposed or unavailable. Define the
input shape, row count, dimension, alphabet and occupied support; account for time and memory,
preprocessing, inference, training and resampling, resource limits, cancellation/failure behavior
and numerical assumptions. Explain intended offline or online use and approximation trade-offs.
Cite actual release measurements with their workload and environment, or explicitly state that
no timing is reported. Separate proof checking from estimator runtime. Keep code, method status,
examples and Markdown/PDF companions consistent; a formula or passing fixture does not establish
an implemented learner, formal refinement or real-time suitability. Use the
[Rust implementation and cost reference](RUST_IMPLEMENTATION_AND_COST.md) as the source-derived
engineering baseline; retain each study's own assumptions and costs.

For each changed publication surface, record one visual council pass through 20 named lenses:
hierarchy; typography; grid; spacing/rhythm; narrative order; motif provenance; motif coherence;
ornamental restraint; palette identity; pattern/data-semantic separation; color-redundant labels;
grayscale legibility; real-text searchability and logical extraction order; print fidelity; A4/PDF
profile and embedded fonts; link/action safety; deterministic reproduction; source/derived-asset
separation; portable repository-local dependencies; and normal-size plus high-resolution rendered
inspection. An applicability reason may replace a pass. A source-code palette check, page count,
render digest, or council judgment does not substitute for the other lenses.

The inert negative-archive and contextual rare-tail gates preserve exact rejected evidence and its
non-adoption boundary. Passing either gate grants no scientific, formal, implementation, or release
credit; do not route those payloads into executable or authority surfaces.
Keep repository prose and commit messages claim-centered and professional: describe the evidence,
correction, and remaining boundary without naming private review settings or personal evaluations.

A reviewer-derived source observation or candidate correction remains reviewer-derived until an
exact author- or publisher-confirmation artifact is recorded; neither a named reviewer nor repeated
agreement upgrades it. Treat every claim from another agent, model, or system as a hypothesis.
Independently read the exact primary-source/repository bytes, rerun the applicable checker and
hostile self-test in normal and optimized Python where provided, and inspect the outputs. Apply the
same rerun-and-inspect standard to your own claims; never inherit a reported green result.

### AI-assisted candidate/judge isolation and research-integrity controls (MANDATORY)

These controls apply prospectively to every research/scientific proof, numerical certificate,
estimator or algorithm implementation, benchmark, or model attempt opened after this policy
revision when it can change a scientific or public claim. They do not retroactively upgrade an
existing claim, proof, certificate, or review. Deterministic execution of an already-fixed
operational custody contract follows that contract's own pre-bound checker and receives no
scientific credit; do not relabel routine receipt generation as a scientific candidate attempt.

An output produced before its attempt is registered and its packet is sealed permanently loses
preregistered, selection-unbiased, and strict-confirmatory credit. Preserve it as retrospective
`exploratory` evidence; do not erase it. Naming it after selection does not repair the boundary, and
rerunning against the same exposed data or judge does not cure adaptive selection. A deterministic
formal or exact artifact may later receive only its separately checked predicate; empirical
promotion needs candidate-inaccessible confirmation or a declared selection-aware design.

- Before candidate access, seal a versioned task packet containing the exact claim or theorem,
  definitions, imports, permitted axioms and trust routes, source/toolchain identities, candidate
  write scope, acceptance predicate, resource budget, stopping rule, and selection rule. Publish
  only a permitted projection or commitment when the packet contains protected material. Any
  semantic or acceptance change starts a new revision; it does not repair the scored attempt.
- Restrict candidate writes to the declared payload. A fresh-checkout, pre-bound judge outside the
  candidate's authority must reject changes to the statement, definitions, imports, axiom policy,
  verifier, tests, fixtures, reference values, or trust surface, including undeclared `sorryAx`, new
  axioms/imports, unsafe/partial execution, code generation or external execution outside the
  packet, network/secret access outside the frozen allowlist, and toolchain drift. An unavailable,
  crashed, timed-out, or incomplete judge is not a pass.
- Give every attempt a durable minimum ledger entry: task revision, purpose/route, candidate and
  judge identity, terminal status, selection decision, reopen condition, and output identity or
  explicit omission. Retain full permitted inputs, decisive output/diff, verifier receipt, resource
  use, and known model/system/tool/context metadata for every promoted, adjudicating, or
  load-bearing failed/withdrawn attempt. Any valid unselected attempt that enters a best-of-$N$ or
  other selection decision is load-bearing: retain its decisive permitted output and verifier
  receipt. If that record is unavailable, mark the selection route incomplete and grant it no
  strict-selection credit. Record bounded omissions/redactions rather than claiming complete
  transcripts or deterministic hosted-model replay. Append corrections; never erase or relabel
  failures and unselected valid candidates.
- Model proposer/judge output remains advisory. A different prompt, session, role, model, vendor,
  file, or implementation is not by itself semantic, data, implementation, epistemic,
  institutional, or custody independence. Record the existing independence vector and require a
  separately scoped human disposition whenever human scientific review is claimed.
- A kernel proof establishes only the exact formal statement under its inventoried imports, axioms,
  kernel, and trust surface. Bind the proof term and its full statement to the named declaration.
  Check its transitive axioms and record what the stock replay actually sends to the kernel,
  including its treatment of axioms, unsafe and partial declarations. Record separately the
  trust used to load compiled imports and the trust used when rechecking declarations. Preserve
  the outcome of each previous verification predicate when a checker changes.
  A numerical certificate establishes only its declared finite
  arithmetic predicate and covered domain. Neither closes paper-to-definition correspondence,
  executable/binary64 refinement, estimator calibration or consistency, PID-functional identity,
  or an application edge. Apply these boundaries separately to every PID, estimator, evaluator,
  objective, law/support class, and downstream consumer.
- Candidate/judge write isolation is tamper resistance, not holdout isolation or scientific
  independence. Repeated judge feedback makes that route development evidence. Empirical packets
  must separate development, selection, and candidate-inaccessible confirmation routes unless a
  declared sequentially valid design permits reuse. A frozen campaign packet may govern multiple
  child attempts while its semantics, judge, budget, stopping rule, and selection rule remain
  unchanged; every child still gets a durable attempt ID, and any frozen-field change starts a new
  packet revision.

## Branch/worktree durability and closure (MANDATORY)

Read the [full preservation and integration procedure](MAINTAINER_REFERENCE.md#preservation-and-integration-procedure).
Protect other work. Retain the exact preimages of important alternatives
and failures. A temporary directory, local commit or verification branch
alone gives no durable publication credit. Before integration check
remote ancestry, the expected previous revision, authorized scope,
uncommitted files, concurrent writers, all relevant checks and the exact
candidate. After publication check the remote object and its own hosted
results. Retire only owned, idle, fully accounted work with a verified
successor. Keep personal paths in local records.

### Current exact-C12 terminal boundary

The current composite-lifecycle authority is
[`ksg-rev4-m1a-composite-v12-terminal-failure-2026-08-23.json`](audit/evidence/ksg-rev4-m1a-composite-v12-terminal-failure-2026-08-23.json),
SHA-256 `375bf287c73dea35c70d21c74be58e54fe17ae27b4c38ebd9cdf543c8beab47c`,
for exact C12 commit `01466e88b0550333c2718f1716289e9642e30dc6`. Its bounded operational
conclusion is `Q12 = false`; `R12 = permanently_unissued`; and
`L12 = not_adjudicated`. The last value is neither success nor failure. The failed attempt-1
repository-CI and dedicated-v12 terms make Q12 false for either Boolean value of L12. These are
operational lifecycle conclusions, not a judgment about the KSG theorem, estimator, or scientific
claim.

`just ksg-composite-v12` refuses replay. The only current repeatable route is
`just ksg-composite-v12-preservation`; it rechecks the immutable terminal record and hostile
controls in normal and optimized Python and grants zero new execution, qualification, hosted,
scientific, or publication credit. `just ksg-composite-v9` and `just ksg-composite-v11` also refuse
replay. A later repair cannot become an exact-C12 attempt-1 term, revive Q12, or issue R12. Any
future lifecycle must have a separately specified version, task boundary, and evidence contract.

### Historical composite lifecycle (not current operational guidance)

The detailed C3--C12 chronology, rejected candidates, exact failure observations, and zero-credit
boundaries live in dated evidence rather than in this operational guide. Start with the
[v3 impossibility record](audit/evidence/ksg-rev4-m1a-composite-v3-impossibility-2026-08-15.json),
[v4 process](audit/evidence/ksg-rev4-m1a-composite-v4-process-2026-08-15.md),
[v5](audit/evidence/ksg-rev4-m1a-composite-v5-boundary-2026-08-18.md),
[v6](audit/evidence/ksg-rev4-m1a-composite-v6-boundary-2026-08-18.md),
[v7](audit/evidence/ksg-rev4-m1a-composite-v7-boundary-2026-08-18.md),
[v8](audit/evidence/ksg-rev4-m1a-composite-v8-boundary-2026-08-19.md),
[v9](audit/evidence/ksg-rev4-m1a-composite-v9-boundary-2026-08-19.md),
[v11](audit/evidence/ksg-rev4-m1a-composite-v11-boundary-2026-08-23.md), and
[v12](audit/evidence/ksg-rev4-m1a-composite-v12-boundary-2026-08-23.md) records.
Imperative wording inside those historical contracts describes the rule that applied then; it is
not permission to execute, replay, merge, promote, or reuse their artifacts now. Use only the
exact-C12 refusal/preservation boundary above unless a separately reviewed lifecycle is added.

`AGENTS.md` is part of the exact current operational-wiring projection checked by the Lean freeze
gate. Since C12, that mutable projection is separate from the immutable historical `r14` receipt.
After operational text changes, freeze all bytes, rebind only the current operational-wiring
hashes, and pass the freeze checker and self-test under normal and optimized Python. Generate the
source-state manifest last. This rebind gives no Lean execution or replay credit. Never edit or
repin the preserved `r14` maps or receipt. A new replay requires a separate reviewed, versioned
route and a new receipt; do not reuse the one-shot `r14` generator.

Preserve Lean 4.32 receipts as immutable historical evidence: never rewrite an old observed run as
4.33, and never transfer a historical receipt to the current descendant. The most recent accepted
4.33 replay receipt is
`audit/evidence/lean-4.33.0-darwin-aarch64-current-project-replay-2026-08-19-r14.json`;
the 11 August, unsuffixed 12 August, finalized `r2`, finalized `r3`, finalized `r4`, finalized `r5`,
finalized `r6`, finalized `r7`, finalized `r8`, finalized `r9`, finalized `r10`, finalized `r11`,
finalized `r12`, and finalized `r13` receipts are exact-hash-bound prior replays. Here `r14` is the
fourteenth accepted slot in the sequence beginning 12 August. Counting the separate 11 August
historical receipt, it is the fifteenth receipt in the accepted/historical lineage. Rejected
same-slot artifacts are additional zero-credit documents; no total count of every generated
receipt is claimed. The suffix does not denote a calendar date, schema, theorem, review, assurance
tier, or independence revision. The `r14` route receives execution credit only for its exact bound
command and source state when that receipt exists and validates. Current operational-wiring checks
do not extend that credit to changed operational bytes.

## Checks before integration

Use the command catalog in the reference. Select the applicable checks from the changed paths, causal
dependencies, current claim packet, and release state. Record that scope before execution. The
catalog includes historical NO-GO results, refusal commands, and ordered replay phases. Do not run
it as one all-green queue or reopen a closed attempt. A command's presence does not change its
current authority or expected result.

For Rust or API changes, the practical matrix remains mandatory: stable workspace tests;
no-default-feature, parallel, all-feature, and release tests; formatting; all-target Clippy; the
listed rustdoc and docs.rs checks; examples and run-log replay; software-identity and API/package
checks; and applicable binding tests. Keep the declared dependency-policy preflight and check.
For publication changes, run the affected complete exact PDF checks and their self-tests, all
required normal and optimized modes, the full formal-PDF-set check, and publication-link checks.
Also run the milestone's causal, source-consistency, and package gates. Applicable failures remain
failures; do not lower scientific thresholds or remove a check to complete the milestone.

Local `just deny` and `just certified-sxpid` require exactly cargo-deny 0.20.2 and run the shared
version preflight plus its hostile self-test before their policy command. A raw `cargo deny`
invocation bypasses that repository preflight. The exact version-output check detects the known
0.19/0.20 command-grammar split; it does not authenticate the binary or atomically bind the later
process.

Use the [commands and their scope](MAINTAINER_REFERENCE.md#build--test--lint-mirror-ci) and [current evidence checks](MAINTAINER_REFERENCE.md#evidence-routes).

- **Trace the effects of an error.** Record the first wrong step and every result
  that used it. Review dependent statements, evidence readers, code, tests,
  diagrams, calculations, publications and working instructions. Recheck each
  affected conclusion with corrected inputs. Preserve the earlier outcome,
  explain the change and list what remains open. Test the complete positive
  case and make each negative case fail for its stated reason. For the
  [108-position count report](audit/formal/sxpid3-count-intervals/README.md),
  run the reader tests, matrix comparison, graph comparison and both complete
  Lean replays. For the [six declarations on exact means](audit/formal/sxpid3-decoded-real-means/README.md),
  require each named type, term and negative diagnostic in both modes. Keep the
  original observer as historical source. A reader test cannot discharge a proof
  obligation. For report builds, check the selected executables and registrations
  before launch. Inspect the new records, streams and files after execution.
  An inert control, a count or a zero exit alone gives no execution credit.

## Before you push

When a change affects a result, method, limitation, or linked report described in the root README,
update that entry in the same change. Check its number, method identity, source revision, and link
against the files that will be published. Keep the [reading index](READING_INDEX.md)
paired with the declared report sources. For the two current guides
edit the [results input](audit/formal/latex/mathematical-results-guide-current/print.md.in)
or [foundations input](audit/formal/latex/mathematical-foundations/print.md.in).
Keep the September and November inputs at their original bytes. Follow
the [reproduction steps](reading/reproduction.md) for all formats.
Preserve existing links when splitting a long guide. Compare the equations
and figures in each rendered chapter with the corresponding print pages.
A link can resolve while a hosting service omits the body of the file.
Check both themes. Every new figure needs a caption, a large view that
opens from the caption and a reproducible drawing with the source data.
Test the source and zoom destinations against the same figure.
Pair README figures in `<picture>` light and dark SVGs with subtle hairline borders and no thick left-side vertical accent bars. Keep the `assets/zoom.svg` zoom button aligned and verify with `python3 -I -S -B scripts/render-dark-readme-figures.py --check` and `python3 -I -S -B scripts/reader_pages.py --check`.
Use the warm parchment light palette (`#F7F3E9` canvas, `#FCFBF7` card, `#EFE9DB` surface, `#D2E0E2` rule, `#2C3E50` ink, `#1F3F60`/`#1F6968`/`#916400`/`#743E37`/`#187052` accents) and the midnight sapphire dark palette (`#0D1826` canvas, `#142336` card, `#1B2E43` surface, `#2C435D` rule, `#FAF8F2` ink, `#6FA8DC`/`#4EC6C2`/`#E5BA48`/`#E0867B`/`#4BD19E` accents).
Even a web-only link can change a source-derived PDF identifier.
Rebuild dependent reports. Reopen each altered test file and check
the intended change before claiming a successful rejection.
See the [identifier controls](audit/evidence/web-and-print-2026-12-27.md#a-pdf-can-look-correct-after-its-source-changes).
State which records remain historical and link to their corrected versions. A report, claim, executable, study or
entry point can be missing even when every existing link resolves. Stage both
guides and the affected paths. Run the [guide and example checks](scripts/README.md#reader-guide).
For release-specific commands test the actual release. For current examples
build the current checkout. A shared version string cannot identify those bytes.
For every change to a mathematical statement, bound, study, formal record or report,
check the [count table](README.md#what-the-counts-mean) and [scope](audit/research/result-map/README.md#how-to-count-the-results).
Update the topic register, both guides, maps and checks together. Recount each
label from the source in both Python modes with [the count check](audit/research/result-map/counts.py).
A project derivation may repeat a known result. A theorem can include several
bounds. Explain the counting rule. Explain whether a count covers a selection,
a complete set of files, occurrences on paper or distinct statements with a
specified meaning. When showing project derivations and prior work, show
their overlap and every remaining entry. Never count examples, failed
attempts or copies of a proof as separate confirmed results. Keep formal dependencies, solver obligations,
statements and reports separate. Repeat the affected proofs and negative tests.
Use the [line register](audit/research/result-map/LEAN.md) to find the formal
declaration. Compare its actual hypotheses and conclusion with the
statement in the source and in the PDF. For the [supplementary proof
replays](audit/research/symmetric-response/README.md#repeat-the-checks),
keep the fixed formula, analytic proof, decisions and executable checks
separate. A read-only count cannot stand in for a kernel run.
Run the [root Rust examples](scripts/check-reader-rust.py) in both Python modes.
Use Cargo's artifact messages for separately compiled clients. The library
can be in one directory and its dependencies in several others. A hard-coded
intermediate directory failed on Rust 1.100.1. Test the original client with
a fresh build, the locked dependencies and the intended features.
For [placement](audit/evidence/placement-and-editions-2026-12-21.md), check the same target before
subtracting information values. Distinguish sufficient conditions from necessary ones.
Compare the printed labels and passages with the source after the final reference pass.
Verify all figure values and labels against the data, including units, loss,
sample selection, missing classes and denominators. A digest only binds bytes.

When editing the scripts guide, also check the [reviewed documentation](scripts/check-certified-sxpid2-claim.py).
Review the changed text. Run that check and its self-test in both modes.
Update current hashes in dependency order. Keep the historical ones fixed.
After freezing the operational files, review any changed inputs of the
[current guide profile](audit/formal/latex/mathematical-results-guide-current/edition.json).
Check the exact changed sources and their effects. Keep earlier receipts.
Keep the [reader](scripts/current_guide.py) outside that profile to avoid a
circular digest. Reconcile its expected counts and digest after review.
Check the current file tables in each publication note against the actual files.
Record earlier identities with their revision. A design change can alter the
coordinates of words, the PDF objects and source identifiers. Read the
[installed reports](scripts/check-native-report-observations.py) before
registration. Rebuild every affected report after all shared inputs are final.
Run both checks of the [current guide](scripts/README.md#reader-guide) before
emitting the source state. The profile includes operational files as well as
printed content. A passing source-state check alone can miss a stale guide.

Complete one coherent milestone and run its applicable causal, source-consistency, package, and
scientific gates. Use the mandatory Rust/API and publication checks stated above when those
surfaces change. Record exact inputs, commands, results, and remaining obligations. Keep expected
diagnostic NO-GO results and lifecycle refusals separate from passing checks. Do not omit a failing
applicable gate or reinterpret a closed failure as permission to proceed.

Reconcile the changed code, proofs, claims, and publications. Update `CHANGELOG.md` under
`[Unreleased]` for the accepted change, keep the commit small and unsigned, and push under the
established authorization. Verify the pushed object and required hosted workflows at its exact
SHA before advancing main. Then follow the ancestry, lease, preservation, and exact-mainline
hosted-check procedure above. A side-branch preflight does not satisfy the mainline evidence gate.
Update the handoff with the result and remaining work.

For security issues, follow `SECURITY.md` and do not open a public issue. See `CONTRIBUTING.md`
for the full contributor guide.
