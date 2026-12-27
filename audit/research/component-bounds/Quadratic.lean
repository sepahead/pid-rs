import Differences

/- Hermite interpolation with repeated node p and one endpoint e.
   The identities also cover the values of the nodes themselves. -/
set_option autoImplicit false
noncomputable section

namespace PidOrder

theorem interpolate {f : ℝ → ℝ} (hf : differences 3 f)
    {p e : ℝ} (hp : p ∈ Set.Icc (0:ℝ) 1) (he : e ∈ Set.Icc (0:ℝ) 1) :
    ∃ (A B D : ℝ) (j : ℝ → ℝ), (∀ x ∈ Set.Icc (0:ℝ) 1, 0 ≤ j x) ∧
      ∀ x ∈ Set.Icc (0:ℝ) 1, f x = A+B*x+D*x^2+(x-p)^2*(x-e)*j x := by
  obtain ⟨g, hg, a⟩ := hf.2 p hp
  obtain ⟨h, hh, b⟩ := hg.2 p hp
  obtain ⟨j, hj, d⟩ := hh.2 e he
  refine ⟨f p-p*g p+p^2*h e, g p-2*p*h e, h e, j, hj, ?_⟩
  intro x hx
  rw [a x hx, b x hx, d x hx]
  ring

def rule (p e l : ℝ) (f : ℝ → ℝ) : ℝ := l*f p+(1-l)*f e

def admissible (a b σ p e l : ℝ) : Prop :=
  p ∈ Set.Icc (0:ℝ) 1 ∧ e ∈ Set.Icc (0:ℝ) 1 ∧ l ∈ Set.Icc (0:ℝ) 1 ∧
    l*p+(1-l)*e=a ∧ l*p^2+(1-l)*e^2=b ∧
    ∀ x ∈ Set.Icc (0:ℝ) 1, σ*(x-e) ≤ 0

theorem quadratic_bound {f : ℝ → ℝ} (hf : differences 3 f)
    {a b σ p e l : ℝ} (hr : admissible a b σ p e l) :
    ∃ A B D : ℝ, (∀ x ∈ Set.Icc (0:ℝ) 1, σ*f x ≤ A+B*x+D*x^2) ∧
      A+B*a+D*b = σ*rule p e l f := by
  obtain ⟨hp, he, _, ha, hb, hs⟩ := hr
  obtain ⟨A,B,D,j,hj,h⟩ := interpolate hf hp he
  refine ⟨σ*A, σ*B, σ*D, ?_, ?_⟩
  · intro x hx
    rw [h x hx]
    have hn := mul_nonpos_of_nonpos_of_nonneg (hs x hx)
      (mul_nonneg (sq_nonneg (x-p)) (hj x hx))
    linarith
  · rw [rule, h p hp, h e he, ← ha, ← hb]
    ring

def lowRule (a b : ℝ) (f : ℝ → ℝ) : ℝ := rule (b/a) 0 (a^2/b) f

def highRule (a b : ℝ) (f : ℝ → ℝ) : ℝ :=
  rule ((a-b)/(1-a)) 1 ((1-a)^2/(1-2*a+b)) f

def interiorMoments (a b : ℝ) : Prop :=
  0 < a ∧ a < 1 ∧ a^2 < b ∧ b < a

theorem lower_valid {a b : ℝ} (h : interiorMoments a b) :
    admissible a b (-1) (b/a) 0 (a^2/b) := by
  obtain ⟨ha, _, he, hl⟩ := h
  have hb : 0 < b := (sq_nonneg a).trans_lt he
  refine ⟨⟨by positivity, (div_le_one ha).mpr hl.le⟩, ⟨le_rfl, zero_le_one⟩,
    ⟨by positivity, (div_le_one hb).mpr he.le⟩, ?_, ?_, ?_⟩
  · field_simp
    ring
  · field_simp
    ring
  · intro x hx
    linarith [hx.1]

theorem upper_valid {a b : ℝ} (h : interiorMoments a b) :
    admissible a b 1 ((a-b)/(1-a)) 1 ((1-a)^2/(1-2*a+b)) := by
  obtain ⟨_, ha, he, hl⟩ := h
  have hd : 0 < 1-2*a+b := by nlinarith [sq_nonneg (1-a)]
  have hw : 0 < 1-a := by linarith
  refine ⟨⟨div_nonneg (by linarith) hw.le, (div_le_one hw).mpr (by linarith)⟩,
    ⟨zero_le_one, le_rfl⟩, ⟨by positivity, (div_le_one hd).mpr (by nlinarith)⟩, ?_, ?_, ?_⟩
  · generalize hx : 1-2*a+b = t at *
    field_simp
    rw [← hx]
    ring
  · generalize hx : 1-2*a+b = t at *
    field_simp
    rw [← hx]
    ring
  · intro x hx
    linarith [hx.2]

end PidOrder
