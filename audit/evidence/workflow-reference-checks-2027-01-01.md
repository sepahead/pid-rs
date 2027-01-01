# Can several tests agree on the wrong answer?

Sepehr Mahmoudian · 1 January 2027. Cite the exact project revision and the
[software](../../CITATION.cff). The [mathematical workflow](../../MATHEMATICAL_PROBLEM_SOLVING_WORKFLOW.md)
and [printed version](../../output/pdf/mathematical-problem-solving-workflow.pdf)
give the method. This review records a fault in an earlier check, a smaller
test that reproduces it and the consequences for the [applications](../research/result-map/APPLICATIONS.md).

**Result.** The same 930 exact comparisons passed after the repair. All
18 input tables and their complete lists of labelled products gave the
same results. The 14 sensor tables still give 148 zero signed means
among 252. One of these 148 had a small nonzero decimal.
Three other small decimals referred to separate components.
One was informative and two were misinformative. All four values
were exactly zero. The [four entries](../research/component-bounds/README.md)
refer to room data. The earlier helper
could accept an invalid group label if it came from a faulty calculation.
The actual calculation supplied valid labels.

## What supplies the expected answer?

A test oracle gives an expected result for a stated input. It can be
a count, a second algorithm or an independently proved range. Agreement
with it has a specific meaning. Two implementations that both require
all inputs to match can agree on the wrong sign.

[Makkeh, Gutknecht and Wibral (2021), Section II, equations 1–3 and 6–8](https://arxiv.org/pdf/2002.03356v5)
define categorical shared exclusions. Each group matches if every
reading in the group matches. A row enters the pool once if any group
matches. Local shared information compares the conditional probability of
the observed target in the pool with its probability in the full table.
The natural logarithm of this ratio gives nats. The paper uses bits.
Multiplication by the natural logarithm of two converts bits to nats.

Each of the next four rows has probability one quarter. Each input is
a separate group. The query has both inputs and the target equal to zero.

| First input | Second input | Target | Which inputs match the query? | Pool weight in rows |
|---:|---:|---:|---|---:|
| 0 | 0 | 0 | Both | 1 |
| 0 | 1 | 1 | First | 1 |
| 1 | 0 | 1 | Second | 1 |
| 1 | 1 | 0 | Neither | 0 |

One of the three matches has target zero. The full table has two
zeros among four targets. The ratio is $(1/3)/(2/4)=2/3$. Its logarithm
is negative. Taking only the first row gives a ratio of two. Counting
the first row twice gives $(2/4)/(2/4)=1$. Three definitions therefore
give three different signs, including zero. This finite calculation
requires no fitted model or estimate of future performance.

Two other uses of the word have different meanings. A [forecast in the
fault study](../research/fault-tolerant-shared-exclusions/EXPOSITION.md)
knows the simulated mechanism and number of fields selected. It can
still miss the target. A *complete separation oracle* in the workflow
must terminate on every allowed input and return a checkable violation
or a certificate that there is none. The project used one below for
logical implication. Separate counts test numerical values.

## Why check the labels as well as the numbers?

The [earlier helper](https://github.com/sepahead/pid-rs/blob/4cc41ba448087d42b5a2aedee8f3096d5673a043/audit/research/result-map/attribution.py#L714-L752)
constructed its match rules from the supplied group labels. Each position
contributes a distinct power of two, starting at one. With two inputs the
only group numbers are 1 for the first input, 2 for the second and 3
for both. A family lists one or more groups in increasing order. No
group in the family may contain another. Thus the four families are
`(1,)`, `(2,)`, `(3,)` and `(1,2)`. A final comma marks a one-item
tuple in Python.

Five is one plus four. The earlier helper read only the first two
positions. It therefore interpreted five as one. Asking twice for
the first input also gives the same logical event as asking once.
It could accept `(1,1)` in place of `(1,)`. Both labels violate the
contract. The number of distinct match rules stayed at four.

For a minimal example, take just the first and last input pairs of the
table above. Set the target equal to the first input in both cases.
These are the two rows `000` and `111` with equal weights. Run this
probe in each checkout. The current program must reject both changes.
The archived program completed twelve comparisons for each.

```sh
python3 -I -S -B - <<'PY'
import runpy
module = runpy.run_path("audit/research/result-map/attribution.py")
rows = {(0, 0, 0): 1, (1, 1, 1): 1}
original = module["decompose"](rows)
check = module["direct_checks"]
if check(rows, original) != 12:
    raise RuntimeError("baseline")
accepted = []
for key in [(5,), (1, 1)]:
    altered = original.copy()
    altered[key] = altered.pop((1,))
    try:
        total = check(rows, altered)
    except ValueError as exc:
        if exc.args != ("family roster",):
            raise
        print(key, "rejected", exc)
    else:
        print(key, "accepted", total)
        accepted.append(key)
if accepted:
    raise RuntimeError("accepted invalid group labels")
PY
```

This probe stops with an error after reporting the two acceptances on
the old revision. Only the new revision passes. The [full controls](#how-to-reproduce-the-comparison)
also check the individual diagnostic messages. The earlier program already
constructed the canonical groups in its main calculation. The archive
of fourteen tables also compared its stored labels with those groups.
Neither fact made the helper a separate check of the labels.

## How can the checker construct the groups by a different method?

For a given observation, list the input positions that agree with it.
A match rule is a yes or no answer for each such list. The empty list
must give no. A complete match must give yes. Adding agreements to a
list that gives yes must keep that answer.

With two inputs, two lists remain undecided. With three inputs, six
remain. Try all four or 64 assignments of yes and no respectively.
Discard any assignment in which adding agreements can lose a match.
For every remaining assignment, take the smallest lists that give
yes. Here *smallest* means that no proper subset also gives yes.
There are four valid assignments for two inputs and eighteen for three.

This gives all permitted families exactly once. In a finite list
that gives yes, repeated removal of unnecessary positions eventually
reaches a smallest list. Conversely, every list containing that
smallest list gives yes. Two distinct smallest lists cannot contain
one another. The family of all smallest lists therefore determines
the original rule and is determined by it. This argument uses all
possible agreement patterns, even when a particular table never
contains some of them.

The [revised check](../research/result-map/attribution.py) builds this
list before reading the offered labels. It checks their exact types
and compares the whole set. Boolean true, the integer one and the
floating-point number one compare equal in Python. Only the integer
is a valid group number here. The check acts on the mapping it receives.
If a caller has already collapsed duplicate keys into one, the lost keys
cannot be recovered from that mapping. The study inputs have separate
byte checks, duplicate-key checks and checks of occupied cells.

## Why also check every sum?

An atom is the part left after subtracting the parts already assigned
to less restrictive rules. A cumulative value is the sum of all the
parts for one rule. If one rule accepts every pattern accepted by
a second, its part enters the cumulative value of the second.
The primary calculation orders groups by inclusion. The second uses
the complete sets of accepted patterns and checks their containment.

Let $N$ be the positive number of rows with repetitions and $a$ a
mean in nats. For the exact check use $\exp(Na)$. A sum of logarithms
turns into a product of positive fractions. For example, with `000`
and `111` each input alone, either input and both inputs give the
target with certainty. The target probability before the match is
one half. Each of these four cumulative means is $\ln 2$ nats. Thus
each cumulative product equals four. In order of shared, first unique,
second unique and joint remainder, the atom products are $(4,1,1,1)$.
A change to $(2,2,1,1)$ leaves the total and the first input correct.
Both the shared product and the product for the second input now give
two. Each should give four.

A label swap can also leave a symmetric example unchanged. In a
third test use equally frequent `000` and `101`. Only the first input
distinguishes the target. Matching the second input selects both rows,
so the shared and second unique means vanish. The first unique product
is four and the second is one. Interchanging them now fails.

## How to reproduce the comparison

At the repository root, run the following in a shell with CPython.

```sh
for opt in '' -O; do
  python3 $opt -I -S -B audit/research/result-map/attribution.py --self-test || exit 1
  python3 $opt -I -S -B audit/research/result-map/attribution_tables.py || exit 1
  python3 $opt -I -S -B audit/research/result-map/attribution.py --products || exit 1
done
```

The [input list and study checks](application-contributions-2027-01-01.md#how-to-repeat-the-numerical-comparisons)
identify the sixteen files by content. The four study functions that
call the slower route read eight files. Four of those files supply the
18 tables. The fourteen sensor tables, one stimulus table
and two office storage tables each have three inputs. The later office
sensor table has two. Check three products per family, for the
informative part, the misinformative part and their signed difference.
The count is $3(17\times18+4)=930$. Repeating a calculation in a second
Python mode does not double this count.

The quick test checked ten comparisons on sixteen files, 16 earlier
adverse cases, 49 additional changes and the pair of cancelling errors.
The additional changes comprise 24 group lists, eight invalid product
types or shapes including a zero, two inconsistent component ratios,
three wrong cumulative products and twelve invalid count tables.
Both modes passed with CPython 3.11.6, 3.12.16, 3.13.7, 3.14.9 and 3.15.0.
The separate product comparison passed in both modes of 3.15.0.
For each table the review also compared each earlier group number,
fraction numerator and denominator with the revised output. It used
the same input files and interpreter. Neither this comparison nor
the quick test repeated a simulation, fitted a new neuron model,
replayed a formal proof or measured a new population.

## Which small tables were checked in full?

The [separate enumeration](../research/result-map/attribution_tables.py)
writes each source group as a set of positions. For each query it
intersects the row numbers that agree within one group and takes
their union across groups. This counts a row once even when several
groups match it. Distinct rows with the same values still have distinct
numbers.

With two binary inputs and a binary target there are eight possible
rows. With three inputs there are sixteen. Let $m$ be that number
and $s$ the total count, here one, two or three. A table assigns a
nonnegative integer count to each possible row. Its counts sum to
$s$. Each table has one representation by a sorted list of $s$ row
numbers with repetition. Equivalently, insert $m-1$ separators
between or around $s$ identical marks. The counts are the numbers
of marks in the $m$ sections. Choosing the $s$ mark positions among
$s+m-1$ places gives $\binom{s+m-1}{s}$ tables. The calculation
compares this count with the number of different count vectors
visited at each size.

| Binary inputs | One row | Two rows | Three rows | Total tables | Products per table | Comparisons |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 8 | 36 | 120 | 164 | 12 | 1,968 |
| 3 | 16 | 136 | 816 | 968 | 54 | 52,272 |

All 54,240 products agreed on 1,132 tables in both modes of the
five Python versions. The program also compares every pair of
match rules for logical implication, using the explicit groups and
the accepted patterns. On the copies, exchanging the two unique
values left the output unchanged. With a constant second input
the same intervention failed the cumulative check as expected.

The enumeration is exhaustive for that small domain. The 18 study
tables above have different counts and alphabets. Neither comparison
establishes a result on unseen data. There is no assumption that
the constructed tables are equally plausible in a population. No
percentage of correct predictions is estimated.

## Which answer can be proved by a complete search?

The calculation uses an ordering of match rules. A mistake in its
direction changes which parts must be subtracted from a cumulative
value. The question is whether every pattern accepted by the first
rule must be accepted by the second. "Every" includes patterns absent
from the table. The order used to build the mathematical decomposition
does not depend on which rows happened to occur.

[Gutknecht, Wibral and Makkeh, equation (4.1) and Theorem 1](https://arxiv.org/pdf/2008.09535v2)
give the logical order. The [Lean proof in pid-rs](../formal/lean-sx-dnf-order/Candidate.lean#L11-L26)
formalizes the implication in both directions. Its [statement](../formal/lean-sx-dnf-order/Contract.lean)
and [derivation](../formal/lean-sx-dnf-order/EXPOSITION.md)
cover more general families. The order by itself gives no numerical
rule for the information shared by the sources.

A *complete separation oracle* here means a procedure with a proof
that it finishes and gives a checkable answer on every allowed input.
Here the input is two match rules for the same two or three positions.
They each consist of incomparable nonempty groups. Each rule has at
least one group. Within a group all positions must match. A match of
any group suffices for the rule. A pattern lists exactly the positions
that agree with a query.

For example, write $A$ for agreement at the first position and $B$
for agreement at the second. Write $AB$ for the group that needs both
and $A,B$ for the rule that needs at least one. With input query $00$
the four possible rows decide the question.

| Inputs | Matching positions | $AB$ | $A,B$ |
|---|---|---|---|
| 00 | $A$ and $B$ | Yes | Yes |
| 01 | $A$ | No | Yes |
| 10 | $B$ | No | Yes |
| 11 | None | No | No |

Thus $AB$ implies $A,B$. The converse fails on row 01 or 10.
On support restricted to 00 and 11 the rules agree. A proposed
observation from a counterexample needs a separate support check.
If a target restriction applies, check the target too.

### How to check every reason

Write $P$ for the first rule and $Q$ for the second. For each group
of $P$, look for a group of $Q$ contained in it, allowing equality.

1. If all searches succeed, return one choice per group of $P$ in
   order. Any pattern passing $P$ contains at least one of its groups.
   It contains the corresponding choice too. It must pass $Q$.
2. If a search fails, return the positions of that group of $P$.
   Make exactly those positions agree. This suffices for $P$.
   No group of $Q$ fits inside them. Thus $Q$ fails.

The [saved reasons](../research/result-map/match-implications.tsv) use
letters in input order. The letter $C$ denotes the third input when
there is one. Commas separate groups. `covers` gives a list of choices.
`miss` gives a pattern. In the example the choice $A$ works, and $B$
also works. Repeating a choice can be correct. The group $A$ suffices
for both groups of $AB,AC$ when testing whether $AB,AC$ implies $A$.

The [program](../research/result-map/attribution_tables.py) checks every
answer. It compares all patterns and the integer representation in
[the study calculation](../research/result-map/attribution.py).
The latter tests `before(conclusion, premise)` in this order because
a rule that accepts more patterns comes earlier. A direct count also
checks which terms enter each cumulative value.

With two positions there are three nonempty groups. With three
positions there are seven. The first list supplies three one-group
rules and one pair. The second list supplies seven one-group rules.
For two groups use two single positions in three ways, two pairs in
three ways or one single position and its complementary pair in three
ways. The only possible triples consist of all three single positions
or all three pairs. No other group can accompany the group of all
positions. If a single occurs with a pair there is room only for its
complementary pair. This accounts for $7+9+2=18$ rules and proves
that three groups suffice. Each search on two or three inputs thus
inspects at most nine group pairs, with at most three positions to
compare per pair. It stores at most three choices or one pattern.
This bound applies after input validation. It excludes the separate
exhaustive test and reconstruction of the numerical values.

### What ran

An ordered pair includes a rule compared with itself. For the check
of possible reasons, let $u$ be the number of groups of the premise,
$v$ the number of groups of the conclusion and $n$ the input count.
Each of the $u$ positions in a list of choices can use any of $v$
groups, so there are $v^u$ lists. The $n$ positions can agree or
disagree separately, so there are $2^n$ patterns. The calculation
tried every list and every pattern for each pair. A list is valid if
each choice fits its group. A pattern is valid as a counterexample
if it passes only the first rule.

| Inputs | Pairs | Implication holds | Implication fails | Valid lists out of all lists | Valid counterexamples out of all patterns |
|---:|---:|---:|---:|---:|---:|
| 2 | 16 | 9 | 7 | 10 of 22 | 8 of 64 |
| 3 | 324 | 129 | 195 | 176 of 1,032 | 390 of 2,592 |

The search found 138 true implications and 202 false ones.
Across the 340 questions there were 584 valid reasons among
3,710 candidates of the specified forms. The extra valid reasons
are alternatives for the same answers. A separate calculation
also generated the rules from all increasing truth tables. It tried
every possible string of choices drawn from the full list of subsets,
including the empty set and groups outside the conclusion. It found
the same valid lists and patterns. A choice outside the conclusion
cannot be a proof. These tests used the same interpreter, the same
source definitions and the same machine.

The reasoning uses no measured probabilities, approximations,
intervals, fitted parameters or random draws. No statistical
confidence or floating-point error bound applies to the counts.
The Python tests check this finite domain. The Lean proof concerns
logic. Its verified statement does not assert that the Python or Rust
implementation obeys it. Neither gives a complete search for all
possible defects in a program.

The three commands above include the comparison against the saved
list. To reproduce the list, use this additional check in a shell at
the project root.

```sh
set -eu
d=audit/research/result-map
f=$(mktemp)
trap 'rm -f "$f"' EXIT
for opt in '' -O; do
  python3 $opt -I -S -B "$d/attribution_tables.py" --reasons > "$f"
  cmp "$f" "$d/match-implications.tsv"
done
```

The SHA-256 digest of the table is
`daa59cdd61b7a9f38affa556239dd2cbb5598581ef51e34cbbf7bf415a118340`.
This fixes the displayed choices. The validation function accepts a
different correct reason. Reproducing the exact file also requires
the same order and the same first choices.

## A second defect in the draft of the new test

A second review challenged the auxiliary program before publication.
It checked keys by equality and read product positions zero through
two. It could therefore miss both a change of type and an extra field.
For example, the last two-input table consists of three copies of
`111`. All the products equal one. On that table only, replace the
key `(1,)` by `(True,)`, append the integer 99 to its product triple,
or replace the triple by `(True, True, True)`. Each change separately
left the old count of 1,968 comparisons unchanged. Python considers
the Boolean value `True` and the integer 1 equal. It also considers
both equal to the exact fraction one.

The review also changed the group label in the explicit list or in
the reference output, or returned 0 and 1 in place of logical answers.
The earlier check accepted all three. The new check requires the
actual data types, the complete list of group labels, exactly three
positive fractions and the correct quotient. It rejects each change
for its own reason. The draft's SHA-256 digest was
`b9540f1e93a86c0c3b26916283875a4f6333d3e17cc440963199cafcde98d662`.
This was a development test. It did not supply the original study
products. No earlier application or proof depends on this draft.
The original values and the current results agree. The tests do not
establish how often other errors might pass.

## Limits of this repair

A test of an expected answer can itself be inactive. The [cache
example](adjacent-cache-2027-01-01.md) gives a separate case. A test of
a theorem must also separate a change to the statement from a false
conclusion. A real square is nonnegative both with and without a
nonnegative input assumption. A replacement can change the agreed
statement while leaving a true theorem. Zero refutes a strictly
positive lower bound on all real squares.

The [reader workflow](../../.github/workflows/reader-guide.yml)
specifies all three commands in both modes. Two more commands test
the [channel assignments](../research/result-map/sequence_check.py) on constructed cases
and the [224 settings](../research/result-map/training_grid.py) on stored training paths.
Two further commands check the [uses of each result](../research/result-map/DEPENDENCIES.md)
and the [room forecast](../research/result-map/ROOM-FORECAST.md).
The [instruction check](../../scripts/check-study-clients.py) checks ten
required command lines including these seven. Fourteen removals,
three changes per line and one joint omission give 45 controls. Each must fail for the specified reason. This tests the
instructions. Only the run log shows what actually executed.

The workflow now fixes the expected controls before a run. It asks for
a feasible example or an existence proof before applying a conditional
statement. It requires the premises, mappings and justification to
belong to one complete route. It distinguishes a later record of an
earlier run from evidence that a different commit passed. These changes
clarify project procedure. They add no theorem or performance claim.
