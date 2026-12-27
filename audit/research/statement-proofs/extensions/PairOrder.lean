import AvailabilityOrder

/- Verify every level of the two-source order. The first coordinate
   is indexed by false and the second by true. -/
set_option autoImplicit false
open Finset PidDecision
open scoped Classical
noncomputable section

namespace PidOrder

def low : Node Bool :=
  ⟨{{false}, {true}}, by simp, by simp, by simp [minimal]⟩

def left : Node Bool := picked {false} (by simp)

def right : Node Bool := picked {true} (by simp)

def high : Node Bool := picked {false, true} (by simp)

theorem nodes_two (b : Node Bool) : b = low ∨ b = left ∨ b = right ∨ b = high := by
  have he : ∀ a ∈ (univ : Finset Bool).powerset.powerset, a.Nonempty →
      (∀ j ∈ a, j.Nonempty) → (∀ i ∈ a, ∀ j ∈ a, i ⊆ j → i = j) →
      a = {{false}, {true}} ∨ a = {{false}} ∨ a = {{true}} ∨ a = {{false,true}} := by
    decide
  have hb : b.val ∈ (univ : Finset Bool).powerset.powerset :=
    mem_powerset.mpr (fun _ _ => mem_powerset.mpr (subset_univ _))
  rcases he _ hb b.property.1 b.property.2.1 b.property.2.2 with h | h | h | h
  · exact Or.inl (Subtype.ext h)
  · exact Or.inr (Or.inl (Subtype.ext h))
  · exact Or.inr (Or.inr (Or.inl (Subtype.ext h)))
  · exact Or.inr (Or.inr (Or.inr (Subtype.ext h)))

theorem order_two (x y : Node Bool) : x ≤ y ↔ before x.val y.val := Iff.rfl

theorem same_two (x y : Node Bool) : x = y ↔ x.val = y.val :=
  ⟨fun h => congrArg (fun z : Node Bool => z.val) h, fun h => Subtype.ext h⟩

theorem pair_lower :
    lower low = {low} ∧ lower left = {low,left} ∧ lower right = {low,right} ∧
    lower high = {low,left,right,high} := by
  refine ⟨?_, ?_, ?_, ?_⟩ <;> ext x <;> rcases nodes_two x with rfl | rfl | rfl | rfl <;>
    simp only [mem_lower, mem_insert, mem_singleton, order_two, same_two] <;>
    unfold before <;> decide

theorem pair_distinct :
    low ≠ left ∧ low ≠ right ∧ low ≠ high ∧ left ≠ right ∧ left ≠ high ∧ right ≠ high := by
  simp only [ne_eq, same_two]
  decide

section Pair
variable {K : Type*} [Fintype K] {Y : Type*} {σ : Bool → Type*}
variable (P : Law K) (T : K → Y) (X : ∀ i, K → σ i)

omit [Fintype K] in
theorem pair_events (k j : K) :
    (sameGroup X low k j ↔ X false j = X false k ∨ X true j = X true k) ∧
    (sameGroup X left k j ↔ X false j = X false k) ∧
    (sameGroup X right k j ↔ X true j = X true k) ∧
    (sameGroup X high k j ↔ both (X false) (X true) j = both (X false) (X true) k) := by
  simp [sameGroup, low, left, right, high, picked, both]

theorem pair_pool (k : K) :
    pool P X low k = eitherMass P (X false) (X true) k ∧
    poolTarget P T X low k = eitherTarget P T (X false) (X true) k := by
  constructor
  · simp only [pool, eitherMass, sum_filter, (pair_events X k _).1]
  · simp only [poolTarget, eitherTarget, sum_filter, (pair_events X k _).1]

theorem pair_low :
    shared P T X low = redundancy P T (X false) (X true) := by
  refine sum_congr rfl ?_
  intro k _
  obtain ⟨hs, ht⟩ := pair_pool P T X k
  rw [hs, ht]

theorem from_observation {O : Type*} (A : K → O) (a : Node Bool)
    (h : ∀ k j, sameGroup X a k j ↔ A j = A k) : shared P T X a = mi P T A := by
  simp only [shared, poolTarget, pool, mi, joint, weight, sum_filter, h]

theorem pair_cumulatives :
    shared P T X left = mi P T (X false) ∧ shared P T X right = mi P T (X true) ∧
    shared P T X high = mi P T (both (X false) (X true)) :=
  ⟨from_observation P T X _ _ (fun k j => (pair_events X k j).2.1),
   from_observation P T X _ _ (fun k j => (pair_events X k j).2.2.1),
   from_observation P T X _ _ (fun k j => (pair_events X k j).2.2.2)⟩

theorem four_lower_sums (c : Node Bool → ℝ) :
    atoms c low = c low ∧ atoms c low + atoms c left = c left ∧
    atoms c low + atoms c right = c right ∧
    atoms c low + (atoms c left + (atoms c right + atoms c high)) = c high := by
  obtain ⟨a, b, d, e⟩ := pair_lower
  obtain ⟨p, q, r, s, t, u⟩ := pair_distinct
  have g : low ∉ ({left,right,high} : Finset (Node Bool)) := by simp [p, q, r]
  have h : left ∉ ({right,high} : Finset (Node Bool)) := by simp [s, t]
  have i : right ∉ ({high} : Finset (Node Bool)) := by simp [u]
  have j : low ∉ ({left} : Finset (Node Bool)) := by simp [p]
  have k : low ∉ ({right} : Finset (Node Bool)) := by simp [q]
  refine ⟨?_, ?_, ?_, ?_⟩
  · simpa only [a, sum_singleton] using reconstruct c low
  · simpa only [b, sum_insert j, sum_singleton] using reconstruct c left
  · simpa only [d, sum_insert k, sum_singleton] using reconstruct c right
  · simpa only [e, sum_insert g, sum_insert h, sum_insert i, sum_singleton] using reconstruct c high

theorem pair_atoms :
    let c := shared P T X
    let r := redundancy P T (X false) (X true)
    atoms c low = r ∧
    atoms c left = uniqueTo P T (X false) r ∧
    atoms c right = uniqueTo P T (X true) r ∧
    atoms c high = synergy P T (X false) (X true) r := by
  obtain ⟨hl, hm, hh⟩ := pair_cumulatives P T X
  obtain ⟨a, b, d, e⟩ := four_lower_sums (shared P T X)
  rw [pair_low] at a
  rw [hl] at b
  rw [hm] at d
  rw [hh] at e
  dsimp only [synergy, uniqueTo]
  exact ⟨a, by linarith, by linarith, by linarith⟩

theorem pair_increment (U : Law Mask) :
    saving P T U (X false) (X true) =
      U.p (false,true) * atoms (shared P T X) low +
      (U.p (false,true) + U.p (true,true)) * atoms (shared P T X) right +
      U.p (true,true) * atoms (shared P T X) high := by
  obtain ⟨a, _, b, c⟩ := pair_atoms P T X
  rw [a, b, c, mgw_gain]

theorem pair_separate (U : Law Mask) (hi : separate U) :
    saving P T U (X false) (X true) =
      weight U Prod.snd true * ((1 - weight U Prod.fst true) * atoms (shared P T X) low +
        atoms (shared P T X) right + weight U Prod.fst true * atoms (shared P T X) high) := by
  obtain ⟨a, _, b, c⟩ := pair_atoms P T X
  rw [a, b, c]
  exact separate_gain P T U (X false) (X true) _ hi

end Pair
end PidOrder
