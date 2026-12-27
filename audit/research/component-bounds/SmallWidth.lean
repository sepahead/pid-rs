import MixtureApplication

/- With at most three axes, the same summaries determine the exact
   logarithm argument. No numerical evaluation of a real logarithm. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

def ratio1 (r J : ℝ) : ℝ := 1+J/(1-r)
def ratio2 (r J : ℝ) : ℝ := 1+J/((1-r)*(1+r))
def cubicPart (r J a : ℝ) : ℝ := (1-r)*(1+r)^2+2*r^2*(1-3*a)*(1+r)-J/2
def ratio3 (r J a : ℝ) : ℝ := 1+J/((1-r)*cubicPart r J a)

theorem one_ratio {u x : ℝ} (hu : 0 < u) (hx : 0 < x) :
    let c := u+x/2
    ratio1 ((x/2)/c) (x/c) = (u+x)/u := by
  dsimp only [ratio1]
  have he : 1-x/2/(u+x/2) = u/(u+x/2) := by field_simp; ring
  rw [he]
  field_simp

theorem two_ratio {u x y : ℝ} (hu : 0 < u) (hx : 0 < x) (hy : 0 < y) :
    let μ := (x+y)/2
    let c := u+μ
    ratio2 (μ/c) (x*y/c^2) = (u+x)*(u+y)/(u*(u+x+y)) := by
  let μ := (x+y)/2
  let c := u+μ
  have hc : 0 < c := by unfold c μ; positivity
  have hs : 1-μ/c = u/c := by field_simp; unfold c; ring
  have ht : 1+μ/c = (u+x+y)/c := by
    have he : c+μ = u+x+y := by unfold c μ; ring
    field_simp
    linarith
  dsimp only [ratio2]
  rw [hs,ht]
  field_simp
  ring

theorem cubic_product {u x y z : ℝ} (hu : 0 < u) (hx : 0 < x) (hy : 0 < y) (hz : 0 < z) :
    let μ := (x+y+z)/2
    let c := u+μ
    let J := 2*x*y*z/c^3
    let a := ((x^2+y^2+z^2)/12)/μ^2
    cubicPart (μ/c) J a = (u+x+y)*(u+x+z)*(u+y+z)/c^3 := by
  let μ := (x+y+z)/2
  let c := u+μ
  have hm : 0 < μ := by unfold μ; positivity
  have hc : 0 < c := by unfold c; positivity
  have he : 2*(μ/c)^2*(1-3*((x^2+y^2+z^2)/12/μ^2)) = (x*y+x*z+y*z)/c^2 := by
    field_simp
    unfold μ
    ring
  dsimp only [cubicPart]
  rw [he]
  change (1-μ/c)*(1+μ/c)^2+(x*y+x*z+y*z)/c^2*(1+μ/c)-2*x*y*z/c^3/2 =
    (u+x+y)*(u+x+z)*(u+y+z)/c^3
  field_simp
  unfold c μ
  ring

theorem three_ratio {u x y z : ℝ} (hu : 0 < u) (hx : 0 < x) (hy : 0 < y) (hz : 0 < z) :
    let μ := (x+y+z)/2
    let c := u+μ
    let J := 2*x*y*z/c^3
    let a := ((x^2+y^2+z^2)/12)/μ^2
    ratio3 (μ/c) J a = (u+x)*(u+y)*(u+z)*(u+x+y+z) /
      (u*(u+x+y)*(u+x+z)*(u+y+z)) := by
  let μ := (x+y+z)/2
  let c := u+μ
  have hc : 0 < c := by unfold c μ; positivity
  have hs : 1-μ/c = u/c := by field_simp; unfold c; ring
  dsimp only [ratio3]
  rw [cubic_product hu hx hy hz, hs]
  change 1 + (2*x*y*z/c^3)/(u/c*((u+x+y)*(u+x+z)*(u+y+z)/c^3)) = _
  field_simp
  unfold c μ
  ring

variable {α : Type*} [DecidableEq α]

def widthRatio (s : Finset α) (w : α → ℝ) (u : ℝ) : ℝ :=
  halfRange s w / (u + halfRange s w)

theorem one_exact (w : α → ℝ) (i : α) {u : ℝ} (hu : 0 < u) (hi : 0 < w i) :
    shiftSum w {i} 0 u =
    Real.log (ratio1 (widthRatio {i} w u) (centralScale {i} w u)) := by
  have he : centralScale {i} w u = w i/(u+w i/2) := by
    simp [centralScale, halfRange, kernel, div_eq_mul_inv]
  rw [he, show widthRatio {i} w u = (w i/2)/(u+w i/2) by simp [widthRatio, halfRange],
    one_ratio hu hi, Real.log_div (by positivity) hu.ne']
  rw [show ({i} : Finset α) = insert i ∅ by rfl, shift_insert _ _ _ _ (notMem_empty _)]
  simp [shiftSum, kernel]
  ring

theorem two_exact (w : α → ℝ) (i j : α) (hij : i ≠ j) {u : ℝ}
    (hu : 0 < u) (hi : 0 < w i) (hj : 0 < w j) :
    shiftSum w {i,j} 0 u =
    Real.log (ratio2 (widthRatio {i,j} w u) (centralScale {i,j} w u)) := by
  have hn : i ∉ ({j} : Finset α) := by simp [hij]
  have he : centralScale {i,j} w u = w i*w j/(u+(w i+w j)/2)^2 := by
    simp [centralScale, halfRange, kernel, div_eq_mul_inv, hn]
  rw [he, show widthRatio {i,j} w u = ((w i+w j)/2)/(u+(w i+w j)/2) by
    simp [widthRatio, halfRange, hn], two_ratio hu hi hj, Real.log_div (by positivity) (by positivity)]
  rw [Real.log_mul (by positivity) (by positivity), Real.log_mul (by positivity) (by positivity)]
  rw [shift_insert _ _ _ _ hn, show ({j} : Finset α) = insert j ∅ by rfl,
    shift_insert _ _ _ _ (notMem_empty _), shift_insert _ _ _ _ (notMem_empty _)]
  simp [shiftSum, kernel]
  ring

theorem three_exact (w : α → ℝ) (i j l : α) (hij : i ≠ j) (hil : i ≠ l) (hjl : j ≠ l)
    {u : ℝ} (hu : 0 < u) (hi : 0 < w i) (hj : 0 < w j) (hl : 0 < w l) :
    shiftSum w {i,j,l} 0 u =
    Real.log (ratio3 (widthRatio {i,j,l} w u) (centralScale {i,j,l} w u)
      (widthMean {i,j,l} w)) := by
  have hn : i ∉ ({j,l} : Finset α) := by simp [hij,hil]
  have hm : j ∉ ({l} : Finset α) := by simp [hjl]
  have he : centralScale {i,j,l} w u =
      2*w i*w j*w l/(u+(w i+w j+w l)/2)^3 := by
    simp [centralScale, halfRange, kernel, hn, hm, ← add_assoc, Nat.factorial]
    ring
  have ha : widthMean {i,j,l} w =
      ((w i^2+w j^2+w l^2)/12)/((w i+w j+w l)/2)^2 := by
    simp [widthMean, variance, halfRange, hn, hm, ← add_assoc]
  rw [he, ha, show widthRatio {i,j,l} w u =
    ((w i+w j+w l)/2)/(u+(w i+w j+w l)/2) by
      simp [widthRatio, halfRange, hn, hm, ← add_assoc], three_ratio hu hi hj hl,
    Real.log_div (by positivity) (by positivity)]
  repeat rw [Real.log_mul (by positivity) (by positivity)]
  rw [shift_insert _ _ _ _ hn, shift_insert _ _ _ _ hm, shift_insert _ _ _ _ hm,
    show ({l} : Finset α) = insert l ∅ by rfl]
  repeat rw [shift_insert _ _ _ _ (notMem_empty _)]
  simp [shiftSum, kernel]
  ring

end PidOrder
