import TaylorBounds

/- Exact endpoint expressions and the positive component at the same
   node and the same law. Zero widths use component_zero. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

theorem kernel_orders {k : ℕ} (hk : 0 < k) (x : ℝ) :
    let F : ℝ := ((k-1).factorial : ℝ)
    kernel k x = F/x^k ∧
    kernel (k+2) x = F*k*(k+1:ℝ)/x^(k+2) ∧
    kernel (k+4) x = F*k*(k+1:ℝ)*(k+2:ℝ)*(k+3:ℝ)/x^(k+4) := by
  cases k with
  | zero => omega
  | succ n =>
    dsimp only
    simp [kernel, Nat.factorial_succ]
    constructor <;> ring

theorem second_formula {k : ℕ} (hk : 0 < k) (P u μ v : ℝ) :
    P*(kernel k (u+μ)+kernel (k+2) u*v/2) =
      upperTwo k (((k-1).factorial : ℝ)*P) u μ v := by
  rw [(kernel_orders hk (u+μ)).1, (kernel_orders hk u).2.1, upperTwo]
  simp only [div_eq_mul_inv, mul_inv]
  ring

theorem fourth_formula {k : ℕ} (hk : 0 < k) (P u μ v m : ℝ) :
    P*(kernel k (u+μ)+kernel (k+2) (u+μ)*v/2+paired (k+4) (u+μ) μ*m/24) =
      upperFour k (((k-1).factorial : ℝ)*P) u μ v m := by
  rw [paired, add_sub_cancel_right, show u+μ+μ = u+2*μ by ring]
  rw [(kernel_orders hk (u+μ)).1, (kernel_orders hk (u+μ)).2.1,
    (kernel_orders hk u).2.2, (kernel_orders hk (u+2*μ)).2.2, upperFour]
  simp only [div_eq_mul_inv, mul_inv]
  ring

theorem atom_intervals {ι : Type*} [Fintype ι] {p : Finset ι → ℝ}
    (hp : ∑ i, p i = 1) (h0 : ∀ i, 0 ≤ p i) (hp' : 0 < p univ) (a : Node ι) :
    let s := gaps a
    let k := s.card
    let P := ∏ i ∈ s, p i
    let C := ((k-1).factorial : ℝ)*P
    let u := eventSum p a
    let μ := halfRange s p
    let v := variance s p
    let m := centralFour s p
    let z := atoms (exclusions p) a
    let r := kernel k (u+μ)+kernel (k+2) (u+μ)*v/2
    P*(kernel k (u+μ)+kernel (k+2) (u+2*μ)*v/2) ≤ z ∧
    z ≤ upperTwo k C u μ v ∧
    P*(r+kernel (k+4) (u+μ)*m/24) ≤ z ∧
    z ≤ upperFour k C u μ v m := by
  have hk := card_pos.mpr (gaps_nonempty a)
  have he := event_positive h0 hp' a
  obtain ⟨hl, hh⟩ := shift_second (gaps a) p (fun i _ => h0 i) he
  obtain ⟨hl', hh'⟩ := shift_fourth (gaps a) p (fun i _ => h0 i) he
  dsimp only
  rw [localized p hp, ← second_formula hk, ← fourth_formula hk]
  exact ⟨hl, hh, hl', hh'⟩

theorem atom_envelope {ι : Type*} [Fintype ι] {p : Finset ι → ℝ}
    (hp : ∑ i, p i = 1) (h0 : ∀ i, 0 ≤ p i) (hp' : 0 < p univ) (a : Node ι)
    (hx : 0 < atoms (exclusions p) a) :
    let s := gaps a
    let k := s.card
    let C := ((k-1).factorial : ℝ)*(∏ i ∈ s, p i)
    let u := eventSum p a
    let μ := halfRange s p
    let v := variance s p
    let m := centralFour s p
    let h := min (C/u^k) (upperFour k C u μ v m)
    atoms (exclusions p) a ≤ h ∧ min h (upperTwo k C u μ v) = h := by
  exact ⟨le_min (rectangle_bounds hp h0 hp' a).2 (atom_intervals hp h0 hp' a).2.2.2,
    upper_minimum hp h0 hp' a hx⟩

end PidOrder
