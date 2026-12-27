import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Prod
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scores use natural logs. A prediction must give positive probability
   to each possible target. At unobserved values we extend the posterior
   by the target marginal. No such extension enters a positive term. -/
set_option autoImplicit false
open Finset
open scoped Classical
noncomputable section

namespace PidDecision

variable {Y : Type*} [Fintype Y]

structure Law (K : Type*) [Fintype K] where
  p : K → ℝ
  nonneg : ∀ k, 0 ≤ p k
  total : ∑ k, p k = 1

def distribution (r : Y → ℝ) : Prop := (∀ y, 0 ≤ r y) ∧ ∑ y, r y = 1

def kl (r q : Y → ℝ) : ℝ := ∑ y, r y * Real.log (r y / q y)

def gap (x y : ℝ) : ℝ := x * Real.log (x / y) - x + y

theorem gap_strict {x y : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hs : 0 < x → 0 < y) (hne : x ≠ y) : 0 < gap x y := by
  rcases hx.eq_or_lt with he | hp
  · subst x
    simpa [gap] using lt_of_le_of_ne hy hne
  · have hq := hs hp
    have hu : y / x ≠ 1 := fun h => hne ((div_eq_one_iff_eq hp.ne').mp h).symm
    have h := mul_lt_mul_of_pos_left
      (Real.log_lt_sub_one_of_pos (div_pos hq hp) hu) hp
    rw [mul_sub, mul_div_cancel₀ _ hp.ne', mul_one, Real.log_div hq.ne' hp.ne'] at h
    rw [gap, Real.log_div hp.ne' hq.ne']
    linarith

theorem gap_self (x : ℝ) : gap x x = 0 := by simp [gap]

theorem gibbs (r q : Y → ℝ) (hr : distribution r) (hq : distribution q)
    (hs : ∀ y, 0 < r y → 0 < q y) :
    0 ≤ kl r q ∧ (kl r q = 0 ↔
      (∀ y, 0 < r y → q y = r y) ∧ (∀ y, r y = 0 → q y = 0)) := by
  have he : kl r q = ∑ y, gap (r y) (q y) := by
    simp only [kl, gap, sum_add_distrib, sum_sub_distrib, hr.2, hq.2, sub_add_cancel]
  have hn : ∀ y, 0 ≤ gap (r y) (q y) := by
    intro y
    by_cases h : r y = q y
    · rw [h, gap_self]
    · exact (gap_strict (hr.1 y) (hq.1 y) (hs y) h).le
  rw [he]
  refine ⟨sum_nonneg (fun y _ => hn y), ?_⟩
  have eq : ∑ y, gap (r y) (q y) = 0 ↔ q = r := by
    constructor
    · intro hz
      ext y
      by_contra hne
      have hp := gap_strict (hr.1 y) (hq.1 y) (hs y) (Ne.symm hne)
      have ht := hp.trans_le (single_le_sum (s := univ) (fun y _ => hn y) (mem_univ y))
      exact ht.ne hz.symm
    · rintro rfl
      simp [gap_self]
  rw [eq]
  constructor
  · rintro rfl
    exact ⟨fun _ _ => rfl, fun _ h => h⟩
  · rintro ⟨h, g⟩
    ext y
    rcases (hr.1 y).eq_or_lt with hz | hp
    · exact (g y hz.symm).trans hz
    · exact h y hp

variable {K : Type*} [Fintype K] {O : Type*} [Fintype O] {V : Type*} [Fintype V]
variable (P : Law K) (T : K → Y) (A : K → O) (B : K → V)

def weight (o : O) : ℝ := ∑ k with A k = o, P.p k

def joint (o : O) (y : Y) : ℝ := ∑ k with A k = o ∧ T k = y, P.p k

def posterior (o : O) (y : Y) : ℝ :=
  if 0 < weight P A o then joint P T A o y / weight P A o else weight P T y

def admissible (q : O → Y → ℝ) : Prop :=
  (∀ o, distribution (q o)) ∧ ∀ o y, 0 < joint P T A o y → 0 < q o y

def loss (q : O → Y → ℝ) : ℝ := ∑ k, P.p k * (-Real.log (q (A k) (T k)))

def risk : ℝ := loss P T A (posterior P T A)

def surprise (p : Y → ℝ) : ℝ := ∑ y, p y * (-Real.log (p y))

def conditional : ℝ := ∑ o, weight P A o * surprise (posterior P T A o)

def penalty (q : O → Y → ℝ) : ℝ :=
  ∑ o with 0 < weight P A o, weight P A o * kl (posterior P T A o) (q o)

def both (k : K) := (A k, B k)

def mi : ℝ := ∑ k, P.p k * Real.log
  (joint P T A (A k) (T k) / (weight P A (A k) * weight P T (T k)))

def cmi : ℝ := ∑ k, P.p k * Real.log
  ((joint P T (both A B) (both A B k) (T k) * weight P A (A k)) /
   (weight P (both A B) (both A B k) * joint P T A (A k) (T k)))

omit [Fintype O] in
theorem weight_nn (o : O) : 0 ≤ weight P A o :=
  sum_nonneg fun k _ => P.nonneg k

omit [Fintype O] [Fintype Y] in
theorem joint_nn (o : O) (y : Y) : 0 ≤ joint P T A o y :=
  sum_nonneg fun k _ => P.nonneg k

omit [Fintype O] in
theorem weight_pos (k : K) (hk : 0 < P.p k) : 0 < weight P A (A k) :=
  hk.trans_le (single_le_sum (fun j _ => P.nonneg j) (mem_filter.mpr ⟨mem_univ _, rfl⟩))

omit [Fintype O] [Fintype Y] in
theorem joint_pos (k : K) (hk : 0 < P.p k) : 0 < joint P T A (A k) (T k) :=
  hk.trans_le (single_le_sum (fun j _ => P.nonneg j)
    (mem_filter.mpr ⟨mem_univ _, rfl, rfl⟩))

theorem weight_dist : distribution (weight P A) := by
  refine ⟨weight_nn P A, ?_⟩
  simp only [weight, sum_filter]
  rw [sum_comm]
  simpa using P.total

omit [Fintype O] in
theorem sum_joint (o : O) : ∑ y, joint P T A o y = weight P A o := by
  simp only [joint, weight, sum_filter]
  rw [sum_comm]
  refine sum_congr rfl ?_
  intro k _
  by_cases h : A k = o <;> simp [h]

omit [Fintype O] in
theorem joint_le (o : O) (y : Y) : joint P T A o y ≤ weight P A o := by
  rw [← sum_joint P T A o]
  exact single_le_sum (fun y _ => joint_nn P T A o y) (mem_univ y)

omit [Fintype O] in
theorem factor (o : O) (y : Y) :
    joint P T A o y = weight P A o * posterior P T A o y := by
  rcases (weight_nn P A o).eq_or_lt with hz | hp
  · rw [← hz, zero_mul]
    exact le_antisymm ((joint_le P T A o y).trans_eq hz.symm) (joint_nn P T A o y)
  · rw [posterior, ite_eq_left hp, mul_div_cancel₀ _ hp.ne']

omit [Fintype O] in
theorem posterior_pos (o : O) (y : Y) (h : 0 < joint P T A o y) :
    0 < posterior P T A o y := by
  have hp := h.trans_le (joint_le P T A o y)
  rw [posterior, ite_eq_left hp]
  exact div_pos h hp

omit [Fintype O] in
theorem posterior_fit : admissible P T A (posterior P T A) := by
  refine ⟨?_, posterior_pos P T A⟩
  intro o
  by_cases h : 0 < weight P A o
  · constructor
    · intro y
      rw [posterior, ite_eq_left h]
      exact div_nonneg (joint_nn P T A o y) h.le
    · simp only [posterior, ite_eq_left h, div_eq_mul_inv, ← sum_mul, sum_joint,
        mul_inv_cancel₀ h.ne']
  · have he : posterior P T A o = weight P T := by
      funext y
      rw [posterior, ite_eq_right h]
    rw [he]
    exact weight_dist P T

theorem group (g : O → Y → ℝ) :
    ∑ k, P.p k * g (A k) (T k) = ∑ o, ∑ y, joint P T A o y * g o y := by
  simp only [joint, sum_mul, sum_filter]
  conv_rhs => enter [2, o]; rw [sum_comm]
  rw [sum_comm (s := (univ : Finset O))]
  refine sum_congr rfl ?_
  intro k _
  have he (o : O) : (∑ y, (if A k = o ∧ T k = y then P.p k else 0) * g o y) =
      if A k = o then P.p k * g o (T k) else 0 := by
    by_cases h : A k = o <;> simp [h, ite_mul]
  simp only [he]
  simp

theorem decomposition (q : O → Y → ℝ) (hq : admissible P T A q) :
    loss P T A q = conditional P T A + penalty P T A q := by
  unfold loss conditional penalty
  rw [group P T A (fun o y => -Real.log (q o y)), sum_filter, ← sum_add_distrib]
  refine sum_congr rfl ?_
  intro o _
  rcases (weight_nn P A o).eq_or_lt with hz | hp
  · simp only [factor P T A o, ← hz, zero_mul, ite_self, add_zero, sum_const_zero]
  · rw [ite_eq_left hp, surprise, kl, mul_sum, mul_sum, ← sum_add_distrib]
    refine sum_congr rfl ?_
    intro y _
    have hf := factor P T A o y
    rcases (joint_nn P T A o y).eq_or_lt with h | h
    · have hr := (mul_eq_zero.mp (hf.symm.trans h.symm)).resolve_left hp.ne'
      simp only [← h, hr, zero_mul, mul_zero, add_zero]
    · rw [Real.log_div (posterior_pos P T A o y h).ne' (hq.2 o y h).ne', hf]
      ring

theorem penalty_nonneg (q : O → Y → ℝ) (hq : admissible P T A q) :
    0 ≤ penalty P T A q := by
  apply sum_nonneg
  intro o ho
  have hp := (mem_filter.mp ho).2
  have hs : ∀ y, 0 < posterior P T A o y → 0 < q o y := by
    intro y hy
    exact hq.2 o y (by rw [factor]; exact mul_pos hp hy)
  exact mul_nonneg hp.le
    (gibbs _ _ ((posterior_fit P T A).1 o) (hq.1 o) hs).1

theorem attained : risk P T A = conditional P T A := by
  rw [risk, decomposition P T A _ (posterior_fit P T A)]
  simp [penalty, kl]

theorem bayes (q : O → Y → ℝ) (hq : admissible P T A q) :
    risk P T A ≤ loss P T A q := by
  rw [attained, decomposition P T A q hq]
  exact le_add_of_nonneg_right (penalty_nonneg P T A q hq)

omit [Fintype O] [Fintype Y] in
theorem risk_congr {C : K → O} {V' : Type*} {D : K → V'}
    (h : ∀ j k, 0 < P.p j → 0 < P.p k → (C j = C k ↔ D j = D k)) :
    risk P T C = risk P T D := by
  unfold risk loss
  refine sum_congr rfl ?_
  intro k _
  rcases (P.nonneg k).eq_or_lt with hk | hk
  · simp [← hk]
  have hw : weight P C (C k) = weight P D (D k) := by
    simp only [weight, sum_filter]
    refine sum_congr rfl ?_
    intro j _
    rcases (P.nonneg j).eq_or_lt with hj | hj
    · simp [← hj]
    · simp only [h j k hj hk]
  have hjt : joint P T C (C k) (T k) = joint P T D (D k) (T k) := by
    simp only [joint, sum_filter]
    refine sum_congr rfl ?_
    intro j _
    rcases (P.nonneg j).eq_or_lt with hj | hj
    · simp [← hj]
    · simp only [h j k hj hk]
  simp only [posterior, hw, hjt]

omit [Fintype O] in
theorem constant_risk (c : O) :
    risk P T (fun _ => c) = surprise (weight P T) := by
  have hw : weight P (fun _ => c) c = 1 := by simp [weight, P.total]
  have hj (y : Y) : joint P T (fun _ => c) c y = weight P T y := by simp [joint, weight]
  unfold risk loss surprise
  simp only [posterior, hw, zero_lt_one, ite_true, hj, div_one]
  conv_rhs =>
    enter [2, y, 1]
    unfold weight
  simp only [sum_mul, sum_filter]
  symm
  rw [sum_comm]
  exact sum_congr rfl fun k _ => by simp

omit [Fintype O] [Fintype Y] in
theorem constant_gain : risk P T (fun _ => ()) - risk P T A = mi P T A := by
  unfold risk loss mi
  rw [← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro k _
  rcases (P.nonneg k).eq_or_lt with hk | hk
  · simp [← hk]
  have hw : weight P (fun _ => ()) () = 1 := by simp [weight, P.total]
  have hj : joint P T (fun _ => ()) () (T k) = weight P T (T k) := by simp [joint, weight]
  have ho := weight_pos P A k hk
  have hy := weight_pos P T k hk
  have h := joint_pos P T A k hk
  rw [posterior, hw, ite_eq_left zero_lt_one, hj, div_one, posterior, ite_eq_left ho,
    Real.log_div h.ne' ho.ne', Real.log_div h.ne' (mul_pos ho hy).ne',
    Real.log_mul ho.ne' hy.ne']
  ring

omit [Fintype O] in
theorem gain : surprise (weight P T) - risk P T A = mi P T A := by
  rw [← constant_risk P T (), constant_gain]

omit [Fintype O] [Fintype Y] [Fintype V] in
theorem additional_gain :
    risk P T A - risk P T (both A B) = cmi P T A B := by
  unfold risk loss cmi
  rw [← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro k _
  rcases (P.nonneg k).eq_or_lt with hk | hk
  · simp [← hk]
  have ha := weight_pos P A k hk
  have hb := weight_pos P (both A B) k hk
  have hu := joint_pos P T A k hk
  have hv := joint_pos P T (both A B) k hk
  rw [posterior, ite_eq_left ha, posterior, ite_eq_left hb, Real.log_div hu.ne' ha.ne',
    Real.log_div hv.ne' hb.ne', Real.log_div (mul_pos hv ha).ne' (mul_pos hb hu).ne',
    Real.log_mul hv.ne' ha.ne', Real.log_mul hb.ne' hu.ne']
  ring

omit [Fintype O] [Fintype Y] [Fintype V] in
theorem joint_projection (f : V → O) (hf : ∀ k, A k = f (B k)) (v : V) (y : Y) :
    joint P T B v y ≤ joint P T A (f v) y := by
  apply sum_le_sum_of_subset_of_nonneg _ (fun k _ _ => P.nonneg k)
  intro k hk
  obtain ⟨hu, he, ht⟩ := mem_filter.mp hk
  exact mem_filter.mpr ⟨hu, (hf k).trans (congrArg f he), ht⟩

theorem cmi_nonneg : 0 ≤ cmi P T A B := by
  let q : O × V → Y → ℝ := fun o => posterior P T A o.1
  have hq : admissible P T (both A B) q := by
    refine ⟨fun o => (posterior_fit P T A).1 o.1, ?_⟩
    intro o y hy
    apply posterior_pos P T A
    exact hy.trans_le (joint_projection P T A (both A B) Prod.fst (fun _ => rfl) o y)
  rw [← additional_gain, sub_nonneg]
  exact bayes P T (both A B) q hq

theorem conditional_gain :
    cmi P T A B = conditional P T A - conditional P T (both A B) ∧
    cmi P T A B = mi P T (both A B) - mi P T A ∧ 0 ≤ cmi P T A B := by
  refine ⟨?_, ?_, cmi_nonneg P T A B⟩
  · rw [← attained, ← attained, additional_gain]
  · rw [← constant_gain P T (both A B), ← constant_gain P T A, ← additional_gain]
    ring

omit [Fintype O] [Fintype Y] [Fintype V] in
theorem deterministic (f : O → V) (hf : ∀ k, 0 < P.p k → B k = f (A k)) :
    cmi P T A B = 0 := by
  rw [← additional_gain, sub_eq_zero]
  apply risk_congr
  intro j k hj hk
  unfold both
  simp only [Prod.mk.injEq, hf j hj, hf k hk]
  exact ⟨fun h => ⟨h, congrArg f h⟩, And.left⟩

end PidDecision
