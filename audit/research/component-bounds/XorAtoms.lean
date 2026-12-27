import Components
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/- The signed counterexample uses the same law, nodes and atom
   inversion as the nonnegativity theorem for the two components. -/
set_option autoImplicit false
open Finset FaultTolerantInformation
open scoped Classical
noncomputable section

namespace PidOrder

theorem posterior_prior {n : ℕ} {σ : Fin n → Type*} [∀ i, Fintype (σ i)]
    {τ : Type*} [Fintype τ] (P : FiniteLaw σ τ) (z : Row σ τ) (a : Node (Fin n))
    (hz : 0 < P.mass z) :
    0 < forecast P a.val z.1 z.2 ∧ 0 < marginal P z.2 ∧
    localNet P z a = Real.log (forecast P a.val z.1 z.2 / marginal P z.2) := by
  obtain ⟨_, _, h, _, hf⟩ := positive_masses P a z hz
  refine ⟨hf, h, ?_⟩
  rw [localNet, forecast, div_div, mul_comm]

abbrev BitRow := Row (fun _ : Fin 2 => Bool) Bool

def parity (k : Bool × Bool) : BitRow :=
  ⟨fun i => if i = 0 then k.1 else k.2, xor k.1 k.2⟩

def parityLaw : FiniteLaw (fun _ : Fin 2 => Bool) Bool where
  mass z := ∑ k : Bool × Bool, if parity k = z then (1:ℝ)/4 else 0
  nonneg z := sum_nonneg fun k _ => by split <;> norm_num
  total := by
    rw [sum_comm]
    simp

def eitherBit : Node (Fin 2) := threshold 1 (by decide)

theorem either_contains (s : Finset (Fin 2)) :
    s ∈ eitherBit.val ↔ ∃ i, s = {i} := by
  change s ∈ univ.powersetCard (2-1) ↔ _
  rw [mem_powersetCard]
  exact ⟨fun h => card_eq_one.mp h.2, fun h => ⟨subset_univ _, card_eq_one.mpr h⟩⟩

theorem either_low (b : Node (Fin 2)) : eitherBit ≤ b := by
  intro i hi
  obtain ⟨j, hj⟩ := b.property.2.1 i hi
  exact ⟨{j}, (either_contains _).mpr ⟨j, rfl⟩, singleton_subset_iff.mpr hj⟩

theorem either_event (x y : BitRow) :
    mgwEvent eitherBit.val x.1 y.1 ↔ y.1 0 = x.1 0 ∨ y.1 1 = x.1 1 := by
  constructor
  · rintro ⟨s, hs, h⟩
    obtain ⟨i, rfl⟩ := (either_contains _).mp hs
    have e := h i (mem_singleton_self _)
    fin_cases i
    · exact Or.inl e
    · exact Or.inr e
  · intro h
    obtain ⟨i, hi⟩ : ∃ i : Fin 2, y.1 i = x.1 i :=
      h.elim (fun h => ⟨0,h⟩) (fun h => ⟨1,h⟩)
    exact ⟨{i}, (either_contains _).mpr ⟨i, rfl⟩, fun j hj => (mem_singleton.mp hj).symm ▸ hi⟩

theorem parity_mean (f : BitRow → ℝ) :
    ∑ x, parityLaw.mass x * f x = ∑ k, (1:ℝ)/4 * f (parity k) := by
  simp only [parityLaw, sum_mul]
  rw [sum_comm]
  refine sum_congr rfl fun k _ => ?_
  simp [ite_mul]

theorem parity_filtered (p : BitRow → Prop) [DecidablePred p] :
    ∑ x with p x, parityLaw.mass x = ∑ k, if p (parity k) then (1:ℝ)/4 else 0 := by
  simpa [sum_filter] using parity_mean (fun x => if p x then 1 else 0)

theorem parity_supported (k : Bool × Bool) : 0 < parityLaw.mass (parity k) := by
  simp only [parityLaw]
  apply sum_pos'
  · intro i _
    split <;> norm_num
  · exact ⟨k, mem_univ _, by simp⟩

theorem parity_masses (k : Bool × Bool) :
    eventMass parityLaw eitherBit.val (parity k).1 = 3/4 ∧
    eventTargetMass parityLaw eitherBit.val (parity k).1 (parity k).2 = 1/4 ∧
    marginal parityLaw (parity k).2 = 1/2 := by
  unfold eventMass eventTargetMass marginal
  rw [parity_filtered, parity_filtered, parity_filtered]
  simp only [either_event]
  rcases k with ⟨x, y⟩
  cases x <;> cases y <;>
    norm_num [Fintype.sum_prod_type, Fintype.sum_bool, parity]

theorem negative_local (k : Bool × Bool) :
    atoms (localNet parityLaw (parity k)) eitherBit = Real.log (2/3) ∧
    atoms (localNet parityLaw (parity k)) eitherBit < 0 := by
  have he : lower eitherBit = {eitherBit} := by
    ext x
    rw [mem_lower, mem_singleton]
    exact ⟨fun h => le_antisymm h (either_low x), fun h => h.le⟩
  have hs := reconstruct (localNet parityLaw (parity k)) eitherBit
  rw [he, sum_singleton] at hs
  obtain ⟨ha, hb, hc⟩ := parity_masses k
  rw [hs, localNet]
  simp only [eventTargetMass, eventMass, sum_filter] at ha hb ⊢
  simp only [hb, hc, ha, show ((1:ℝ)/4)/(1/2*(3/4)) = 2/3 by norm_num]
  exact ⟨True.intro, Real.log_neg (by norm_num) (by norm_num)⟩

theorem negative_mean :
    meanAtom parityLaw eitherBit = Real.log (2/3) ∧ meanAtom parityLaw eitherBit < 0 := by
  have h : meanAtom parityLaw eitherBit = Real.log (2/3) := by
    unfold meanAtom
    rw [parity_mean (fun z => atoms (localNet parityLaw z) eitherBit)]
    simp_rw [fun k => (negative_local k).1]
    simp
  exact ⟨h, h.trans_lt (Real.log_neg (by norm_num) (by norm_num))⟩

end PidOrder
