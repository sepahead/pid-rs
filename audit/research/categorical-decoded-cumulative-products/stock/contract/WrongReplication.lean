prelude
import A1Fixtures
import Lean.Elab.Tactic.Guard
set_option maxRecDepth 16000
open A1 A1.Examples
#guard ratioIs (measured replicated .informative 2) 27 4
