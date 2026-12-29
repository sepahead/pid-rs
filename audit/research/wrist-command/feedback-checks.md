# Checks before interpreting the return comparison

29 December 2026. Use [the design](feedback-plan.md) unchanged.
The following are extra rejection tests on the same estimates.
The parent records and earlier work on one window are visible.
The projected table of twenty parent runs was open for development.
The new switch comparisons have not yet run.

Two separate advisory reviews examined the design and pinned route source
before seeing each other's comments. Both required a silent control.
Each switch can add at most 100 picoamperes. A cell with zero initial
bias, zero initial rise above rest and no incoming synapses has a
limiting voltage rise of only four millivolts at this current. Its time
constant is ten milliseconds and its capacitance is 250 picofarads.
A constant maximum gives a rise of at most 100 times 10 divided by
250, in these units. Each exact active update averages the previous
rise and the current equilibrium with nonnegative weights. Even allowing
an extra error of one billionth of a millivolt per step, the excess
is less than one billionth divided by 0.009. This follows by summing
the geometric progression with ratio exp(−0.01), less than 0.991.
This is a conditional calculation. No such error bound on the compiled
simulator is assumed in the count.

Check that every such cell stays silent. The threshold is 15 millivolts
above rest. In input 01 both brake cells and the trim cell have zero bias.
The west return cannot alter any of their counts. At fixed east switch
both command histories should agree for either west setting. This one
input alone would force at least two classification errors or four
refusals in forty equally weighted four-setting cases. For input 02 both
brake cells again have zero bias. The trim cell supplies only west. At
fixed east switch the east requests should agree for either west setting.
At step one all four settings must agree per input in either view,
giving 30 errors or 40 refusals per build.

One review stressed the first millisecond of each later readable window.
If the first current difference occurs at step two, even the spikes
between 19 and 20 milliseconds must still match. In general compare
every spike up to and including the last step boundary before a changed
current. Test each cell by its index within its own kernel. Check both
the previous estimate and the identity of the corresponding reply.
The other review stressed tracing outcomes through applied accelerations
and saturation. Keep those data and compare them separately. Only the
requested vector enters the stated decision.

Both reviews warned that holding a switch fixed permits its input signal
to vary. A change at the opposite world can include later changes through
either loop. It need not identify a direct path. Agreement on the code
and the design is advisory. Neither reviewer ran new recordings.
