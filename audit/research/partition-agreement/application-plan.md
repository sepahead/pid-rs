# Did the exchange preserve distinctions between spike trains?

**Application plan N1. 22 December 2026.** A retrospective development
study. We knew the earlier channel-copy pattern and event totals.
The candidate matching bound, its proof and the test data were visible.
There is no selection-unbiased test. This is a new analysis of existing
simulations, with no new biological experiment or clinical inference.

Use NCP source `479ae410bc30695eb531def32239f5ed33eb0a09`.
Export `benchmarks/nest-campaign/music-threads` and `harness` in that
campaign. Check the original six inputs against `replay.sha256`.
Read the [conditions](https://github.com/sepahead/NCP/blob/479ae410bc30695eb531def32239f5ed33eb0a09/benchmarks/nest-campaign/music-threads/README.md).
The archive `trains.jsonl.xz` has SHA-256
`b9228b8e50d2776788a640e0a8812957620c1a3b534617f7bafa9afc80b9483a`.
The [original comparison](https://github.com/sepahead/NCP/blob/479ae410bc30695eb531def32239f5ed33eb0a09/benchmarks/nest-campaign/music-threads/replay.csv)
has SHA-256 `3800af403c1ed707604b54393fc17b3577bcd6a186412c064242607f1a425cb5`.
Compare its recorder and receiver digests per run. NEST 3.10.0 and
MUSIC 1.2.1 were connected using Open MPI 5.0.10. NCP stores the study.
This exchange used no NCP messages.

For every seed 20261025 to 20261032 and thread count 1, 2, 4 and 8,
verify the individual and list forms of the connections and report both.
Do not treat the two forms as independent. Within that simulation use
the NEST recorder as the reference for the exchange. Use the same
channel number and the same simulation grid for comparison. No matching
of individual runs between thread counts. Preserve copies at equal times.
The empirical population for each question is fixed, with equal weights.

1. Choose one of 1,000 channels. The two categorical labels are the complete
   sequences of times locally and remotely. Equality includes multiplicity.
   Compare literal identity with the best one-to-one relabelling of the
   **train values** within this run. Check whether every local train is
   distinct. If so the maximum matching has one edge per distinct receiver
   train. Use the receiver group sizes as a second derivation of the bound.
   If a premise fails, stop and retain the evidence. Test the original
   mapping separately. A bijection of train values is no guarantee of
   correct physical channel identities. Deliberately rotate the local
   train list by one position as a negative control.
2. Choose a channel and a one millisecond interval. A bit indicates at
   least one spike. The intervals are open on the left and closed on the
   right, from 0 to 2,000 milliseconds. Each covers ten consecutive
   indices of the time grid. Require indices from 1 through 20,000.
   Record multiple spikes in one bin and the exact binary table. Test
   literal equality, bit reversal and the two constant actions. Give
   the number of missed active bins and false alarms separately.
   Also give the fraction of active bins missed and the fraction of silent
   bins called active when each denominator is positive. Compare the
   matching loss with the bound and with variation of information.
   Use marginal and intersection counts, then a second direct binned
   calculation. This is an offline comparison, with no deadline model.

Check both informative unique terms directly from positive cells with
the categorical shared exclusions of Makkeh, Gutknecht and Wibral.
Use natural logarithms. A target is unnecessary for these components.
Use a constant target for a compiled check, verifying the signed terms
separately. Complete both normal and optimised modes. Use the same
tolerance as the [finite test](plan.md). Check an out-of-range time,
swapped receiver channel, dropped event, missing run, changed order,
incorrect form and a bin-edge error. Preserve original failures.

Keep all 64 records per resolution. For each configuration give the mean,
sample standard deviation (divisor seven), median and range over the eight
seeds. Do not infer independence, unbiasedness, a causal diagnosis,
relative speed or a universal property of MUSIC. Different thread counts
can change the simulation itself. Report whether a bound actually helps
and when direct comparison is simpler. No optimisation of grouping, time
resolution or selected seeds. No claim about a PID learner or spike
generation by a particular neuron.
