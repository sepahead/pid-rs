import OddProof
import FiniteProof

/- The odd terms use the same integer indices as the count reader.
   All upper and lower bounds include the endpoints. -/
set_option autoImplicit false
open Finset PIDRealTail
namespace CountEnclosure

/-- The dropped half-logarithm tail is strictly above the first omitted
    term at positive input. The public source statement only asks for zero. -/
theorem first_omitted (n : ℕ) {x : ℝ} (hx : 0 < x) (h1 : x < 1) :
    x ^ (2*n+1) / (2*(n:ℝ)+1) < halfTail n x := by
  have h := (sharp (n+1) hx.le h1).2.2 hx
  simp only [halfTail, sum_range_succ] at h ⊢
  linarith [h.1]

/-- A direct estimate of the power left when one term is kept for every
    three extra bits. This estimate holds at both input endpoints. -/
theorem scheduled_power (b : ℕ) {x : ℝ} (hx : 0 ≤ x) (hc : x ≤ 1/3) :
    (2:ℝ)^b * x^(2*N2.count b+1) ≤ 1/27 := by
  let k := N2.up b 3
  have hbk : b ≤ 3*k := by unfold k N2.up; omega
  have hp : (8:ℝ)*x^2 ≤ 1 := by nlinarith
  calc
    _ ≤ (2:ℝ)^(3*k) * x^(2*N2.count b+1) :=
      mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) hbk) (by positivity)
    _ = (8*x^2)^k * x^3 := by
      have h : 2*N2.count b + 1 = 2*k + 3 := by unfold N2.count k; omega
      rw [h, pow_add, pow_mul, pow_mul, mul_pow]
      ring
    _ ≤ 1^k * (1/3:ℝ)^3 := by gcongr
    _ = _ := by norm_num

/-- The integer loop always permits one unit for the omitted terms.
    The actual scaled error is strictly smaller than 1/36 of a unit. -/
theorem scaled_tail (b : ℕ) {x : ℝ} (hx : 0 ≤ x) (hc : x ≤ 1/3) :
    0 ≤ (2:ℝ)^b * (2 * halfTail (N2.count b) x) ∧
        (2:ℝ)^b * (2 * halfTail (N2.count b) x) < 1/36 := by
  have h := sharp (N2.count b) hx (by linarith)
  refine ⟨mul_nonneg (by positivity) (mul_nonneg (by norm_num) h.1), ?_⟩
  rcases hx.eq_or_lt with h0 | hp
  · subst x
    norm_num [halfTail]
  have hcount : 1 ≤ N2.count b := Nat.succ_pos _
  have hn : (3:ℝ) ≤ 2*(N2.count b:ℝ)+1 := by exact_mod_cast (show 3 ≤ 2*N2.count b+1 by omega)
  have hd : (8:ℝ)/9 ≤ 1-x^2 := by nlinarith
  have hprod := mul_le_mul hn hd (by norm_num) (by linarith)
  have htail := mul_lt_mul_of_pos_left (h.2.2 hp).2 (show (0:ℝ) < 2^b*2 by positivity)
  rw [← mul_assoc]
  refine htail.trans_le ?_
  unfold upper
  rw [← mul_div_assoc, div_le_iff₀ (by linarith)]
  linarith [scheduled_power b hx hc]

/-- The fraction in the integer recurrence equals the doubled real sum. -/
theorem partial_value (n d j : ℕ) (hd : 0 < d) :
    ((N2.partialSum n d j).1 : ℝ) / (N2.partialSum n d j).2 =
      2 * ∑ i ∈ range j, ((n:ℝ)/d)^(2*i+1)/(2*(i:ℝ)+1) := by
  induction j with
  | zero => simp [N2.partialSum]
  | succ j ih =>
    have hden : 0 < (N2.partialSum n d j).2 := (N2Round.all_prefixes n d 0 j hd).1
    rw [sum_range_succ, mul_add, ← ih]
    rw [N2.partialSum]
    dsimp only
    push_cast
    rw [div_pow]
    field_simp

/-- The extra integer in the upper endpoint covers the infinite tail.
    No extra integer is needed at zero. -/
theorem inner (n d b : ℕ) (hd : 0 < d) (hs : 3*n ≤ d) :
    let x := (n:ℝ)/d
    let out := N2.returned n d b
    (out.1:ℝ) ≤ (2:ℝ)^b * Real.log ((1+x)/(1-x)) ∧
      (2:ℝ)^b * Real.log ((1+x)/(1-x)) ≤ out.2 := by
  by_cases hn : n = 0
  · subst n
    simp [N2.returned]
  have hx : (n:ℝ)/d ≤ 1/3 := by
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    rw [one_mul, mul_comm]
    exact_mod_cast hs
  have ht := scaled_tail b (show 0 ≤ (n:ℝ)/d by positivity) hx
  let j := N2.count b
  let r := N2.partialSum n d j
  let out := N2.returned n d b
  have hr : 0 < r.2 := (N2Round.all_prefixes n d b j hd).1
  have hr' : 0 < (r.2:ℝ) := by exact_mod_cast hr
  have hu := N2Round.returned_finite n d b hd
  simp only [N2.returnedClaim, hn, ite_false, N2.scale] at hu
  have hlo : (out.1:ℝ) ≤ (2:ℝ)^b * ((r.1:ℝ)/r.2) := by
    rw [← mul_div_assoc, le_div_iff₀ hr']
    exact_mod_cast hu.1
  have hhi : (2:ℝ)^b * ((r.1:ℝ)/r.2) + 1 ≤ out.2 := by
    have hc : (2:ℝ)^b * r.1 + r.2 ≤ out.2 * (r.2:ℝ) := by exact_mod_cast hu.2
    rw [← mul_div_assoc, ← le_sub_iff_add_le, div_le_iff₀ hr']
    linarith
  have hsum : (r.1:ℝ)/r.2 = 2 * ∑ i ∈ range j, ((n:ℝ)/d)^(2*i+1)/(2*(i:ℝ)+1) :=
    partial_value n d j hd
  rw [hsum] at hlo hhi
  simp only [halfTail] at ht
  change (out.1:ℝ) ≤ (2:ℝ)^b * Real.log ((1+(n:ℝ)/d)/(1-(n:ℝ)/d)) ∧
    (2:ℝ)^b * Real.log ((1+(n:ℝ)/d)/(1-(n:ℝ)/d)) ≤ out.2
  unfold j at hlo hhi
  constructor <;> linarith [ht.1, ht.2]

end CountEnclosure
