import WidthDomain

/- Evaluate the symmetric power and its integral without a square root.
   If y is z squared, return E and O with (1+z)^n = E+z*O. -/
set_option autoImplicit false
noncomputable section

namespace PidOrder

def evenOdd : ℕ → ℝ → ℝ × ℝ
  | 0, _ => (1,0)
  | n+1, y =>
    let z := evenOdd n y
    (z.1+y*z.2, z.1+z.2)

theorem power_pair (n : ℕ) {y z : ℝ} (hy : z^2 = y) :
    (1+z)^n = (evenOdd n y).1 + z*(evenOdd n y).2 ∧
    (1-z)^n = (evenOdd n y).1 - z*(evenOdd n y).2 := by
  induction n with
  | zero => simp [evenOdd]
  | succ n ih =>
    rw [pow_succ, pow_succ, ih.1, ih.2]
    simp only [evenOdd]
    constructor <;> linear_combination (evenOdd n y).2 * hy

theorem at_origin (n : ℕ) : evenOdd n 0 = (1,(n:ℝ)) := by
  induction n with
  | zero => simp [evenOdd]
  | succ n ih => simp [evenOdd, ih, add_comm]

theorem evenOdd_differences (n : ℕ) {t : ℝ} (ht : 0 ≤ t) :
    differences 3 (fun x => (evenOdd n (t*x)).1) ∧
    differences 3 (fun x => (evenOdd n (t*x)).2) := by
  induction n with
  | zero =>
    exact ⟨differences_const 3 zero_le_one, differences_const 3 le_rfl⟩
  | succ n ih =>
    have hv := differences_mul (differences_const 3 ht) (differences_var 3)
    exact ⟨differences_add ih.1 (differences_mul hv ih.2), differences_add ih.1 ih.2⟩

def basicFunction (k : ℕ) (t q : ℝ) : ℝ :=
  (evenOdd k (t*q)).1 * ((1-t*q)⁻¹)^k

def mixtureFunction (k : ℕ) (t q : ℝ) : ℝ :=
  (evenOdd (k-1) (t*q)).2 * ((1-t*q)⁻¹)^(k-1) * ((k-1 : ℕ) : ℝ)⁻¹

theorem basic_differences (k : ℕ) {t : ℝ} (ht : 0 ≤ t) (ht' : t < 1) :
    differences 3 (basicFunction k t) :=
  differences_mul (evenOdd_differences k ht).1
    (differences_pow (differences_inverse 3 ht ht') k)

theorem mixture_differences (k : ℕ) {t : ℝ} (ht : 0 ≤ t) (ht' : t < 1) :
    differences 3 (mixtureFunction k t) :=
  differences_mul (differences_mul (evenOdd_differences (k-1) ht).2
    (differences_pow (differences_inverse 3 ht ht') (k-1)))
    (differences_const 3 (by positivity))

theorem origin_values {k : ℕ} (hk : 1 < k) (t : ℝ) :
    basicFunction k t 0 = 1 ∧ mixtureFunction k t 0 = 1 := by
  have hn : (0:ℝ) < ((k-1:ℕ) : ℝ) := by exact_mod_cast (show 0 < k-1 by omega)
  simp [basicFunction, mixtureFunction, at_origin, hn.ne']

theorem inverse_powers (n : ℕ) {c x : ℝ} (hc : 0 < c) (hl : -c < x) (hr : x < c)
    {y : ℝ} (hy : (x/c)^2 = y) :
    ((c-x)^n)⁻¹ = (c^n)⁻¹ * ((1+x/c)^n) * ((1-y)⁻¹)^n ∧
    ((c+x)^n)⁻¹ = (c^n)⁻¹ * ((1-x/c)^n) * ((1-y)⁻¹)^n := by
  have hm : 0 < c-x := by linarith
  have hp : 0 < c+x := by linarith
  have he : 1-y = (c-x)*(c+x)/c^2 := by rw [← hy]; field_simp; ring
  simp only [← inv_pow, ← mul_pow]
  have ha : (c-x)⁻¹ = c⁻¹*(1+x/c)*(1-y)⁻¹ := by rw [he]; field_simp
  have hb : (c+x)⁻¹ = c⁻¹*(1-x/c)*(1-y)⁻¹ := by rw [he]; field_simp
  rw [ha,hb]
  exact ⟨rfl,rfl⟩

theorem scaled_square {μ : ℝ} (hm : 0 < μ) (x c : ℝ) :
    (x/c)^2 = (μ/c)^2 * (x^2/μ^2) := by
  rw [div_pow, div_pow]
  field_simp

theorem basic_identity {k : ℕ} (hk : 0 < k) {μ c x : ℝ} (hm : 0 < μ)
    (hc : μ < c) (hx : -μ ≤ x) (hy : x ≤ μ) :
    paired k c x = kernel k c * basicFunction k ((μ/c)^2) (x^2/μ^2) := by
  have hs := scaled_square hm x c
  obtain ⟨hl,hr⟩ := inverse_powers k (hm.trans hc) (by linarith) (by linarith) hs
  obtain ⟨h1,h2⟩ := power_pair k hs
  rw [paired, (kernel_orders hk _).1, (kernel_orders hk _).1, (kernel_orders hk _).1,
    basicFunction]
  simp only [div_eq_mul_inv] at *
  rw [hl,hr,h1,h2]
  ring

end PidOrder
