# Can we train a controller by bounding how often it disagrees with a teacher?

Sepehr Mahmoudian · 27 December 2026 · Study 1, revised 28 December 2026 before fitting. Cite the exact project commit and the [software](../../../CITATION.cff).

## Decision and status

Choose a rule that turns simulated spikes into one of three actions.
A device may assign its three output symbols to the three actions once, before use.
The assignment must be one-to-one. Can a guarantee about partitions help select the rule?
Also test the rule when its commands change the next observation.

This is an exploratory, deterministic study. The inputs are public.
I chose this question after seeing the earlier mathematical results and examples of these simulators.
The simulation settings and comparisons below precede the new fits. The [revision record](revision.json) identifies the first design, the corrections and the checks to apply.
They do not give a hidden test, independent data, independent custody or a claim of priority.
The earlier robot, sensor and neural comparisons are separate.
No controller can operate hardware here. This study trains a readout, the rule after the neurons.
It does not train the neurons, learn synapses, reproduce biological learning or validate a drone.

## Definitions and source

- A spike is a simulated neuron firing. A population here contains one neuron.
  The implementation uses the [Engram model contract](https://github.com/sepahead/Paper2Brain/blob/a54cf5c52a4fb37fd046fc7c93c2e5f55ed22e06/packages/ncp2-nest/README.md).
- A symbol is an element of the ordered alphabet `−1, 0, +1`. A permutation uses each output once.
  A partition groups observations that have the same symbol.
- The teacher is a rule that supplies the desired action for each available observation.
  It is a reference for imitation. It need not give optimal position control.
- Partial information decomposition (PID) assigns parts of information to combinations of sources.
  For finite categories use [Makkeh, Gutknecht and Wibral, equations 6–8, 13 and 15 and Appendix A](https://arxiv.org/abs/2002.03356v5).
  The informative part depends on the source events. The signed difference also depends on the target.
  The sources here are the readout symbol and the teacher symbol. They are **not** the two spike features.
  If a target is needed, copy the pair of symbols. A constant target gives the same informative parts and zero signed terms.
- [Project statement G2](../partition-agreement/README.md) bounds disagreement after the best change of names.
  This study proposes to minimize that upper bound during fitting.
  The inequality supplies a guarantee on one table. It supplies no training theorem or guarantee on new runs.

Use one table of counts for each possible readout.
The row is its symbol. The column is the teacher symbol.
Let $n>0$ count available commands. For each occupied cell let $c$ be its count.
Let $a$ and $b$ count its row and column. The union count is $u=a+b-c$.
Let $D$ be the sum of the two average informative unique terms.
Let $V$ be the sum of the two conditional entropies and $I$ the mutual information.
Use natural logarithms and nats. Sum over occupied cells only.

$$
 D=\frac{1}{n}\sum c\ln\frac{u^2}{ab},\qquad
 V=\frac{1}{n}\sum c\ln\frac{ab}{c^2},\qquad
 I=\frac{1}{n}\sum c\ln\frac{nc}{ab}.
$$

The informative unique terms in one cell are $\ln(u/a)$ and $\ln(u/b)$.
G2 gives $E\ln 4\le nD\le nV$, where $E$ is the fewest disagreements over the six permutations.
Unused rows or columns have zero weight. Any partial matching extends to a permutation of this equal-size alphabet.
The full table already gives $E$ exactly. A simpler bound is $\lfloor 2n/3\rfloor$.
Each cell matches in two of the six permutations, so at least one permutation matches at least a third of all cases.

Use integer products. For example $P=\exp(nD)=\prod(u^2/(ab))^c$.
Compare the fractions by cross multiplication. For a bound of $k$ errors before the simple cap, require
$4^k\le P<4^{k+1}$. Record the cap and the uncapped result.
Minimize the unrounded objective. Report ties after the bound is rounded down separately.

Two adverse cases are fixed before fitting. First take six abstract cases.
The second feature is zero and the first feature is either −1 or +1.
Against teacher labels −1 and +1, the two count rows are (2,1) and (1,2).
Every allowed rule separates the rows or is constant.
A constant gives $D=\ln 2$ and three errors.
A split gives $D=(2\ln(16/9)+\ln(25/9))/3=\ln(6400/729)/3$ and two errors.
Since $6400>8\times729$, minimizing $D$ selects the worse rule. Both integer bounds are three.
Second, reverse the teacher signs between two balanced tables with no zero labels.
Both give $D=0$, but the identity learned on the first table gets every second-table case wrong.
These constructed tables need not occur in the simulator.

A separate review proposed a third, stronger adverse table before the fit. Use the same feature inputs and the two rows (2,1) and (2,5). The teacher totals are four and six. A constant symbol gives four errors. Splitting gives three. For the constant, $P=10^{10}/(4^4 6^6)=9765625/11664$. For the split, the union counts in row order are 5, 8, 9 and 8. Therefore
$$
P=(25/12)^2(64/18)(81/28)^2(64/42)^5=2621440000/2470629.
$$
The first fraction lies between $4^4$ and $4^5$. The second lies between $4^5$ and $4^6$. The simple cap is six. Even the smaller **integer** bound can select a rule with more errors. This comparison tests a limitation of optimizing the bound. It leaves the bound itself intact.

## Observations and interventions

Use the [CREBAIN simulated body](https://github.com/sepahead/crebain/blob/89ef72fe93ef155a39794dee6f580e0a23848308/docs/NATIVE_NCP_SIMULATION.md).
One episode starts one body, one controller and one fresh NEST kernel in an Engram subprocess.
Use the Neuro-Cybernetic Protocol (NCP) version 2.0, release candidate 8, for all three exchanges.
No simulated time elapses in the body while computing its next action.
Use 300 steps of 20 milliseconds. At decision number $t$ from 1 to 300, use the observation after step $t-1$.
Step zero is preparation. Apply the command over step $t$. Score the physical state at the end of that step.
This timing convention supplies no latency measurement.

Set north to zero and height to ten metres. These two components have zero velocity, zero acceleration and fixed targets.
The east target is zero. Specify the initial east position in metres and the initial east velocity in metres per second.

| Set | Initial east positions | Initial east velocities | Use every combination |
|---|---|---|---|
| Fit | −6, −2, 2, 6 | −1, 0, 1 | 12 starts |
| Evaluate | −8, −4, −1, 1, 4, 8 | −0.5, 0.5 | 12 starts per condition |

Use a declared visual variance of 0.01 square metres on each axis. No offset or sampled sensor noise.
Each available visual measurement includes the simulated velocity as well as position. An ordinary Kalman filter correction uses position. Initializing a track uses **both** exact values. This happens at the start and again after deletion. The initial velocity variance is 400 square metres per square second, although the initial velocity supplied is exact. The visual variance sets a filter weight. See [measurement construction](https://github.com/sepahead/crebain/blob/89ef72fe93ef155a39794dee6f580e0a23848308/src-tauri/crates/managed-simulation/src/simulation.rs#L1121-L1133), [ordinary correction](https://github.com/sepahead/crebain/blob/89ef72fe93ef155a39794dee6f580e0a23848308/src-tauri/src/sensor_fusion.rs#L3575-L3579) and [track initialization](https://github.com/sepahead/crebain/blob/89ef72fe93ef155a39794dee6f580e0a23848308/src-tauri/src/sensor_fusion.rs#L3781-L3805).
Use only the reported position and velocity, including tentative estimates. Keep other fields out of the learned inputs.
Never use simulator truth, identifiers, digests, the input filename or future rows for the learned rule.

Training and the primary test use uninterrupted observations. Two further comparisons use the same test starts.

1. Withhold sensor reports at body steps 40–49, 110–119 and 180–189 inclusive.
   The controller must skip decisions 41–50, 111–120 and 181–190.
   A surviving prediction is hidden. Check deletion on the fifth miss and birth on the next admitted measurement after each block.
   A new track can have the same external label. Check estimate availability, exact initial position and velocity and the missing innovation (measurement minus predicted position) at track creation. Check the internal track number on the next accepted update. Its absence alone cannot identify track creation. Record velocity errors on the last available estimate before each gap and on the first new one. There is no velocity estimate just before the new track starts.
2. Keep the sensor available to the filter. Deliver the unaltered message to the controller. Withhold these observations inside the controller, before any policy uses them.
   This distinguishes the effect of withholding input from the combined effect of missing observations and restarting tracks.
   A restart provides an exact velocity again at steps 50, 120 and 190. The controller can use it one decision later. Subsequent trajectories can differ. A benefit cannot be attributed to deletion alone.

On a skip, deliver zero current, keep neural state and force zero command independently of the readout.
A zero current can still produce a report of prior spikes.
Zero acceleration preserves velocity. It does not stop the body.
Count skipped decisions separately. Include them in physical loss. Exclude them from imitation scores.
Do not discard other rows, failed starts or extreme errors.

## Teacher, encoder and fitting

Let $e$ be the east target minus reported position in metres and $v$ reported east velocity in metres per second.
The proportional gain is one per second squared. The derivative gain is two per second.
The desired acceleration in metres per second squared has numerical value $s=e-2v$ in these units.
Choose teacher symbol −1 if $s<-1$, +1 if $s>1$, and zero otherwise. Ties give zero.
Multiply a symbol by two to obtain an acceleration in metres per second squared.

Use eight uncoupled `iaf_psc_alpha` neurons. For each pair $(B,K)$ in (600,180), (1000,350), use four currents.
In order they are $B+Ke$, $B-Ke$, $B-2Kv$, $B+2Kv$, clipped separately to 0 through 2,500 picoamperes.
Here $B$ is a current in picoamperes. $K$ scales the numerical position in metres.
The velocity coefficient $2K$ scales the numerical velocity in metres per second.
Use Engram's fixed parameters, 100 microsecond grid, one thread and seed 42. There are no random inputs.
The first count interval is (0,19] milliseconds. The next is (19,39]. Continue to (5979,5999] milliseconds.
The final millisecond remains unread. State carries across steps. This is not a memoryless encoding.

At both current scales subtract the second count from the first and the fourth from the third.
Let $p$ be the sum of the position differences and $q$ the sum of the velocity differences.
For nonnegative coprime integers $i,j$ from 0 to 4, form $z=ip+jq$.
Use each integer threshold $h$ from 0 to $6\max(i,j)$ inclusive.
Return the sign of $z$ if $|z|>h$. Return zero otherwise.
Include the constant zero setting first. Order the rest by $(i+j,i,j,h)$.
There are 224 settings and 1,344 setting and permutation pairs.
A tie between settings selects the first. For the best permutation of a setting prefer the identity on a tie.
Then use lexicographic order of the three outputs for inputs −1, 0, +1.

Run the quantized teacher on all training starts. Fit on exactly its available observations with equal row weights.
For each setting select the minimum-error permutation.
Select four rules by minimizing $D$, minimizing $V$, maximizing $I$ and minimizing $E$, respectively.
Record every tied setting, optimal permutation count, distinct outputs on observed keys and ties on the integer bound.
Freeze all rules before starting the evaluation episodes. Do not select again after seeing their results.

For the other comparisons use the following rules.

- Minimize training errors over settings with an unrestricted choice of action for each symbol.
  For each observed symbol use the most frequent teacher action. Actions can now coincide.
- Apply the same majority rule directly to the observed $(p,q)$ pairs. Separately use all eight counts as a key.
  For all majority rules use the overall modal action for an unseen key. Resolve count ties in order 0, −1, +1.
- Use the sign of $p+q$ with ties to zero, the training mode alone and constant zero.
- Use the quantized teacher itself. Also use its continuous acceleration clipped to [−2,2].
  The continuous controller has no categorical imitation score. It uses more input and output precision.
- Use a controller with the same initial reported position and velocity that predicts motion using its own previous commands.
  Quantize the predicted proportional and derivative command with the teacher thresholds.
  Keep the same forced skips. Advance the estimate with its own commands, including zero on a skip. Do this even on the teacher-driven recordings. In that case the observer's predicted state can differ from the actual simulated state. Report this as a model-based comparison with extra knowledge of the dynamics.

## Outcomes and rejection rules

Compare the rule selected by $D$ with the one selected by exact errors first.
On evaluation starts under the teacher, count disagreements of the **fixed** assignments on the same available inputs.
Also count the best one-to-one errors after refitting the assignment for diagnosis only. Refit **one** permutation on the pooled available rows of each condition. Keep all other choices fixed. Separately report equality of selected settings, overlap among all minimizing settings, equality of error counts and equality of the actual action sequences.
Report per-start denominators, class counts, overlap with training keys and unseen cases.
Identical starts are absent across the split. Mirrored trajectories and reused keys can still occur.

Then run every frozen policy with feedback from the same 12 starts in each condition.
Report mean episode root mean square east error, in metres.
For each start, take the square root of the mean of the 300 squared post-step east positions.
Compare the means across starts with equal weights. Use the clean condition first.
Report paired wins, losses and ties. Count position differences at most $10^{-10}$ metres as numerical ties.
Integer disagreement ties are exact. Call the order preserved only if both comparisons have the same sign including ties.
Report terminal absolute position error, terminal absolute speed, peak absolute position, mean absolute acceleration,
command changes between steps and disagreement with the teacher on the policy's own observations separately.

Keep all three conditions separate. Count identical policies and repeated recordings as dependent.
These are finite comparisons on chosen grids, without confidence levels, claims of generalization or statistical significance.
An improvement over a particular rule is not a performance record.

Each session must end normally. Require exactly one world, one controller and 300 proposals.
Check 304 body, 303 controller and 304 neural requests with their replies, order, identities and contents.
Bind the observation to the next input and the actual command to the body.
Check all positions and speeds. The largest possible speed over six seconds is at most 13 metres per second,
below the simulator limit of 100. With prior velocity $v_0$, acceleration $a$ and prior position $x_0$,
the new velocity is $v_1=v_0+0.02a$ and the new position is $x_1=x_0+0.01(v_0+v_1)$ in the stated units.
Check both inactive axes, saturation, skipped steps, filter availability, counts, timing and exit.
Repeat the neural currents with direct NEST calls and a separate interval count.
Check all results against recomputation and adverse changes, including omitted, moved and changed records.
An incomplete run, mismatch or timeout supplies no result for the full comparison.

## Attempt boundary

Use the project state `ffb2168bca9fc6683349d9621639403dee51800f` for G2.
Freeze this plan and [its execution rules](packet.json) with [their revision](revision.json) before fitting.
The primary runtime uses Python 3.11.15 and NEST 3.11.0 with Engram contract 1.1.0.
The comparison runtime uses NEST 3.10.0 and contract 1.0.0.
Use the same deterministic rules and report any differences. Do not select the better runtime.
The simulation depends on the [NCP 2 commit](https://github.com/sepahead/NCP/tree/52716db0f7448b1caf7ddc1bb9ddd788d34f69a0),
the two source projects above and their own build tools.
A change of settings or acceptance rules requires a new record before execution. Preserve any failed attempts.

The budget covers at most 12 training and 12 × 3 × 13 evaluation episodes per runtime per complete pass.
There are thirteen policies, including the teacher. Its feedback run also supplies the matched test inputs.
Identical policy functions can share a trace only when the identity is established before scoring.
Repeat the training and test with the second runtime. Keep process startup failures and runtime checks separate from the scientific comparison.
Retain compressed observations and direct calculation results with the code.
Each simulator run must be repeatable from the pinned inputs.
Keep the large, machine-specific transcripts outside the project. Verify them before reduction.
Record separately which bytes are public and which checks need a fresh simulation.

These are study rules for known models with public inputs.
An artificial intelligence assistant helped design the alternatives and write the code.
Two separate model reviews examined the proposal before sharing their findings.
The same project controls the programs, data collection and checks.
The checks provide development evidence. No external judge, formal proof of this implementation or human review is claimed.
