import MixModel
set_option autoImplicit false
namespace Price
open Case

theorem expandPrices (x y z m f r : Nat) :
  (s x y z + t x y z) * pooled small x y z m f r + y*y*(120*m) =
    s x y z * pooled lookup x y z m f r + t x y z * pooled variation x y z m f r +
    rest x y z m r + y*y*(436*r) := by
  unfold s t pooled rest
  simp only [small, variation, lookup]
  grind

theorem commonLimit (x y z m f r : Nat)
    (beatsB : pooled small x y z m f r < pooled variation x y z m f r)
    (beatsL : pooled small x y z m f r < pooled lookup x y z m f r) :
  0 < y ∧ 109*r < 30*m := by
  have active : 0 < x+y+z := by
    apply Nat.pos_of_ne_zero
    intro fail
    have hx : x = 0 := by omega
    have hy : y = 0 := by omega
    have hz : z = 0 := by omega
    simp [pooled, hx, hy, hz] at beatsL
  have hs : 0 < s x y z := by unfold s; omega
  have ht : 0 < t x y z := by unfold t; omega
  have strict := Nat.add_lt_add (Nat.mul_lt_mul_of_pos_left beatsL hs)
    (Nat.mul_lt_mul_of_pos_left beatsB ht)
  rw [← Nat.add_mul] at strict
  have exp := expandPrices x y z m f r
  have only : y*y*(436*r) < y*y*(120*m) := by omega
  constructor
  · cases y with
    | zero => simp at only
    | succ n => exact Nat.succ_pos n
  · have h := Nat.lt_of_mul_lt_mul_left only
    omega

theorem commonWitness (m r : Nat) :
  wins drop (109*m) (189*m) (109*r) ↔ 109*r < 30*m := by
  simp only [wins, small, variation, lookup]
  omega

theorem tieFamily (a b c m f r u v w : Nat) (bound : 15*m ≤ 16*r) :
  (atPrices small a b c m f r u v w ≤ atPrices variation a b c m f r u v w ∧
   atPrices small a b c m f r u v w ≤ atPrices lookup a b c m f r u v w) ↔
  a = 0 ∧ c = 0 ∧ f = 0 ∧ u = 0 ∧ v = 0 ∧ w = 0 ∧ 16*r = 15*m ∧ 16*b = 21*m := by
  simp only [atPrices, small, variation, lookup]
  omega

theorem variableWitness (m r : Nat) :
  fixedWin 0 (21*m) 0 (16*m) 0 (16*r) 0 0 0 ↔ 16*r < 15*m := by
  simp only [fixedWin, atPrices, small, variation, lookup]
  omega

theorem sensorNeeded (a b c m f r u v w : Nat) (h : fixedWin a b c m f r u v w) :
  feasible m f r := by
  simp only [fixedWin, atPrices, small, variation, lookup] at h
  unfold feasible
  omega

theorem sensorEnough (m f r : Nat) (h : feasible m f r) :
  ∃ k a b : Nat, 0 < k ∧ fixedWin a b 0 (k*m) (k*f) (k*r) 0 0 0 := by
  unfold feasible at h
  let a₀ := small drop m f r
  let b₀ := variation drop m f r
  let l₀ := lookup drop m f r
  by_cases hb : b₀ ≤ a₀
  · refine ⟨9744, 58*(a₀-b₀) + 84*(l₀-a₀), 0, by decide, ?_⟩
    simp only [fixedWin, atPrices, a₀, b₀, l₀, small, variation, lookup] at hb ⊢
    omega
  by_cases hl : l₀ ≤ a₀
  · refine ⟨4560, 0, 60*(a₀-l₀) + 38*(b₀-a₀), by decide, ?_⟩
    simp only [fixedWin, atPrices, a₀, b₀, l₀, small, variation, lookup] at hl ⊢
    omega
  refine ⟨1, 0, 0, by decide, ?_⟩
  simp only [fixedWin, atPrices, a₀, b₀, l₀, small, variation, lookup] at hb hl ⊢
  omega

theorem recognition (a b c m f r u v w : Nat)
    (h : atPrices small a b c m f r u v w < knowSensor a b c m f r u v w) :
  wins drop m f r ∧ 109*r < 30*m := by
  simp only [atPrices, knowSensor, wins, small, variation, lookup] at h ⊢
  omega

theorem extraLimit (a b c m f r u v w : Nat) (cleanPrice : 28*b ≤ 55*c)
    (sensorPrice : 28*f ≤ 55*r) (controlPrice : 28*v ≤ 55*w) :
  ¬ fixedWin a b c m f r u v w := by
  simp only [fixedWin, atPrices, small, variation, lookup]
  omega

theorem extraWitness (v w : Nat) :
  fixedWin 0 0 0 (79*v) 0 0 0 (165*v) (165*w) ↔ 55*w < 28*v := by
  simp only [fixedWin, atPrices, small, variation, lookup]
  omega

theorem positiveExample :
  fixedWin 1 22 1 15 1 5 1 1 1 ∧
  atPrices small 1 22 1 15 1 5 1 1 1 = 9812 ∧ knowSensor 1 22 1 15 1 5 1 1 1 = 7890 ∧
  ¬ fixedWin 1 28 1 20 1 10 1 1 1 := by
  unfold fixedWin
  decide

end Price
