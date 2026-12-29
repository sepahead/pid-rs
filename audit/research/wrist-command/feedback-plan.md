# Does feedback from one simulation change the request in the other?

Design of 29 December 2026. Project experiment. The [first study](packet.json)
and [complete observations](observations.json) are public. The paired schedules,
their outcomes with both links present and their first few requests were
available before this question. The test reuses them. It has no new holdout,
no isolated judge and no prospective or independent replication claim.
See [the question about destination names](WORLDS.md) separately.

## Choose a test

A common controller can send commands to two bodies without either body
affecting the other. We need an intervention to separate a common input from
a change passed back through the controller. A second question is whether
the commands we keep for analysis would identify the intervention.

| Option | Assumption, cost, failure and what would justify it |
|---|---|
| Keep the route description | Enough to show a possible path. No execution. Cannot establish an effect. Use for an interface inventory. |
| Inspect correlations between worlds | Cheap to count. The same drive cell can affect both. Use as a description only. |
| Calculate ordinary mutual information | The joint distribution must be specified. Direct counts suffice for distinctions on a finite set of cases. No causal inference. |
| Calculate the published matching probabilities | Matching at least one group of fields can pool different interventions. Estimating the probability is a different task. |
| Use a fitted classifier | Requires a split by independent starts and a reason to extrapolate. There are ten selected inputs here. |
| Predict from a learned model | Requires training data and a model-error test. Not needed when all four reference runs are feasible. |
| Change only the command in an existing record | Low cost. Would leave the subsequent feedback inconsistent. Useful to test a file reader. |
| Remove both returns at once | Two settings suffice to find an overall difference but can hide cancellation. |
| Remove one return from the existing system | Three settings isolate each link only when the other is on. |
| Remove both and then restore each separately | Three settings show isolated effects only. A second active return might change them. |
| Run all four settings and keep the complete plan | Four runs per input. Compares each link with its other input held fixed. Use this test. |
| Also compare the command records without the plan | Sort four records per schedule and ask which agree. Exact for these cases. No field prevalence claim. |

## Fixed inputs and controls

Use pid-rs `c03972a37d57e4793e75eb251c0c9c32673d981b` and the
[repeat environment](repeat.json). The SHA-256 values of [the parent](packet.json),
[the driver](runs.py), the reference observations and the repeat plan are
`ace0a8979257e9ef56fb73267b06208888b9fcae1c7f2eacd8d12bae20cf8cda`,
`4c2935cc14b21c020ddd3969eec4a776011b6c0c7b70e0201f6273c670606903`,
`311e6cbcb83478faee1050baa56e8e155e71eb3472faa762d136836af02cb0ce` and
`710859e6992a5c557febcc79ae27bd99d2c2edd3760bc4116a5c4adca965748f`.
Keep the pinned body, route plan, local pipes, Python versions, simulator
builds, event windows, feedback, step length, upper and lower limits, order
of additions and initial positions. One thread per neural simulator.
Use each of the ten initial current vectors in the paired design exactly
once per setting per release. Each schedule comprises 64 commands at 20 ms
intervals. Each includes all three drones and both neural kernels.
The only change to each matched plan is the return or returns set to
`null` before starting. Start a new simulation in each case.

1. Both returns active (the prior plan).
2. East return disabled. The two drive cells receive zero adjustment.
3. West return disabled. The brake cells and the trim cell receive zero adjustment.
4. Both disabled.

Record the version, input index and both switches. Keep the requested
accelerations, all event times in the readable windows, returned velocities
and current corrections. Keep the journals for local replay. Check
the exact same step and run totals. Require complete closed recordings,
replay and a scalar recalculation of every request. Check that the first
step is identical across all four settings. Every disabled input must be
zero throughout. With both returns present require all stored spike times,
corrections and count rows of the earlier study. With one return absent
the corresponding kernel must match the open-loop run throughout. Check
that a link changes neither counts nor commands before its adjustment can
act. Recompute the adjustment from the prior observation. Use both simulator
releases separately. Report any difference. A discrepancy under a check
stops promotion. Keep the failed attempt.

## What to count

Primary question for each direction, with the other return present.
Does disabling this return change at least one requested acceleration in
the **other** world? Compare the full named vector for that destination
world at each step. Require at least one such difference to answer yes.
Repeat with the other return absent. Show both results and the differences
per schedule, including zero cases. Report numbers of affected schedules,
the fraction of differing steps using all 640 matched steps in each setting
pair and the mean of the ten step counts. Report the first changed
adjustment, cell counts and request for one earliest observed effect
per direction, breaking ties by schedule index. Check how a changed spike
can fail to change a count or a command. Compare addresses as well as values.
No inference from elapsed time or number of differing steps to a reward,
effect in real hardware, learning, efficiency or dependence in a population.

For the identification question keep the input schedule and the order,
step, axes and destination of each request. Conceal filenames, identifiers,
mode, plan, metadata, feedback, other measurements and any ordering
between runs. Take one whole history in a fixed build as the query. A
history is the sequence of requested accelerations from step one through
the chosen step. Use steps 1 and 64 and report the first step of separation
where possible. Compare east histories, west histories and the two together.
Ask for both switches. Compare with keeping the two explicit settings. Use
all four settings at equal weight within each schedule and all ten schedules
at equal weight. Tabulate the number of different histories, the fewest
forced errors (choose the first setting above on ties) and the minimum
refusals for certainty. Record a pair of different settings with identical
records if one exists. Compare grouping with all six pair comparisons.
The design uses the existing criterion of a unique answer per retained
record. No partial information decomposition or posterior over real faults
is needed.

## Execution and retention

Use the parent permissions, local test binaries and standard library.
No change to the original simulator, recordings or network protocol.
Permitted changes are the separate analysis, logs, tests, figures and
publications. Run the fixed 80 simulations in the order above within each
schedule, ten schedules in input order per release, 3.10 then 3.11.
Stop on the first failure or after two hours. Recheck all 80 recordings
under normal and optimized Python. Limit replay to one hour per mode.
Check altered plans, timestamps, roster, adjustments, counts, destinations,
clipping and totals with explicit failures. Recount derived results by
a second route. Preserve the observed data even if the answer is no.
Record what was executed, deviations, diagnostic failures, versions and
limitations separately. The same project proposed, implemented and read
the tests. No proof of simulator correctness, measurement on a vehicle,
independent selection, human adjudication or scientific priority.
