import Mixture

/- Strict containment refers to the two endpoints of a positive
   component with at least two axes. It is not a relative error for
   the signed difference. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

theorem mixture_positive {k : ℕ} (hk : 1 < k) {t : ℝ} (ht : 0 < t) (ht' : t < 1) :
    positiveDifferences 3 (mixtureFunction k t) := by
  have hn : (0:ℝ) < ((k-1:ℕ) : ℝ) := by exact_mod_cast (show 0 < k-1 by omega)
  have he := (evenOdd_differences (k-1) ht.le).2
  have hp : ∀ x ∈ Set.Icc (0:ℝ) 1, 0 < (evenOdd (k-1) (t*x)).2 := by
    obtain ⟨j,hj,h⟩ := he.2 0 ⟨le_rfl, zero_le_one⟩
    intro x hx
    have hh := h x hx
    simp only [mul_zero, at_origin, sub_zero] at hh
    linarith [mul_nonneg hx.1 (differences_nonneg hj x hx)]
  have hb := differences_pow (differences_inverse 3 ht.le ht') (k-2)
  have hi := positive_inverse_product ht ht'
    (differences_mul (differences_mul he hb) (differences_const 3 (inv_pos.mpr hn).le))
    (fun x hx => mul_pos (mul_pos (hp x hx)
      (pow_pos (inv_pos.mpr (pole_positive ht.le ht' hx)) (k-2))) (inv_pos.mpr hn))
  have hf : mixtureFunction k t = fun x =>
      ((evenOdd (k-1) (t*x)).2*((1-t*x)⁻¹)^(k-2)*((k-1:ℕ):ℝ)⁻¹)*(1-t*x)⁻¹ := by
    ext x
    unfold mixtureFunction
    rw [show ((1-t*x)⁻¹)^(k-1) = ((1-t*x)⁻¹)^(k-2)*(1-t*x)⁻¹ by
      rw [← pow_succ, show k-2+1 = k-1 by omega]]
    ring
  rwa [hf]

theorem strict_endpoints {a b : ℝ} (h : interiorMoments a b)
    {f : ℝ → ℝ} (hf : positiveDifferences 3 f) :
    lowRule a b f < highRule a b f := by
  obtain ⟨A,B,D,hb,hs,he⟩ := strict_bound hf (upper_valid h) one_ne_zero
  have hl := lower_valid h
  obtain ⟨ha,hu,hr,ht⟩ := h
  have hx : 0 < b := (sq_nonneg _).trans_lt hr
  have hp : b/a ∈ Set.Ioo (0:ℝ) 1 := ⟨div_pos hx ha, (div_lt_one ha).mpr ht⟩
  have hn : b/a ≠ (a-b)/(1-a) := by
    apply ne_of_gt
    rw [div_lt_div_iff₀ (sub_pos.mpr hu) ha]
    nlinarith
  have hd := add_lt_add_of_lt_of_le
    (mul_lt_mul_of_pos_left (hs _ hp hn) (div_pos (sq_pos_of_pos ha) hx))
    (mul_le_mul_of_nonneg_left (hb 0 ⟨le_rfl,zero_le_one⟩) (sub_nonneg.mpr hl.2.2.1.2))
  have hg := hl.2.2.2.1
  have hj := hl.2.2.2.2.1
  unfold lowRule highRule rule
  unfold rule at he
  linear_combination hd + he + B*hg + D*hj

variable {ι : Type*} [Fintype ι]

theorem smaller_range (p : PatternLaw ι) (a : Node ι) (hk : 1 < (gaps a).card)
    (hx : 0 < atoms (exclusions p.cell) a) :
    let b := componentRange false p a
    let m := componentRange true p a
    b.1 < m.1 ∧ m.1 < m.2 ∧ m.2 < b.2 := by
  have hw := (component_positive p.total p.nonneg p.full a).mp hx
  have hn : ¬∃ i ∈ gaps a, p.cell i = 0 := by
    rintro ⟨i,hi,h⟩
    exact (hw i hi).ne' h
  have hm := (valid_factors (gaps_nonempty a) hw).1
  have hu := event_positive p.nonneg p.full a
  have hc := add_pos hu hm
  have hd := mixture_domain hk hw
  obtain ⟨hl,hh⟩ := mixture_nested hk hm (lt_add_of_pos_left _ hu)
    (basic_domain (gaps_nonempty a) hw) hd
  have hJ : 0 < centralScale (gaps a) p.cell (eventSum p.cell a) :=
    mul_pos (prod_pos hw) (kernel_positive (by omega) hc)
  have he := strict_endpoints hd
    (mixture_positive hk (sq_pos_of_pos (div_pos hm hc)) (normalized_pole hm hu))
  simp only [componentRange, ite_eq_right hn, Bool.false_eq_true, false_and, ite_false,
    true_and, ite_eq_left hk, quadratureEnds]
  exact ⟨mul_lt_mul_of_pos_left hl hJ, mul_lt_mul_of_pos_left he hJ, mul_lt_mul_of_pos_left hh hJ⟩

end PidOrder
