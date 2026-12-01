prelude
import A1Fixtures
import Lean.Elab.Tactic.Guard
set_option maxRecDepth 16000
open A1 A1.Examples
#guard ratioIs (measured revealing .informative 2) 1 1
