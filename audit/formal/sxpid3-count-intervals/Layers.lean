import OrderModel
import Inner

set_option autoImplicit false
open CountOrder Finset
namespace OrderOnly

/-- All the nodes below the queried node, including itself. -/
def down (i : Node) : Finset Node := univ.filter (bitOrder i)

def predSet (i : Node) : Finset Node := (down i).erase i

/-- A pattern records which of the three sources match. Zero never satisfies
    a node and seven always does. -/
def patterns (i : Node) : Finset (Fin 8) :=
  univ.filter (fun t => accepts (node i) t.val = true)

def height (i : Node) : ℕ := 8 - (patterns i).card

private theorem anti : ∀ i j : Node, bitOrder i j → bitOrder j i → i = j := by
  decide +kernel

theorem limits (i : Node) : 1 ≤ height i ∧ height i ≤ 7 := by
  have hp : ∀ j : Node, accepts (node j) 0 = false ∧ accepts (node j) 7 = true := by decide
  have hn : (0 : Fin 8) ∉ patterns i := by simp [patterns, (hp i).1]
  have hy : (7 : Fin 8) ∈ patterns i := by simp [patterns, (hp i).2]
  have ha := card_pos.mpr (show (patterns i).Nonempty from ⟨7,hy⟩)
  have hc : (patterns i).card < 8 :=
    card_lt_univ_of_notMem hn |>.trans_le (by simp)
  unfold height
  omega

theorem lower (i j : Node) (h : j ∈ predSet i) : height j < height i := by
  simp only [predSet, down, mem_erase, mem_filter, mem_univ, true_and] at h
  have hsub : patterns i ⊂ patterns j := by
    constructor
    · intro t ht
      simp only [patterns, mem_filter, mem_univ, true_and] at ht ⊢
      exact h.2 t ht
    · intro h'
      apply h.1
      refine anti j i ?_ h.2
      intro t ht
      exact (mem_filter.mp (h' (mem_filter.mpr ⟨mem_univ t,ht⟩))).2
  have ha := card_lt_card hsub
  have hc : (patterns j).card ≤ 8 := (card_le_univ _).trans (by simp)
  unfold height
  omega

/-- Solve one layer per pass, starting with all ones. The definition
    uses the masks alone and has no table of inversion coefficients. -/
def solve (q : Node → ℚ) : ℕ → Node → ℚ
  | 0 => fun _ => 1
  | k+1 => fun i => q i / ∏ j ∈ predSet i, solve q k j

theorem positive (q : Node → ℚ) (hq : ∀ j, 0 < q j) (k : ℕ) (i : Node) :
    0 < solve q k i := by
  induction k generalizing i with
  | zero => simp [solve]
  | succ k ih =>
    rw [solve]
    exact div_pos (hq i) (prod_pos (fun j _ => ih j))

theorem unique (q a : Node → ℚ) (ha : ∀ j, 0 < a j)
    (hz : ∀ i, ∏ j ∈ down i, a j = q i) (k : ℕ) (i : Node) (hk : height i ≤ k) :
    solve q k i = a i := by
  induction k generalizing i with
  | zero => have := limits i; omega
  | succ k ih =>
    have prod_eq : ∏ j ∈ predSet i, solve q k j = ∏ j ∈ predSet i, a j :=
      prod_congr rfl fun j hj => ih j (by have := lower i j hj; omega)
    simp only [solve, prod_eq]
    rw [← hz, div_eq_iff (prod_pos (s := predSet i) (fun j _ => ha j)).ne']
    exact (mul_prod_erase (down i) a (mem_filter.mpr ⟨mem_univ i, fun _ hj => hj⟩)).symm

end OrderOnly
