import Word

open Finset
set_option autoImplicit false
namespace OrderOnly

/-- Subtract all strict predecessors on the previous pass. -/
noncomputable def splitMean (v : CountOrder.Node → ℝ) : ℕ → CountOrder.Node → ℝ
  | 0 => fun _ => 0
  | k+1 => fun i => v i - ∑ j ∈ predSet i, splitMean v k j

theorem log_solve (q : A2.Vec) (hq : ∀ i, 0 < q i) (n k : ℕ) (i : A2.Node) :
    Real.log (solve q k i:ℝ) / n =
      splitMean (fun j => Real.log (q j:ℝ) / n) k i := by
  induction k generalizing i with
  | zero => simp [solve, splitMean]
  | succ k ih =>
    have hp (j : A2.Node) : (0:ℝ) < (solve q k j:ℝ) := by exact_mod_cast positive q hq k j
    have hu : (0:ℝ) < (q i:ℝ) := by exact_mod_cast hq i
    simp only [solve, splitMean, Rat.cast_div, Rat.cast_prod]
    rw [Real.log_div hu.ne' (prod_pos (fun j _ => hp j)).ne',
      Real.log_prod (fun j _ => (hp j).ne'), sub_div]
    simp only [div_eq_mul_inv, sum_mul]
    simp only [div_eq_mul_inv] at ih
    simp only [ih]

end OrderOnly
