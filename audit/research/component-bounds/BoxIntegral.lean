import BoxOrder
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Algebra.BigOperators.Group.Finset.Powerset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/- An alternating logarithm is an iterated integral. The indices
   label distinct cells. Equal widths still give distinct axes. -/
set_option autoImplicit false
open Finset MeasureTheory
open scoped Classical Interval
noncomputable section

namespace PidOrder

def kernel : ℕ → ℝ → ℝ
  | 0 => fun x => -Real.log x
  | n+1 => fun x => (n.factorial : ℝ) / x^(n+1)

theorem kernel_slope (n : ℕ) {x : ℝ} (hx : 0 < x) :
    HasDerivAt (kernel n) (-kernel (n+1) x) x := by
  cases n with
  | zero =>
    simpa [kernel] using (Real.hasDerivAt_log hx.ne').fun_neg
  | succ n =>
    have h := (hasDerivAt_const x (n.factorial : ℝ)).div
      ((hasDerivAt_id' x).pow (n+1)) (pow_ne_zero _ hx.ne')
    change HasDerivAt (fun t => (n.factorial : ℝ) / t^(n+1)) _ x
    convert h using 1
    simp [kernel, Nat.factorial_succ]
    field_simp
    ring

variable {α : Type*}

def shiftSum (w : α → ℝ) (s : Finset α) (n : ℕ) (x : ℝ) : ℝ :=
  ∑ t ∈ s.powerset, (-1 : ℝ)^t.card * kernel n (x + ∑ i ∈ t, w i)

theorem shift_insert [DecidableEq α] (w : α → ℝ) (s : Finset α) (n : ℕ) (x : ℝ) {i : α}
    (hi : i ∉ s) : shiftSum w (insert i s) n x =
      shiftSum w s n x - shiftSum w s n (x + w i) := by
  simp only [shiftSum, sum_powerset_insert hi, sub_eq_add_neg, ← sum_neg_distrib]
  congr 1
  refine sum_congr rfl fun t ht => ?_
  have h : i ∉ t := fun h' => hi (mem_powerset.mp ht h')
  rw [card_insert_of_notMem h, sum_insert h, pow_succ, ← add_assoc]
  ring

theorem shift_slope {w : α → ℝ} (s : Finset α) (hw : ∀ i ∈ s, 0 ≤ w i)
    (n : ℕ) {x : ℝ} (hx : 0 < x) :
    HasDerivAt (shiftSum w s n) (-shiftSum w s (n+1) x) x := by
  let f (t : Finset α) (y : ℝ) := (-1 : ℝ)^t.card * kernel n (y + ∑ i ∈ t, w i)
  let g (t : Finset α) := -((-1 : ℝ)^t.card * kernel (n+1) (x + ∑ i ∈ t, w i))
  have hs : ∀ t ∈ s.powerset, HasDerivAt (f t) (g t) x := by
    intro t ht
    have h : 0 < x + ∑ i ∈ t, w i :=
      add_pos_of_pos_of_nonneg hx (sum_nonneg fun i hi => hw i (mem_powerset.mp ht hi))
    have d := (kernel_slope n h).comp x ((hasDerivAt_id' x).add_const (∑ i ∈ t, w i))
    simpa [f, g, Function.comp_def] using d.const_mul ((-1 : ℝ)^t.card)
  unfold shiftSum
  rw [← sum_neg_distrib]
  exact HasDerivAt.fun_sum hs

theorem integrable_shift {w : α → ℝ} (s : Finset α) (hw : ∀ i ∈ s, 0 ≤ w i)
    (n : ℕ) {x b : ℝ} (hx : 0 < x) (hb : 0 ≤ b) :
    IntervalIntegrable (fun y => shiftSum w s n (x+y)) volume 0 b := by
  apply ContinuousOn.intervalIntegrable
  rw [Set.uIcc_of_le hb]
  intro y hy
  exact ((shift_slope s hw n (add_pos_of_pos_of_nonneg hx hy.1)).continuousAt.comp
    (continuousAt_const.add continuousAt_id)).continuousWithinAt

theorem integrate_shift {w : α → ℝ} (s : Finset α) (hw : ∀ i ∈ s, 0 ≤ w i)
    (n : ℕ) {x b : ℝ} (hx : 0 < x) (hb : 0 ≤ b) :
    (∫ y in (0 : ℝ)..b, shiftSum w s (n+1) (x+y)) =
    shiftSum w s n x - shiftSum w s n (x+b) := by
  have hd : ∀ y ∈ Set.uIcc 0 b, HasDerivAt (fun z => -shiftSum w s n (x+z))
      (shiftSum w s (n+1) (x+y)) y := by
    rw [Set.uIcc_of_le hb]
    intro y hy
    have h := shift_slope s hw n (add_pos_of_pos_of_nonneg hx hy.1)
    simpa [Function.comp_def] using (h.comp y ((hasDerivAt_id' y).const_add x)).fun_neg
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd (integrable_shift s hw _ hx hb)]
  simp [sub_eq_add_neg, add_comm]

def nestedBox (w : α → ℝ) (f : ℝ → ℝ) : List α → ℝ → ℝ
  | [], x => f x
  | i :: l, x => ∫ y in (0 : ℝ)..w i, nestedBox w f l (x+y)

theorem shift_integral [DecidableEq α] (w : α → ℝ) (l : List α) (nd : l.Nodup)
    (hw : ∀ i ∈ l, 0 ≤ w i) (n : ℕ) {x : ℝ} (hx : 0 < x) :
    shiftSum w l.toFinset n x = nestedBox w (kernel (n + l.length)) l x := by
  induction l generalizing n x with
  | nil => simp [shiftSum, nestedBox]
  | cons i l ih =>
    obtain ⟨hi, hl⟩ := List.nodup_cons.mp nd
    have wi := hw i (List.mem_cons_self ..)
    have wl : ∀ j ∈ l, 0 ≤ w j := fun j hj => hw j (List.mem_cons_of_mem _ hj)
    have ws : ∀ j ∈ l.toFinset, 0 ≤ w j := fun j hj => wl j (List.mem_toFinset.mp hj)
    rw [List.toFinset_cons, shift_insert _ _ _ _ (by simpa using hi),
        ← integrate_shift l.toFinset ws n hx wi, nestedBox]
    apply intervalIntegral.integral_congr
    intro y hy
    rw [Set.uIcc_of_le wi] at hy
    dsimp only
    rw [ih hl wl (n+1) (add_pos_of_pos_of_nonneg hx hy.1),
      List.length_cons, show n+1+l.length = n+(l.length+1) by omega]

/-- Every listing of the maximal uncovered patterns without repeats yields
    the same iterated integral. The normalization is inside the integrand. -/
theorem atom_integral {ι : Type*} [Fintype ι] (p : Finset ι → ℝ)
    (hp : ∑ x, p x = 1) (h0 : ∀ x, 0 ≤ p x) (a : Node ι) (ha : 0 < eventSum p a)
    (l : List (Finset ι)) (nd : l.Nodup) (hs : l.toFinset = gaps a) :
    atoms (exclusions p) a =
    nestedBox p (fun y => (((gaps a).card-1).factorial : ℝ) / y^(gaps a).card)
      l (eventSum p a) := by
  have hc : l.length = (gaps a).card := by rw [← hs, List.toFinset_card_of_nodup nd]
  have hk : 0 < (gaps a).card := card_pos.mpr (gaps_nonempty a)
  have he : kernel (gaps a).card =
      fun y => (((gaps a).card-1).factorial : ℝ) / y^(gaps a).card := by
    generalize (gaps a).card = k at *
    cases k with
    | zero => omega
    | succ k => simp [kernel]
  rw [localized p hp]
  change shiftSum p (gaps a) 0 (eventSum p a) = _
  have h := shift_integral p l nd (fun i _ => h0 i) 0 ha
  rw [zero_add, hc, he] at h
  exact (congrArg (fun s => shiftSum p s 0 (eventSum p a)) hs.symm).trans h

end PidOrder
