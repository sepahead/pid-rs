prelude
import OrderModel
import Init.Omega
set_option autoImplicit false
set_option maxRecDepth 12000
set_option maxHeartbeats 7000000
namespace CountOrder
open CountedEvent
open D1Whole (Table Key Bytes)

theorem lookup_node (i : Node) : registry[i.val]? = some (node i) := by
  revert i
  decide
theorem source_identities : ∀ i : Node,
    (node i).map code = Literals.registryMasks i ∧
    Literals.familyLiterals[i.val]? = some (familyCode (node i)) := by
  decide
theorem row_bits (i j : Node) : Literals.expectedZeta i j = true ↔ bitOrder i j := by
  revert i j
  decide
theorem three_counts (i j : Node) : Literals.expectedZeta i j = true ↔ SOrder i j := by
  revert i j
  decide
theorem pattern_bound (z x : Key) : CountedEvent.pattern z x < 8 := by
  unfold CountedEvent.pattern
  split <;> split <;> split <;> decide
theorem mask_at (ms : List Mask) (z x : Key) :
    accepts ms (CountedEvent.pattern z x) = matchOne ms z x := by
  rfl
theorem probe_admission : ∀ k : Chain,
    D1Whole.readFile (D1Whole.emit (probeRows k)) = some (probeRows k) ∧
    0 < D1Whole.weight (probeRows k) (center "0") := by
  have large := Nat.pow_le_pow_right (show 0 < 2 from (by decide)) (show 5 ≤ 8192 from (by decide))
  intro k
  have hb : k = 0 ∨ k = 1 ∨ k = 2 := by
    have hh := k.isLt
    have hv : k.val = 0 ∨ k.val = 1 ∨ k.val = 2 := by
      omega
    rcases hv with h0 | h1 | h2
    · exact Or.inl (Fin.ext h0)
    · exact Or.inr (Or.inl (Fin.ext h1))
    · exact Or.inr (Or.inr (Fin.ext h2))
  rcases hb with e | e | e <;> subst k <;> refine ⟨?_,(by decide)⟩
  · apply (D1Whole.file_iff _ _).mpr
    refine ⟨?_,rfl⟩
    refine ⟨(by decide),(by decide),?_,?_,?_,?_⟩
    · intro y hy
      simp [probeRows] at hy
      rcases hy with rfl | rfl | rfl
      all_goals simp [D1Whole.validRow,D1Whole.validState,D1Token.Admissible,D1Whole.digits,center,probeKey,CountedEvent.Fixtures.key,CountedEvent.Fixtures.value,D1Whole.ascii,D1Token.tokenByte] <;> decide
    · decide
    · exact Nat.lt_of_lt_of_le (by decide) large
    · decide
  · apply (D1Whole.file_iff _ _).mpr
    refine ⟨?_,rfl⟩
    refine ⟨(by decide),(by decide),?_,?_,?_,?_⟩
    · intro y hy
      simp [probeRows] at hy
      rcases hy with rfl | rfl | rfl
      all_goals simp [D1Whole.validRow,D1Whole.validState,D1Token.Admissible,D1Whole.digits,center,probeKey,CountedEvent.Fixtures.key,CountedEvent.Fixtures.value,D1Whole.ascii,D1Token.tokenByte] <;> decide
    · decide
    · exact Nat.lt_of_lt_of_le (by decide) large
    · decide
  · apply (D1Whole.file_iff _ _).mpr
    refine ⟨?_,rfl⟩
    refine ⟨(by decide),(by decide),?_,?_,?_,?_⟩
    · intro y hy
      simp [probeRows] at hy
      rcases hy with rfl | rfl | rfl
      all_goals simp [D1Whole.validRow,D1Whole.validState,D1Token.Admissible,D1Whole.digits,center,probeKey,CountedEvent.Fixtures.key,CountedEvent.Fixtures.value,D1Whole.ascii,D1Token.tokenByte] <;> decide
    · decide
    · exact Nat.lt_of_lt_of_le (by decide) large
    · decide
theorem combined_admission : D1Whole.readFile (D1Whole.emit combined) = some combined ∧
    ∀ k : Chain, 0 < D1Whole.weight combined (center (stratum k)) := by
  have large := Nat.pow_le_pow_right (show 0 < 2 from (by decide)) (show 5 ≤ 8192 from (by decide))
  constructor
  · apply (D1Whole.file_iff _ _).mpr
    refine ⟨?_,rfl⟩
    refine ⟨(by decide),(by decide),?_,?_,?_,?_⟩
    · intro y hy
      simp [combined] at hy
      rcases hy with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl
      all_goals simp [D1Whole.validRow,D1Whole.validState,D1Token.Admissible,D1Whole.digits,center,probeKey,CountedEvent.Fixtures.key,CountedEvent.Fixtures.value,D1Whole.ascii,D1Token.tokenByte] <;> decide
    · decide
    · exact Nat.lt_of_lt_of_le (by decide) large
    · decide
  · decide
theorem probes_joint : ∀ (i : Node) (k : Chain),
    (observe (probeRows k) (node i) (center "0")).v = sig i k ∧
    stratifiedSig i k = sig i k := by
  decide
theorem read_node (w : Bytes) (rs : Table) (i : Node) (z : Key)
    (h : D1Whole.readFile w = some rs) :
    readCounts w i.val z = some (rs,observe rs (node i) z) := by
  simp [readCounts,h,lookup_node]
theorem table_mono (i j : Node) (h : bitOrder i j) (rs : Table) (z : Key) :
    (observe rs (node i) z).u ≤ (observe rs (node j) z).u ∧
    (observe rs (node i) z).v ≤ (observe rs (node j) z).v := by
  have hs : ∀ x, matchOne (node i) z x = true → matchOne (node j) z x = true := by
    intro x hx
    rw [← mask_at] at hx ⊢
    exact h ⟨_,pattern_bound z x⟩ hx
  constructor
  · exact mass_mono rs _ _ hs
  · apply mass_mono
    intro x hx
    change (matchOne (node j) z x && matchTarget z x) = true
    change (matchOne (node i) z x && matchTarget z x) = true at hx
    exact Bool.and_eq_true_iff.mpr ⟨hs x (Bool.and_eq_true_iff.mp hx).1,(Bool.and_eq_true_iff.mp hx).2⟩
theorem universal_u (i j : Node) : Literals.expectedZeta i j = true ↔ Universal Counts.u i j := by
  constructor
  · intro h w rs z hw hz
    exact ⟨_,_,read_node w rs i z hw,read_node w rs j z hw,(table_mono i j ((row_bits i j).mp h) rs z).1⟩
  · intro h
    apply (three_counts i j).mpr
    intro k
    have hf := probe_admission k
    rcases h _ _ _ hf.1 hf.2 with ⟨ci,cj,hi,hj,hle⟩
    rw [read_node _ _ i _ hf.1] at hi
    rw [read_node _ _ j _ hf.1] at hj
    have ei : observe (probeRows k) (node i) (center _) = ci := congrArg Prod.snd (Option.some.inj hi)
    have ej : observe (probeRows k) (node j) (center _) = cj := congrArg Prod.snd (Option.some.inj hj)
    subst ci
    subst cj
    exact hle
theorem universal_v (i j : Node) : Literals.expectedZeta i j = true ↔ Universal Counts.v i j := by
  constructor
  · intro h w rs z hw hz
    exact ⟨_,_,read_node w rs i z hw,read_node w rs j z hw,(table_mono i j ((row_bits i j).mp h) rs z).2⟩
  · intro h
    apply (three_counts i j).mpr
    intro k
    have hf := probe_admission k
    rcases h _ _ _ hf.1 hf.2 with ⟨ci,cj,hi,hj,hle⟩
    rw [read_node _ _ i _ hf.1] at hi
    rw [read_node _ _ j _ hf.1] at hj
    have ei : observe (probeRows k) (node i) (center _) = ci := congrArg Prod.snd (Option.some.inj hi)
    have ej : observe (probeRows k) (node j) (center _) = cj := congrArg Prod.snd (Option.some.inj hj)
    subst ci
    subst cj
    rw [← (probes_joint i k).1,← (probes_joint j k).1]
    exact hle
theorem one_table (i j : Node) : Literals.expectedZeta i j = true ↔
    ∀ k : Chain, stratifiedSig i k ≤ stratifiedSig j k := by
  constructor
  · intro h k
    rw [(probes_joint i k).2,(probes_joint j k).2]
    exact (three_counts i j).mp h k
  · intro h
    apply (three_counts i j).mpr
    intro k
    rw [← (probes_joint i k).2,← (probes_joint j k).2]
    exact h k
theorem opposed_pairs :
    Literals.expectedZeta low1 high1 = false ∧ Literals.expectedZeta low2 high2 = false ∧
    Literals.expectedZeta low3 high3 = false ∧
    Literals.expectedZeta low1 high2 = true ∧ Literals.expectedZeta low1 high3 = true ∧
    Literals.expectedZeta low2 high1 = true ∧ Literals.expectedZeta low2 high3 = true ∧
    Literals.expectedZeta low3 high1 = true ∧ Literals.expectedZeta low3 high2 = true := by
  decide
theorem two_measurements_impossible (f g : Node → Nat) :
    ¬ (∀ i j : Node, Literals.expectedZeta i j = true ↔ f i ≤ f j ∧ g i ≤ g j) := by
  intro h
  have n1 := mt (h low1 high1).mpr (by decide)
  have n2 := mt (h low2 high2).mpr (by decide)
  have n3 := mt (h low3 high3).mpr (by decide)
  have c12 := (h low1 high2).mp (by decide)
  have c13 := (h low1 high3).mp (by decide)
  have c21 := (h low2 high1).mp (by decide)
  have c23 := (h low2 high3).mp (by decide)
  have c31 := (h low3 high1).mp (by decide)
  have c32 := (h low3 high2).mp (by decide)
  omega
end CountOrder
