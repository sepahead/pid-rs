import TaylorPair

/- Average a polynomial over one more centred interval. The computation
   includes the cross term between the two variances. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

def majorant (a b d v m x : ℝ) : ℝ :=
  a + b*(x^2+v)/2 + d*(x^4+6*x^2*v+m)/24

def primitive (a b d v m x : ℝ) : ℝ :=
  (a+b*v/2+d*m/24)*x + (b/2+d*v/4)*x^3/3 + d*x^5/120

theorem primitive_deriv (a b d v m x : ℝ) :
    HasDerivAt (primitive a b d v m) (majorant a b d v m x) x := by
  unfold primitive
  convert (((hasDerivAt_id' x).const_mul (a+b*v/2+d*m/24)).fun_add
    ((((hasDerivAt_id' x).fun_pow 3).const_mul (b/2+d*v/4)).div_const 3)).fun_add
      ((((hasDerivAt_id' x).fun_pow 5).const_mul d).div_const 120) using 1
  norm_num [majorant]
  ring

theorem polynomial_step (a b d v m x w : ℝ) :
    primitive a b d v m (x+w/2) - primitive a b d v m (x-w/2) =
    w * majorant a b d (v+w^2/12) (m+v*w^2/2+w^4/80) x := by
  unfold primitive majorant
  ring

variable {α : Type*} [DecidableEq α]

theorem half_insert (s : Finset α) (w : α → ℝ) {i : α} (hi : i ∉ s) :
    halfRange (insert i s) w = halfRange s w + w i/2 := by
  unfold halfRange
  rw [sum_insert hi]
  ring

theorem variance_insert (s : Finset α) (w : α → ℝ) {i : α} (hi : i ∉ s) :
    variance (insert i s) w = variance s w + (w i)^2/12 := by
  unfold variance
  rw [sum_insert hi]
  ring

theorem fourth_insert (s : Finset α) (w : α → ℝ) {i : α} (hi : i ∉ s) :
    centralFour (insert i s) w =
      centralFour s w + variance s w*(w i)^2/2 + (w i)^4/80 := by
  unfold centralFour
  rw [variance_insert s w hi, sum_insert hi]
  ring

theorem step_scaled (s : Finset α) (w : α → ℝ) {i : α} (hi : i ∉ s)
    (a b d x : ℝ) :
    (∏ j ∈ s, w j) * primitive a b d (variance s w) (centralFour s w) (x+w i/2) -
    (∏ j ∈ s, w j) * primitive a b d (variance s w) (centralFour s w) (x-w i/2) =
    (∏ j ∈ insert i s, w j) *
      majorant a b d (variance (insert i s) w) (centralFour (insert i s) w) x := by
  rw [← mul_sub, polynomial_step, prod_insert hi, variance_insert s w hi, fourth_insert s w hi]
  ring

end PidOrder
