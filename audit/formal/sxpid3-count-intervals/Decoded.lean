import Additive
import Intervals
import CoordinateProof

set_option autoImplicit false
open A2 A2.RealValues
namespace CountEnclosure

/-- This second definition refers to no Möbius row. It starts with the
    log ratios of counted events before any inversion. -/
noncomputable def fromEvents (rs : D1Whole.Table) (c : A1.Part) (i : A2.Node) : ℝ :=
  (rs.map (fun r => (r.1 : ℝ) * Real.log (pointRatio rs r c i : ℝ))).sum / (D1Whole.total rs : ℝ)

noncomputable def byOrder (rs : D1Whole.Table) (l : Layer) (c : A1.Part) (i : A2.Node) : ℝ :=
  match l with
  | .cumulative => fromEvents rs c i
  | .atom => OrderOnly.splitMean (fromEvents rs c) 7 i

theorem independent_formula (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (l : Layer) (c : A1.Part) (i : A2.Node) :
    logValue rs l c i = byOrder rs l c i := by
  have he : (fun j => Real.log (cumulative rs c j:ℝ) / (D1Whole.total rs:ℝ)) = fromEvents rs c :=
    funext fun j => mean_from_counts w rs ok .cumulative c j
  cases l with
  | cumulative => exact congrFun he i
  | atom =>
    have hp := fun j => (Decoded.exact_recovery w rs ok c j).1
    have h := OrderOnly.log_solve (cumulative rs c) hp (D1Whole.total rs) 7 i
    rw [OrderOnly.seven _ hp, he] at h
    exact h

theorem two_means (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (l : Layer) (c : A1.Part) (i : A2.Node) :
    countMean rs l c i = byOrder rs l c i :=
  (mean_from_counts w rs ok l c i).symm.trans (independent_formula w rs ok l c i)

/-- The array index fixes the layer, component and node. Both means refer
    to counts in the same decoded table. -/
theorem all_coordinates (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (j : Fin 108) (p : ℕ) :
    let n := D1Whole.total rs
    let x := coord rs j.val
    let q := x.2.2.2
    let id := locate j.val
    let y := byOrder rs id.1 id.2.1 id.2.2
    let r := indices q n p
    ∃ xs, read108 w = some xs ∧ xs.length = 108 ∧ xs[j.val]? = some x ∧
      0 < n ∧ 0 < q ∧
      Real.log (q:ℝ) / n = y ∧
      countMean rs id.1 id.2.1 id.2.2 = y ∧
      (endpoint r.1 p:ℝ) ≤ y ∧ y ≤ (endpoint r.2 p:ℝ) := by
  obtain ⟨xs, ha, hl, hj, hq⟩ := Decoded.all_positions w rs ok j
  have hn := sample_positive w rs ok
  have m := independent_formula w rs ok (locate j.val).1 (locate j.val).2.1 (locate j.val).2.2
  refine ⟨xs, ha, hl, hj, hn, hq, m, two_means w rs ok _ _ _, ?_⟩
  rw [← m]
  exact contained _ _ p hq hn

end CountEnclosure
