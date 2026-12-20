import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- The analytic formula in nats. The probability interpretation is a separate argument. -/
set_option autoImplicit false

namespace SymmetricResponse

noncomputable def J (u : ℝ) : ℝ :=
  ((1 + u) * Real.log (1 + u) + (1 - u) * Real.log (1 - u)) / 2

noncomputable def L (s x : ℝ) : ℝ :=
  ((s + x) * Real.log (1 + x / (2 - s)) + (s - x) * Real.log (1 - x / (2 - s))) / 2

noncomputable def gap (q x h : ℝ) : ℝ := L q x + L (1 - q) h - J (x - h)

end SymmetricResponse
