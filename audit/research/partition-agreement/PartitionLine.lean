import PartitionCell

set_option autoImplicit false
open Real Finset

namespace PartitionAgreement

variable {J : Type} [DecidableEq J]

theorem sum_logs (s : Finset J) (x : J → ℝ) (h : ∀ j, 0 ≤ x j)
    (small : ∑ j ∈ s, x j < 1) :
    ∑ j ∈ s, -log (1 - x j) ≤ -log (1 - ∑ j ∈ s, x j) := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert j s hj ih =>
    rw [sum_insert hj] at small ⊢
    rw [sum_insert hj]
    have hn : 0 ≤ ∑ k ∈ s, x k := sum_nonneg (fun k _ => h k)
    have hs : ∑ k ∈ s, x k < 1 := by linarith [h j]
    have ht : 0 < 1 - x j := by linarith
    have hu := sub_pos.mpr hs
    have hv : 0 < 1 - (x j + ∑ k ∈ s, x k) := sub_pos.mpr small
    have ineq : 1 - (x j + ∑ k ∈ s, x k) ≤ (1-x j)*(1-∑ k ∈ s, x k) := by
      nlinarith [mul_nonneg (h j) hn]
    have k := log_le_log hv ineq
    rw [log_mul ht.ne' hu.ne'] at k
    linarith [ih hs]

variable [Fintype J]

theorem line (b c : J → ℝ) (hc : ∀ j, 0 ≤ c j) (hb : ∀ j, c j ≤ b j) :
    ∑ j, credit (∑ k, c k) (b j) (c j) ≤ log 4 := by
  let a := ∑ k, c k
  change ∑ j, credit a (b j) (c j) ≤ log 4
  have ha : 0 ≤ a := sum_nonneg (fun j _ => hc j)
  have he (j : J) : c j ≤ a :=
    single_le_sum (f := c) (fun i _ => hc i) (mem_univ j)
  rcases ha.eq_or_lt with hz | ap
  · have h (j : J) : c j = 0 := le_antisymm ((he j).trans hz.ge) (hc j)
    simpa [h, credit] using log_four_pos.le
  let x := fun j => c j / a
  have hx (j : J) : 0 ≤ x j := div_nonneg (hc j) ap.le
  have one : ∑ j, x j = 1 := by
    change ∑ j, c j / a = 1
    rw [← sum_div]
    exact div_self ap.ne'
  by_cases light : ∀ j, x j ≤ 1 / 2
  · calc
      _ ≤ ∑ j, log 4 * x j := by
        apply sum_le_sum
        intro j _
        have w : c j < a := (div_lt_one ap).mp ((light j).trans_lt (by norm_num))
        exact (smaller (hc j) (hb j) w).trans (small_share (hx j) (light j))
      _ = log 4 := by rw [← Finset.mul_sum, one, mul_one]
  push Not at light
  obtain ⟨j, big⟩ := light
  let s := univ.erase j
  have rest : ∑ i ∈ s, x i = 1 - x j := by
    rw [show s = univ.erase j from rfl, sum_erase_eq_sub (mem_univ j), one]
  have lt1 : ∑ i ∈ s, x i < 1 := by linarith
  have le : ∑ i ∈ s, credit a (b i) (c i) ≤ -log (x j) := by
    calc
      _ ≤ ∑ i ∈ s, -log (1 - x i) := by
        apply sum_le_sum
        intro i hi
        have k : x i ≤ ∑ t ∈ s, x t := single_le_sum (fun t _ => hx t) hi
        exact smaller (hc i) (hb i) ((div_lt_one ap).mp (k.trans_lt lt1))
      _ ≤ -log (1 - ∑ i ∈ s, x i) := sum_logs s x hx lt1
      _ = -log (x j) := by rw [rest, sub_sub_cancel]
  have ag : a ≤ 2*c j := by
    have l := (lt_div_iff₀ ap).mp big
    linarith
  have g : credit a (b j) (c j) ≤ log 4 + log (x j) := larger ap (hb j) ag
  have whole := sum_erase_add univ (fun i => credit a (b i) (c i)) (mem_univ j)
  rw [← whole]
  exact (add_le_add le g).trans (by linarith)

end PartitionAgreement
