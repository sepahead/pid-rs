# Additional checks on the order of the requests

26 December 2026. Sepehr Mahmoudian. The [first plan](plan1.md)
and [counts](tables.json) are fixed. Separate review of those counts
identified a limit. Two readers can agree on the totals and masks
even if they associate a label with the wrong index. The test below
adds no credit to previous runs. This review follows exposure to
the aggregate results and has no confirmatory status.

Compare every reference index, both choices of coordinates, every
availability indicator in all eight variants, all valid values
and all primary and shifted four-band labels in index order.
Also compare the two and eight band labels on the primary lookup.
Use the same files, pins, environment and limits as before.
Reject unequal values, position order, sizes and masks. Require
deliberate changes to a mask, coordinate and label to be refused
in both modes. Keep both data readers, the common decoded quaternion
transform and the same underlying array library. The sources and
review setting remain shared. This check supplies no registration
or physical reference. Save only the command and aggregate results.
