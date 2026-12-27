import OddBounds
import BoxSupport

/- Apply both versions to every finite pattern law. Before division,
   handle a zero width. The stronger rule uses the original rule for
   one width. No assumption of positive masses at all cells. -/
set_option autoImplicit false
open Finset FaultTolerantInformation
open scoped Classical
noncomputable section

namespace PidOrder

variable {ι : Type*} [Fintype ι]

def quadratureEnds (J a b : ℝ) (F : ℝ → ℝ) : ℝ × ℝ :=
  (J*lowRule a b F, J*highRule a b F)

def componentRange (mixed : Bool) (p : PatternLaw ι) (a : Node ι) : ℝ × ℝ :=
  let s := gaps a
  let w := p.cell
  let u := eventSum w a
  let A := widthMean s w
  let B := widthSecond s w
  let J := centralScale s w u
  if ∃ i ∈ s, w i = 0 then (0,0)
  else if mixed = true ∧ 1 < s.card then
    quadratureEnds J (3*A) (5*B) (mixShape s w u)
  else quadratureEnds J A B (baseShape s w u)

theorem moment_atom (mixed : Bool) (p : PatternLaw ι) (a : Node ι) :
    (componentRange mixed p a).1 ≤ atoms (exclusions p.cell) a ∧
    atoms (exclusions p.cell) a ≤ (componentRange mixed p a).2 := by
  by_cases he : ∃ i ∈ gaps a, p.cell i = 0
  · have h := (component_zero p.total p.nonneg p.full a).mpr he
    simp [componentRange, he, h]
  have hw : ∀ i ∈ gaps a, 0 < p.cell i :=
    fun i hi => lt_of_le_of_ne (p.nonneg i) fun h => he ⟨i,hi,h.symm⟩
  have hu := event_positive p.nonneg p.full a
  rw [localized p.cell p.total]
  simp only [componentRange, ite_eq_right he]
  split
  · rename_i h
    exact mixture_interval h.2 hw hu
  · exact basic_interval (gaps_nonempty a) hw hu

variable {n : ℕ} {σ : Fin n → Type*} {τ : Type*}
variable [∀ i, Fintype (σ i)] [Fintype τ]
variable (mixed : Bool) (P : FiniteLaw σ τ) (a : Node (Fin n)) (z : Row σ τ)

theorem moment_components (hz : 0 < P.mass z) :
    let p := componentRange mixed (givenSource P z hz) a
    let q := componentRange mixed (givenTarget P z hz) a
    p.1 ≤ atoms (positivePart P z) a ∧ atoms (positivePart P z) a ≤ p.2 ∧
    q.1 ≤ atoms (negativePart P z) a ∧ atoms (negativePart P z) a ≤ q.2 := by
  dsimp only
  rw [informative P z hz, misinformative P z hz]
  have h := moment_atom mixed (givenSource P z hz) a
  exact ⟨h.1, h.2, moment_atom mixed (givenTarget P z hz) a⟩

def netRange : ℝ × ℝ :=
  if hz : 0 < P.mass z then
    let p := componentRange mixed (givenSource P z hz) a
    let q := componentRange mixed (givenTarget P z hz) a
    (p.1-q.2, p.2-q.1)
  else (0,0)

theorem moment_net (hz : 0 < P.mass z) :
    (netRange mixed P a z).1 ≤ atoms (localNet P z) a ∧
    atoms (localNet P z) a ≤ (netRange mixed P a z).2 := by
  obtain ⟨h1,h2,h3,h4⟩ := moment_components mixed P a z hz
  simp only [netRange, dite_eq_left hz, local_atom P z a hz, signedDifference]
  exact ⟨sub_le_sub h1 h4, sub_le_sub h2 h3⟩

end PidOrder
