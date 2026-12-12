import Decoded
set_option autoImplicit false
open A2 A2.RealValues D1Whole
namespace CountEnclosure

private theorem positive_log_bound {n a b c : ℝ} (hc : 0 < c)
    (h₁ : c ≤ b) (h₂ : b ≤ a) (h₃ : a ≤ n) :
    0 ≤ Real.log (a/b) ∧ Real.log (a/b) ≤ Real.log (n/c) := by
  have hb : 0 < b := hc.trans_le h₁
  exact ⟨Real.log_nonneg ((one_le_div hb).mpr h₂), Real.log_le_log
    (div_pos (hb.trans_le h₂) hb) ((div_le_div_iff₀ hb hc).mpr (mul_le_mul h₃ h₁ hc.le (by linarith)))⟩

private theorem factor_bound (z : CountedEvent.Counts) (a : ℕ) (c : A1.Part) (ha : 0 < a)
    (hv : a ≤ z.v) (hvu : z.v ≤ z.u) (hu : z.u ≤ z.n)
    (hvt : z.v ≤ z.t) (ht : z.t ≤ z.n) :
    |Real.log (asRat (A1.localFactor c z):ℝ)| ≤ Real.log ((z.n:ℝ)/a) := by
  have hu' := positive_log_bound (n := (z.n:ℝ)) (a := z.n) (b := z.u) (c := a)
    (by exact_mod_cast ha) (by exact_mod_cast hv.trans hvu) (by exact_mod_cast hu) le_rfl
  have ht' := positive_log_bound (n := (z.n:ℝ)) (a := z.t) (b := z.v) (c := a)
    (by exact_mod_cast ha) (by exact_mod_cast hv) (by exact_mod_cast hvt) (by exact_mod_cast ht)
  cases c <;> simp only [A1.localFactor, asRat, Rat.mkRat_eq_div, Rat.cast_div,
    Rat.cast_natCast, Int.cast_natCast, Rat.cast_mul, Int.cast_mul, Nat.cast_mul]
  · rw [abs_of_nonneg hu'.1]; exact hu'.2
  · rw [abs_of_nonneg ht'.1]; exact ht'.2
  · have eq : (z.n:ℝ)*z.v / ((z.u:ℝ)*z.t) = ((z.n:ℝ)/z.u) / ((z.t:ℝ)/z.v) := by
      simp only [div_eq_mul_inv, mul_inv, inv_inv]
      ring
    have pos : 0 < z.v := ha.trans_le hv
    have pu := pos.trans_le hvu
    have pt := pos.trans_le hvt
    have pn := pu.trans_le hu
    rw [eq, Real.log_div (by positivity) (by positivity), abs_le]
    constructor <;> linarith [hu'.1, hu'.2, ht'.1, ht'.2]

theorem event_bound (w : Bytes) (rs : Table) (ok : readFile w = some rs)
    (r : Row) (hr : r ∈ rs) (c : A1.Part) (i : A2.Node) :
    |Real.log (pointRatio rs r c i : ℝ)| ≤ Real.log ((total rs:ℝ)/r.1) := by
  have hi : i.val < CountedEvent.registry.length := by
    simpa only [CountedEvent.registry_facts.1] using i.isLt
  have reg : CountedEvent.registry[i.val]? = some (A1.node i) := List.getElem?_eq_getElem hi
  have read : A1.readTerms w i.val = some (rs,A1.terms rs (A1.node i)) := by
    simp [A1.readTerms, ok, reg]
  have member : (r, CountedEvent.observe rs (A1.node i) r.2) ∈ A1.terms rs (A1.node i) :=
    List.mem_map.mpr ⟨r, hr, rfl⟩
  obtain ⟨hp, _, hv, hvu, hu, hvt, ht⟩ :=
    (A1.accepted_terms w i.val rs _ read).2.2 r _ member
  unfold pointRatio
  rw [← CountedEvent.observed_exact]
  exact factor_bound _ _ c hp hv hvu hu hvt ht

private theorem word_bound (s : Word) (f : A2.Node → ℝ) (x : ℝ)
    (hf : ∀ i, |f i| ≤ x) : |signedSum s f| ≤ s.length * x := by
  induction s with
  | nil => simp [signedSum]
  | cons t ts ih =>
    have ht : |if t.1 then f t.2 else -f t.2| ≤ x := by
      split <;> simp [hf]
    simp only [signedSum, List.map_cons, List.sum_cons, List.length_cons, Nat.cast_succ]
    apply (abs_add_le _ _).trans
    unfold signedSum at ih
    linarith

theorem point_bound (w : Bytes) (rs : Table) (ok : readFile w = some rs)
    (r : Row) (hr : r ∈ rs) (l : Layer) (c : A1.Part) (i : A2.Node) :
    |localInformation rs r l c i| ≤ 8*Real.log ((total rs:ℝ)/r.1) := by
  have h := event_bound w rs ok r hr c
  have hn := (abs_nonneg _).trans (h i)
  cases l with
  | cumulative => exact (h i).trans (by linarith)
  | atom =>
    have hw : ∀ j : A2.Node, (mobius j).length ≤ 8 := by decide
    exact (word_bound (mobius i) _ _ h).trans (mul_le_mul_of_nonneg_right
      (by exact_mod_cast hw i) hn)

end CountEnclosure
