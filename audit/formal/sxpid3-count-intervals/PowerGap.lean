import Inner

set_option autoImplicit false
open N2
namespace CountEnclosure

/-- Two directed roundings can add at most d-1 to each scaled numerator. -/
private theorem rounds (x y d k : Nat) (hd : 0 < d)
    (bound : y + 2*(d-1) < x + (k+1)*d) :
    up y d ≤ x/d + k := by
  have hc : up y d * d ≤ y+(d-1) := Nat.div_mul_le_self _ _
  have hx := Nat.lt_mul_div_succ x hd
  rw [Nat.mul_add, Nat.mul_one, Nat.mul_comm d] at hx
  by_contra h
  have hh : (x/d+k+1)*d ≤ up y d*d := Nat.mul_le_mul_right d (by omega)
  rw [Nat.add_mul, Nat.add_mul, Nat.one_mul] at hh
  rw [Nat.add_mul, Nat.one_mul] at bound
  omega

private theorem fixed (l h S : Nat) (hs : 256 ≤ S) (hl : 3*l ≤ S) (hh : h ≤ l+1) :
    l*l/S ≤ S ∧ 8*up (h*h) S ≤ S ∧ up (h*h) S ≤ l*l/S+2 := by
  have hp : 0 < S := by omega
  have hu : up (h*h) S * S ≤ h*h+(S-1) := Nat.div_mul_le_self _ _
  refine ⟨?_, ?_, rounds _ _ _ _ hp ?_⟩
  · apply Nat.le_of_mul_le_mul_right _ hp
    exact (Nat.div_mul_le_self _ _).trans (Nat.mul_le_mul (by omega) (by omega))
  · apply Nat.le_of_mul_le_mul_right _ hp
    have hc : 8*(S+3)*(S+3)+72*S ≤ 9*S*S := by
      have hk : 256*S ≤ S*S := Nat.mul_le_mul_right S hs
      nlinarith
    have hz : (3*h)*(3*h) ≤ (S+3)*(S+3) := Nat.mul_le_mul (by omega) (by omega)
    nlinarith only [hz, hc, hu, show S-1 ≤ S by omega]
  · have hx : h*h ≤ (l+1)*(l+1) := Nat.mul_le_mul hh hh
    nlinarith [show S-1 ≤ S by omega]

private theorem next (l h v u S : Nat) (hs : 0 < S) (hl : 3*l ≤ S) (hh : h ≤ l+2)
    (hv : v ≤ S) (hu : 8*u ≤ S) (hg : u ≤ v+2) :
    3*(l*v/S) ≤ S ∧ up (h*u) S ≤ l*v/S+2 := by
  constructor
  · apply Nat.le_of_mul_le_mul_right _ hs
    rw [Nat.mul_assoc]
    exact (Nat.mul_le_mul_left 3 (Nat.div_mul_le_self (l*v) S)).trans
      (by rw [← Nat.mul_assoc]; exact Nat.mul_le_mul hl hv)
  · apply rounds _ _ _ _ hs
    have h₁ := Nat.mul_le_mul_right u hh
    have h₂ := Nat.mul_le_mul_left l hg
    nlinarith only [h₁, h₂, hu, hl, hs, show S-1 ≤ S by omega]

private theorem entry (n d S : Nat) (hd : 0 < d) (hz : 3*n ≤ d) :
    3*(n*S/d) ≤ S ∧ up (n*S) d ≤ n*S/d+1 := by
  constructor
  · apply Nat.le_of_mul_le_mul_right _ hd
    rw [Nat.mul_assoc]
    exact (Nat.mul_le_mul_left 3 (Nat.div_mul_le_self _ _)).trans
      (by rw [← Nat.mul_assoc, Nat.mul_comm S d]; exact Nat.mul_le_mul_right S hz)
  · exact rounds _ _ _ _ hd (by omega)

theorem power_gap (n d b i : Nat) (hd : 0 < d) (hz : 3*n ≤ d) (hs : 256 ≤ scale b) :
    let a := loopState n d b i
    3*a.lo ≤ scale b ∧ a.hi ≤ a.lo+2 := by
  have init := entry n d (scale b) hd hz
  have fixed_bounds := fixed _ _ _ hs init.1 init.2
  induction i with
  | zero =>
    simp only [loopState, start]
    omega
  | succ i ih =>
    exact next _ _ _ _ _ (by omega) ih.1 ih.2 fixed_bounds.1 fixed_bounds.2.1 fixed_bounds.2.2

private theorem term (l h i : Nat) (hh : h ≤ l+2) (hh₀ : i = 0 → h ≤ l+1) :
    up (2*h) (2*i+1) ≤ 2*l/(2*i+1)+2 := by
  apply rounds _ _ _ _ (by omega)
  by_cases hi : i = 0 <;> omega

theorem inner_width (n d b : Nat) (hd : 0 < d) (hz : 3*n ≤ d) (hs : 256 ≤ scale b) :
    (returned n d b).2 ≤ (returned n d b).1 + (2*count b+1) := by
  have total (i : Nat) : (loopState n d b i).sumHi ≤ (loopState n d b i).sumLo + 2*i := by
    induction i with
    | zero => simp [loopState, start]
    | succ i ih =>
      have ht := term _ _ i (power_gap n d b i hd hz hs).2 (by
        intro hi
        subst i
        exact (entry n d (scale b) hd hz).2)
      simp only [loopState, advance]
      omega
  by_cases h : n = 0
  · simp [returned, h]
  · simp only [returned, h, ite_false]
    have := total (count b)
    omega

end CountEnclosure
