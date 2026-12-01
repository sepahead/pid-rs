prelude
import JoinProof
import Mathlib.Analysis.SpecialFunctions.Log.Basic

set_option autoImplicit false
namespace A2.RealValues
noncomputable section

def pointRatio (rs : D1Whole.Table) (r : D1Whole.Row) (c : A1.Part) (i : A2.Node) : Rat :=
  A2.asRat (A1.localFactor c (CountedEvent.mathematicalCounts rs (A1.node i) r.2))

def signedSum (word : A2.Word) (f : A2.Node → ℝ) : ℝ :=
  (word.map (fun term => if term.1 then f term.2 else -f term.2)).sum

def localInformation (rs : D1Whole.Table) (r : D1Whole.Row) (l : A2.Layer)
    (c : A1.Part) (i : A2.Node) : ℝ :=
  let f := fun j => Real.log (pointRatio rs r c j : ℝ)
  match l with
  | .cumulative => f i
  | .atom => signedSum (A2.mobius i) f

def countMean (rs : D1Whole.Table) (l : A2.Layer) (c : A1.Part) (i : A2.Node) : ℝ :=
  (rs.map (fun r => (r.1 : ℝ) * localInformation rs r l c i)).sum / (D1Whole.total rs : ℝ)

def logValue (rs : D1Whole.Table) (l : A2.Layer) (c : A1.Part) (i : A2.Node) : ℝ :=
  Real.log ((A2.make rs l c i).2.2.2 : ℝ) / (D1Whole.total rs : ℝ)

end
end A2.RealValues
