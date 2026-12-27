import TaylorAtom

/- Nonnegative divided differences. At a repeated argument we
   supply the extended function, without a division by zero. -/
set_option autoImplicit false
noncomputable section

namespace PidOrder

def differences : ℕ → (ℝ → ℝ) → Prop
  | 0, f => ∀ x ∈ Set.Icc (0:ℝ) 1, 0 ≤ f x
  | n+1, f => differences n f ∧ ∀ p ∈ Set.Icc (0:ℝ) 1, ∃ g, differences n g ∧
      ∀ x ∈ Set.Icc (0:ℝ) 1, f x = f p + (x-p)*g x

theorem differences_nonneg {n : ℕ} {f : ℝ → ℝ} (h : differences n f) :
    ∀ x ∈ Set.Icc (0:ℝ) 1, 0 ≤ f x := by
  induction n with
  | zero => exact h
  | succ n ih => exact ih h.1

theorem differences_const (n : ℕ) {c : ℝ} (hc : 0 ≤ c) :
    differences n (fun _ => c) := by
  induction n generalizing c with
  | zero => exact fun _ _ => hc
  | succ n ih =>
    refine ⟨ih hc, fun p _ => ⟨fun _ => 0, ih le_rfl, ?_⟩⟩
    intro x _
    ring

theorem differences_var (n : ℕ) : differences n (fun x => x) := by
  induction n with
  | zero => exact fun _ h => h.1
  | succ n ih =>
    refine ⟨ih, fun p _ => ⟨fun _ => 1, differences_const n zero_le_one, ?_⟩⟩
    intro x _
    ring

theorem differences_add {n : ℕ} {f h : ℝ → ℝ} (hf : differences n f)
    (hh : differences n h) : differences n (fun x => f x + h x) := by
  induction n generalizing f h with
  | zero => exact fun x hx => add_nonneg (hf x hx) (hh x hx)
  | succ n ih =>
    refine ⟨ih hf.1 hh.1, ?_⟩
    intro p hp
    obtain ⟨g, hg, he⟩ := hf.2 p hp
    obtain ⟨j, hj, hj'⟩ := hh.2 p hp
    refine ⟨_, ih hg hj, ?_⟩
    intro x hx
    dsimp only
    rw [he x hx, hj' x hx]
    ring

theorem differences_mul {n : ℕ} {f h : ℝ → ℝ} (hf : differences n f)
    (hh : differences n h) : differences n (fun x => f x * h x) := by
  induction n generalizing f h with
  | zero => exact fun x hx => mul_nonneg (hf x hx) (hh x hx)
  | succ n ih =>
    refine ⟨ih hf.1 hh.1, ?_⟩
    intro p hp
    obtain ⟨g, hg, he⟩ := hf.2 p hp
    obtain ⟨j, hj, hj'⟩ := hh.2 p hp
    refine ⟨_, differences_add (ih hg hh.1)
      (ih (differences_const n (differences_nonneg hf p hp)) hj), ?_⟩
    intro x hx
    dsimp only
    rw [he x hx, hj' x hx]
    ring

theorem differences_pow {n : ℕ} {f : ℝ → ℝ} (hf : differences n f) (k : ℕ) :
    differences n (fun x => f x ^ k) := by
  induction k with
  | zero => simp only [pow_zero]; exact differences_const n zero_le_one
  | succ k ih => simp only [pow_succ]; exact differences_mul ih hf

theorem pole_positive {t x : ℝ} (ht : 0 ≤ t) (ht' : t < 1) (hx : x ∈ Set.Icc (0:ℝ) 1) :
    0 < 1-t*x := sub_pos.mpr ((mul_le_of_le_one_right ht hx.2).trans_lt ht')

theorem differences_inverse (n : ℕ) {t : ℝ} (ht : 0 ≤ t) (ht' : t < 1) :
    differences n (fun x => (1-t*x)⁻¹) := by
  induction n with
  | zero => exact fun x hx => inv_nonneg.mpr (pole_positive ht ht' hx).le
  | succ n ih =>
    refine ⟨ih, ?_⟩
    intro p hp
    have hu := pole_positive ht ht' hp
    refine ⟨_, differences_mul (differences_const n
      (mul_nonneg ht (inv_nonneg.mpr hu.le))) ih, ?_⟩
    intro x hx
    have hv := pole_positive ht ht' hx
    field_simp
    ring

end PidOrder
