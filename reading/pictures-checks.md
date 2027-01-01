[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)

# How do checks depend on each other?

An obligation is a step a result requires. The first four diagrams describe the workflow. In the last four, C with a number denotes an earlier revision and R with that number a record that could be issued only after its checks. The [handoff](../SESSION_HANDOFF.md) records the final failure.

An **input** is a reading. The **target** is the quantity to predict. Partial information decomposition (PID) separates information into contributions from groups of inputs. Here **MGW** names the categorical shared exclusions of [Makkeh, Gutknecht and Wibral](https://arxiv.org/abs/2002.03356v5). Match every input in at least one group. Count each matching case once. A **nat** uses natural logarithms. A **bit** as an information unit uses logarithms to base two. A **signed atom** is an individual contribution that may be negative. For an example see [one calculation in four cases](start.md).

## What does each check cover?

![Compare the written claim, formal statement, program and actual use. A proof can check its formal statement while an error in the translation remains.](../assets/figures/four-object-assurance-chain.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/four-object-assurance-chain.png) Compare the written claim, formal statement, program and actual use. A proof can check its formal statement while an error in the translation remains. [Original figure](../audit/formal/latex/figures/mathematical-workflow/four-object-assurance-chain.svg) · [Read the study](../MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md)

## Can separate checks share one error?

![A test oracle gives the expected answer. Here the five sets of tests all use one rule C. This shared dependence is the shared cut in the diagram. A pass means agreement with C. If C is wrong, a test may still detect the error. All five can miss it if the program makes the same mistake. The lower route still needs a check for shared assumptions.](../assets/figures/shared-oracle-correlated-routes.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/shared-oracle-correlated-routes.png) A test oracle gives the expected answer. Here the five sets of tests all use one rule C. This shared dependence is the shared cut in the diagram. A pass means agreement with C. If C is wrong, a test may still detect the error. All five can miss it if the program makes the same mistake. The lower route still needs a check for shared assumptions. [Original figure](../audit/formal/latex/figures/mathematical-workflow/shared-oracle-correlated-routes.svg) · [Read the study](../MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md)

## Which failed step blocks a conclusion?

![Some conclusions require all inputs. Others have alternative sufficient inputs. Look for the smallest sets of failures under inclusion that break every available argument.](../assets/figures/obligation-dag-minimal-cuts.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/obligation-dag-minimal-cuts.png) Some conclusions require all inputs. Others have alternative sufficient inputs. Look for the smallest sets of failures under inclusion that break every available argument. [Original figure](../audit/formal/latex/figures/mathematical-workflow/obligation-dag-minimal-cuts.svg) · [Read the study](../MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md)

## What happens after a correction?

![Each arrow in the top row goes from an input to a step that needs it. Here the check for the meaning of the result changed. The rule for acceptance and the publication now need review. The return arrows below show when to reopen the question. A new success leaves the earlier outcome on record. Other claims need review if they share the changed premise.](../assets/figures/invalidation-publication-state-machine.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/invalidation-publication-state-machine.png) Each arrow in the top row goes from an input to a step that needs it. Here the check for the meaning of the result changed. The rule for acceptance and the publication now need review. The return arrows below show when to reopen the question. A new success leaves the earlier outcome on record. Other claims need review if they share the changed premise. [Original figure](../audit/formal/latex/figures/mathematical-workflow/invalidation-publication-state-machine.svg) · [Read the study](../MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md)

## How an earlier check avoided a circular dependency

![Historical procedure. The diagram distinguishes the revision to check from the subsequent record of its check. See the current handoff for the final outcome.](../assets/figures/c4-r4-acyclic-custody.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/c4-r4-acyclic-custody.png) Historical procedure. The diagram distinguishes the revision to check from the subsequent record of its check. See the current handoff for the final outcome. [Original figure](../audit/formal/latex/figures/ksg-m1a-composite-v4-process/c4-r4-acyclic-custody.svg) · [Read the study](../audit/evidence/ksg-m1a-composite-v4-process-visual-receipt-2026-08-17.md)

## An earlier check failed

![Historical procedure. A later procedure cannot issue the missing record for its predecessor. See the current handoff for the final outcome.](../assets/figures/c4-failure-c5-r5.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/c4-failure-c5-r5.png) Historical procedure. A later procedure cannot issue the missing record for its predecessor. See the current handoff for the final outcome. [Original figure](../audit/formal/latex/figures/ksg-m1a-composite-v5-boundary/c4-failure-c5-r5.svg) · [Read the study](../audit/evidence/ksg-rev4-m1a-composite-v5-boundary-visual-receipt-2026-08-18.md)

## A comparison between two toolchains failed

![Historical procedure. The next procedure changed how the outputs were matched. Its result has to be judged separately. See the current handoff for the final outcome.](../assets/figures/c5-failure-c6-r6.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/c5-failure-c6-r6.png) Historical procedure. The next procedure changed how the outputs were matched. Its result has to be judged separately. See the current handoff for the final outcome. [Original figure](../audit/formal/latex/figures/ksg-m1a-composite-v6-boundary/c5-failure-c6-r6.svg) · [Read the study](../audit/evidence/ksg-rev4-m1a-composite-v6-boundary-visual-receipt-2026-08-18.md)

## Two operational failures

![Historical procedure. The proposed repair addressed two defects. Neither was a counterexample to the mathematical statement. See the current handoff for the final outcome.](../assets/figures/c6-failure-c7-r7.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/c6-failure-c7-r7.png) Historical procedure. The proposed repair addressed two defects. Neither was a counterexample to the mathematical statement. See the current handoff for the final outcome. [Original figure](../audit/formal/latex/figures/ksg-m1a-composite-v7-boundary/c6-failure-c7-r7.svg) · [Read the study](../audit/evidence/ksg-rev4-m1a-composite-v7-boundary-visual-receipt-2026-08-18.md)

[All figures](figures.md) · [Results and definitions](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md)
