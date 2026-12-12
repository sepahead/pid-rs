import Report

set_option autoImplicit false
open A2 D1Whole
namespace CountEnclosure

/-- Build one typed report from the first scheduled precision. -/
def generated (rs : Table) (j : Fin 108) : Item :=
  let q := (coord rs j.val).2.2.2
  let r := indices q (total rs) 256
  ⟨q, decision q, endpoint r.1 256, endpoint r.2 256⟩

private theorem narrow (l u : ℤ) (h : 0 ≤ u-l ∧ u-l ≤ 2) :
    endpoint l 256 ≤ endpoint u 256 ∧
      endpoint u 256 - endpoint l 256 ≤ 1/(2:ℚ)^160 := by
  have hh : (l:ℚ) ≤ u := by exact_mod_cast sub_nonneg.mp h.1
  have hu : (u:ℚ) - l ≤ 2 := by exact_mod_cast h.2
  unfold endpoint
  refine ⟨div_le_div_of_nonneg_right hh (by positivity), ?_⟩
  rw [← sub_div]
  exact (div_le_div_of_nonneg_right hu (by positivity)).trans (by norm_num)

theorem example_report (w : Bytes) (rs : Table) (ok : readFile w = some rs) :
    check w (generated rs) = true := by
  simp only [check, ok, decide_eq_true_eq]
  intro j
  have hb := narrow _ _ (decoded_width w rs ok j 256 (by decide))
  simp only [checkItem, Bool.and_eq_true, decide_eq_true_eq, List.any_eq_true]
  refine ⟨⟨rfl,rfl, sub_nonneg.mpr hb.1, hb.2⟩, 256, by simp [schedule], ?_⟩
  exact ⟨le_rfl, hb.1, le_rfl⟩

theorem bad_input (w : Bytes) (report : Fin 108 → Item) (bad : readFile w = none) :
    check w report = false := by simp [check, bad]

theorem wrong_product (w : Bytes) (rs : Table) (ok : readFile w = some rs)
    (report : Fin 108 → Item) (j : Fin 108)
    (wrong : (report j).product ≠ (coord rs j.val).2.2.2) : check w report = false := by
  by_contra hb
  obtain ⟨s, hs, h⟩ := report_sound w report (by simpa using hb)
  have he := Option.some.inj (hs.symm.trans ok)
  subst s
  exact wrong (h j).1

end CountEnclosure
