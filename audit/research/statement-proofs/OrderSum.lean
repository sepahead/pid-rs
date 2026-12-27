import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/- Real Möbius inversion on a finite partially ordered set.
   Each lower sum includes its own index. -/
set_option autoImplicit false
open Finset
open scoped Classical
noncomputable section

namespace PidOrder

variable {ι : Type*} [Fintype ι] [PartialOrder ι]

def lower (x : ι) : Finset ι := univ.filter (fun y => y ≤ x)

theorem mem_lower {x y : ι} : y ∈ lower x ↔ y ≤ x := by simp [lower]

theorem fewer_below {x y : ι} (h : y < x) : (lower y).card < (lower x).card := by
  apply card_lt_card
  constructor
  · intro z hz
    exact mem_lower.mpr ((mem_lower.mp hz).trans h.le)
  · intro incl
    exact h.not_ge (mem_lower.mp (incl (mem_lower.mpr le_rfl)))

def accumulate : (ι → ℝ) →ₗ[ℝ] (ι → ℝ) where
  toFun f x := ∑ y ∈ lower x, f y
  map_add' f g := by ext x; exact sum_add_distrib
  map_smul' c f := by ext x; simp [mul_sum]

theorem accumulate_apply (f : ι → ℝ) (x : ι) :
    accumulate f x = ∑ y ∈ lower x, f y := rfl

/-- Pick a disagreement with the fewest indices below it.
Every other summand there must already be equal. -/
theorem accumulate_injective : Function.Injective (accumulate (ι := ι)) := by
  intro f g h
  by_contra hn
  let d := univ.filter (fun x => f x ≠ g x)
  have hd : d.Nonempty := by
    obtain ⟨x, hx⟩ := Function.ne_iff.mp hn
    exact ⟨x, mem_filter.mpr ⟨mem_univ _, hx⟩⟩
  obtain ⟨x, hx, hmin⟩ := exists_min_image d (fun y => (lower y).card) hd
  have he : ∑ y ∈ (lower x).erase x, f y = ∑ y ∈ (lower x).erase x, g y := by
    refine sum_congr rfl ?_
    intro y hy
    obtain ⟨hyx, hle⟩ := mem_erase.mp hy
    by_contra hne
    exact (fewer_below (lt_of_le_of_ne (mem_lower.mp hle) hyx)).not_ge
      (hmin y (mem_filter.mpr ⟨mem_univ _, hne⟩))
  have hs := congrFun h x
  have hxx : x ∈ lower x := mem_lower.mpr le_rfl
  rw [accumulate_apply, accumulate_apply, ← sum_erase_add _ f hxx,
      ← sum_erase_add _ g hxx, he] at hs
  exact (mem_filter.mp hx).2 (add_left_cancel hs)

def inversion : (ι → ℝ) ≃ₗ[ℝ] (ι → ℝ) :=
  LinearEquiv.ofBijective accumulate
    ⟨accumulate_injective, LinearMap.injective_iff_surjective.mp accumulate_injective⟩

def atoms : (ι → ℝ) →ₗ[ℝ] (ι → ℝ) := inversion.symm.toLinearMap

theorem reconstruct (c : ι → ℝ) (x : ι) :
    ∑ y ∈ lower x, atoms c y = c x :=
  congrFun (inversion.apply_symm_apply c) x

theorem recover (a : ι → ℝ) :
    atoms (fun x => ∑ y ∈ lower x, a y) = a :=
  inversion.symm_apply_apply a

theorem unique (c a : ι → ℝ) (h : ∀ x, ∑ y ∈ lower x, a y = c x) :
    a = atoms c := by
  have he : (fun x => ∑ y ∈ lower x, a y) = c := funext h
  exact (recover a).symm.trans (congrArg atoms he)

theorem subtract (c d : ι → ℝ) (x : ι) :
    atoms (fun y => c y - d y) x = atoms c x - atoms d x :=
  congrFun (map_sub atoms c d) x

theorem average {Ω : Type*} [Fintype Ω] (p : Ω → ℝ) (c : Ω → ι → ℝ) (x : ι) :
    atoms (fun y => ∑ z, p z * c z y) x = ∑ z, p z * atoms (c z) x := by
  have h : (fun y => ∑ z, p z * c z y) = ∑ z, p z • c z := by
    ext y
    simp [sum_apply]
  rw [h, map_sum, sum_apply]
  simp

/-- All indices outside the lower set, counted exactly once. -/
theorem cost (c : ι → ℝ) (x t : ι) (ht : ∀ y, y ≤ t) :
    c t - c x = ∑ y with ¬y ≤ x, atoms c y := by
  have he : lower t = univ := by ext y; simp [mem_lower, ht]
  have h := sum_filter_add_sum_filter_not univ (fun y => y ≤ x) (atoms c)
  have hs := reconstruct c t
  rw [he] at hs
  change (∑ y ∈ lower x, atoms c y) + _ = _ at h
  rw [reconstruct, hs] at h
  exact sub_eq_of_eq_add (by rw [add_comm]; exact h.symm)

end PidOrder
