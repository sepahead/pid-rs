# Two false values and their negations

Sepehr Mahmoudian · 26 December 2026

Keep [version 1](POSITIONS.md), its positive obligations and its limits.
Driver SHA-256 `245e3bf51d25f2e2381c0727d173a2aa1334a51863445160c31bcb335b736e49`
stopped on the ordinary run. The guard checks and the five true equations
completed. Changing 91 to one gave `did not reduce to` and
`Reduction got stuck` during diagnosis. This fails the promised reason.
There is no credit for rejecting a false equation on that run. It
did not get as far as the change to 92 or the optimized mode.

**Version 2.** Use the same input identities, original guard mutation,
computational budget and import restrictions. Check both false products
in each run. For each, change just the product and prove the **negation**
of the resulting equality by `decide +kernel`. Include the two negations
in the axiom inventory and fresh module check with the five positives.
An error here fails the attempt. Then try to certify each changed equality
with the proof of the correct one in the same file. Require exactly one
type mismatch at the altered line, including the actual and expected
products and the unchanged component, label and index. No stuck or
unrelated diagnostic qualifies. Keep separate logs for these additional
tests. These finite checks change no general theorem or study count.
