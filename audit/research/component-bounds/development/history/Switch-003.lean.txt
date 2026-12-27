import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Comparison of the actual upper endpoints as functions of the
   volume factor, covered mass, half range, variance and fourth moment. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

def upperTwo (k : ℕ) (C u μ v : ℝ) : ℝ :=
  C / (u + μ)^k + C*k*(k+1:ℝ)*v / (2*u^(k+2))

def upperFour (k : ℕ) (C u μ v m : ℝ) : ℝ :=
  C / (u + μ)^k + C*k*(k+1:ℝ)*v / (2*(u+μ)^(k+2)) +
    C*k*(k+1:ℝ)*(k+2:ℝ)*(k+3:ℝ)*m / 48 * ((u^(k+4))⁻¹ + ((u+2*μ)^(k+4))⁻¹)

def secondFactor (k : ℕ) (μ v : ℝ) : ℝ := k*(k+1:ℝ)*v / (2*μ^2)

def fourthFactor (k : ℕ) (μ v m : ℝ) : ℝ :=
  (k+2:ℝ)*(k+3:ℝ)*m / (24*v*μ^2)

def rate (n : ℕ) (d : ℝ) : ℝ := d*(1+((1+2*d)⁻¹)^n)

def steps (n : ℕ) (d : ℝ) : ℝ := ∑ j ∈ range n, ((1+d)⁻¹)^(j+1)

def comparison (k : ℕ) (c d : ℝ) : ℝ := c * rate (k+4) d - steps (k+2) d

theorem steps_identity (n : ℕ) {d : ℝ} (hd : 0 ≤ d) :
    d * steps n d = 1 - ((1+d)⁻¹)^n := by
  induction n with
  | zero => simp [steps]
  | succ n ih =>
    rw [steps, sum_range_succ, mul_add, ← steps, ih, pow_succ]
    have h : (1+d) * (1+d)⁻¹ = 1 := mul_inv_cancel₀ (by linarith)
    linear_combination ((1+d)⁻¹)^n * h

theorem comparison_identity (k : ℕ) (c : ℝ) {d : ℝ} (hd : 0 ≤ d) :
    d * comparison k c d = c*d^2*(1+((1+2*d)⁻¹)^(k+4)) - (1-((1+d)⁻¹)^(k+2)) := by
  rw [comparison, mul_sub, steps_identity _ hd, rate]
  ring

theorem inv_shift {u : ℝ} (hu : 0 < u) (x : ℝ) (n : ℕ) :
    ((1+x/u)⁻¹)^n = u^n / (u+x)^n := by
  rw [show 1+x/u = (u+x)/u by field_simp, inv_div, div_pow]

theorem upperTwo_scaled (k : ℕ) (C : ℝ) {u μ : ℝ} (hu : 0 < u) (hμ : 0 < μ) (v : ℝ) :
    upperTwo k C u μ v = C/u^k * (((1+μ/u)⁻¹)^k + secondFactor k μ v * (μ/u)^2) := by
  rw [upperTwo, secondFactor, inv_shift hu, pow_add]
  field_simp

theorem upperFour_scaled (k : ℕ) (C : ℝ) {u μ v : ℝ}
    (hu : 0 < u) (hμ : 0 < μ) (hv : 0 < v) (m : ℝ) :
    upperFour k C u μ v m = C/u^k * (((1+μ/u)⁻¹)^k + secondFactor k μ v * (μ/u)^2 *
      (((1+μ/u)⁻¹)^(k+2) + fourthFactor k μ v m * (μ/u)^2 * (1+((1+2*(μ/u))⁻¹)^(k+4)))) := by
  rw [upperFour, secondFactor, fourthFactor, ← mul_div_assoc, inv_shift hu, inv_shift hu,
    inv_shift hu]
  simp only [pow_add]
  field_simp
  ring

theorem endpoint_difference (k : ℕ) (C : ℝ) {u μ v : ℝ}
    (hu : 0 < u) (hμ : 0 < μ) (hv : 0 < v) (m : ℝ) :
    upperFour k C u μ v m - upperTwo k C u μ v =
      (C/u^k * secondFactor k μ v * (μ/u)^3) *
        comparison k (fourthFactor k μ v m) (μ/u) := by
  rw [upperFour_scaled k C hu hμ hv, upperTwo_scaled k C hu hμ]
  have h := comparison_identity k (fourthFactor k μ v m) (div_pos hμ hu).le
  linear_combination -(C/u^k * secondFactor k μ v * (μ/u)^2) * h

theorem multiplier_positive {k : ℕ} (hk : 0 < k) {C u μ v : ℝ}
    (hC : 0 < C) (hu : 0 < u) (hμ : 0 < μ) (hv : 0 < v) :
    0 < C/u^k * secondFactor k μ v * (μ/u)^3 := by
  unfold secondFactor
  positivity

theorem endpoint_comparison {k : ℕ} (hk : 0 < k) {C u μ v : ℝ}
    (hC : 0 < C) (hu : 0 < u) (hμ : 0 < μ) (hv : 0 < v) (m : ℝ) :
    upperFour k C u μ v m ≤ upperTwo k C u μ v ↔
      fourthFactor k μ v m * rate (k+4) (μ/u) ≤ steps (k+2) (μ/u) := by
  rw [← sub_nonpos, endpoint_difference k C hu hμ hv]
  have ht := multiplier_positive hk hC hu hμ hv
  constructor
  · intro hn
    by_contra he
    exact (not_lt_of_ge hn) (mul_pos ht (sub_pos.mpr (lt_of_not_ge he)))
  · intro h
    exact mul_nonpos_of_nonneg_of_nonpos ht.le (sub_nonpos.mpr h)

end PidOrder
