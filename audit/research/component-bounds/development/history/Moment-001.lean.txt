import Envelope
import BoxBounds

/- The hypotheses in the upper-bound comparison follow from
   the actual power sums of the maximal uncovered masses. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

variable {α : Type*}

def halfRange (s : Finset α) (w : α → ℝ) : ℝ := (∑ i ∈ s, w i)/2

def variance (s : Finset α) (w : α → ℝ) : ℝ := (∑ i ∈ s, (w i)^2)/12

def centralFour (s : Finset α) (w : α → ℝ) : ℝ :=
  3*(variance s w)^2 - (∑ i ∈ s, (w i)^4)/120

theorem fourth_sum_le (s : Finset α) (w : α → ℝ) :
    (∑ i ∈ s, (w i)^4) ≤ (∑ i ∈ s, (w i)^2)^2 := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i t hi ih =>
    rw [sum_insert hi, sum_insert hi]
    have h : 0 ≤ ∑ j ∈ t, (w j)^2 := sum_nonneg fun _ _ => sq_nonneg _
    nlinarith [mul_nonneg (sq_nonneg (w i)) h]

theorem fourth_positive (s : Finset α) (w : α → ℝ) (hv : 0 < variance s w) :
    0 < centralFour s w ∧ centralFour s w ≤ 3*(variance s w)^2 := by
  have he : 0 ≤ ∑ j ∈ s, (w j)^4 := sum_nonneg fun _ _ => by positivity
  unfold centralFour variance
  unfold variance at hv
  constructor
  · nlinarith [fourth_sum_le s w]
  · linarith

theorem fourth_one (s : Finset α) (w : α → ℝ) (hk : s.card = 1) :
    5*centralFour s w = 9*(variance s w)^2 := by
  obtain ⟨i, rfl⟩ := card_eq_one.mp hk
  simp [centralFour, variance]
  ring

theorem fourth_support (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) :
    centralFour s w ≤ variance s w * (halfRange s w)^2 := by
  classical
  have h : (∑ i ∈ s, (w i)^2) ≤ (∑ i ∈ s, w i)^2 := by
    induction s using Finset.induction_on with
    | empty => simp
    | @insert i t hi ih =>
      have ht : ∀ j ∈ t, 0 ≤ w j := fun j hj => hw j (mem_insert_of_mem hj)
      rw [sum_insert hi, sum_insert hi]
      nlinarith [ih ht, mul_nonneg (hw i (mem_insert_self ..)) (sum_nonneg ht)]
  have he : 0 ≤ ∑ j ∈ s, (w j)^4 := sum_nonneg fun _ _ => by positivity
  have hv : 0 ≤ ∑ j ∈ s, (w j)^2 := sum_nonneg fun _ _ => sq_nonneg _
  unfold centralFour variance halfRange
  nlinarith [mul_le_mul_of_nonneg_left h hv]

theorem valid_factors {s : Finset α} (hs : s.Nonempty)
    {w : α → ℝ} (hw : ∀ i ∈ s, 0 < w i) :
    0 < halfRange s w ∧ 0 < variance s w ∧
      0 < fourthFactor s.card (halfRange s w) (variance s w) (centralFour s w) := by
  have hμ : 0 < halfRange s w := div_pos (sum_pos hw hs) (by norm_num)
  have hv : 0 < variance s w :=
    div_pos (sum_pos (fun i hi => pow_pos (hw i hi) 2) hs) (by norm_num)
  have hm := (fourth_positive s w hv).1
  refine ⟨hμ, hv, ?_⟩
  unfold fourthFactor
  positivity

theorem upper_minimum {ι : Type*} [Fintype ι] {p : Finset ι → ℝ}
    (hp : ∑ i, p i = 1) (h0 : ∀ i, 0 ≤ p i) (hp' : 0 < p univ) (a : Node ι)
    (hx : 0 < atoms (exclusions p) a) :
    let s := gaps a
    let k := s.card
    let C := ((k-1).factorial : ℝ) * ∏ i ∈ s, p i
    let u := eventSum p a
    let μ := halfRange s p
    let v := variance s p
    let m := centralFour s p
    min (min (C/u^k) (upperFour k C u μ v m)) (upperTwo k C u μ v) =
      min (C/u^k) (upperFour k C u μ v m) := by
  have hw := (component_positive hp h0 hp' a).mp hx
  obtain ⟨hμ, hv, _⟩ := valid_factors (gaps_nonempty a) hw
  obtain ⟨hm, h3⟩ := fourth_positive (gaps a) p hv
  have hc := mul_pos
    (show (0:ℝ) < (((gaps a).card-1).factorial : ℝ) by positivity) (prod_pos hw)
  exact two_redundant (card_pos.mpr (gaps_nonempty a)) hc (event_positive h0 hp' a)
    hμ hv hm.le (fourth_one (gaps a) p) h3

end PidOrder
