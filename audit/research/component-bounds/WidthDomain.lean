import Quadratic

/- The domain of both two-point formulas follows from the width sums.
   Equal widths at distinct indices are distinct summands. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

variable {α : Type*}

theorem sq_sum_strict {s : Finset α} (hk : 1 < s.card) (w : α → ℝ)
    (hw : ∀ i ∈ s, 0 < w i) :
    (∑ i ∈ s, (w i)^2) < (∑ i ∈ s, w i)^2 := by
  classical
  have he : ∀ i ∈ s, (w i)^2 < w i * ∑ j ∈ s, w j := by
    intro i hi
    obtain ⟨j,hj,hij⟩ := exists_mem_ne hk i
    have hp : 0 < ∑ j ∈ s.erase i, w j :=
      sum_pos (fun j hj => hw j (mem_erase.mp hj).2) ⟨j, mem_erase.mpr ⟨hij,hj⟩⟩
    rw [sq]
    exact mul_lt_mul_of_pos_left (by linarith [sum_erase_add s w hi]) (hw i hi)
  obtain ⟨i,hi⟩ := card_pos.mp (show 0 < s.card by omega)
  rw [sq (∑ i ∈ s, w i), sum_mul]
  exact sum_lt_sum (fun j hj => (he j hj).le) ⟨i,hi,he i hi⟩

theorem cross_upper (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) :
    let T := ∑ i ∈ s, (w i)^2
    T^2 - (∑ i ∈ s, (w i)^4) ≤ T*((∑ i ∈ s, w i)^2-T) := by
  classical
  let T := ∑ i ∈ s, (w i)^2
  let S := ∑ i ∈ s, w i
  have hs : ∀ i ∈ s, (w i)^2 ≤ T :=
    fun i hi => single_le_sum (f := fun j => (w j)^2) (fun j _ => sq_nonneg _) hi
  have h : ∀ i ∈ s, T*(w i)^2-(w i)^4 ≤ T*(S*w i-(w i)^2) := by
    intro i hi
    have he : ∀ j ∈ s.erase i, w i * (w j)^2 ≤ T * w j := by
      intro j hj
      have hh := (mem_erase.mp hj).2
      have hm : w i*w j ≤ T := by nlinarith [sq_nonneg (w i-w j), hs i hi, hs j hh]
      rw [sq, ← mul_assoc]
      exact mul_le_mul_of_nonneg_right hm (hw j hh)
    have hsum := sum_le_sum he
    rw [← mul_sum, ← mul_sum] at hsum
    have hf : (∑ j ∈ s.erase i, (w j)^2) = T-(w i)^2 :=
      eq_sub_of_add_eq (sum_erase_add s (fun j => (w j)^2) hi)
    have hg : (∑ j ∈ s.erase i, w j) = S-w i := eq_sub_of_add_eq (sum_erase_add s w hi)
    rw [hf,hg] at hsum
    linarith [mul_le_mul_of_nonneg_left hsum (hw i hi)]
  have he := sum_le_sum h
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum, sum_sub_distrib, ← mul_sum] at he
  simpa only [T, S, sq (∑ i ∈ s, (w i)^2), sq (∑ i ∈ s, w i)] using he

def widthMean (s : Finset α) (w : α → ℝ) : ℝ := variance s w/(halfRange s w)^2

def widthSecond (s : Finset α) (w : α → ℝ) : ℝ := centralFour s w/(halfRange s w)^4

theorem scaled_moments (s : Finset α) (w : α → ℝ) :
    let S := ∑ i ∈ s, w i
    let T := ∑ i ∈ s, (w i)^2
    let U := ∑ i ∈ s, (w i)^4
    3*widthMean s w = T/S^2 ∧ 5*widthSecond s w = (5*T^2-2*U)/(3*S^4) := by
  dsimp only [widthMean, widthSecond, centralFour, variance, halfRange]
  simp only [div_eq_mul_inv, mul_inv, mul_pow, inv_pow, inv_inv]
  constructor <;> ring

theorem mixture_domain {s : Finset α} (hk : 1 < s.card) {w : α → ℝ}
    (hw : ∀ i ∈ s, 0 < w i) :
    interiorMoments (3*widthMean s w) (5*widthSecond s w) := by
  obtain ⟨ha,hb⟩ := scaled_moments s w
  rw [ha,hb]
  have hs := card_pos.mp (show 0 < s.card by omega)
  have hp := sum_pos hw hs
  have ht := sum_pos (f := fun i => (w i)^2) (fun i hi => pow_pos (hw i hi) 2) hs
  have hm := sq_sum_strict hk w hw
  have hu := sq_sum_strict hk (fun i => (w i)^2) (fun i hi => pow_pos (hw i hi) 2)
  simp only [← pow_mul, show 2*2 = (4:ℕ) by rfl] at hu
  have he := cross_upper s w (fun i hi => (hw i hi).le)
  refine ⟨by positivity, (div_lt_one (by positivity)).mpr hm, ?_, ?_⟩
  · field_simp
    linarith
  · field_simp
    linarith [mul_lt_mul_of_pos_left hm ht]

theorem basic_domain {s : Finset α} (hs : s.Nonempty) {w : α → ℝ}
    (hw : ∀ i ∈ s, 0 < w i) :
    interiorMoments (widthMean s w) (widthSecond s w) := by
  have hk := card_pos.mpr hs
  rcases Nat.eq_or_lt_of_le hk with h | h
  · obtain ⟨i, rfl⟩ := card_eq_one.mp h.symm
    have hi := hw i (mem_singleton_self _)
    simp [interiorMoments, widthMean, widthSecond, centralFour, variance, halfRange]
    constructor
    · positivity
    · field_simp
      norm_num
  obtain ⟨h1,h2,h3,h4⟩ := mixture_domain h hw
  exact ⟨by linarith, by linarith, by nlinarith, by linarith⟩

end PidOrder
