# Which destination fields can the analyst omit?

29 December 2026. A retrospective annex to the command study.
The question arose after the logs, the work on shortening rows and a review
of the routes. The main example and first commands were already known.
New checks apply to retained data. No claim to prospective testing,
scientific priority, field frequency or independent test data.

## Fix the question and the decision first

Use all ten 64-step plans in each of two simulator builds from
[the original study packet](packet.json) and its [observations](observations.json).
The observation is one named destination in one world at one step
of one run. The value to recover is the requested acceleration along
its selected axis after the ordered sums and limits. It precedes
the response of the simulated body. Use the signed integer number
of millimetres per second squared. No tolerance on equality. In
each build tabulate both `wrist` fields, then both `elbow` fields
and then all destinations including `lift`. Report groups, destinations
and commands separately. Do not combine counts from the two builds.

Assume that the analyst has a correct complete table. For each of its
destination queries the program must look up a single request using
only the retained key. Keep the run and step fixed. Keep the part
name and compare these choices of further fields.

1. Keep the world. In the fixed plan this should always work.
2. Keep the drone name instead. The drones have different names in
   this plan. Recheck uniqueness before transferring the conclusion.
3. Drop both fields. The names `wrist` and `elbow` repeat. Compare
   all commands within each key, count conflicts and identify the
   earliest disagreement in run 00. Equal actions can conceal a
   destination error.
4. Instead use the drone and axis in the plan as the destination
   within these recordings. Check that the aliasing disappears.
5. For comparison use the axis and part alone. An axis can recur
   in two worlds. Test its effect directly.

Give each query unit weight. Count a wrong answer as one error.
Optimise a separate lookup for each set of keys on this same table,
using the smaller signed request at a tie. Give the best error count
and the number of requests a reader must decline when it requires
certainty. Compare this with the number of key collisions independent
of the command. No unrecorded world may enter through row order,
a filename or a hidden state. This is a question about retained
fields only. It is not a classification of a live transmission.
The numerical answer is not a probability on future commands.

## What to verify

Derive the possible duplicate keys from the fixed plan at CREBAIN
`89ef72fe93ef155a39794dee6f580e0a23848308`. Compare with
the actual commands in both sets of recordings. Reproduce the
projection from the five spike series in every pinned run in
pid-rs `c03972a37d57e4793e75eb251c0c9c32673d981b`. Check the
step boundary, source order, individual counts, population counts,
route order, signs, units, clipping after each addition, both world
destinations and all unused axes. Compare against a separately
implemented check from physical indices at the destination, without
the routing interpreter. Sort equal-key blocks for one calculation,
then compare unordered pairs in a second. For each empirical error,
compare the denominator, false acceptance and abstention counts.
Retain the exact version and plan in each comparison. Identify
repetitions that cannot serve as additional evidence.

Use the supplied compressed or plain text projections and original
journals from the named executions. A missing input is a failure of
that check. No new simulator runs are necessary to verify the retained
table. Check the change of a destination, count, event time near a
boundary, axis, sign, run order, tick, step total, duplicate name,
tie, saturated contribution, loss and denominator. Require a positive
case and rejection for the intended reason in normal and optimized
Python. Verify that every highlighted number can be obtained from
the inputs. Examine light and dark drawings, the printed graphic,
the source and the caption. Preserve unsuccessful checks.

## Scope of the review

Use the Python standard library. No network or new packages at run
time. Stop after ten minutes per mode or the first missing input
or failed comparison. Only public study code, projections, drawings,
checks and publication records may change. The advisory review, code
and checker use common source material. No isolated referee, independent
new recordings or review by a human is claimed. This calculation uses
the existing test for recoverability under a fixed projection and
ordinary counting. It does not extend the earlier kernel checks, add
a PID estimator or require a change to the wire format.
