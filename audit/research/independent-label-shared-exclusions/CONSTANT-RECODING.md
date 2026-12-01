# Replacing a sensor label and selecting observations

Sepehr Mahmoudian, 27 November 2026. Cite this note with the exact repository commit or release. [Software citation](../../../CITATION.cff)

The occupancy recording provides the target and two motion-sensor readings. The analyst chooses which other sensor data to retain. Let $R$ denote the sensor data to keep, $T$ the recorded number of people and $C$ the pair of motion-sensor readings. The October report calls the retained data $X$. An observation is one complete recording. The empirical probability of a pair $(r,t)$ is the fraction of recordings with that pair. [Archived October report, lines 45–72 and Section 2](../../archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/CONSTANT_CHANNEL_OCCUPANCY_SCREEN_2026_10_12.md.txt)

**Replacing the label** assigns one value to $C$ in every observation. Every $(R,T)$ pair keeps its original frequency, including pairs whose original label was different. **Selecting a label** keeps only observations that originally had $C=c$. If the label occurs, the resulting frequencies are $P(R=r,T=t\mid C=c)$. They agree with the original frequencies exactly when $P(R=r,T=t,C=c)=P(R=r,T=t)P(C=c)$ for every pair. Independence of $C$ from $(R,T)$ guarantees this equality for every observed label. If the label never occurs, there are no observations on which to calculate a conditional frequency.

Each triple below gives the retained reading, target and original label, in that order. Each listed triple occurs once.

| Original observations $(R,T,C)$ | Replace every label by 0 | Select the observations originally labelled 0 |
|---|---|---|
| $(0,0,0),(0,0,1),(1,1,0),(1,1,1)$ | The pairs $(0,0)$ and $(1,1)$ each occur twice, with probability $1/2$. | Two observations remain. Both pairs still have probability $1/2$. |
| $(0,0,0),(1,1,1)$ | Both pairs still have probability $1/2$. | One observation remains. The pair $(0,0)$ has probability 1. |

Selecting label 2 from either table yields an empty sample. Replacing every label by 2 preserves all the original pairs.

Equality for one selected label can also occur when the label depends on the target. In the four-observation table, change the label of $(1,1,1)$ to 2. The original pair frequencies and the frequencies at label 0 stay the same. Label 1 now occurs only at target 0, and label 2 occurs only at target 1.

## What the October recording establishes

Lines 71–72 say that filtering to motion label 00 would change the marginal distribution of the retained data and target. The recorded counts support that statement for these observations. Of the 8,931 observations with that label, 8,204 have zero occupants. Of all 10,129 observations, 8,228 have zero occupants. The fractions $8204/8931$ and $8228/10129$ differ. The target frequencies changed, so the joint frequencies of $(R,T)$ also changed, whatever retained sensor data the analyst chooses. The four-observation example above shows why a different recording can give equality. [Original count table and definitions](../../archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/CONSTANT_CHANNEL_OCCUPANCY_SCREEN_2026_10_12.md.txt) · [UCI Room Occupancy Estimation](https://doi.org/10.24432/C5P605)

The archived source is §2 and lines 71–72 of <code>audit/archive/retained-worktree-fragments-20261113/payload/shared-pending-v1/output/CONSTANT_CHANNEL_OCCUPANCY_SCREEN_2026_10_12.md.txt</code>. Its SHA-256 is <code>f80ce815ac954bedad6e1885ca5676839afabb2d2f41084543379c6910d9c65d</code>.

From this study directory, run <code>python3 -I -S -B check_recoding.py</code> to reproduce the counts and fractions using the Python standard library. The program reads the cited archived table and compares its bytes with the recorded digest. [Exact check](check_recoding.py) · [Recorded output](CONSTANT-RECODING.json) · [How an independent label changes shared information](README.md)
