import BoxIntegral

/- Bounds by the two corners of the box and by one selected width. -/
set_option autoImplicit false
open Finset MeasureTheory
open scoped Classical Interval
noncomputable section

namespace PidOrder

theorem kernel_positive {n : ℕ} (hn : 0 < n) {x : ℝ} (hx : 0 < x) :
    0 < kernel n x := by
  cases n with
  | zero => omega
  | succ k =>
    rw [kernel]
    exact div_pos (by exact_mod_cast Nat.factorial_pos k) (pow_pos hx _)

theorem kernel_decreasing {n : ℕ} (hn : 0 < n) {x y : ℝ} (hx : 0 < x) (h : x ≤ y) :
    kernel n y ≤ kernel n x := by
  cases n with
  | zero => omega
  | succ k =>
    simp only [kernel]
    exact div_le_div_of_nonneg_left (Nat.cast_nonneg _) (pow_pos hx _)
      (pow_le_pow_left₀ hx.le h _)

variable {α : Type*}

theorem shift_bounds (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (n : ℕ) (hn : 0 < n + s.card) {x : ℝ} (hx : 0 < x) :
    (∏ i ∈ s, w i) * kernel (n+s.card) (x + ∑ i ∈ s, w i) ≤ shiftSum w s n x ∧
    shiftSum w s n x ≤ (∏ i ∈ s, w i) * kernel (n+s.card) x := by
  induction s using Finset.induction_on generalizing n x with
  | empty => simp [shiftSum]
  | @insert i s hi ih =>
    have wi := hw i (mem_insert_self ..)
    have ws : ∀ t ∈ s, 0 ≤ w t := fun t ht => hw t (mem_insert_of_mem ht)
    have ps := prod_nonneg ws
    have ss := sum_nonneg ws
    have hp : 0 < n+1+s.card := by omega
    have he : n+(insert i s).card = n+1+s.card := by rw [card_insert_of_notMem hi]; omega
    rw [he, prod_insert hi, sum_insert hi, shift_insert _ _ _ _ hi,
      ← integrate_shift s ws n hx wi]
    let low := (∏ j ∈ s, w j) * kernel (n+1+s.card) (x+(w i+∑ j ∈ s, w j))
    let high := (∏ j ∈ s, w j) * kernel (n+1+s.card) x
    have h1 : ∀ y ∈ Set.Icc (0 : ℝ) (w i),
        low ≤ shiftSum w s (n+1) (x+y) ∧ shiftSum w s (n+1) (x+y) ≤ high := by
      intro y hy
      have hxy := add_pos_of_pos_of_nonneg hx hy.1
      obtain ⟨hl, hh⟩ := ih ws (n+1) hp hxy
      constructor
      · exact le_trans (mul_le_mul_of_nonneg_left
          (kernel_decreasing hp (add_pos_of_pos_of_nonneg hxy ss) (by linarith [hy.2])) ps) hl
      · exact le_trans hh (mul_le_mul_of_nonneg_left
          (kernel_decreasing hp hx (le_add_of_nonneg_right hy.1)) ps)
    have hint := integrable_shift s ws (n+1) hx wi
    have hl := intervalIntegral.integral_mono_on wi
      (intervalIntegrable_const (c := low)) hint (fun y hy => (h1 y hy).1)
    have hh := intervalIntegral.integral_mono_on wi
      hint (intervalIntegrable_const (c := high)) (fun y hy => (h1 y hy).2)
    rw [intervalIntegral.integral_const, sub_zero, smul_eq_mul] at hl hh
    simpa only [low, high, mul_assoc] using And.intro hl hh

theorem shift_nonneg {s : Finset α} (hs : s.Nonempty) {w : α → ℝ}
    (hw : ∀ i ∈ s, 0 ≤ w i) {x : ℝ} (hx : 0 < x) : 0 ≤ shiftSum w s 0 x := by
  have hn : 0 < 0+s.card := by simpa using card_pos.mpr hs
  exact le_trans (mul_nonneg (prod_nonneg hw)
    (kernel_positive hn (add_pos_of_pos_of_nonneg hx (sum_nonneg hw))).le)
    (shift_bounds s w hw 0 hn hx).1

theorem shift_zero {s : Finset α} (hs : s.Nonempty) {w : α → ℝ}
    (hw : ∀ i ∈ s, 0 ≤ w i) {x : ℝ} (hx : 0 < x) :
    shiftSum w s 0 x = 0 ↔ ∃ i ∈ s, w i = 0 := by
  have hn : 0 < 0+s.card := by simpa using card_pos.mpr hs
  obtain ⟨hl, hh⟩ := shift_bounds s w hw 0 hn hx
  constructor
  · intro h
    by_contra he
    have wi : ∀ i ∈ s, 0 < w i := fun i hi =>
      lt_of_le_of_ne (hw i hi) fun e => he ⟨i, hi, e.symm⟩
    have hp := mul_pos (prod_pos wi) (kernel_positive hn
      (add_pos_of_pos_of_nonneg hx (sum_nonneg hw)))
    exact (ne_of_gt (lt_of_lt_of_le hp hl)) h
  · rintro ⟨i, hi, hz⟩
    rw [prod_eq_zero hi hz, zero_mul] at hh
    exact le_antisymm hh (shift_nonneg hs hw hx)

theorem shift_singleton (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    {x : ℝ} (hx : 0 < x) (i : α) (hi : i ∈ s) :
    shiftSum w s 0 x ≤ Real.log (1 + w i / x) := by
  have wi := hw i hi
  have h : ∀ t : Finset α, i ∉ t → (∀ j ∈ t, 0 ≤ w j) →
      shiftSum w (insert i t) 0 x ≤ Real.log (1 + w i / x) := by
    intro t
    induction t using Finset.induction_on with
    | empty =>
      intro _ _
      rw [shift_insert _ _ _ _ (notMem_empty i)]
      simp only [shiftSum, powerset_empty, sum_singleton, card_empty, pow_zero,
        sum_empty, add_zero, one_mul, kernel]
      rw [show 1 + w i / x = (x+w i)/x by field_simp,
        Real.log_div (add_pos_of_pos_of_nonneg hx wi).ne' hx.ne']
      linarith
    | @insert j t hj ih =>
      intro hne ht
      have hne' : i ≠ j := fun e => hne (mem_insert.mpr (Or.inl e))
      have hi' : i ∉ t := fun h => hne (mem_insert_of_mem h)
      have ht' : ∀ a ∈ t, 0 ≤ w a := fun a ha => ht a (mem_insert_of_mem ha)
      have hui : ∀ a ∈ insert i t, 0 ≤ w a := by
        intro a ha
        rcases mem_insert.mp ha with rfl | ha
        · exact wi
        · exact ht' _ ha
      rw [insert_comm, shift_insert _ _ _ _ (fun he => (mem_insert.mp he).elim (Ne.symm hne') hj)]
      exact le_trans (sub_le_self _ (shift_nonneg (insert_nonempty _ _) hui
        (add_pos_of_pos_of_nonneg hx (ht j (mem_insert_self ..))))) (ih hi' ht')
  have key := h (s.erase i) (notMem_erase i s) (fun j hj => hw j (mem_erase.mp hj).2)
  rwa [insert_erase hi] at key

variable {ι : Type*} [Fintype ι]

theorem event_positive {p : Finset ι → ℝ} (h0 : ∀ i, 0 ≤ p i) (hp : 0 < p univ)
    (a : Node ι) : 0 < eventSum p a :=
  sum_pos' (fun i _ => h0 i) ⟨_, full_covered a, hp⟩

theorem component_zero {p : Finset ι → ℝ}
    (hp : ∑ i, p i = 1) (h0 : ∀ i, 0 ≤ p i) (hp' : 0 < p univ) (a : Node ι) :
    atoms (exclusions p) a = 0 ↔ ∃ i ∈ gaps a, p i = 0 := by
  rw [localized p hp]
  exact shift_zero (gaps_nonempty a) (fun i _ => h0 i) (event_positive h0 hp' a)

theorem component_nonneg {p : Finset ι → ℝ}
    (hp : ∑ i, p i = 1) (h0 : ∀ i, 0 ≤ p i) (hp' : 0 < p univ) (a : Node ι) :
    0 ≤ atoms (exclusions p) a := by
  rw [localized p hp]
  exact shift_nonneg (gaps_nonempty a) (fun i _ => h0 i) (event_positive h0 hp' a)

theorem component_positive {p : Finset ι → ℝ}
    (hp : ∑ i, p i = 1) (h0 : ∀ i, 0 ≤ p i) (hp' : 0 < p univ) (a : Node ι) :
    0 < atoms (exclusions p) a ↔ ∀ i ∈ gaps a, 0 < p i := by
  constructor
  · intro h i hi
    exact lt_of_le_of_ne (h0 _) fun he =>
      h.ne' ((component_zero hp h0 hp' a).mpr ⟨i, hi, he.symm⟩)
  · intro h
    refine lt_of_le_of_ne (component_nonneg hp h0 hp' a) ?_
    intro he
    obtain ⟨i, hi, hz⟩ := (component_zero hp h0 hp' a).mp he.symm
    exact (h i hi).ne' hz

theorem one_width_bound {p : Finset ι → ℝ}
    (hp : ∑ i, p i = 1) (h0 : ∀ i, 0 ≤ p i) (hp' : 0 < p univ) (a : Node ι)
    (i : Finset ι) (hi : i ∈ gaps a) :
    atoms (exclusions p) a ≤ Real.log (1 + p i / eventSum p a) := by
  rw [localized p hp]
  exact shift_singleton _ p (fun j _ => h0 j) (event_positive h0 hp' a) i hi

theorem rectangle_bounds {p : Finset ι → ℝ}
    (hp : ∑ i, p i = 1) (h0 : ∀ i, 0 ≤ p i) (hp' : 0 < p univ) (a : Node ι) :
    let k := (gaps a).card
    let C := ((k-1).factorial : ℝ) * ∏ i ∈ gaps a, p i
    C / (eventSum p a + ∑ i ∈ gaps a, p i)^k ≤ atoms (exclusions p) a ∧
    atoms (exclusions p) a ≤ C / (eventSum p a)^k := by
  dsimp only
  rw [localized p hp]
  have hk : 0 < (gaps a).card := card_pos.mpr (gaps_nonempty a)
  have he : ∀ x, kernel (gaps a).card x =
      (((gaps a).card-1).factorial : ℝ) / x^(gaps a).card := by
    generalize (gaps a).card = k at *
    cases k with
    | zero => omega
    | succ k => simp [kernel]
  have hb := shift_bounds (gaps a) p (fun i _ => h0 i) 0 (by omega) (event_positive h0 hp' a)
  rw [zero_add, he, he, ← mul_div_assoc, ← mul_div_assoc, mul_comm (∏ i ∈ gaps a, p i)] at hb
  exact hb

end PidOrder
