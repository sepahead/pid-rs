import Inner

set_option autoImplicit false
namespace CountEnclosure

/-- Subtracting bit lengths of positive naturals cancels the two extra ones. -/
def guess (a b : ℕ) : ℤ := (a.log2 : ℤ) - b.log2

def top (a : ℕ) (e : ℤ) : ℕ := a * 2^(-e).toNat
def bot (b : ℕ) (e : ℤ) : ℕ := b * 2^e.toNat

def exponent (a b : ℕ) : ℤ :=
  let g := guess a b
  if top a g < bot b g then g-1 else g

theorem shift (a b : ℕ) (e : ℤ) :
    (top a e : ℝ) / bot b e = ((a:ℝ)/b) / (2:ℝ)^e := by
  have he : (2:ℝ)^e = (2:ℝ)^e.toNat / (2:ℝ)^(-e).toNat := by
    conv => lhs; rw [← Int.toNat_sub_toNat_neg e]
    rw [zpow_sub₀ (by norm_num), zpow_natCast, zpow_natCast]
  rw [he]
  simp only [top, bot, Nat.cast_mul, Nat.cast_pow, Nat.cast_ofNat, div_eq_mul_inv, mul_inv, inv_inv]
  ring

private theorem initial (a b : ℕ) (ha : 0 < a) (hb : 0 < b) :
    (1:ℝ)/2 < ((a:ℝ)/b) / (2:ℝ)^(guess a b) ∧
    ((a:ℝ)/b) / (2:ℝ)^(guess a b) < 2 := by
  have ha₁ : (2:ℝ)^a.log2 ≤ a := by exact_mod_cast Nat.log2_self_le ha.ne'
  have hb₁ : (2:ℝ)^b.log2 ≤ b := by exact_mod_cast Nat.log2_self_le hb.ne'
  have ha₂ : (a:ℝ) < 2^(a.log2 + 1) := by exact_mod_cast Nat.lt_log2_self
  have hb₂ : (b:ℝ) < 2^(b.log2 + 1) := by exact_mod_cast Nat.lt_log2_self
  rw [pow_succ] at ha₂ hb₂
  unfold guess
  rw [zpow_sub₀ (by norm_num), zpow_natCast, zpow_natCast]
  have hid : (a:ℝ)/b / (2^a.log2 / 2^b.log2) = (a:ℝ) * 2^b.log2 / (b * 2^a.log2) := by
    simp only [div_eq_mul_inv, mul_inv, inv_inv]
    ring
  rw [hid]
  constructor
  · rw [div_lt_div_iff₀ (by norm_num) (by positivity)]
    nlinarith only [mul_lt_mul_of_pos_left hb₂ (show (0:ℝ) < 2^a.log2 by positivity),
      mul_le_mul_of_nonneg_right ha₁ (show (0:ℝ) ≤ 2^b.log2 by positivity)]
  · rw [div_lt_iff₀ (by positivity)]
    nlinarith only [mul_lt_mul_of_pos_right ha₂ (show (0:ℝ) < 2^b.log2 by positivity),
      mul_le_mul_of_nonneg_left hb₁ (show (0:ℝ) ≤ 2^a.log2 by positivity)]

/-- One integer comparison suffices. The reduced ratio is in [1,2). -/
theorem reduced (a b : ℕ) (ha : 0 < a) (hb : 0 < b) :
    let e := exponent a b
    0 < bot b e ∧ bot b e ≤ top a e ∧ top a e < 2 * bot b e := by
  let g := guess a b
  have hbot (j : ℤ) : 0 < bot b j := by unfold bot; positivity
  have h := initial a b ha hb
  have he : (1:ℝ) ≤ ((a:ℝ)/b) / (2:ℝ)^(exponent a b) ∧
      ((a:ℝ)/b) / (2:ℝ)^(exponent a b) < 2 := by
    by_cases hlt : top a g < bot b g
    · have hsmall : ((a:ℝ)/b) / (2:ℝ)^g < 1 := by
        rw [← shift, div_lt_iff₀ (by exact_mod_cast hbot g), one_mul]
        exact_mod_cast hlt
      have hh : exponent a b = g - 1 := by unfold exponent; simp only [← show g = guess a b from rfl, hlt, ite_true]
      rw [hh, zpow_sub₀ (by norm_num), zpow_one, div_div_eq_mul_div, mul_div_right_comm]
      change (1:ℝ)/2 < ((a:ℝ)/b) / (2:ℝ)^g ∧ _ at h
      constructor <;> linarith [h.1]
    · have hh : exponent a b = g := by unfold exponent; simp only [← show g = guess a b from rfl, hlt, ite_false]
      rw [hh]
      refine ⟨?_, h.2⟩
      rw [← shift, le_div_iff₀ (by exact_mod_cast hbot g), one_mul]
      exact_mod_cast le_of_not_gt hlt
  rw [← shift, le_div_iff₀ (by exact_mod_cast hbot _), one_mul, div_lt_iff₀ (by exact_mod_cast hbot _)] at he
  exact ⟨hbot _, by exact_mod_cast he.1, by exact_mod_cast he.2⟩

end CountEnclosure
