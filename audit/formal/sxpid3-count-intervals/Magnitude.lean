import EventBound

set_option autoImplicit false
open A2 A2.RealValues D1Whole
namespace CountEnclosure

/-- A tangent at 1024 bounds each summand without assuming uniform counts. -/
private theorem tangent (n a : ℝ) (hn : 0 < n) (ha : 0 < a) :
    a * Real.log (n/a) ≤ a * (10*Real.log 2 - 1) + n/1024 := by
  have hp := Real.log_le_sub_one_of_pos (show 0 < n/a/(2:ℝ)^10 by positivity)
  rw [Real.log_div (by positivity) (by positivity), Real.log_pow] at hp
  have he : a*(n/a/(2:ℝ)^10) = n/1024 := by field_simp; norm_num
  have h := mul_le_mul_of_nonneg_left hp ha.le
  push_cast at h
  linarith

private theorem weighted_bound (s : Table) (n : ℝ) (f : Row → ℝ)
    (hn : 0 < n) (hs : ∀ r ∈ s, 0 < r.1)
    (hf : ∀ r ∈ s, |f r| ≤ 8*Real.log (n/r.1)) :
    |(s.map (fun r => (r.1:ℝ)*f r)).sum| ≤
      8*((total s:ℝ)*(10*Real.log 2 - 1) + s.length*(n/1024)) := by
  induction s with
  | nil => simp [total]
  | cons r s ih =>
    have h := ih (fun q hq => hs q (List.mem_cons_of_mem _ hq))
      (fun q hq => hf q (List.mem_cons_of_mem _ hq))
    have hr : 0 < (r.1:ℝ) := by exact_mod_cast hs r List.mem_cons_self
    have hu := mul_le_mul_of_nonneg_left (hf r List.mem_cons_self) hr.le
    have ht := tangent _ _ hn hr
    have he : total (r::s) = r.1+total s := rfl
    simp only [List.map_cons, List.sum_cons, List.length_cons, he, Nat.cast_add, Nat.cast_succ]
    apply (abs_add_le _ _).trans
    rw [abs_mul, abs_of_pos hr]
    linarith

theorem magnitude (w : Bytes) (rs : Table) (ok : readFile w = some rs)
    (l : Layer) (c : A1.Part) (i : A2.Node) :
    |Real.log ((make rs l c i).2.2.2:ℝ)| ≤ 80 * total rs * Real.log 2 := by
  have ha := ((file_iff w rs).mp ok).1
  have hn : (0:ℝ) < total rs := by exact_mod_cast sample_positive w rs ok
  have hw := weighted_bound rs _ (fun r => localInformation rs r l c i) hn
    (fun r hr => (ha.2.2.1 r hr).1.1) (fun r hr => point_bound w rs ok r hr l c i)
  have he := mean_from_counts w rs ok l c i
  unfold logValue countMean at he
  rw [div_left_inj' hn.ne'] at he
  rw [he]
  have hc : (rs.length:ℝ) ≤ 1024 := by exact_mod_cast ha.2.1
  linarith [mul_le_mul_of_nonneg_right hc hn.le]

theorem exp_bound (q : ℚ) (n : ℕ) (hq : 0 < q)
    (h : |Real.log (q:ℝ)| ≤ 80 * n * Real.log 2) :
    let e := exponent q.num.toNat q.den;
    -(80*(n:ℤ)) ≤ e ∧ e ≤ 80*(n:ℤ) := by
  let e := exponent q.num.toNat q.den
  have hnum := Rat.num_pos.mpr hq
  have ha : 0 < q.num.toNat := by omega
  have cast : (q.num.toNat:ℝ) / q.den = (q:ℝ) := by
    rw [Rat.cast_def, ← Int.cast_natCast, Int.toNat_of_nonneg hnum.le]
  have hp : (0:ℝ) < (q:ℝ) := by exact_mod_cast hq
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  obtain ⟨hb, h₁, h₂⟩ := reduced _ _ ha q.den_pos
  have hu : 1 ≤ (q:ℝ)/(2:ℝ)^e ∧ (q:ℝ)/(2:ℝ)^e < 2 := by
    rw [← cast, ← shift, le_div_iff₀ (by exact_mod_cast hb), one_mul,
      div_lt_iff₀ (by exact_mod_cast hb)]
    exact ⟨by exact_mod_cast h₁, by exact_mod_cast h₂⟩
  have hlo := Real.log_nonneg hu.1
  have hhi := Real.log_lt_log (by positivity) hu.2
  rw [Real.log_div hp.ne' (by positivity), Real.log_zpow] at hlo hhi
  have hlow : -(80*(n:ℝ)) < (e:ℝ)+1 := by
    apply lt_of_mul_lt_mul_right _ hl.le
    linarith [(abs_le.mp h).1]
  have hhigh : (e:ℝ) ≤ 80*(n:ℝ) := by
    apply le_of_mul_le_mul_right _ hl
    linarith [(abs_le.mp h).2]
  exact ⟨Int.lt_add_one_iff.mp (by exact_mod_cast hlow), by exact_mod_cast hhigh⟩

end CountEnclosure
