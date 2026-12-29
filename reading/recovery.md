[Previous · What happens when an input stops varying?](binary.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 246–268](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Can a disagreement bound train a useful controller?](readout.md)

# Can a reduced command record survive a stale field?

Count every possible explanation. Find the smallest label that preserves the requested acceleration, or return only certain answers.

[Definitions and a worked example](start.md)

---

## Can we recover the acceleration a simulator requested?

Sepehr Mahmoudian · 29 December 2026. Cite the exact commit of this study and the [software](../CITATION.cff).

**Keep the original recording. Export each complete row with its run, step and sources.** A simplified table can give the same four numbers for two different commands. We constructed this ambiguity from a working simulation. We found no such error in the original recordings. The [CREBAIN reader](https://github.com/sepahead/crebain/blob/9e72281f0f6dd298504c757b8b61243d8f93b325/docs/NATIVE_NCP_SIMULATION.md#export-complete-rows-for-analysis) now checks an offline table against those recordings. This needs no extra command bits in the live system.

**If only selected numbers survive** and every command must be recovered, the answer changes. Allow arbitrary replacement in one specified group. With only the clean command available to compute an extra label, five extra bits suffice for this neural model. Which five matters. Keeping the last five command bits can hide a difference of 3.2 metres per second squared. We reproduced the two clean commands with the neural simulator. The earlier example with a difference of 6.4 uses a wider range of counts. This neural model excludes one of its commands **at the required inputs**.

**Scope.** We knew the earlier example before the study. This is a retrospective analysis. An artificial intelligence assistant developed arguments, wrote code and checked outputs. Other runs of the assistant challenged the work. They shared inputs and a host. No independent human replication or hardware test is claimed. CREBAIN and the Neuro-Cybernetic Protocol software are evolving research tools. They can share bugs across runs.

[Reproduce the study](../audit/research/wrist-command/REPLAY.md) · [Review and limits](../audit/research/wrist-command/REVIEW.md) · [Numerical tables](../audit/research/wrist-command/results.json) · [Proof checks](../audit/research/wrist-command/ProjectionChecks.lean) · [Practical checks](../audit/research/wrist-command/PolicyChecks.lean)

## What can go wrong in a table?

[CREBAIN](https://github.com/sepahead/crebain/tree/89ef72fe93ef155a39794dee6f580e0a23848308/integrations/ncp2-routes) simulates two worlds with three drones. East and west name the worlds. Both have a part named `wrist`. In the east world this means the acceleration channel along the first horizontal axis of drone `alpha`. There is no articulated joint. Our target is the **request** the simulator received, before any change by the body. It is not the measured motion.

The NEST neural simulator models the cells. A spike is one recorded firing event. Each 20 millisecond control step has a completed interval for counting spikes. Two cells in the drive population and two in the brake population contribute to the east request. Drive cell 1 supplies the west elbow and lift separately. It also contributes to the total of both drive cells at the west wrist. We keep the individual count at the elbow and check it against the lift. The matching east and west counts concern **the same spikes**. The reduced table omits the separate lift record, the west wrist sum and all other routes. A fifth cell, in the trim population, contributes to the west. The Neuro-Cybernetic Protocol (NCP) version 2 carries the messages between programs over local pipes.

---

## Which fields could come from a different step?

![At steps 2 and 3 of a simulation, two different substitutions of previous values give the same four entries. Their true requests are minus one and minus two metres per second squared.](../assets/figures/wrist-record.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/wrist-record.png) At steps 2 and 3 of a simulation, two different substitutions of previous values give the same four entries. Their true requests are minus one and minus two metres per second squared. [Original figure](../audit/research/wrist-command/figures/wrist-record.svg)

The first three steps of run 00 agree in NEST 3.10 and 3.11. Only drive cell 1 fires among the two drive cells. The request here is its count minus the total brake count in metres per second squared. The two substitutions are tests created in pid-rs. [Clean rows](../audit/research/wrist-command/observations.json) · [Substitutions](../audit/research/wrist-command/practical.json) · [Drawing](../audit/research/wrist-command/figures/draw.py)

Consider a table with just the brake count, both copies of the drive count and the request. In step 2 replace both drive counts with those from step 1. In step 3 replace the request with that from step 2. Either edit gives 5, 3, 3 and −1. The true requests were −1 and −2. A reader who sees only those four entries cannot always choose correctly. The count from the west cannot identify the step. The full recording distinguishes the alternatives.

---

## Can a step number settle the question?

A known step can help. It does not always suffice without the plan. At step 2 of run 00 replace the request from step 1. At the same step of run 07 replace both drive counts from step 1. For the normalized fields defined below, the reports now agree. The two requests are −1 and 0. This comparison assumes a reader who cannot use the run identity to look up the answer.

### Why test this failure?

Time matters when a table combines different streams. The [LatestTime policy in Robot Operating System 2](https://github.com/ros2/message_filters/blob/954ae02c9e100b42a33c9313f638179f0428a135/include/message_filters/sync_policies/latest_time.hpp#L28-L38) can reuse an earlier value. [Wu, Li, Zhan and Guan](https://doi.org/10.1109/TCAD.2024.3446709) analyse that policy. [Grafana](https://grafana.com/docs/grafana/latest/visualizations/panels-visualizations/query-transform-data/expression-queries/) can fill a gap with the previous sample. These operations are useful when the time of each observation is clear. A problem arises if someone removes this information and treats all entries as current.

These examples establish a mechanism. They supply no incidence rate here. We have no evidence that a consumer used either operation on these recordings. The CREBAIN experiment has synchronized steps. A test replaced a decoded response step with a wrong one. Both worlds skipped the update. A separate edit to the stored command failed the replay check. The ambiguity concerns a possible **later export** with less evidence. It requires no wireless interference or physical sensor failure. The [two-world experiment](../audit/research/wrist-command/FEEDBACK.md) asks a different question. Feedback from one simulation can change a request in the other. When a table combines worlds, keep the world as well as the name of the part. Save the feedback settings explicitly.

---

## From spikes to the integer in the table

### Terms and units

The [routing plan](https://github.com/sepahead/crebain/blob/89ef72fe93ef155a39794dee6f580e0a23848308/integrations/ncp2-routes/examples/many-to-many.json) specifies the order and weights. All counts and codes below are integers. A field contains one value. A group specifies which fields may change together. An alphabet is a set of allowed values. The clean support is the list of possible rows before an error. The decoder is a rule that uses the received fields to return the original command. A collision is one received report with two possible commands.

| Symbol | Meaning for one completed interval |
|---|---|
| $`x,y`$ | Spike counts of drive cells 0 and 1, respectively |
| $`z`$ | Sum of the spike counts of brake cells 0 and 1 |
| $`u`$ | Magnitude of the negative contribution after limiting, from 0 to 50 in tenths of a metre per second squared |
| $`v,w`$ | Drive cell 1 count limited to 10, read at the east and west inputs, respectively |
| $`q`$ | East request in tenths of a metre per second squared, shifted up by 50 so it lies between 0 and 100 |
| $`f,c`$ | A fixed function of the command and its extra label, if kept. The label comes from the journal before the proposed export error. |

The east reducer starts at zero. It limits the running sum to the interval from −5000 to 5000 millimetres per second squared after **each** contribution. The three additions in order are $`-1000z`$, $`-100x`$ and $`+1000y`$ in those units. The first two are nonpositive. Dividing by 100 makes their combined limited value $`-u`$. The last is nonnegative. Ten spikes suffice to go from the lower limit to the upper limit. More cannot change the result. Thus a clean row satisfies

```math
u=\min(50,10z+x),\quad v=w=\min(10,y),\quad
q=\min(100,50-u+10v),\quad c=f(q).
```

Subtract 50 from $`q`$ and divide by 10 to get the request in metres per second squared. At step 2 of run 00 the additions give −5000, 0 and 4000. The final sum is −1000. Thus $`u=50`$, $`v=w=4`$ and $`q=40`$. At step 3 the same $`u`$ and one fewer drive spike give $`q=30`$. In the second example above, both edited records have $`(u,v,w,q)=(50,4,4,50)`$.

Limiting only the final sum is incorrect. With six brake spikes, no first drive spike and four second drive spikes it would give −2 instead of −1. This alternative changed 256 of 640 requests in **each** set of ten long runs. The [independent count check](../audit/research/wrist-command/trains.py) retains this failed route.

---

## Which rows can occur?

We need three lists. A run can miss a possible case. A general range for integers can include cases the cells cannot produce.

| Clean inputs | Pairs of $`(u,v)`$ | Different commands | What licenses use of this list? |
|---|---:|---:|---|
| Ten runs of 64 steps in each version | 24 | 19 | Only the steps in these particular recordings |
| Specified cell model across current plans | 186 | 61 | The spike bound below and a first-interval construction for each pair |
| All $`u`$ from 0 to 50 and all $`v`$ from 0 to 10 | 561 | 101 | A deliberately wider design with no dependence restriction on the two fields |

### Why at most five spikes per cell?

Use the [3.10](https://github.com/nest/nest-simulator/blob/v3.10/models/iaf_psc_alpha.cpp#L247-L357) and [3.11](https://github.com/nest/nest-simulator/blob/v3.11/models/iaf_psc_alpha.cpp#L247-L359) cell update for `iaf_psc_alpha`. These leaky integrate-and-fire cells charge towards an equilibrium, emit a spike at threshold and reset. Here they have no incoming synaptic spikes. The initial, rest and reset potentials are −70 millivolts. The threshold is −55 millivolts. The capacitance is 250 picofarads. The membrane time constant is 10 milliseconds. After a spike the cell holds the reset value for 20 updates of 0.1 milliseconds each. Each applied current stays between −100 and 2100 picoamperes. The base currents are from 0 to 2000 picoamperes. The [feedback function](https://github.com/sepahead/crebain/blob/89ef72fe93ef155a39794dee6f580e0a23848308/integrations/ncp2-routes/exchange.py#L51-L58) uses the last estimated velocity of the east wrist for both drive cells and of the west lift for the brake and trim cells. Multiply the velocity in metres per second by −20 to obtain the adjustment in picoamperes. Round to the nearest integer, with ties to the even integer. Limit the result to the interval from −100 to 100. The first adjustment is zero.

---

## How soon can another spike occur?

Let $`V`$ be the potential **above rest** in millivolts before an active update. Let $`V'`$ be its next value before the spike test. For a constant current $`I`$ in picoamperes over that update, the equilibrium above rest is $`E=10I/250=I/25`$ millivolts. The remaining distance to equilibrium has factor $`a=\exp(-0.1/10)`$. Allow an additive update error $`e`$ with $`|e|\le 10^{-9}`$ millivolts. This is a hypothesis for all allowed updates, not a proof about floating-point instructions. Thus

```math
V'=aV+(1-a)E+e,\qquad 0.990<a<0.991,\quad E\le84.
```

The alternating series for $`\exp(-0.01)`$ lies between its sums through degrees 9 and 10. The [rational check](../audit/research/wrist-command/trains.py) uses these to give the tighter bounds 0.9900498337491680 and 0.9900498337491681. For the spike bound it suffices to use the wider ones. Let $`U_k`$ bound the nonnegative part of the voltage in **microvolts**, after $`k`$ active updates since reset. Set $`U_0=0`$. The current can add at most $`0.010\cdot84\cdot1000=840`$ microvolts. One more microvolt covers the error even after rounding this contribution up. A voltage below rest cannot raise the bound. Round the retained part up to a whole microvolt, denoted by the ceiling signs. This gives

```math
U_{k+1}=\left\lceil991 U_k/1000\right\rceil+841.
```

To connect the model with the integer proof, let $`V_i`$ be the value above rest in millivolts after $`i`$ active updates, before a possible reset. Use $`m_i=\lceil1000\max(0,V_i)\rceil`$. Then $`m_0=0`$ and the same inequality gives $`m_{i+1}\le\lceil991m_i/1000\rceil+841`$. By induction $`m_i\le U_i`$. This is the hypothesis on the integer sequence in [the formal model](../audit/research/wrist-command/ProjectionModel.lean).

The update is increasing in its input, and the first value exceeds zero. By induction the bounds do not decrease. Iteration gives $`U_{19}=14757<15000`$. The next upper bound is 15,466. The sequence of upper bounds itself meets the integer premises for a 40-step gap. That fact shows the integer example is possible within the bounds. It does not predict an exact voltage. A spike requires at least 20 active updates since reset. From one spike to the next there are at least 20 skipped updates and 20 active ones. Six spikes would span at least $`5\cdot40=200`$ grid steps. They cannot fit in an interval of at most 200 steps with the left endpoint excluded.

---

## Why does the spike limit determine the clean rows?

At control step $`j`$, numbered from 1, the **simulation** has advanced to $`20j`$ milliseconds. The **available** interval ends one millisecond earlier. Write $`b=20j-1`$ milliseconds. Count timestamps strictly greater than $`\max(0,b-20)`$ and at most $`b`$. Thus the first interval is 19 milliseconds long. The next one includes the last millisecond of the preceding control period. The last millisecond of a run is unread. Per version, 54 of 8,237 spikes in the ten longer recordings lay exactly at right endpoints. A further timing check counts 408 spikes from preceding periods. Use the actual timestamps. A count from the most recent 20 milliseconds of simulation can be wrong.

### Why all 186 pairs?

The drive counts run from 0 to 5. The two brake counts sum to at most 10. Below 50, $`u=10z+x`$ has tens digit from 0 to 4 and units digit from 0 to 5. All larger contributions give 50. This allows $`5\cdot6+1=31`$ values. Each can combine with six values of $`v`$.

We tested attainability across plans, **not** within one fixed trajectory. Start each plan at rest. In a single cell, currents 0, 600, 800, 1100, 1500 and 2000 picoamperes gave 0 through 5 completed spikes respectively. For example, 2000 gave spikes at grid steps 21, 62, 103, 144 and 185. To obtain $`u<50`$, use the tens digit as the first brake count and the units digit as the first drive count. For 50 use five brake spikes and zero first drive spikes. The second brake cell and the trim cell stay silent. Set the second drive count to each desired $`v`$. This constructs every pair with zero initial feedback. In **each** release 186 one-step runs returned all 186 pairs with 1,305 spikes. An independent interval calculation checked the recorded times and counts. [Totals](../audit/research/wrist-command/totals.json) · [Plan and parameters](../audit/research/wrist-command/packet.json)

Changing the cell, current limit, input connections, time grid, window or refractory period requires another support check. A name such as NEST does not specify these assumptions.

---

## How to decide whether recovery is possible

The reader sees **only** $`(u,v,w,q,c)`$. The role, units and plan family have been checked. The reader cannot infer the command from a run identifier, a known stimulus, a trusted timestamp with a lookup table or a second copy of the complete row. If any of those supplies the answer, use it. If there is no label, treat $`c`$ as a constant.

Allow one group of fields to be replaced by **any** permitted values. They can include the original values. We use the full field ranges above even when the clean support is smaller. Each letter below names a possible location of the error. The reader does not know which.

| Group | Values that may change | Remaining fields that must be correct |
|---|---|---|
| A | Both normalized east inputs $`u,v`$ | $`w,q,c`$ |
| B | Both records of the same drive count $`v,w`$ | $`u,q,c`$ |
| C | Request $`q`$ | $`u,v,w,c`$ |
| D | Label $`c`$ | $`u,v,w,q`$ |

A and B overlap. These are allowed operations on a table. B acts on the two retained drive counts. They need no statistical independence. The assumption that an error in the request cannot also affect its label is strong. The label must be formed before that error. If it is derived from the possibly wrong request at read time, the result below does not apply.

---

## The pair test and its proof

The [pid-rs recovery criterion](https://github.com/sepahead/pid-rs/blob/main/reading/decisions.md#when-can-the-target-survive-a-false-reading) compares two possible explanations of the same report. Each explanation specifies a clean row and a set of fields that must survive. The original command is always recoverable **if and only if** agreement on the intersection of any two surviving sets forces equal commands. Include each set paired with itself.

**Proof.** Two explanations of one report must agree on every field protected by both. Conversely, if two clean rows agree on these fields, make a report from the first row on its protected set and from the second on its protected set. There is no conflict. Elsewhere choose any allowed value. This report has two explanations. They cannot demand different commands if recovery is possible. When all explanations give the same command, return that command. Reject a report with no explanation. An empty intersection would require a constant command.

Here most intersections already contain the request. When both explanations allow C, the normalized inputs remain, and the formula determines the request. Pairing C with D also leaves both inputs. Only the following two tests remain.

* A with C leaves $`(w,c)`$. On clean rows $`w=v`$.
* B with C leaves $`(u,c)`$.

Thus **two different commands at fixed $`u`$ or at fixed $`v`$ must have different labels**. This is both necessary and sufficient when the label depends only on the command. The [decoder](../audit/research/wrist-command/decision.py) lists the possible commands from all four sets of surviving values. It rejects an impossible row or a tie. A guarantee here means that every attainable report has exactly one answer.

An equivalent method that requires no information measure draws one vertex for each command. Connect two commands if some conflicting pair needs them to differ. Assign labels so connected vertices differ. This is a graph coloring problem in zero-error coding with additional observations at the receiver. See [Witsenhausen](https://doi.org/10.1109/TIT.1976.1055607) and [Simonyi](https://doi.org/10.1109/TIT.2003.820048). We use this established method below. This study makes no priority claim for graph coloring or error correction.

---

## Exactly how many labels?

![The minimum number of extra labels changes from 3, 4 and 8 on selected recordings to 31 for the specified cells and 52 on a wider input range. Two realizable requests have identical last five bits.](../assets/figures/wrist-labels.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/wrist-labels.png) The minimum number of extra labels changes from 3, 4 and 8 on selected recordings to 31 for the specified cells and 52 on a wider input range. Two realizable requests have identical last five bits. [Original figure](../audit/research/wrist-command/figures/wrist-labels.svg)

Each row permits at most one group to change. The label in this figure is a function of the clean command alone. The first two cases restrict the replacement to past fields of that run. The rest allow any value in a group. Bits give the length of a fixed binary label. These are counts of values in an offline calculation. They exclude the cost of storing the other fields, the rule and the source identifiers. [Calculations](../audit/research/wrist-command/classes.json) · [General case](../audit/research/wrist-command/results.json) · [Drawing](../audit/research/wrist-command/figures/draw.py)

---

## The specified cells require 31 labels

**Lower bound.** Set $`v=0`$. Each of the 31 possible values of $`u`$ gives a different command $`50-u`$. All have the same $`w`$. The A and C comparison forces 31 different labels even if the encoder can use both inputs.

**What to store.** A rank is the position of a value in the sorted list, counting the smallest as zero. Here the command values are zero, then ten blocks of six numbers each. They start at 5 through 10, then 15 through 20, and end at 95 through 100. To see this, write $`u=10t+p`$, with tens digit $`t`$ and units digit $`p`$. For $`t=5`$ require $`p=0`$. Otherwise $`0\le p\le5`$. There is no final overflow because $`v\le5`$. Put $`d=5+v-t`$. Then $`q=10d-p`$. Only $`d=0`$ forces $`p=0`$ by this formula and the restrictions on $`t,v`$. For $`d=1`$ through 5 choose $`t=5-d`$ and $`v=0`$. For 6 through 10 choose $`t=0`$ and $`v=d-5`$. Thus each block occurs in full.

There are four skipped integers before each block. Let $`r(q)`$ be the rank. Write $`n\bmod m`$ for the remainder on dividing a nonnegative integer $`n`$ by a positive integer $`m`$. Keep just

```math
r(q)=q-4\left\lceil q/10\right\rceil,\qquad f(q)=r(q)\bmod31.
```

**Proof that it works.** The ceiling equals $`d`$, including at zero. Thus $`r(q)=6d-p=30+6v-(6t+p)`$. At fixed $`v`$ the term $`6t+p`$ runs from 0 to 30. At fixed $`u`$ the term $`6v`$ runs from 0 to 30 in steps of six. In either comparison, different ranks differ by at least 1 and at most 30. Reducing modulo 31 cannot merge them. This proves sufficiency and matches the lower bound. Keeping the last five bits **of the rank** works too, since that uses modulus 32. Four bits have only 16 values. Five are enough.

**Why the obvious five bits fail.** Use clean pairs $`(u,v)=(0,0)`$ and $`(32,0)`$. They give commands 50 and 18, or 0 and −3.2 metres per second squared. The first plan has no spikes. For the second, give the first drive cell 800 picoamperes and the first brake cell 1100, with all other currents zero. The first interval gives two and three spikes. Both commands have remainder 18 on division by 32. From the first report, replace group A with 32 and 0. From the second, replace C with 50. Both give $`(32,0,0,50,18)`$. The ranks are $`50-4\cdot5=30`$ and $`18-4\cdot2=10`$. Their labels differ.

**Six raw bits already work here.** At fixed $`v`$ the largest possible difference is 50. At fixed $`u`$ it is also 50. Neither allows a difference of 64. In fact we tested all 128 ways to keep a subset of the seven raw command bits. Only the lowest six together, or all seven, suffice on this support. Choosing any five original bits loses something important. Converting to ranks first changes the result.

---

## The wider model requires 52 labels when the encoder sees only the command

**Lower bound.** At $`v=0`$ the 51 commands from 0 through 50 require different labels. For each of these, hold its $`u`$ fixed and set $`v=10`$. The command is 100. Its label must differ from every one of the 51.

**Construction and proof.** Reserve label 51 for command 100. For the others use $`q\bmod51`$. At fixed $`v`$ changing $`u`$ can change $`q`$ by at most 50. At fixed $`u`$ two different commands below 100 differ by a positive multiple of ten in absolute value. They cannot differ by 51, the only nonzero multiple of 51 below 100. Command 100 has its own label. The construction meets the lower bound. It needs six bits. A full command copy would need seven.

**Where the earlier example belongs.** At $`u=14`$ the two values $`v=0,7`$ give $`q=36,100`$, or −1.4 and +5 metres per second squared. Both leave 36 modulo 64. With a C change from 36 to 100 in the first case, or a B change to two zeros in the second, both reports are $`(14,0,0,100,36)`$. The reserved label separates them. This example and the 52-label rule came from an earlier study design [identified in the input record](../audit/research/wrist-command/packet.json). The argument is valid on the wider support. Both commands occur separately in the smaller model. At $`u=14`$ its maximum is $`50-14+10\cdot5=86`$. Seven spikes from the second drive cell violate the present bound. A check of ten recordings could neither show that exclusion nor prove recovery for all plans.

Conversely, using the smaller code beyond its assumptions can fail silently. At $`u=1`$, values $`v=0,6`$ give 49 and 100. Their ranks under the formula are 29 and 60. Each gives label 29 modulo 31. The report $`(1,0,0,100,29)`$ can come from the wider model with command 100 and group B replaced. The smaller model's decoder returns 49. Recheck the model before reducing the number of labels.

### A label computed from both inputs needs only 51 values in the wider model

The 52-label lower bound used a label determined by the command alone. If the writer can read both clean inputs, use $`(u+v)\bmod51`$ instead. Two different input pairs at fixed $`v`$ have sums differing by at most 50. At fixed $`u`$ the difference is at most 10. Either way, unequal sums cannot have the same remainder. The earlier intersection argument now separates all required pairs. At $`v=0`$ the 51 distinct commands still require different labels, so 51 is the minimum.

At $`u=0`$, both $`v=5`$ and $`v=6`$ give command 100. The two input labels are 5 and 6. This is precisely why a writer that sees only the command cannot use this rule. Reducing the modulus to 50 merges pairs $`(0,0)`$ and $`(50,0)`$. They have commands 50 and 0. [All 467,874 allowed assignments](../audit/research/wrist-command/boundary.json) with modulus 51 passed a complete decoder check. Both the 51- and the 52-value rules still need **six fixed bits**. Using two inputs saves one symbol but does not reduce this bit count. The CREBAIN journal need not store either code.

**Which bit errors are covered?** The rule permits only valid replacement symbols. The 31-value decoder rejects binary pattern 31. The 52-value decoder rejects patterns 52 through 63. We never promise recovery from arbitrary damaged bytes. With a trusted indication that only the label is missing, simply read the intact request.

---

## Why the ten longer recordings give smaller answers

In these trajectories the last five command bits also work without ranking. That success does **not** extend to the 186 pairs. On the observed 24 pairs we can require even fewer labels if the replacement must come from the same run. We allowed two explanations to use different runs or different steps. The rule must serve all ten runs at once. The receiver has no time or plan lookup. Each replacement copies a whole group. Unchanged rows are allowed.

| Allowed replacement | Pairs of commands that must differ | Example commands that must all differ from each other | Minimum labels | Assignment checks |
|---|---:|---|---:|---:|
| Previous step only | 10 | 30, 40, 50 | 3 | 2,520 |
| Any earlier step of that run | 20 | 56, 57, 66, 67 | 4 | 80,640 |
| Any permitted value in the group | 59 | 40, 50, 56, 57, 60, 66, 67, 90 | 8 | 18,984 |

**Proof on these finite lists.** First omit the label. Compare each report with every other explanation of that report. A change to D alone cannot conflict with a different command. The request and the two inputs remain correct. For the other three changes the label survives. Give every pair of commands in conflict different labels. The [witness list](../audit/research/wrist-command/witnesses.json) supplies both explanations for every such pair. The sets in column three give lower bounds because every two members conflict. The [complete assignments](../audit/research/wrist-command/classes.json) meet those bounds. We applied the resulting label to every command and repeated all changes, including changes to D. There was no ambiguous report. These label tables were chosen and checked on the same recordings.

With no label, 564 of the $`10\cdot63\cdot4=2520`$ previous-step assignments were ambiguous. With any earlier step, 14,816 of $`10\cdot(64\cdot63/2)\cdot4=80640`$ were ambiguous. Some assignments write back the same values. A single report can occur many times. These counts describe the tests and give no probability of a fault.

**A failed search matters here.** Could the collision of the last five bits occur from two actual past values rather than arbitrary replacements? A [simplified calculation](../audit/research/wrist-command/search.rs) screened 612,066 current plans. It reproduced the development runs' projected counts and feedback. It found no two matching explanations for this collision under the [specified lag search](../audit/research/wrist-command/lag.json). We checked the five control plans again with both NEST installations. There was no positive candidate to confirm. The simplified calculation omits part of the controller and uses approximate cell dynamics. It cannot prove impossibility. The raw five-bit collision demonstrates a failure under **arbitrary** replacement. The three-step previous-value example demonstrates a separate failure **without** an extra label.

---

## What did partial information decomposition contribute?

Partial information decomposition (PID) asks how different groups of observations share information about a target. [Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 15a–b and 17](https://arxiv.org/abs/2002.03356v5) define the categorical shared-exclusion value at an observation. Use a union of matches. The published logarithm has base two. Here we use the natural logarithm $`\ln`$, so the unit is the nat. The value below is **cumulative**, before subtracting contributions lower in the ordering of groups. An **atom** is the part left at a node after subtracting the contributions strictly below it. A cumulative value generally differs from its atom. For the two tuple-valued sources in each Rust calculation, the redundancy node is at the bottom. Its cumulative value equals its atom. The calculation uses no continuous estimator.

Take a clean table with $`N`$ rows of equal weight. For the two model calculations include each allowed **pair** once. For the recordings count each of the 640 steps once in its release. The releases agree and we do not pool them. For the row being scored, let $`M`$ be the number of rows with its command. A row matches if it agrees on every field in at least one of the chosen sets. Let $`U`$ count the matching rows once each and $`K`$ count those matches with the correct command. The row itself matches. Thus $`K`$ is positive. Rows of zero weight do not enter.

The forecast probability of the command changes, if at all, from $`M/N`$ to $`K/U`$. Its log loss is the negative logarithm of this latter probability. In the MGW definition, the informative part is $`\ln(N/U)`$. The misinformative part is $`\ln(M/K)`$. Subtract to obtain the local shared value

```math
\ln(N/U)-\ln(M/K)=\ln(NK/(MU))=\ln(N/M)-\ln(U/K).
```

The mean of $`\ln(N/M)`$ is the target entropy, the mean uncertainty before seeing a report. As $`U\ge K`$, the mean shared value equals the entropy exactly when **every** supported query has only matches with the same command. With arbitrary positive row weights the same proof uses sums of weights. A small nonzero loss can hide one important conflict. We test equality by counting, never by comparing rounded logarithms.

**Why change the groups?** The sets $`\{q\}`$ and $`\{u,v\}`$ each give the command on a clean row. So does every surviving set in the four-group table. For each of these two families, the clean shared value already equals the entropy even with no label. This equality cannot tell us whether we can recover the command when the location of a change is **unknown**. Apply the test instead to all pairwise intersections of surviving sets. The [earlier consistency argument](https://github.com/sepahead/pid-rs/blob/main/audit/research/fault-tolerant-shared-exclusions/EXPOSITION.md#2-the-mgw-event-is-a-fault-consistency-set) identifies rows that can explain the same report. The [recovery result](https://github.com/sepahead/pid-rs/blob/main/reading/decisions.md#when-can-the-target-survive-a-false-reading) turns that idea into an exact test on intersections. Drop duplicates and any set containing another. Matching the larger set adds no rows. The remaining sets include $`(q,c)`$ and $`(u,v,w)`$, which admit only rows with the same command. For a yes or no answer here, testing just the two decisive sets suffices. The two averages need not be equal.

**One query by hand.** Take the 186 pairs. Keep the last five bits of the original command. Query $`(0,0,0,50,18)`$. Six rows have command 50. For $`(u,c)`$ or $`(w,c)`$ only this row and $`(32,0,0,18,18)`$ match. Thus $`M=6`$, $`U=2`$, $`K=1`$ and the loss is $`\ln2`$. With every intersection, the fields $`(q,c)`$ also admit the other five rows with command 50. Now $`U=7`$, $`K=6`$ and the loss is $`\ln(7/6)`$. Both tests reject recovery.

---

## When does the mean loss vanish?

| Clean support and label | Queries with a conflict | Entropy (nats) | Mean loss, two decisive sets (nats) | Mean loss, all intersections (nats) |
|---|---:|---:|---:|---:|
| 186 pairs, last five bits | 96 | 3.988948 | 0.357753 | 0.149076 |
| 186 pairs, rank modulo 31 | 0 | 3.988948 | 0 | 0 |
| 561 pairs, last six bits | 14 | 3.858422 | 0.008969 | 0.003468 |
| 561 pairs, reserved label for 100 | 0 | 3.858422 | 0 | 0 |

For example, the first mean shared value on the two decisive sets is $`3.988948-0.357753\approx3.631195`$ nats. The exact integer test finds 48 conflicting pairs among 3,255 pairs with different commands at fixed $`u`$ or $`v`$. Enumerating assignments and testing the possible answers and final decisions gives 192 ambiguous assignments out of 151,590. In the wider six-bit case the counts are 10 pairs and 34 ambiguous assignments out of 475,167. Queries, pairs and assignments count different things. [Recount and comparison](../audit/research/wrist-command/decision.py) · [Unrounded count results and rounded means](../audit/research/wrist-command/results.json)

**What is new here?** This study derives the clean support from the cell constraints, constructs every input pair, proves the optimum for the smaller support, checks the wider result, and compares the loss, rejection and recovery rules on the same rows. The project criterion suggested exactly which fields to compare. The published clean value on the original sets alone leaves that question unanswered. Direct comparison of the full rows also settles it. No PID quantity needs to run in CREBAIN. We make no claim of faster control, more accurate movements or a result unavailable to all classical methods.

---

## When the extra bits are unnecessary or insufficient

1. **Keep the recording.** Check the run, plan and file identities against trusted values. Keep each step, world, destination, input, gain, limited sum, request and body response together. Read the original if a row is missing or fails a check. This is the implemented recommendation. It uses more storage than the hypothetical five fields.
2. **If a field is visibly missing**, assume all present fields are correct and only entries of one allowed group can be missing. Read the request when present. When it is missing, the two inputs remain. Recompute the request. This works for every subset of one group. We checked 2,232 assignments on 186 pairs and 6,732 on 561. Each pair has four choices for subsets of A, four for B and two each for C and D. Empty choices repeat the intact row.
3. **If rejection is allowed**, compare the supplied request with the recomputed request. Return it only on agreement. A C error leaves the inputs correct. Every other single error leaves the request correct. Thus agreement gives the right request on every attainable report, even if other fields are wrong. We found zero wrong acceptances. The rule rejected 142,370 of 145,824 assignments on 186 pairs and 401,610 of 439,824 on 561. The denominators include a constant label. Each clean row has $`51\cdot11+11\cdot11+101+1=784`$ assignments. These high rejection fractions reflect adversarial enumeration. They cannot estimate field reliability.
4. **If the west reading is unavailable**, the A and C comparison leaves only the label. Every different command must then have a different label. This needs 61 distinct values in the cell model or 101 in the wider model. A full command copy suffices. The duplicate drive observation helps here because of the location of possible edits. It adds no new spike measurement.
5. **If the command and label may fail together**, even a full copy can fail. The intersection with the fields protected against A leaves only $`w`$. At $`v=0`$, choose $`u=0`$ or 1. Both have $`w=0`$ but their commands are 50 and 49. If an input and the command can also change together, a false row with $`u=1`$ and $`q=49`$ can pass the consistency check on a true $`u=0`$, $`q=50`$ row. These are two different extensions of the error rule. Neither grants authority to act on a recovered value.

---

## With no label, keep each command that the evidence settles

We can improve the simple agreement rule without storing a single extra bit. Accept a command only if it is correct for **every** allowed explanation of the report. Among such rules, keep as many reports as possible. We still assume the four groups above. Only values in the group that changed may be wrong. The fifth field is a constant zero. Consider three rules.

* **Agreement.** Assume an attainable report. Use the supplied request only when the two east inputs recompute it.
* **Also use unequal counts.** If the two drive counts differ, they cannot both be correct. Then C cannot be the only affected group. The request must be correct. This shortcut assumes the report is attainable. For example, $`(u,v,w,q)=(0,1,0,50)`$ recomputes 60. The two counts disagree, so keep 50.
* **Use all possible explanations.** Make an initially empty set of possible original commands. Apply the two tests below. Return the only member if there is exactly one. Reject two different answers. An empty set means that the report violates the assumptions.

**First test.** Include the supplied request if some clean row with this request has the reported west count or the reported first east input. In the first case A can explain the other inputs. In the second B can explain the drive counts. With constant label, any report explained by D also meets this test.

**Second test.** If the two drive counts agree and the reported input pair is possible, include its recomputed command. C explains the supplied request even when it differs.

These tests give **all and only** the possible answers. Every allowed change has just been covered, and each included answer has a supporting explanation. If two answers remain, any one answer is wrong in at least one of the explanations. This proves that the last rule rejects as few attainable reports as possible under the specified model. For example, $`(1,0,0,100)`$ recomputes 49. In the smaller model no row with first east input 1 or west count 0 can supply 100. Only 49 survives. The wider model allows both answers. **A model that wrongly excludes a case can cause a silent error.**

---

## How much must the reader reject?

![Rejections with no extra label when one group is copied from the preceding step or any earlier step of the same simulated run.](../assets/figures/wrist-rejection.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/wrist-rejection.png) Rejections with no extra label when one group is copied from the preceding step or any earlier step of the same simulated run. [Original figure](../audit/research/wrist-command/figures/wrist-rejection.svg)

Each bar counts refusals among the same constructed assignments in that column. The first three rules use the input model and the reported fields. The last uses the exact ten recorded trajectories and the allowed time difference. All four have zero wrong acceptances on these assignments. This comparison uses data already examined in the study. [Counts](../audit/research/wrist-command/boundary.json) · [Programs](../audit/research/wrist-command/boundary.py) · [Drawing](../audit/research/wrist-command/figures/draw.py)

The complete cell model reduced the rejection count for the previous step from 1,062 to 728. That keeps **334 more assignments**. The rule based on unequal counts alone accounts for 313 of those 334. The same 728 also results with the wider input model on these data. Knowing that only the ten recorded trajectories and only previous values are possible would remove a further 164 refusals. That last constraint is useful for diagnosis on this particular list. We cannot assume it for a new plan.

---

## How many errors can the reader resolve?

The following counts test a different question. Allow arbitrary replacement, then restrict each replacement to a group of fields from one clean donor row. For each of the four group choices, use every ordered pair of current row and donor. Self-pairs count too. Keep the same decoder under both tests. No rule accepted a wrong request. Each entry counts **rejections** except the total assignments column.

| Inputs and replacement values | Assignments | Agreement | Also use unequal counts | All explanations |
|---|---:|---:|---:|---:|
| 186 pairs, any values | 145,824 | 142,370 | 29,755 | 12,510 |
| 186 pairs, clean donor | 138,384 | 96,630 | 68,310 | 56,550 |
| 561 pairs, any values | 439,824 | 401,610 | 83,680 | 50,835 |
| 561 pairs, clean donor | 1,258,884 | 841,240 | 575,110 | 453,960 |

The first and second rows each have 6,000 distinct ambiguous reports. Their multiplicities differ. For instance, under a clean donor rule there can be several donors for the same request. The wider pair set has 23,255 distinct ambiguous reports in each test. Restricting the donor can also remove implausible reports that would have been easy to resolve. None of these ratios establishes a real fault frequency or the value of deployment. If the original is available, check it.

[Proof of the answer set and the selection rule](../audit/research/wrist-command/BoundaryProof.lean) · [Exact formal statements](../audit/research/wrist-command/BoundaryChecks.lean) · [Separate enumeration](../audit/research/wrist-command/boundary.py) · [Study plan and prior exposure](../audit/research/wrist-command/boundaries.json)

---

## Can a correct recovery proof coexist with a wrong answer?

**Yes.** Give the reader the 186 clean pairs with the last five command bits as the label. The report $`(32,0,0,50,18)`$ has two explanations. From $`(0,0)`$ a change to the east inputs leaves the true command 50. From $`(32,0)`$ a change to the request hides the true command 18. Both leave label 18. Returning 50 can therefore be wrong.

An early Python reader found both explanations from a list. A sequence that supplied its rows only once gave a different answer. The first search consumed every row. The second and later searches saw no rows. The reader returned 50. The four-field reader had the same defect. The tables in this study used lists. The [corrected readers](https://github.com/sepahead/pid-rs/blob/main/audit/research/wrist-command/REPLAY.md#check-the-recovery-code) save each row before using the data again. The tests now call the final recovery function as well as checking the set of possible answers.

Without a label there are $`51\cdot11\cdot11\cdot101=623271`$ possible received tuples within the field ranges. For each clean row we generated all replacements and marked the original command against the resulting tuple. Each reader then had to find exactly the marked commands for every tuple. A constant label gives the same test for five fields.

| Clean pairs | Impossible | One command | Two commands |
|---|---:|---:|---:|
| 186 | 491,475 | 125,796 | 6,000 |
| 561 | 328,450 | 271,566 | 23,255 |

For example, $`(1,6,0,100)`$ passes simple agreement. But the smaller model allows neither 100 at first input 1 nor 100 at west count zero. The drive copies disagree. No explanation remains. The wider model permits 100. A consistency check must specify its model.

The [Lean proof](../audit/research/result-map/decisions/REPLAY.md) uses a complete list. It returns no command for both impossibility and ambiguity. Python raises an error on impossible reports. Repeating the [calculations](../audit/research/wrist-command/report_tests.py) gave the same numerical tables. The proved result concerns the stated model. The program still needs separate tests.

---

## What changed in CREBAIN?

The proof identified the information that the shortened table loses. It informed the choice to preserve **complete, checkable rows**. CREBAIN [added this offline operation](https://github.com/sepahead/crebain/commit/9e72281f0f6dd298504c757b8b61243d8f93b325). The reader replays a private copy of the named files. It checks the table against those same bytes. It can compare trusted identifiers supplied by the user. It does not authenticate the source of a recording. Rewriting all copies can defeat a comparison without an external reference.

We ran the reader on the recordings from both simulator versions. All 392 runs and 1,652 steps gave 8,260 rows with 16,520 route contributions. There were 1,494 occasions on which an addition took the sum beyond a reducer limit and the running sum was limited. No body saturation occurred. Recounting events by sender agreed with the rows. A test deliberately changed both a decoded output and its journal entry. Agreement with the journal alone missed the change. The reader can check an extra condition. Each drone starts at rest, with no scheduled actuator fault. Even with 64 steps of 0.020 seconds at 5 metres per second squared, the speed on one axis cannot exceed $`64\cdot0.020\cdot5=6.4`$ metres per second. The three-axis speed is at most $`6.4\sqrt{3}<11.1`$, below the speed limit of 100 metres per second. The reader therefore requires a clear saturation flag and equality of the applied and requested accelerations on every axis. This check rejected the edit. The reader does not reconstruct the speed independently. This was an artificial change inside a reader test. [Tests and assumptions](https://github.com/sepahead/crebain/blob/9e72281f0f6dd298504c757b8b61243d8f93b325/integrations/ncp2-routes/test_export.py)

The reader changes no live controller, simulator update, packet format or deadline. No result here demonstrates a fault in NCP or a performance advantage over another transport.

---

## Rust implementation and computational cost

The [Rust client](../audit/research/wrist-command/compare.rs) calls [`pid_core::stable::categorical::discrete_sxpid2_averaged`](../crates/pid-core/src/sxpid.rs) at the [pinned commit](https://github.com/sepahead/pid-rs/tree/ffb2168bca9fc6683349d9621639403dee51800f). There is no optional feature requirement. We used the release profile with default features off. This is an offline calculation of categorical MGW averages. Neither the label optimizer nor the recording reader is a public PID estimator.

For each of 10 codes on 186 rows and seven on 561 rows, the two inputs have two integer columns each. The target has one. The clean comparison uses $`(q,0)`$ and $`(u,v)`$. The other uses $`(u,c)`$ and $`(w,c)`$. In each case the combined inputs determine both clean inputs and hence the command. Joint mutual information with the target equals its entropy. All rows are distinct. For each pair with different commands, the Rust client tests whether some union of two error groups covers all the differing fields. It stops at the first such union for that pair. It agrees with the direct integer counts. Each of the 34 sets of binary64 means agrees with the corresponding decimal computation within $`10^{-10}`$ nats. This tolerance is an implementation comparison. It is not a certified floating-point bound.

For these fixed five columns the client stores a number of values proportional to the row count. The two-source routine builds count tables and visits the empirical distribution for each distinct outcome and each of four source combinations. With distinct rows the event calculation and the separate pair test both take quadratic work. The client propagates refusal or an error. For larger tasks the [budget and cancellation interface](../RUST_IMPLEMENTATION_AND_COST.md) permits resource checks and cooperative cancellation. A timeout gives no result. There is no training or resampling. The direct rule instead groups rows by the two decisive pairs of fields. A dictionary can implement that pass in expected linear time and linear space. A stored decoder needs four lookups per report plus a check for disagreement. The [full enumeration](../audit/research/wrist-command/decision.py) also loops over every allowed replacement. Searching for an optimal coloring on other graphs may take exponential time. The closed formulas above avoid that search on the two design supports.

---

## What does it cost to check the export?

**Elapsed time for a different operation.** We timed [the Python reader](../audit/research/wrist-command/export_cost.py), separately from the Rust computations, proof checks and simulation. The machine was an Apple M4 Max running macOS 26.5.1 and CPython 3.11.15. Each file covers 64 steps, 320 rows and 640 contributions. We rotated the order of three operations. Each entry below is the mean of five timed calls on each of ten recordings. Parentheses give the smallest and largest single time. The version identifies which NEST release produced the file.

| Recording source | Verify original (ms) | Export with checks (ms) | Check table against original (ms) |
|---|---:|---:|---:|
| 3.10 | 39.08 (33.99–41.78) | 46.66 (41.38–49.97) | 46.20 (40.92–49.90) |
| 3.11 | 39.31 (34.58–46.37) | 46.75 (41.72–50.43) | 46.36 (41.25–55.01) |

These are elapsed times per **whole file** with warm code and reusable files. They include the reader's work inside the function call. They exclude process startup, creation of the recording and subsequent comparison of the returned bytes. Calls on the same files share caches and system load. The [individual times](../audit/research/wrist-command/measurements.json) support a description of this machine only. We report no timing for the Rust calculations and no real-time guarantee.

[Replay the calculations and proofs](../audit/research/wrist-command/REPLAY.md) · [Scope, alternatives and negative evidence](../audit/research/wrist-command/REVIEW.md) · [Reading guide](../README.md)

---

[Previous · What happens when an input stops varying?](binary.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 246–268](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Can a disagreement bound train a useful controller?](readout.md)
