# Unsuccessful checks before the final executions

26 December 2026. These differences recover the failed versions. The left file is the current driver. The right file is an earlier attempt. Keep the two separate. Lines marked with a tilde fence are evidence only. [Corrected checks](REVIEW.md)

## launch.py

The export started in a subdirectory and the archive was empty. Extraction stopped at the end of the header. The correction starts the export at the repository root.

Earlier SHA-256 `732d46d1a2f975a3fb26ad7995e4398064dbf16f01c93e1b8a65966033cd5ff4`. Current SHA-256 `c1e35131b83cfa18cd3782cf9e964496aa01422e51c24e914359d90c1db547f8`.

~~~diff
--- current/launch.py
+++ first/launch.py
@@ -52,3 +52 @@
-    top = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=HERE, check=True,
-                         text=True, capture_output=True, timeout=30).stdout.rstrip("\n")
-    subprocess.run(["git", "archive", "-o", str(tar), REVISION], cwd=top, check=True, timeout=600)
+    subprocess.run(["git", "archive", "-o", str(tar), REVISION], cwd=HERE, check=True, timeout=600)
~~~

## reference.py

The program tried to read the plan as plain ASCII text. It stopped before arithmetic at byte 78. The correction reads UTF-8.

Earlier SHA-256 `796e5ecc3e615240b053aa4900da8ede90c352b8d98a107fb92543589381c46e`. Current SHA-256 `016f44460b021ea54c730abed992a61890ec66015c29c905d9602342c3392a6a`.

~~~diff
--- current/reference.py
+++ first/reference.py
@@ -48 +48 @@
-    return raw.decode("utf-8")
+    return raw.decode("ascii")
~~~

## positions.py

The first incorrect theorem did not produce the required rejection. The decision procedure got stuck. The driver rejected this attempt. See [the next predicate](NEGATIONS.md).

Earlier SHA-256 `245e3bf51d25f2e2381c0727d173a2aa1334a51863445160c31bcb335b736e49`. Current SHA-256 `cc8677f43f7608ac11294a13e22065987e77c6609732c8ded6c7d062ce2d977b`.

~~~diff
--- current/positions.py
+++ first/positions.py
@@ -1 +1 @@
-"""Replay the closed checks in POSITIONS.md and NEGATIONS.md after stock/replay.py prepare.
+"""Replay the closed checks in POSITIONS.md after stock/replay.py prepare.
@@ -49 +48,0 @@
-    pinned(HERE / "NEGATIONS.md", "8f7a29ab0bfff01d078edb4a6b88dff5b62ca8092054fd508fddea63cbdf4f6a")
@@ -97 +96 @@
-def check_axioms(text, names):
+def check_axioms(text):
@@ -99,3 +98,3 @@
-    need(len(lines) == len(names) == 7, "seven axiom reports")
-    for line, i in zip(lines, names, strict=True):
-        if line == f"'{i}' does not depend on any axioms":
+    need(len(lines) == len(CASES), "five axiom reports")
+    for line, (_, i, _, _, _) in zip(lines, CASES, strict=True):
+        if line == f"'test{i}' does not depend on any axioms":
@@ -103 +102 @@
-        match = re.fullmatch(rf"'{i}' depends on axioms: \[([^]]+)\]", line)
+        match = re.fullmatch(rf"'test{i}' depends on axioms: \[([^]]+)\]", line)
@@ -143,2 +142,4 @@
-    names = [f"test{i}" for _, i, _, _, _ in CASES]
-    alternatives = {}
+    source += "".join(f"#print axioms test{i}\n" for _, i, _, _, _ in CASES)
+    check_axioms(compile_one("Positions", source))
+    call("fresh", [str(bin_dir / "leanchecker"), "--fresh", "Positions"])
+    print("Five closed kernel reductions, named axiom lists and fresh checking.", flush=True)
@@ -148,22 +149,5 @@
-        i = case[1]
-        need(alt != equation(case) and alt.count(" = ") == 1, "changed equation")
-        names.append(f"unequal{i}")
-        source += alt.replace(" = ", " ≠ ").replace(f"test{i}", f"unequal{i}")
-        # A proposed proof of the wrong equality must fail at the exact replacement.
-        original = equation(case)
-        proposed = alt.replace(f"test{i}", f"bad{i}").replace("by decide +kernel", f"test{i}")
-        alternatives[i] = PRELUDE + original + proposed
-    source += "".join(f"#print axioms {name}\n" for name in names)
-    check_axioms(compile_one("Positions", source), names)
-    call("fresh", [str(bin_dir / "leanchecker"), "--fresh", "Positions"])
-    print("Five equations, two negations, seven axiom lists and fresh checking.", flush=True)
-    for i, body in alternatives.items():
-        rejection = compile_one("Bad" + str(i), body, "Type mismatch", 6)
-        mask = "s2" if i == 91 else "s12"
-        prefix = (f"A2.coord A1.Examples.revealing {i} = "
-                  f"(A2.Layer.atom, A1.Part.net, [CountedEvent.Mask.{mask}], ")
-        right, wrong = ("mkRat 27 4", "1") if i == 91 else ("1", "mkRat 27 4")
-        a, marker, b = " ".join(rejection.split()).partition("but is expected to have type")
-        need(marker and f"test{i}" in a and prefix + right + ")" in a and
-             prefix + wrong + ")" in b, f"exact mismatched products at {i}")
-    print("The wrong values at 91 and 92 each failed by type mismatch.")
+        need(alt != equation(case), "changed equation")
+        failure = compile_one("Bad" + str(case[1]), PRELUDE + alt, "is false", 5)
+        need("Tactic `decide` proved that the proposition" in failure and
+             f"A2.coord A1.Examples.revealing {case[1]}" in failure, "false proposition")
+    print("The wrong values at 91 and 92 each failed by decision.")
~~~

## Bad91.lean

SHA-256 `b32652bc4f19e19c7eaea27c7dc1eb92c925cd8f34e816acbfd0254d74787336`. The compiler exited 1. Its standard error stream was empty.

~~~text
prelude
import A2Fixtures
set_option maxRecDepth 16000
set_option maxHeartbeats 9000000
theorem test91 : A2.coord A1.Examples.revealing 91 = (.atom, .net, [.s2], 1) := by decide +kernel
~~~

## Bad91.stdout

SHA-256 `84cf4a251b02273a2271cbc0da962707a74a9335c6c6f0fbd9569a2241502c4b`. The compiler exited 1. Its standard error stream was empty.

~~~text
Bad91.lean:5:83: error: Tactic `decide` failed for proposition
  A2.coord A1.Examples.revealing 91 = (A2.Layer.atom, A1.Part.net, [CountedEvent.Mask.s2], 1)
because its `Decidable` instance
  instDecidableEqProd (A2.coord A1.Examples.revealing 91) (A2.Layer.atom, A1.Part.net, [CountedEvent.Mask.s2], 1)
did not reduce to `isTrue` or `isFalse`.

Reduction got stuck at the `Decidable` instance
  match
    ((A2.factor (true, 1) (A2.cumulative A1.Examples.revealing (A2.locate 91).snd.fst)).mul
        (A2.eval [(false, 11)] (A2.cumulative A1.Examples.revealing (A2.locate 91).snd.fst))).num,
    ↑1 with
  | Int.ofNat a, Int.ofNat b =>
    match decEq a b with
    | isTrue h => isTrue ⋯
    | isFalse h => isFalse ⋯
  | Int.ofNat a, Int.negSucc a_1 => isFalse ⋯
  | Int.negSucc a, Int.ofNat a_1 => isFalse ⋯
  | Int.negSucc a, Int.negSucc b =>
    match decEq a b with
    | isTrue h => isTrue ⋯
    | isFalse h => isFalse ⋯
~~~

## Rejection of the first combined directory

The first command to read both result directories ended with
`ValueError: original modules roster`. It expected a separate directory
containing precisely the 24 dependencies and `JoinProof.olean` for each
interpreter mode. The supplied directories did not provide that set.
The successful reading used fresh computations in both modes and selected
exactly those 25 objects before starting the six-declaration check.
[Commands and scope](REVIEW.md)
