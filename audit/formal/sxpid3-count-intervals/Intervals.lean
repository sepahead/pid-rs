import Raw

set_option autoImplicit false
namespace CountEnclosure

open SignedGrid

def indices (q : ℚ) (n p : ℕ) : ℤ × ℤ :=
  if q = 1 then (0,0) else
  let r := raw q.num.toNat q.den (N2.internalBits p)
  let d := bitDivisor n
  (r.1 / d, up r.2 d)

def endpoint (i : ℤ) (p : ℕ) : ℚ := (i:ℚ) / 2^p

theorem round_out (l u : ℤ) (n p : ℕ) (x : ℝ)
    (hn : 0 < n) (hl : (l:ℝ) ≤ (2:ℝ)^(N2.internalBits p) * x)
    (hu : (2:ℝ)^(N2.internalBits p) * x ≤ u) :
    (endpoint (l / bitDivisor n) p : ℝ) ≤ x / n ∧
      x / n ≤ (endpoint (up u (bitDivisor n)) p : ℝ) := by
  let d := bitDivisor n
  have hd : 0 < d := by unfold d bitDivisor; omega
  have hp : (d:ℝ) = n * (16777216:ℝ) := by unfold d bitDivisor; push_cast; rfl
  have h₁ : ((l/d:ℤ):ℝ) * d ≤ (l:ℝ) := by exact_mod_cast Int.ediv_mul_le l hd.ne'
  have h₂ : (u:ℝ) ≤ (up u d : ℝ) * d := by
    exact_mod_cast (GridProof.ceiling_le u (up u d) d hd).mp le_rfl
  rw [hp] at h₁ h₂
  rw [N2.internalBits, N2.guardBits, pow_add] at hl hu
  change (endpoint (l/d) p:ℝ) ≤ _ ∧ _ ≤ (endpoint (up u d) p:ℝ)
  simp only [endpoint, Rat.cast_div, Rat.cast_intCast, Rat.cast_pow, Rat.cast_ofNat]
  constructor <;> rw [div_le_div_iff₀ (by positivity) (by positivity)] <;> linarith

/-- Two integer indices specify an interval on a grid with step 2^(-p).
    No schedule or bound on the positive count is needed for containment. -/
theorem contained (q : ℚ) (n p : ℕ) (hq : 0 < q) (hn : 0 < n) :
    let r := indices q n p
    (endpoint r.1 p:ℝ) ≤ Real.log (q:ℝ) / n ∧
      Real.log (q:ℝ) / n ≤ (endpoint r.2 p:ℝ) := by
  by_cases he : q = 1
  · subst q
    simp [indices, endpoint]
  have hnum : 0 < q.num := Rat.num_pos.mpr hq
  have ha : 0 < q.num.toNat := by omega
  have hr := raw_correct _ q.den (N2.internalBits p) ha q.den_pos
  have cast : (q.num.toNat:ℝ) / q.den = (q:ℝ) := by
    rw [Rat.cast_def]
    have hn' := Int.toNat_of_nonneg hnum.le
    rw [← Int.cast_natCast, hn']
  rw [cast] at hr
  simp only [indices, he, ite_false]
  exact round_out _ _ n p _ hn hr.1 hr.2

end CountEnclosure
