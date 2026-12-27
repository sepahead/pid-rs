# Can we distinguish a real negative mean from a rounding error?

This is a fixed worked example for C5, supplementary to [the check
plan](PLAN.md). It uses the exposed [negative example](../examples/negative.json).
The calculation below was known before writing the check. It is an
illustration of the exact sign rule. It has no test of scientific priority
or new population statement. The data are constructed counts.

## Inputs and prediction before the additional check

Use categorical shared exclusions of Makkeh, Gutknecht and Wibral (2021),
[equations (6), (13)–(15) and (17)](https://arxiv.org/abs/2002.03356v5).
Use the same revision and implementations as in the main plan. Count
each observation once. Target 1 occurs on 101 and 110 and target 0
on 111. Add the source triple 122 with target 0 exactly $m$ times and
with target 1 exactly $2m$ times. Test $m=0,1,7,10^{17}$. For zero, omit
the last two rows. The total is $N=3(1+m)$. Both target proportions are
unchanged. Match source 2 **or** source 3. The lower rule also accepts
a match at source 1. It always accepts because source 1 is constant.
Its signed product is one.

For an occupied query, divide the fraction with the query target
among matches by its fraction among all observations. The first two
ratios are $(1/2)/(2/3)=3/4$ each. The third is $(1/3)/(1/3)=1$.
At the added triple the matched target proportions equal those in
the entire table. Its ratios are one. Thus the cumulative and atomic
signed products are both $9/16$. The exact signed atom is
$\ln(9/16)/N$ nats. Since $0<\ln(16/9)<7/9$, its magnitude at the
largest count is below $3\times10^{-18}$ nats. The inequality follows
by integrating $1/t<1$ from just above $1$ to $16/9$.
The count limit of the reader is finite. We draw no limiting
claim for that reader.

## Scope of the test

Run one deterministic script in standard and optimized isolated Python.
Require exact input order, count limits and round-trip encoding using the
original reader. Compare the labelled cumulative and atom products for all
18 rules against direct target counts followed by inversion ordered by
inclusion of the eight agreement patterns. For the atom at source 2 or 3,
independently use the two rules just described. Confirm that replacing
one added target 1 by 0 at $m=7$ breaks the unchanged-proportion test
and the claimed sign product. Reject the wrong inner operator **and**
on the original three observations. Do not construct powers of huge
integers or expand the repeated rows. Limit a single execution to 60
seconds. Stop on any failure and retain the result before revision.

Only `small.py` and its recorded output belong to this auxiliary
calculation. This is an open, deterministic development check. Input,
selection, arithmetic and check are exposed. A second reading can
find mistakes but shares the same definition. Neither an isolated judge
nor an independent empirical sample is claimed. No Rust execution of
the expanded table is proposed. This case compares exact values with a
hypothetical absolute cutoff. It does not show how a particular binary
will round this large input.
