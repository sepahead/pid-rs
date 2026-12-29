[Previous · Can a disagreement bound train a useful controller?](readout.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 306–325](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Can we tell whether the room is occupied?](room.md)

# Which simulation changed the command?

Disable one feedback path at a time. Find which commands distinguish the settings and when the first difference appears.

[Definitions and a worked example](start.md)

---

## Which simulation changed the command?

Sepehr Mahmoudian · 29 December 2026. Cite the exact commit and the [software](../CITATION.cff).

**Save which feedback links were active.** A scientist wants to repeat a neural control experiment. The only surviving records are the commands sent to two simulations. Can the scientist infer which simulation supplied feedback? Even the complete command records leave 16 of 40 cases ambiguous in each release of the NEST neural simulator. Two trusted on or off settings would settle all 40.

**Is the second recording useful?** Yes, if the choice must be fixed in advance. Counting each incorrect switch pair once, the best lookup makes 12 mistakes from east, 14 from west and 10 from both. The better side depends on the input. If the recorder can choose the side for each known input, one side per input suffices here. Two fixed command fields also preserve these final distinctions. Three fields are necessary to preserve the earliest distinctions.

**What did pid-rs add?** Partial information decomposition (PID) separates information about a target into contributions from the different sources. The project result on copying a source into the target explains an apparent puzzle. The contribution called synergy is exactly zero in this calculation, even though a reader who can use both records makes fewer mistakes overall than one restricted to a fixed side. A second project result explains why two individually sufficient records can still fail to correct an unknown substitution. Direct counting establishes every error total.

[Design](../audit/research/wrist-command/feedback-plan.md) · [Results and inputs](../audit/research/wrist-command/worlds.json) · [Repeat and challenge the calculation](https://github.com/sepahead/pid-rs/blob/main/audit/research/wrist-command/REPLAY.md#repeat-the-two-world-comparison) · [Evidence and limitations](https://github.com/sepahead/pid-rs/blob/main/audit/research/wrist-command/REVIEW.md#two-worlds)

---

## Why use two simulated worlds?

A **world** here is a separate simulation with its own bodies and state history. In the [CREBAIN example](https://github.com/sepahead/crebain/blob/89ef72fe93ef155a39794dee6f580e0a23848308/integrations/ncp2-routes/examples/many-to-many.json) there are two worlds, called east and west. Each has a part called `wrist`. Each part selects an axis of one simulated drone. The experiment has no articulated joint.

**One world** suffices to study whether a drone follows a command. Several drones in one world can test whether the system sends each drone the right request. The [body update](https://github.com/sepahead/crebain/blob/89ef72fe93ef155a39794dee6f580e0a23848308/src-tauri/crates/managed-simulation/src/simulation.rs#L517-L573) here advances each drone separately. It supplies no collision or aerodynamic interaction between drones.

**Two worlds** let us reuse the same local name, check the address and ask whether feedback crosses the boundary through the controller. The starting positions and bodies differ. The worlds share signals. They are neither independent trials nor two actions from one common start.

**Is this a practical question?** [Rudin and colleagues](https://proceedings.mlr.press/v164/rudin22a.html) used many simulated robots for parallel training and tested policies on a physical robot. Here we test routing and what survives in records. Another risk is combining measurements of different ages. [Wu and colleagues](https://doi.org/10.1109/TCAD.2024.3446709) analysed a real synchronization policy that can reuse an earlier reading. That can be intentional. The [substitution experiment](../audit/research/wrist-command/RESULTS.md) asks what happens if a later export hides the times. We observed no mixing of steps or destinations in these complete records. We have no frequency estimate for a faulty export.

---

## Which address belongs to the command?

![The two wrist requests differ. Returning east velocity to the drive cells can affect west. Returning west velocity to the brake cells can affect east. Bars show changed steps per input.](../assets/figures/world-returns.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/world-returns.png) The two wrist requests differ. Returning east velocity to the drive cells can affect west. Returning west velocity to the brake cells can affect east. Bars show changed steps per input. [Original figure](../audit/research/wrist-command/figures/world-returns.svg)

Each path shows the cells that directly supply commands to the other world. West feedback also adjusts a trim cell that supplies only west. A return means that the estimated velocity of a drone changes the input to model cells at the next step. A rounded adjustment can be zero. The bars compare separately executed simulations. The inputs are ten fixed sets of initial currents. Both tested releases give the counts shown. New comparison in pid-rs.

---

## How do the five cells control three drones?

NEST runs two neural simulations for one controller. The first simulation runs two drive cells. The second runs two brake cells and one trim cell. These names describe what the cells do in the program. A spike is a firing event in one model neuron. Each step lasts 20 milliseconds. CREBAIN receives requests on three axes per drone. Four coordinates are always zero by design. The other five have names. The labels wrist, elbow and lift identify commands, with no anatomy implied.

**Units and order.** Use integer millimetres per second squared for a request. Let $`d_0,d_1`$ be the spike counts of drive cells zero and one. Let $`b_0,b_1`$ be the corresponding brake counts and $`r`$ the trim count. For each coordinate start from zero. Add each item in its row from left to right. After **each** addition, replace any value below −5,000 by −5,000 and any value above 5,000 by 5,000. Divide the final integer by 1,000 for the request in metres per second squared.

| World | Drone | Part and axis | Additions in order |
|---|---|---|---|
| east | alpha | wrist, x | $`-1000(b_0+b_1)`$, $`-100d_0`$, $`1000d_1`$ |
| east | alpha | elbow, y | $`200b_0`$, $`250(d_0+d_1)`$ |
| west | bravo | wrist, x | $`500(d_0+d_1)`$, $`500b_1`$ |
| west | bravo | elbow, y | $`-100d_1`$ |
| west | charlie | lift, z | $`500d_1`$, $`-500r`$ |

In the axis column, x, y and z are direction names. On input 00, step one, the counts in the order $`d_0,d_1,b_0,b_1,r`$ are 0, 3, 2, 1, 3. East wrist gives −3,000 plus 0 plus 3,000, or zero. West wrist gives 1,500 plus 500, or 2,000. Using the first brake cell here would give 2,500 and is wrong.

---

## When does a shortened address lose the request?

Keep both feedback links active. Query one command in a complete table by run and step, plus the fields below. A **key** is the combination retained for lookup. The next table gives the best possible result when only the retained fields can be used. This is a separate task from inferring feedback settings, where the reader cannot use a run identifier. A repeated key need not imply a wrong command. Compare the actual values in each group. Ignore row order, file names and all unlisted fields. Each query has equal weight.

Each build supplies 10 runs of 64 steps with five queries per step. World and part give 3,200 distinct keys. Dropping the world leaves 640 steps with three names each. At each step `wrist` occurs twice, `elbow` occurs twice and `lift` once. Adding the axis makes no difference. Both wrists use x and both elbows use y.

| Retained after run and step | Keys | Keys with two answers | Wrong if forced | Decline for certainty |
|---|---|---|---|---|
| World and part | 3,200 | 0 | 0 | 0 |
| Drone and part | 3,200 | 0 | 0 | 0 |
| Drone and axis | 3,200 | 0 | 0 | 0 |
| Part with or without axis | 1,920 | 1,280 | 1,280 | 2,560 |

In all 640 wrist pairs and 640 elbow pairs the two values differ. A single answer per key must miss at least one of the two. Choosing the smaller at a tie attains that bound. It misses 64 east wrists, 576 west wrists and all 640 east elbows. The reader that must be certain declines both queries in each conflicting pair. It answers the 640 lift queries correctly.

**Two controls.** In a separate silent one-step case every request is zero. Losing the destination then hides no value. Conversely the [plan reader](https://github.com/sepahead/crebain/blob/89ef72fe93ef155a39794dee6f580e0a23848308/integrations/ncp2-routes/route_plan.py#L99-L120) permits names to recur across worlds. Calling west drone `bravo` by the name `alpha` and updating its references destroys both alternatives based on drone name. Keep the world.

---

## What did we change in the simulator?

The **east switch** controls feedback from the estimated x velocity of alpha to both drive cells. The **west switch** controls feedback from the estimated z velocity of charlie to both brake cells and the trim cell. Write one digit per switch, east first. A 1 keeps the feedback link. A 0 disables it for the whole run. In order, the settings are 11, 01, 10 and 00. The two-digit input numbers below identify current schedules separately.

Use the last velocity estimate in metres per second. At the start it is zero. For an active link multiply it by −20, round to the nearest integer with ties to even, then limit the result to the interval from −100 to 100. Add that number of picoamperes to each corresponding base current. With feedback disabled add zero. An active link can also return zero.

| Input | Drive 0 | Drive 1 | Brake 0 | Brake 1 | Trim |
|---|---|---|---|---|---|
| 00 | 0 | 1,200 | 900 | 600 | 1,100 |
| 01 | 2,000 | 0 | 0 | 0 | 0 |
| 02 | 0 | 2,000 | 0 | 0 | 2,000 |
| 03 | 2,000 | 0 | 2,000 | 2,000 | 1,200 |
| 04 | 1,200 | 1,600 | 0 | 900 | 600 |
| 05 | 1,300 | 1,200 | 1,600 | 1,900 | 200 |
| 06 | 700 | 1,100 | 500 | 1,500 | 600 |
| 07 | 600 | 1,800 | 1,700 | 700 | 500 |
| 08 | 800 | 800 | 0 | 1,400 | 800 |
| 09 | 1,600 | 1,500 | 1,200 | 1,900 | 1,200 |

All entries after the input number are base currents in picoamperes. We reused the [earlier design](../audit/research/wrist-command/packet.json). Five schedules were chosen directly. Five were generated once with fixed seeds. These selected inputs do not represent a sample of vehicles or tasks.

---

## What can a cell report?

Use the [NEST 3.10](https://github.com/nest/nest-simulator/blob/v3.10/models/iaf_psc_alpha.cpp#L247-L357) and [3.11](https://github.com/nest/nest-simulator/blob/v3.11/models/iaf_psc_alpha.cpp#L247-L359) cell model `iaf_psc_alpha` with no incoming synaptic spikes. The membrane potential starts at −70 millivolts. Take this rest value as the zero of the rise $`V`$ in millivolts. The cell emits a spike at a rise of at least 15 and resets. It then stays at rest for 20 updates of 0.1 milliseconds each.

For current $`I`$ in picoamperes, the membrane time constant of 10 milliseconds and the capacitance of 250 picofarads give an equilibrium rise $`10I/250=I/25`$ in millivolts. Let $`\rho=\exp(-0.1/10)`$ be the fraction of a deviation that survives one active update. The exact model gives the next rise $`\rho V+(1-\rho)I/25`$. A cell with zero base current receives at most 100 picoamperes. Its rise cannot exceed 4 millivolts because each update averages two values at most 4. Thus on input 01 both brake cells and the trim cell stay silent. A west adjustment cannot make them fire. The observed spike trains agree. The model argument assumes exact arithmetic.

**Time convention.** The recorder delay is one millisecond. Number steps by $`k`$ from 1 through 64. Use absolute event times in tenths of a millisecond. At step $`k`$ count spikes strictly after $`\max(0,200k-210)`$ and through $`200k-10`$ inclusive. Step one reads through 19 milliseconds. Step two reads after 19 through 39. The adjustment for step two starts at 20 milliseconds. It cannot change an earlier spike that appears in that window. In a 64-step run, the final millisecond of step 64 remains unread.

---

## Did either return change requests in the other world?

We ran both switches in all four combinations for each current schedule in NEST 3.10.0 and 3.11.0. That gives 80 runs with 64 steps each. Each starts from the same five base currents as its matched runs. Initial positions in metres are (0, 0, 5) for alpha, (10, 0, 5) for bravo and (−3, 4, 9) for charlie. Initial velocities are zero. The [fixed route](https://github.com/sepahead/crebain/tree/89ef72fe93ef155a39794dee6f580e0a23848308/integrations/ncp2-routes) uses two workers and two NEST processes with one thread each. The processes exchange messages over local pipes.

For each matched pair, count a step once if any request in the other world differs. Compare the same input and step in both runs. The other switch stays fixed. Its signal can still change. Each row gives the result in **each** release. The releases agree and share the same inputs and much of the same software.

| Remove | Compare | World tested | Inputs affected | Steps changed | Mean per input |
|---|---|---|---|---|---|
| East | 11 and 01 | West | 8 of 10 | 114 of 640 | 11.4 |
| West | 11 and 10 | East | 5 of 10 | 79 of 640 | 7.9 |
| East | 10 and 00 | West | 8 of 10 | 112 of 640 | 11.2 |
| West | 01 and 00 | East | 5 of 10 | 79 of 640 | 7.9 |

For example, the first row sums 9, 0, 15, 1, 7, 16, 15, 24, 27 and 0 changed steps. Divide 114 by ten schedules. The 640 steps are repeated observations. The differences include later effects through either loop. They establish effects of the switch changes in these simulations. They give no evidence of a benefit to control.

---

## Trace the changes through time

**East affects west.** On input 07 at step five, the estimated east velocity is about −0.02951 metres per second. Multiplying by −20 gives about 0.5902. At step six, east feedback adds one picoampere. With both links active, drive cell zero fires at 105.0 and 116.8 milliseconds in this window. With only west active, the times are 105.1 and 117.0. Both give two spikes. The requests still agree.

At step 13 the counts of drive cell zero are two with east active and one with east off. Drive cell one gives five and brake cell one gives two. The west wrist requests in millimetres per second squared are $`500(2+5+2)=4500`$ and $`500(1+5+2)=4000`$. This is the first step of any input at which this switch changes a west request with west feedback on.

**West affects east.** On input 04 at step three, the estimated west velocity is about 0.03652 metres per second. The step-four adjustment is −1 picoampere. Brake cell one first changes its spike times at step seven. At step 17 it gives two spikes with west active and three with west off. Brake cell zero gives none. The drive counts are three and four. With east feedback active, the first differing east wrist requests are $`-2000-300+4000=1700`$ and $`-3000-300+4000=700`$.

**Check the output separately.** Across all 2,560 steps per release, the applied acceleration equalled the request on all nine axes. The body reported no actuator saturation. The earlier limit on each sum still matters. For example, on input 05 at step 43 with both links active, eight brake spikes first give −8,000. Limiting that to −5,000, limiting again after four drive spikes subtract 400 and adding 3,000 gives −2,000.

---

## Can the commands identify the switches?

![Each row compares all four settings at one input. At input 00, east distinguishes all four. At input 03, west does. Neither can do this at inputs 01 or 09.](../assets/figures/switch-histories.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/switch-histories.png) Each row compares all four settings at one input. At input 00, east distinguishes all four. At input 03, west does. Neither can do this at inputs 01 or 09. [Original figure](../audit/research/wrist-command/figures/switch-histories.svg)

Guess the two switches from the named requests and known input. The right column counts errors when using both worlds. A group with four equal letters costs three errors if the reader must answer, or four refusals for certainty. Two pairs of equal letters cost two errors or four refusals. Use all ten inputs and four settings once per release. This is a finite lookup on the observed records. New comparison in pid-rs.

---

## What would the best lookup do?

Use one whole run as the case. The setting is the answer to recover. The input number and release are known. Compare exact ordered histories of the named requests. Do not use the plan, feedback, file name, run identifier, row position among runs, state estimates or other clues. Assume that the reader knows the complete table of possibilities. This favours the reader. A loss here cannot be blamed on inadequate training.

At a fixed input group the four settings by identical histories. A **prefix** is the part of a history from step one through a specified step. For each distinct prefix give one answer. A wrong pair costs one, even if both digits are wrong. Choose the first compatible setting in the order 11, 01, 10, 00. All four settings have equal weight. No rule can answer correctly for two distinct settings in the same group. Thus if there are $`m`$ distinct prefixes the fewest errors are $`4-m`$. For certainty answer only for groups of size one.

At step one every setting has the same history within its input. There are ten groups. The forced rule makes 30 errors. A certain reader must decline all 40. By step 64 both worlds together distinguish all four settings on six inputs, two groups of two on two inputs, and just one group on the other two. Thus there are $`6\cdot4+2\cdot2+2\cdot1=30`$ distinct cases when the input is retained. The best lookup makes $`40-30=10`$ errors. It must decline $`4\cdot4=16`$ for certainty.

Keeping two trusted bits that directly record the settings gives zero errors. This simple alternative should be the first choice when designing a log for this question. It records which links were enabled. It cannot alone establish that feedback changed a request. The harder question concerns an existing record that lacks these fields.

---

## How can synergy be zero?

**Which PID?** Use the categorical shared exclusions of [Makkeh, Gutknecht and Wibral (MGW), equations 6–8, 15a–b and 17](https://arxiv.org/abs/2002.03356v5). A local contribution refers to one observed case. A cumulative value measures the information available under one matching rule. An atom is the remainder assigned to one part of the decomposition. Use natural logarithms, denoted by $`\ln`$, for units of nats.

Fix a release, input and last step. The target $`T`$ is the ordered switch pair. Its four settings each have probability one quarter. Sources one and two are the east and west prefixes. For a query let $`a,b,j,u`$ be the numbers of settings that match east, west, both and at least one, respectively. All include the query. Then $`u=a+b-j`$. Matching both makes one contribution to the union.

If $`n`$ settings match, exactly one has the true target. The conditional probability of that target is $`1/n`$. Its local log ratio relative to one quarter is $`\ln(4/n)`$. Use $`n=u`$ for the shared atom, $`a`$ for east alone, $`b`$ for west alone and $`j`$ for both. Subtract the shared atom from the two individual values to obtain the two unique atoms. Subtract these three atoms from the joint value for the synergy. Denote that last remainder by $`s`$. This gives

```math
s=\ln(4/j)-\ln(4/a)-\ln(4/b)+\ln(4/u)
  =\ln\!\left(\frac{ab}{ju}\right).
```

**Why copying applies.** Let $`E`$ stand for the east prefix, an ordered list of the two east requests at each step. For each value $`t`$ of $`T`$ there is exactly one such list $`e`$ in this table. Replace the target by the ordered pair $`(E,T)`$. Observing this pair determines $`T`$ from its second coordinate. Conversely, every row with $`T=t`$ has $`E=e`$. Thus the event $`(E,T)=(e,t)`$ contains exactly the same rows as $`T=t`$. All its probabilities, even after restricting the rows to matches, agree. The first coordinate now copies source one, as required by the [pid-rs target-copy identity G8](../audit/evidence/finite-target-copy-mgw-synergy.md). Substitute $`a/4,b/4,j/4,u/4`$ for its east, west, joint and union probabilities. The factors of four cancel and give the same formula as the direct calculation.

---

## What does a zero tell us?

Substitute $`u=a+b-j`$ in the product difference. Then $`ab-ju=ab-ja-jb+j^2=(a-j)(b-j)`$. Both factors are nonnegative. Thus $`s`$ is zero precisely when one set of matches contains the other. The direction may depend on the observation.

At input 00, step 64, the setting 11 matches only itself in east. In west it matches 11 and 10. Thus $`(a,b,j,u)=(1,2,1,2)`$. The factor inside the logarithm is one. On input 03 the roles reverse. Every one of $`10\cdot64\cdot4=2560`$ local factors per release is exactly one. There is no cancellation between positive and negative values. Each table fixes the release, input and last step. It contains four equally weighted settings, with one history pair per setting. If a setting could give several different east histories in that table, the target need no longer determine the east prefix. The copy argument would then need a new premise.

**The final mean.** Give the ten inputs equal weight. At the final step the products of the factors inside the logarithms for the shared, unique east, unique west and synergy atoms over 40 cases are $`2^{44},2^8,2^4,1`$. Take the logarithm of each and divide by 40. The four signed means in nats are $`1.1\ln2`$, $`0.2\ln2`$, $`0.1\ln2`$ and zero. They add to $`1.4\ln2`$, the joint information. For example, each side alone distinguishes all settings on inputs 04, 06 and 07. Each contributes four shared factors of four. On five other inputs all shared factors are two. On the last two inputs they are one. Thus the product is $`4^{12}2^{20}=2^{44}`$. The unique east factor is $`u/a`$. It is two on inputs 00 and 05 and one elsewhere. The unique west factor $`u/b`$ is two on input 03 and one elsewhere. Each such input supplies four factors.

**Decision.** A location can be the better one on some inputs and the worse one on others. With natural logarithms the east record supplies $`(1.1+0.2)\ln2`$ nats and the west record $`(1.1+0.1)\ln2`$. Using both retains both unique contributions. Zero synergy does not select a fixed side. Direct comparisons identify the better side. The project identity explains why the PID value is consistent with those differences.

---

## Can one side always suffice?

**Two constructed controls.** Use four equally likely settings with a distinct target for each. Let the observed east and west pairs in setting order be (0,0), (0,1), (1,2), (2,2). At each observation one side matches only itself. All local synergies vanish. Neither side alone distinguishes all four. For comparison, with pairs (0,0), (0,1), (1,0), (1,1) we have $`a=b=2`$, $`j=1`$ and $`u=3`$. The local synergy is $`\ln(4/3)>0`$ at every observation. These are tests of the calculation.

**All choices on the recordings.** Choose the world before recording each input. There are two choices for each of ten inputs, thus $`2^{10}=1024`$ tables. Test all of them. A table must select the same side for all four settings at an input. Give it no access to the settings.

| Wrong of 40 at step 64 | Declines of 40 for certainty | Tables |
|---|---|---|
| 10 | 16 | 128 |
| 12 | 20 | 384 |
| 14 | 24 | 384 |
| 16 | 28 | 128 |

To match the final result of both worlds, select east for 00 and 05, west for 03. The remaining seven inputs each allow either choice. That gives $`2^7=128`$ tables. Choosing the other side on any one of the three specified inputs adds two errors. There are three ways to make one such change and three to make two.

Only 16 tables preserve the first step of separation for **every** pair. Also select east on 04 and 06 and west on 07. Four choices remain open. On 04 east first separates 10 and 00 at step 49. West needs step 54. A correct final score would hide this delay.

---

## How many individual fields do we need?

![For inputs 05, 03 and 07 the first differing field is respectively east elbow, west lift and west wrist. The first two fields preserve final distinctions. All three are needed to preserve the earliest differences.](../assets/figures/earliest-fields.png)

[![Zoom in](../assets/zoom.svg)](https://raw.githubusercontent.com/sepahead/pid-rs/main/assets/figures/earliest-fields.png) For inputs 05, 03 and 07 the first differing field is respectively east elbow, west lift and west wrist. The first two fields preserve final distinctions. All three are needed to preserve the earliest differences. [Original figure](../audit/research/wrist-command/figures/earliest-fields.svg)

Read each pair downwards. Each comparison uses the same base currents, with west feedback on in the first row and off in the second. East feedback stays on. Compare 11 with 10 in the previous notation. The numbers are simulated requests. The two required fields preserve the distinctions available in the full record. Even that record can leave the setting unknown. New placement analysis in pid-rs.

---

## Why are two fields enough at the end and three for timing?

Fix the same subset of named commands for every run. Compare settings two at a time for each input. The first step at which any retained field differs is the first step at which the histories can differ. This follows because equality of histories means equality of every entry at every preceding step and the present one. When no such step exists the two histories agree throughout.

There are six pairs among four settings and ten inputs. In each build, 44 of these 60 comparisons differ at some step with all five fields. For each of the $`2^5=32`$ subsets, find the first difference for all 60 comparisons. Check the first steps again by comparing whole prefixes.

* **Necessity for the final distinction.** On input 05, only east elbow ever differs between 11 and 10. On 03 only west lift ever differs for that pair. Omitting either field loses a distinction.
* **Sufficiency.** These two fields separate all 44 pairs separated by all five. Exactly eight subsets pass because the other three fields can be kept or dropped.
* **Necessity for timing.** For 11 and 10 on input 07, only west wrist differs at step 15. The other four fields agree through that step. They cannot recover the earlier distinction.
* **Sufficiency for timing.** Keeping the two fields alone delays four comparisons on 04 from step 17 to 19 and two on 07 from step 15 to 16. Adding west wrist removes every delay. Exactly four subsets pass because two fields remain optional.

This is a finite minimum among fixed subsets for these inputs. It does not measure storage in bits. A different encoding, a trusted record of switch settings or new simulation conditions can change the answer.

---

## When can the interpretation fail?

**If the input number goes missing.** The first request vector from either world distinguishes all ten input schedules here. This allows identification after recording. It cannot supply the recorder with an input number before it chooses a side. For a constructed counterexample, number three inputs by 0, 1, 2 and four settings by 0, 1, 2, 3. In both worlds return the remainder after dividing the sum of input and setting by four. With the input known, subtract it and take the remainder. Without it, at least two inputs must use the same side. For one retained value these inputs need different settings, even if the side is known.

**If one world can be replaced.** On input 04, step 64, either clean side identifies all settings. The shared value alone is then $`\ln4`$ nats. Knowing which side survived would suffice. Now allow arbitrary replacement of one side without telling the reader which one. Construct a report from east 11 and west 01. The report differs from the clean 11 case only in west and from the clean 01 case only in east. It is inconsistent with a clean history. Detection still leaves two possible originals.

This applies the [pid-rs recovery criterion J6](https://github.com/sepahead/pid-rs/blob/main/reading/decisions.md#when-can-the-target-survive-a-false-reading). Any two explanations must agree on every field protected by both. Conversely if they agree there, combine their protected fields and fill any remaining fields arbitrarily. This proves that every such intersection must determine the target for recovery to be certain. Here the two possible surviving sides have no field in common. A changing target cannot be recovered from that empty observation. The altered report was constructed to test the rule. We found no such transmission failure.

---

## Does this experiment use a learned world model?

A **learned world model** is a program fitted to observations to predict what happens after actions. In this context “dreaming” means using sequences generated by that model to plan or train a policy. A policy is a rule for choosing commands. This use of the word makes no claim about sleep.

* [Ha and Schmidhuber](https://papers.neurips.cc/paper_files/paper/2018/hash/2de5d16682c3c35007e4e92982f1a2ba-Abstract.html) trained a controller in a learned environment and tested it in the original task.
* [Hafner and colleagues, PlaNet](https://proceedings.mlr.press/v97/hafner19a.html), used a model learned from images to plan by comparing possible sequences of actions.
* [Hafner and colleagues, Dreamer](https://pmc.ncbi.nlm.nih.gov/articles/PMC12003158/), trained a policy and a value predictor with trajectories generated by a learned model.

CREBAIN used programmed dynamics here. The [separate readout study](../audit/research/spiking-readout/RESULTS.md) trained a rule for choosing commands. It did not fit a model of their consequences. Replaying a transcript checks recorded exchanges. It cannot show that one could restore the complete state and obtain the outcome of a different action.

**What pid-rs contributes to a future test.** Before training on a shortened record, check whether two different original actions could give the same training input. Keep the action, its destination and the time of its effect. Also test whether the retained state and action identify which next observation belongs to them. Correct action labels alone do not ensure correct transitions, accurate predictions or useful learning.

---

## How could one test imagined alternatives?

**Proposed experiment.** Reserve complete runs before training. From each unseen history ask the learned model to predict the consequences of candidate commands. Use only observations available to the policy. Save predictions and the selected command before viewing the outcomes. Fix the time horizon, target position, admissible actions, rule for resolving ties and subsequent controller in advance.

For each alternative restore both worlds, both neural simulations, pending events, filters and random states. First repeat the original command and check the whole subsequent history. Stop if that control fails. Then change only the selected request after combining the signals and before the body responds. Preserve feedback inside each branch and prevent feedback between branches. This requires a tested restoration procedure. No such test was part of these runs.

**Two different questions.** Compare position predictions with observed positions, in metres. For a control decision, use distance to the target at the fixed horizon. Subtract the smallest distance achieved by any executed alternative from that of the selected command. Compare this excess distance with a simple controller and with direct simulation under the same time and data budget. For a learning claim compare policies trained with and without imagined sequences on new starts. Match allowed observations and computation. Reserve any extra state used for restoration for the evaluator. Count one start as a matched unit and keep shared histories together.

**Scope.** The [CREBAIN simulator](https://github.com/sepahead/crebain/tree/89ef72fe93ef155a39794dee6f580e0a23848308) and [Neuro-Cybernetic Protocol software, version 2.0 release candidate 8](https://github.com/sepahead/NCP/tree/52716db0f7448b1caf7ddc1bb9ddd788d34f69a0) are evolving research software. Both can contain bugs. Agreement can reproduce a shared defect. This analysis changes neither the protocol nor the controller. Physical transfer requires a separate test.

---

## Rust implementation and computational cost

The [Rust client](../audit/research/wrist-command/histories.rs) uses the categorical functions `discrete_sxpid2` and `discrete_sxpid2_averaged` in `pid_core::stable::categorical`. We used Rust 1.91.1, release optimization and no default features at [pid-rs revision c03972a3](https://github.com/sepahead/pid-rs/tree/c03972a37d57e4793e75eb251c0c9c32673d981b). There is no separate feature switch for this calculation.

At each step give equal prefixes the same integer. Each source matrix has four rows and one column, with one to four occupied labels. The target has four distinct labels. There are four occupied joint rows. Include zero additional mass for every other combination. Compute all local and average atoms and compare two ways to get the averages. For 1,280 tables and two constructed controls, [the reader](../audit/research/wrist-command/rust_history.py) checked 99,996 numerical values. The maximum absolute difference from the high precision log calculations was below $`9.1\cdot10^{-17}`$ nats. Only the integer products establish the exact zeros.

**Cost for this design.** For a run of $`L`$ steps the client stores the five histories for four settings using $`20L`$ signed integers. Repeated comparisons of whole prefixes can inspect a number of entries proportional to $`L^2`$. There are two calls per step on four rows. The [offline Python calculation](../audit/research/wrist-command/worlds.py) also reads the recorded events. It tests 32 field subsets and 1,024 tables of choices. It uses no training or resampling. The client limits input to 524,288 bytes and rejects incomplete cases. The checks stop on an error or timeout. No execution time or hard deadline is claimed. Simulation and proof checking are separate.

An artificial intelligence assistant developed the comparison and checked the records. Advisory reviews shared the inputs. The results are retrospective. They do not establish priority, independent confirmation or a performance record.

---

[Previous · Can a disagreement bound train a useful controller?](readout.md) · [Guide](../MATHEMATICAL_RESULTS_GUIDE_CURRENT.md) · [PDF pp. 306–325](../output/pdf/mathematical-results-guide-current.pdf) · [Next · Can we tell whether the room is occupied?](room.md)
