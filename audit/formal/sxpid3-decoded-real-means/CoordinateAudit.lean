prelude
import CoordinateProof
set_option autoImplicit false
namespace A2.RealValues
noncomputable section

example (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) : 0 < D1Whole.total rs := sample_positive w rs ok

example (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (r : D1Whole.Row) (hr : r ∈ rs)
    (c : A1.Part) (i : A2.Node) : 0 < pointRatio rs r c i := point_positive w rs ok r hr c i

example (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (l : A2.Layer) (c : A1.Part) (i : A2.Node) :
    logValue rs l c i = countMean rs l c i := mean_from_counts w rs ok l c i

example (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (l : A2.Layer) (c : A1.Part) (i : A2.Node) :
    (logValue rs l c i < 0 ↔ (A2.make rs l c i).2.2.2 < 1) ∧
    (logValue rs l c i = 0 ↔ (A2.make rs l c i).2.2.2 = 1) ∧
    (0 < logValue rs l c i ↔ 1 < (A2.make rs l c i).2.2.2) := exact_sign w rs ok l c i

example (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (i : A2.Node) :
    logValue rs .atom .net i = logValue rs .atom .informative i - logValue rs .atom .misinformative i := signed_atom w rs ok i

example (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (j : Fin 108) :
    ∃ xs, A2.read108 w = some xs ∧ xs.length = 108 ∧ xs[j.val]? = some (A2.coord rs j.val) ∧
      Real.log ((A2.coord rs j.val).2.2.2 : ℝ) / (D1Whole.total rs : ℝ) =
        countMean rs (A2.locate j.val).1 (A2.locate j.val).2.1 (A2.locate j.val).2.2 := returned_mean w rs ok j

set_option pp.fullNames true
#check @A2.RealValues.sample_positive
#check @A2.RealValues.point_positive
#check @A2.RealValues.mean_from_counts
#check @A2.RealValues.exact_sign
#check @A2.RealValues.signed_atom
#check @A2.RealValues.returned_mean
#print axioms A2.RealValues.sample_positive
#print axioms A2.RealValues.point_positive
#print axioms A2.RealValues.mean_from_counts
#print axioms A2.RealValues.exact_sign
#print axioms A2.RealValues.signed_atom
#print axioms A2.RealValues.returned_mean

end
end A2.RealValues
