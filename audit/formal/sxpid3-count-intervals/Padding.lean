import Width

set_option autoImplicit false
open SignedGrid A2 D1Whole
namespace CountEnclosure

/-- Pre-rounding bounds in integer numerator units, with the same
    positive divisor on each side. -/
theorem scaled_bounds (n p : ℕ) (b : ℤ) (x : ℝ) (hn : 0 < n) :
    ((endpoint b p:ℝ) ≤ x / n ↔ (b:ℝ) * bitDivisor n ≤ (2:ℝ)^(N2.internalBits p) * x) ∧
    (x / n ≤ (endpoint b p:ℝ) ↔ (2:ℝ)^(N2.internalBits p) * x ≤ (b:ℝ) * bitDivisor n) := by
  simp only [endpoint, Rat.cast_div, Rat.cast_intCast, Rat.cast_pow, Rat.cast_ofNat,
    N2.internalBits, N2.guardBits, pow_add, bitDivisor, Int.cast_mul, Int.cast_natCast, Int.cast_ofNat]
  constructor <;> rw [div_le_div_iff₀ (by positivity) (by positivity)] <;>
    constructor <;> intro h <;> linarith

/-- A true cell on this grid can be too narrow. Extending both edges
    by one step contains both returned endpoints. -/
theorem padded (q : ℚ) (n p : ℕ) (a b : ℤ) (hq : 0 < q) (hn : 0 < n) (hp : p ≤ 2048)
    (h : |Real.log (q:ℝ)| ≤ 80 * n * Real.log 2)
    (ha : (endpoint a p:ℝ) ≤ Real.log (q:ℝ) / n)
    (hb : Real.log (q:ℝ) / n ≤ (endpoint b p:ℝ)) :
    let r := indices q n p
    a - 1 ≤ r.1 ∧ r.2 ≤ b + 1 := by
  let d := bitDivisor n
  have hd : 0 < d := by unfold d bitDivisor; omega
  have hd' : (0:ℝ) < d := by exact_mod_cast hd
  have hl := (scaled_bounds n p a _ hn).1.mp ha
  have hu := (scaled_bounds n p b _ hn).2.mp hb
  by_cases he : q = 1
  · rw [he, Rat.cast_one, Real.log_one, mul_zero] at hl hu
    have ha' : (a:ℝ) ≤ 0 := le_of_mul_le_mul_right (by rw [zero_mul]; exact hl) hd'
    have hb' : (0:ℝ) ≤ b := le_of_mul_le_mul_right (by rw [zero_mul]; exact hu) hd'
    have ha'' : a ≤ 0 := by exact_mod_cast ha'
    have hb'' : 0 ≤ b := by exact_mod_cast hb'
    simp only [indices, he, ite_true]
    omega
  have hnum := Rat.num_pos.mpr hq
  have hpos : 0 < q.num.toNat := by omega
  have hr := raw_correct _ _ (N2.internalBits p) hpos q.den_pos
  have cast : (q.num.toNat:ℝ) / q.den = (q:ℝ) := by
    rw [Rat.cast_def, ← Int.cast_natCast, Int.toNat_of_nonneg hnum.le]
  rw [cast] at hr
  have hab : (a:ℝ) ≤ b := le_of_mul_le_mul_right (hl.trans hu) hd'
  have hg := raw_gap q n p hq hp h
  have hw := GridProof.counted_envelope _ _ _ (by exact_mod_cast hn) hg.1 hg.2
  simp only [indices, he, ite_false]
  exact GridProof.both_padded _ _ _ _ d hd
    ⟨hg.1, by exact_mod_cast hab, by exact_mod_cast hr.1.trans hu,
      by exact_mod_cast hl.trans hr.2⟩ hw.1.le

theorem decoded_padding (w : Bytes) (rs : Table) (ok : readFile w = some rs)
    (j : Fin 108) (p : ℕ) (hp : p ≤ 2048) (a b : ℤ) :
    let id := locate j.val
    let x := byOrder rs id.1 id.2.1 id.2.2
    let r := indices (coord rs j.val).2.2.2 (total rs) p
    (endpoint a p:ℝ) ≤ x → x ≤ (endpoint b p:ℝ) → a-1 ≤ r.1 ∧ r.2 ≤ b+1 := by
  intro id x r hlo hhi
  obtain ⟨_, _, _, _, hn, hq, hx, _⟩ := all_coordinates w rs ok j p
  apply padded _ _ _ _ _ hq hn hp (magnitude w rs ok id.1 id.2.1 id.2.2)
  · exact hx.symm ▸ hlo
  · exact hx.symm ▸ hhi

end CountEnclosure
