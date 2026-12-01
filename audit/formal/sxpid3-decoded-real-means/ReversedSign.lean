prelude
import CoordinateProof
namespace A2.RealValues
example (w : D1Whole.Bytes) (rs : D1Whole.Table) (ok : D1Whole.readFile w = some rs)
    (l : A2.Layer) (c : A1.Part) (i : A2.Node) :
    logValue rs l c i < 0 ↔ 1 < (A2.make rs l c i).2.2.2 :=
  (exact_sign w rs ok l c i).1
end A2.RealValues
