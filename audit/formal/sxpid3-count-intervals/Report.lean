import Padding

set_option autoImplicit false
open A2 D1Whole
namespace CountEnclosure

/-- An item is already parsed. Position j fixes its source masks, layer
    and component. No string, file hash or resource budget is checked here. -/
structure Item where
  product : ℚ
  sign : Ordering
  lo : ℚ
  hi : ℚ

def decision (q : ℚ) : Ordering :=
  if q = 1 then .eq else if q > 1 then .gt else .lt

def schedule : List ℕ := [256,384,512,768,1024,1536,2048]

def fits (q : ℚ) (n : ℕ) (y : Item) (p : ℕ) : Prop :=
  let r := indices q n p
  y.lo ≤ endpoint r.1 p ∧ endpoint r.1 p ≤ endpoint r.2 p ∧ endpoint r.2 p ≤ y.hi

instance (q : ℚ) (n : ℕ) (y : Item) (p : ℕ) : Decidable (fits q n y p) := by
  unfold fits
  infer_instance

def checkItem (q : ℚ) (n : ℕ) (y : Item) : Bool :=
  decide (y.product = q ∧ y.sign = decision q ∧ 0 ≤ y.hi - y.lo ∧
    y.hi - y.lo ≤ 1/(2:ℚ)^160) && schedule.any (fun p => decide (fits q n y p))

def check (w : Bytes) (report : Fin 108 → Item) : Bool :=
  match readFile w with
  | none => false
  | some rs => decide (∀ j : Fin 108, checkItem (coord rs j.val).2.2.2 (total rs) (report j) = true)

theorem signs (q : ℚ) : (decision q = .lt ↔ q < 1) ∧ (decision q = .eq ↔ q = 1) ∧
    (decision q = .gt ↔ 1 < q) := by
  unfold decision
  rcases lt_trichotomy q 1 with h | h | h
  · simp [h, h.ne, not_lt_of_ge h.le]
  · simp [h]
  · simp [h, h.ne', not_lt_of_ge h.le]

/-- Joint implication for all positions. The premise is a Boolean
    decision on a byte input and a typed array of rational endpoints.
    Containment, the exact product and the exact real signs all follow. -/
theorem report_sound (w : Bytes) (report : Fin 108 → Item) (pass : check w report = true) :
    ∃ rs, readFile w = some rs ∧ ∀ j : Fin 108,
      let q := (coord rs j.val).2.2.2
      let id := locate j.val
      let x := byOrder rs id.1 id.2.1 id.2.2
      let y := report j
      y.product = q ∧ y.hi - y.lo ≤ 1/(2:ℚ)^160 ∧
      (y.lo:ℝ) ≤ x ∧ x ≤ (y.hi:ℝ) ∧
      (y.sign = .lt ↔ x < 0) ∧ (y.sign = .eq ↔ x = 0) ∧ (y.sign = .gt ↔ 0 < x) ∧
      ∃ p ∈ schedule, fits q (total rs) y p := by
  unfold check at pass
  cases h : readFile w with
  | none => simp [h] at pass
  | some rs =>
    simp only [h, decide_eq_true_eq] at pass
    refine ⟨rs, rfl, ?_⟩
    intro j q id x y
    have hi := pass j
    simp only [checkItem, Bool.and_eq_true, decide_eq_true_eq, List.any_eq_true] at hi
    obtain ⟨⟨he, hs, _, hw⟩, p, hm, fit⟩ := hi
    have ht := fit
    unfold fits at ht
    obtain ⟨_, _, _, _, _, _, _, _, hl, hu⟩ := all_coordinates w rs h j p
    have heq : A2.RealValues.logValue rs id.1 id.2.1 id.2.2 = x :=
      independent_formula w rs h _ _ _
    have hg := A2.RealValues.exact_sign w rs h id.1 id.2.1 id.2.2
    rw [heq] at hg
    have hy : y.sign = decision q := hs
    refine ⟨he, hw, le_trans ?_ hl, le_trans hu ?_, ?_, ?_, ?_, p, hm, fit⟩
    · exact_mod_cast ht.1
    · exact_mod_cast ht.2.2
    · rw [hy, (signs q).1]
      exact hg.1.symm
    · rw [hy, (signs q).2.1]
      exact hg.2.1.symm
    · rw [hy, (signs q).2.2]
      exact hg.2.2.symm

end CountEnclosure
