# Can we see which module the checker loaded?

The first runs of [the position checks](POSITIONS.md) and
[the whole-file checks](FILES.md) used the stock `--fresh` command.
The checker exited zero without text as expected. The generated
declarations, errors, compiled files and named axiom lists were visible.
Add an observable check on *module selection* after those runs.
It changes no proof, input or original result. It cannot certify the
checker itself or rule out a compromised compiler.

Before this supplementary invocation record the following test.
In each interpreter mode use the five original compiled module identities
in separate directories. Verify the input modules, the exact new
source, the compiled output and the unaltered axiom lists. Invoke
the same tool with `--verbose --fresh` and one explicit module name.
Require exit zero, one line naming the correct module in fresh mode
and no other output. Also omit that file from a separate directory
containing the same dependencies. Require a nonzero exit with the exact
missing-module name. Use the same binary and dependency hashes. Stop on
any discrepancy or after 300 seconds per invocation. Retain the output
and diagnosis. This is a retrospective execution check on exposed
objects in a shared working environment.

A help option is not a probe for this release. The source of
`LeanChecker.main` treats words starting with a dash as flags, recognises
`--fresh` and `--verbose`, and supplies a project name if the list
of module names is empty. A local attempt to look up usage with
`--help` was stopped. It supplies no verification evidence.
