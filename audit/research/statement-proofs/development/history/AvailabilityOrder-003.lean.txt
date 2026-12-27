import Components
import Availability

/- Full value and incremental value when the availability mask is
   observed. The baseline observes the same mask as the new predictor. -/
set_option autoImplicit false
open Finset PidDecision
open scoped Classical
noncomputable section

namespace PidOrder

variable {ι : Type*} [Fintype ι] {σ : ι → Type*}
variable {K : Type*} [Fintype K] {Y : Type*}
variable (P : Law K) (T : K → Y) (X : ∀ i, K → σ i)

def acceptsSet (a : Node ι) (m : Finset ι) : Prop := ∃ b ∈ a.val, b ⊆ m

def picked (m : Finset ι) (hm : m.Nonempty) : Node ι := by
  refine ⟨{m}, singleton_nonempty m, ?_, ?_⟩
  · intro j hj
    exact (mem_singleton.mp hj).symm ▸ hm
  · intro i hi j hj _
    exact (mem_singleton.mp hi).trans (mem_singleton.mp hj).symm

omit [Fintype ι] in
theorem picked_iff (m : Finset ι) (hm : m.Nonempty) (a : Node ι) :
    a ≤ picked m hm ↔ acceptsSet a m := by
  change (∀ b ∈ ({m} : Finset (Finset ι)), ∃ c ∈ a.val, c ⊆ b) ↔ _
  simp [acceptsSet]

omit [Fintype ι] in
theorem empty_unavailable (a : Node ι) : ¬acceptsSet a ∅ := by
  rintro ⟨b, hb, hi⟩
  obtain ⟨i, h⟩ := a.property.2.1 b hb
  exact notMem_empty i (hi h)

omit [Fintype ι] in
theorem accepted_mono {a : Node ι} {m s : Finset ι} (h : m ⊆ s) (ha : acceptsSet a m) :
    acceptsSet a s := by
  obtain ⟨b, hb, hh⟩ := ha
  exact ⟨b, hb, Subset.trans hh h⟩

omit [Fintype ι] [Fintype K] in
def readings (m : Finset ι) (k : K) : ∀ i, Option (σ i) :=
  fun i => if i ∈ m then some (X i k) else none

omit [Fintype ι] [Fintype K] in
theorem readings_eq (m : Finset ι) (j k : K) :
    readings X m j = readings X m k ↔ ∀ i ∈ m, X i j = X i k := by
  constructor
  · intro h i hi
    have g := congrFun h i
    simpa [readings, hi] using g
  · intro h
    funext i
    by_cases hi : i ∈ m
    · simp [readings, hi, h i hi]
    · simp [readings, hi]

def sameGroup (a : Node ι) (k j : K) : Prop := ∃ b ∈ a.val, ∀ i ∈ b, X i j = X i k

def pool (a : Node ι) (k : K) : ℝ := ∑ j with sameGroup X a k j, P.p j

def poolTarget (a : Node ι) (k : K) : ℝ :=
  ∑ j with sameGroup X a k j ∧ T j = T k, P.p j

def shared (a : Node ι) : ℝ :=
  ∑ k, P.p k * Real.log (poolTarget P T X a k / (pool P X a k * weight P T (T k)))

omit [Fintype ι] in
theorem pool_support (a : Node ι) (k : K) (h : 0 < P.p k) :
    0 < poolTarget P T X a k ∧ 0 < pool P X a k ∧ 0 < weight P T (T k) := by
  obtain ⟨b, hb⟩ := a.property.1
  have he : sameGroup X a k k := ⟨b, hb, fun _ _ => rfl⟩
  exact ⟨h.trans_le (single_le_sum (fun j _ => P.nonneg j)
      (mem_filter.mpr ⟨mem_univ _, he, rfl⟩)),
    h.trans_le (single_le_sum (fun j _ => P.nonneg j) (mem_filter.mpr ⟨mem_univ _, he⟩)),
    weight_pos P T k h⟩

omit [Fintype ι] in
theorem self_redundancy (m : Finset ι) (hm : m.Nonempty) :
    shared P T X (picked m hm) = mi P T (readings X m) := by
  have he (k j : K) :
      sameGroup X (picked m hm) k j ↔ readings X m j = readings X m k := by
    rw [readings_eq]
    change (∃ b ∈ ({m} : Finset (Finset ι)), ∀ i ∈ b, X i j = X i k) ↔ _
    simp
  simp only [shared, poolTarget, pool, mi, joint, weight, sum_filter, he]

omit [Fintype ι] in
theorem empty_information : mi P T (readings X ∅) = 0 := by
  rw [← constant_gain, sub_eq_zero]
  apply risk_congr
  intro j k _ _
  simp [readings_eq]

theorem subset_sum (m : Finset ι) :
    mi P T (readings X m) = ∑ a with acceptsSet a m, atoms (shared P T X) a := by
  rcases m.eq_empty_or_nonempty with h | h
  · rw [h, empty_information]
    simp [empty_unavailable]
  · have hl : lower (picked m h) = univ.filter (fun a => acceptsSet a m) := by
      ext a
      simp only [mem_lower, picked_iff, mem_filter, mem_univ, true_and]
    rw [← hl, reconstruct, self_redundancy]

variable {M : Type*} [Fintype M] (W : Law M) (f g : M → Finset ι)

def availableRisk : ℝ :=
  risk (independent P W) (answer T) (revealed (fun m => readings X (f m)))

def totalValue : ℝ :=
  availableRisk P T X W (fun _ => ∅) - availableRisk P T X W f

def increment : ℝ := availableRisk P T X W f - availableRisk P T X W g

def coverage (a : Node ι) : ℝ := ∑ m with acceptsSet a (f m), W.p m

def additional (a : Node ι) : ℝ :=
  ∑ m with acceptsSet a (g m) ∧ ¬acceptsSet a (f m), W.p m

omit [Fintype ι] in
theorem total_information :
    totalValue P T X W f = ∑ m, W.p m * mi P T (readings X (f m)) := by
  unfold totalValue availableRisk
  rw [selected_risk, selected_risk, ← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro m _
  have h := empty_information P T X
  rw [← constant_gain, sub_eq_zero] at h
  rw [← mul_sub, ← h, constant_gain]

theorem total_atoms :
    totalValue P T X W f = ∑ a, coverage W f a * atoms (shared P T X) a := by
  rw [total_information]
  simp only [subset_sum, coverage, sum_filter, sum_mul, mul_sum]
  rw [sum_comm]
  exact sum_congr rfl fun a _ => sum_congr rfl fun m _ => by
    by_cases h : acceptsSet a (f m) <;> simp [h]

omit [Fintype ι] in
theorem weight_change (fg : ∀ m, f m ⊆ g m) (a : Node ι) :
    coverage W g a - coverage W f a = additional W f g a := by
  simp only [coverage, additional, sum_filter, ← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro m _
  by_cases h : acceptsSet a (f m)
  · simp [h, accepted_mono (fg m) h]
  · simp [h]

omit [Fintype ι] in
theorem weight_range (a : Node ι) :
    0 ≤ additional W f g a ∧ additional W f g a ≤ 1 := by
  constructor
  · exact sum_nonneg fun m _ => W.nonneg m
  · rw [← W.total]
    exact sum_le_sum_of_subset_of_nonneg (subset_univ _) (fun m _ _ => W.nonneg m)

theorem incremental_atoms (fg : ∀ m, f m ⊆ g m) :
    increment P T X W f g =
      ∑ a, additional W f g a * atoms (shared P T X) a := by
  have he : increment P T X W f g =
      totalValue P T X W g - totalValue P T X W f := by
    unfold increment totalValue
    ring
  rw [he, total_atoms, total_atoms, ← sum_sub_distrib]
  exact sum_congr rfl fun a _ => by rw [← sub_mul, weight_change W f g fg]

theorem one_more (i : ι) :
    increment P T X W (fun m => (g m).erase i) g =
      ∑ a, (∑ m with acceptsSet a (g m) ∧ ¬acceptsSet a ((g m).erase i), W.p m) *
        atoms (shared P T X) a :=
  incremental_atoms P T X W _ g (fun m => erase_subset i (g m))

end PidOrder
