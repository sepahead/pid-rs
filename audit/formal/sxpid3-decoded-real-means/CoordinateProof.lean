prelude
import CoordinateModel
set_option autoImplicit false
namespace A2.RealValues
noncomputable section

private theorem local_eq (rs : D1Whole.Table) (r : D1Whole.Row) (c : A1.Part) (i : A2.Node) :
    A2.localVec rs c r i = pointRatio rs r c i := by
  simp only [A2.localVec, pointRatio, CountedEvent.observed_exact]

private theorem weighted_product (base rs : D1Whole.Table) (c : A1.Part) (i : A2.Node) :
    A2.weighted (A2.observationRows base c rs) i =
      (rs.map (fun r => A2.localVec base c r i ^ r.1)).prod := by
  induction rs with
  | nil => rfl
  | cons r rs ih =>
    change A2.localVec base c r i ^ r.1 * A2.weighted (A2.observationRows base c rs) i = _
    rw [ih]
    rfl

private theorem action_product (base rs : D1Whole.Table) (c : A1.Part) (i : A2.Node) :
    A2.localAction (A2.mobius i) (A2.observationRows base c rs) =
      (rs.map (fun r => A2.eval (A2.mobius i) (A2.localVec base c r) ^ r.1)).prod := by
  induction rs with
  | nil => rfl
  | cons r rs ih =>
    change A2.eval (A2.mobius i) (A2.localVec base c r) ^ r.1 *
      A2.localAction (A2.mobius i) (A2.observationRows base c rs) = _
    rw [ih]
    rfl

private theorem log_products (rs : D1Whole.Table) (f : D1Whole.Row → Rat)
    (hp : ∀ r ∈ rs, 0 < f r) :
    0 < (rs.map (fun r => f r ^ r.1)).prod ∧
    Real.log (((rs.map (fun r => f r ^ r.1)).prod : Rat) : ℝ) =
      (rs.map (fun r => (r.1 : ℝ) * Real.log (f r : ℝ))).sum := by
  induction rs with
  | nil => simp
  | cons r rs ih =>
    have h := ih (fun s hs => hp s (List.mem_cons_of_mem _ hs))
    have hr := hp r List.mem_cons_self
    have ha : 0 < f r ^ r.1 := pow_pos hr _
    have hb : ((f r ^ r.1 : Rat) : ℝ) ≠ 0 := by exact_mod_cast ha.ne'
    have hc : (((rs.map (fun s => f s ^ s.1)).prod : Rat) : ℝ) ≠ 0 := by exact_mod_cast h.1.ne'
    simp only [List.map_cons, List.prod_cons, List.sum_cons]
    refine ⟨mul_pos ha h.1, ?_⟩
    rw [Rat.cast_mul, Real.log_mul hb hc, Rat.cast_pow, Real.log_pow, h.2]

private theorem log_word (word : A2.Word) (q : A2.Vec) (hp : ∀ i, 0 < q i) :
    Real.log (A2.eval word q : ℝ) = signedSum word (fun i => Real.log (q i : ℝ)) := by
  induction word with
  | nil => simp [A2.eval, signedSum]
  | cons t ts ih =>
    have hfirst := A2.factor_positive t q hp
    have htail := A2.eval_positive ts q hp
    have hfr : (A2.factor t q : ℝ) ≠ 0 := by exact_mod_cast hfirst.ne'
    have htr : (A2.eval ts q : ℝ) ≠ 0 := by exact_mod_cast htail.ne'
    rw [A2.eval, Rat.cast_mul, Real.log_mul hfr htr, ih]
    rcases t with ⟨sgn,j⟩
    cases sgn <;> simp [A2.factor, signedSum, Real.log_inv]

theorem sample_positive (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) : 0 < D1Whole.total rs := by
  have ha := ((D1Whole.file_iff w rs).mp ok).1
  cases rs with
  | nil => exact False.elim (ha.1 rfl)
  | cons r tail =>
    have hr := (ha.2.2.1 r List.mem_cons_self).1.1
    change 0 < r.1 + (tail.map Prod.fst).sum
    omega

theorem point_positive (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (r : D1Whole.Row) (hr : r ∈ rs)
    (c : A1.Part) (i : A2.Node) : 0 < pointRatio rs r c i := by
  have hi : i.val < CountedEvent.registry.length := by
    simpa only [CountedEvent.registry_facts.1] using i.isLt
  have reg : CountedEvent.registry[i.val]? = some (A1.node i) := List.getElem?_eq_getElem hi
  have read : A1.readTerms w i.val = some (rs,A1.terms rs (A1.node i)) := by
    simp [A1.readTerms, ok, reg]
  have member : (r, CountedEvent.observe rs (A1.node i) r.2) ∈ A1.terms rs (A1.node i) :=
    List.mem_map.mpr ⟨r, hr, rfl⟩
  obtain ⟨hrp, _, hv, hu, hn, ht, _⟩ :=
    (A1.accepted_terms w i.val rs _ read).2.2 r _ member
  have vp := Nat.lt_of_lt_of_le hrp hv
  have up := Nat.lt_of_lt_of_le vp hu
  unfold pointRatio
  rw [← CountedEvent.observed_exact]
  exact A2.ratio_positive _ (A1.factor_positive c _ (Nat.lt_of_lt_of_le up hn) up
    (Nat.lt_of_lt_of_le vp ht) vp)

theorem mean_from_counts (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (l : A2.Layer) (c : A1.Part) (i : A2.Node) :
    logValue rs l c i = countMean rs l c i := by
  have pos : ∀ r ∈ rs, ∀ j, 0 < A2.localVec rs c r j := by
    intro r hr j
    rw [local_eq]
    exact point_positive w rs ok r hr c j
  unfold logValue countMean
  apply congrArg (fun x : ℝ => x / (D1Whole.total rs : ℝ))
  cases l with
  | cumulative =>
    change Real.log (A2.cumulative rs c i : ℝ) = _
    rw [A2.cumulative_from_rows, weighted_product]
    refine (log_products rs (fun r => A2.localVec rs c r i) (fun r hr => pos r hr i)).2.trans ?_
    simp only [localInformation, local_eq]
  | atom =>
    change Real.log (A2.atom rs c i : ℝ) = _
    rw [A2.atom_from_rows, action_product]
    refine (log_products rs (fun r => A2.eval (A2.mobius i) (A2.localVec rs c r))
      (fun r hr => A2.eval_positive _ _ (pos r hr))).2.trans ?_
    apply congrArg List.sum
    apply List.map_congr_left
    intro r hr
    rw [log_word _ _ (pos r hr)]
    simp only [localInformation, local_eq]

theorem exact_sign (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (l : A2.Layer) (c : A1.Part) (i : A2.Node) :
    (logValue rs l c i < 0 ↔ (A2.make rs l c i).2.2.2 < 1) ∧
    (logValue rs l c i = 0 ↔ (A2.make rs l c i).2.2.2 = 1) ∧
    (0 < logValue rs l c i ↔ 1 < (A2.make rs l c i).2.2.2) := by
  let q := (A2.make rs l c i).2.2.2
  have hqr : (0 : ℝ) < (q : ℝ) := by
    exact_mod_cast A2.Decoded.positive_value w rs ok l c i
  have hN : (0 : ℝ) < (D1Whole.total rs : ℝ) := by exact_mod_cast sample_positive w rs ok
  change (Real.log (q : ℝ) / _ < 0 ↔ q < 1) ∧ (Real.log (q : ℝ) / _ = 0 ↔ q = 1) ∧
    (0 < Real.log (q : ℝ) / _ ↔ 1 < q)
  constructor
  · rw [div_lt_iff₀ hN, zero_mul, Real.log_neg_iff hqr]
    exact_mod_cast Iff.rfl
  constructor
  · rw [div_eq_zero_iff, or_iff_left hN.ne']
    constructor
    · intro hz
      exact_mod_cast Real.eq_one_of_pos_of_log_eq_zero hqr hz
    · intro h
      rw [h, Rat.cast_one, Real.log_one]
  · rw [lt_div_iff₀ hN, zero_mul, Real.log_pos_iff hqr.le]
    exact_mod_cast Iff.rfl

theorem signed_atom (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (i : A2.Node) :
    logValue rs .atom .net i = logValue rs .atom .informative i - logValue rs .atom .misinformative i := by
  have hi : (A2.atom rs .informative i : ℝ) ≠ 0 := by
    exact_mod_cast (A2.Decoded.exact_recovery w rs ok .informative i).2.1.ne'
  have hm : (A2.atom rs .misinformative i : ℝ) ≠ 0 := by
    exact_mod_cast (A2.Decoded.exact_recovery w rs ok .misinformative i).2.1.ne'
  change Real.log (A2.atom rs .net i : ℝ) / _ = Real.log (A2.atom rs .informative i : ℝ) / _ -
    Real.log (A2.atom rs .misinformative i : ℝ) / _
  rw [(A2.Decoded.signed_from_counts w rs ok i).2.1, Rat.cast_div, Real.log_div hi hm, sub_div]

theorem returned_mean (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (j : Fin 108) :
    ∃ xs, A2.read108 w = some xs ∧ xs.length = 108 ∧ xs[j.val]? = some (A2.coord rs j.val) ∧
      Real.log ((A2.coord rs j.val).2.2.2 : ℝ) / (D1Whole.total rs : ℝ) =
        countMean rs (A2.locate j.val).1 (A2.locate j.val).2.1 (A2.locate j.val).2.2 := by
  obtain ⟨xs, hx, hn, hj, _⟩ := A2.Decoded.all_positions w rs ok j
  exact ⟨xs, hx, hn, hj, mean_from_counts w rs ok _ _ _⟩

end
end A2.RealValues
