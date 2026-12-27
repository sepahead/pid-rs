import Permutation
import XorAtoms
import LogGuarantee

/- Compare with explicitly stated uses. Each altered use must be
   refused for the marked type disagreement. -/
set_option autoImplicit false
open PidOrder FaultTolerantInformation Finset
open scoped Classical

section Observation
variable {n m : ℕ} {σ : Fin n → Type*} {σ' : Fin m → Type*} {τ τ' : Type*}
variable (e : Fin n ≃ Fin m) (f : ∀ i, σ i ≃ σ' (e i)) (t : τ ≃ τ')
variable [∀ i, Fintype (σ i)] [∀ i, Fintype (σ' i)]
variable [Fintype τ] [Fintype τ'] (P : FiniteLaw σ τ) (a : Node (Fin n)) (z : Row σ τ)

-- posterior
example (h : 0 < P.mass z) :
    localNet P z a = Real.log (forecast P a.val z.1 z.2 / marginal P z.2) :=
  (posterior_prior P z a h).2.2

-- rename
example : atoms (localNet P z) a = atoms
    (localNet (transport P (outcomeIso e f t)) (outcomeIso e f t z)) (nodeMap e a) :=
  (rename_local e f t P a z).2.2

-- renamedMean
example : meanAtom P a = meanAtom (transport P (outcomeIso e f t)) (nodeMap e a) :=
  (rename_average e f t P a).2.2

-- components
example (h : 0 < P.mass z) :
    0 ≤ atoms (positivePart P z) a ∧ 0 ≤ atoms (negativePart P z) a :=
  local_nonneg P z a h

-- vanishing
example (h : 0 < P.mass z) :
    atoms (negativePart P z) a = 0 ↔ ∃ i ∈ gaps a, (givenTarget P z h).cell i = 0 :=
  (local_criterion P z a h).2

-- localDirection
example (h : 0 < P.mass z) :
    0 < atoms (negativePart P z) a → 0 < atoms (positivePart P z) a :=
  local_transfer P z a h

-- mean
example : 0 ≤ meanPositive P a ∧ 0 ≤ meanNegative P a :=
  mean_nonneg P a

-- zeroMean
example : meanPositive P a = 0 ↔
    ∀ x, ∀ hx : 0 < P.mass x, ∃ i ∈ gaps a, (givenSource P x hx).cell i = 0 :=
  (mean_criterion P a).1

-- meanDirection
example : 0 < meanNegative P a → 0 < meanPositive P a :=
  mean_transfer P a

end Observation

-- parity
example (j : Bool × Bool) : atoms (localNet parityLaw (parity j)) eitherBit = Real.log (2/3) :=
  (negative_local j).1

-- parityMean
example : meanAtom parityLaw eitherBit < 0 := negative_mean.2

section General
variable {ι : Type*} [Fintype ι] (p : PatternLaw ι) (a : Node ι)

-- inverse
example : atoms (exclusions p.cell) a =
    ∑ d ∈ (gaps a).powerset, (-1 : ℝ)^d.card *
      -Real.log (eventSum p.cell a + ∑ x ∈ d, p.cell x) :=
  localized p.cell p.total a

-- integral
example (l : List (Finset ι)) (hl : l.Nodup) (hs : l.toFinset = gaps a) :
    atoms (exclusions p.cell) a =
    nestedBox p.cell (fun y => (((gaps a).card-1).factorial : ℝ) / y^(gaps a).card)
      l (eventSum p.cell a) :=
  atom_integral p.cell p.total p.nonneg a (event_positive p.nonneg p.full a) l hl hs

-- maxima
example : 0 < atoms (exclusions p.cell) a ↔ ∀ i ∈ gaps a, 0 < p.cell i :=
  component_positive p.total p.nonneg p.full a

-- single
example (i : Finset ι) (hi : i ∈ gaps a) :
    atoms (exclusions p.cell) a ≤ Real.log (1 + p.cell i / eventSum p.cell a) :=
  one_width_bound p.total p.nonneg p.full a i hi

-- rectangle
example : atoms (exclusions p.cell) a ≤
    (((gaps a).card-1).factorial : ℝ) * (∏ i ∈ gaps a, p.cell i) /
      (eventSum p.cell a)^(gaps a).card :=
  (rectangle_bounds p.total p.nonneg p.full a).2

-- second
example :
    let s := gaps a
    let C := ((s.card-1).factorial : ℝ)*(∏ i ∈ s, p.cell i)
    atoms (exclusions p.cell) a ≤
      upperTwo s.card C (eventSum p.cell a) (halfRange s p.cell) (variance s p.cell) :=
  (atom_intervals p.total p.nonneg p.full a).2.1

-- envelope
example (h : 0 < atoms (exclusions p.cell) a) :
    let s := gaps a
    let k := s.card
    let C := ((k-1).factorial : ℝ)*(∏ i ∈ s, p.cell i)
    let u := eventSum p.cell a
    let μ := halfRange s p.cell
    let v := variance s p.cell
    let m := centralFour s p.cell
    let b := min (C/u^k) (upperFour k C u μ v m)
    atoms (exclusions p.cell) a ≤ b ∧ min b (upperTwo k C u μ v) = b :=
  atom_envelope p.total p.nonneg p.full a h

end General

-- switch
example (k : ℕ) {c : ℝ} (hc : 0 < c) :
    ∃! d : ℝ, 0 < d ∧ comparison k c d = 0 := unique_threshold k hc

-- order
example {k : ℕ} (hk : 0 < k) {C u μ v : ℝ}
    (hC : 0 < C) (hu : 0 < u) (hμ : 0 < μ) (hv : 0 < v) (m : ℝ) :
    upperFour k C u μ v m ≤ upperTwo k C u μ v ↔
      fourthFactor k μ v m * rate (k+4) (μ/u) ≤ steps (k+2) (μ/u) :=
  endpoint_comparison hk hC hu hμ hv m

-- moments
example {α : Type*} (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) :
    centralFour s w ≤ variance s w * (halfRange s w)^2 :=
  fourth_support s w hw

section Stronger
variable {ι : Type*} [Fintype ι] (p : PatternLaw ι) (a : Node ι)

-- moment
example (b : Bool) : (componentRange b p a).1 ≤ atoms (exclusions p.cell) a ∧
    atoms (exclusions p.cell) a ≤ (componentRange b p a).2 :=
  moment_atom b p a

-- tighter
example (hk : 1 < (gaps a).card) (h : 0 < atoms (exclusions p.cell) a) :
    (componentRange false p a).1 < (componentRange true p a).1 ∧
    (componentRange true p a).1 < (componentRange true p a).2 ∧
    (componentRange true p a).2 < (componentRange false p a).2 :=
  smaller_range p a hk h

-- scaledVariance
example (w : ι → ℝ) (s : Finset ι) (hk : 1 < s.card) (hw : ∀ i ∈ s, 0 < w i) :
    interiorMoments (3*widthMean s w) (5*widthSecond s w) :=
  mixture_domain hk hw

-- basic
example (w : ι → ℝ) (s : Finset ι) (hk : s.Nonempty) (hw : ∀ i ∈ s, 0 < w i) :
    interiorMoments (widthMean s w) (widthSecond s w) :=
  basic_domain hk hw

-- weights
example {u v : ℝ} (h : interiorMoments u v) :
    admissible u v 1 ((u-v)/(1-u)) 1 ((1-u)^2/(1-2*u+v)) :=
  upper_valid h

-- lower
example {u v : ℝ} (h : interiorMoments u v) :
    admissible u v (-1) (v/u) 0 (u^2/v) :=
  lower_valid h

-- power
example (k : ℕ) {μ c x : ℝ} (hk : 0 < k) (hm : 0 < μ)
    (hc : μ < c) (hx : -μ ≤ x) (hy : x ≤ μ) :
    paired k c x = kernel k c * basicFunction k ((μ/c)^2) (x^2/μ^2) :=
  basic_identity hk hm hc hx hy

-- odd
example (n : ℕ) {μ c x : ℝ} (hn : 0 < n) (hm : 0 < μ)
    (hc : μ < c) (hx : -μ ≤ x) (hy : x ≤ μ) :
    offsetSlope n c x = x*kernel (n+1) c * mixtureFunction (n+1) ((μ/c)^2) (x^2/μ^2) :=
  primitive_identity hn hm hc hx hy

-- exactOne
example (w : ι → ℝ) (i : ι) {u : ℝ} (hu : 0 < u) (hi : 0 < w i) :
    shiftSum w {i} 0 u =
    Real.log (ratio1 (widthRatio {i} w u) (centralScale {i} w u)) :=
  one_exact w i hu hi

-- exactTwo
example [DecidableEq ι] (w : ι → ℝ) (i j : ι) (hij : i ≠ j) {u : ℝ}
    (hu : 0 < u) (hi : 0 < w i) (hj : 0 < w j) :
    shiftSum w {i,j} 0 u =
    Real.log (ratio2 (widthRatio {i,j} w u) (centralScale {i,j} w u)) :=
  two_exact w i j hij hu hi hj

-- exactThree
example [DecidableEq ι] (w : ι → ℝ) (i j l : ι) (hij : i ≠ j) (hil : i ≠ l) (hjl : j ≠ l)
    {u : ℝ} (hu : 0 < u) (hi : 0 < w i) (hj : 0 < w j) (hl : 0 < w l) :
    shiftSum w {i,j,l} 0 u =
    Real.log (ratio3 (widthRatio {i,j,l} w u) (centralScale {i,j,l} w u)
      (widthMean {i,j,l} w)) :=
  three_exact w i j l hij hil hjl hu hi hj hl

end Stronger

section Accuracy
variable {n : ℕ} {σ : Fin n → Type*} [∀ i, Fintype (σ i)]
variable {τ : Type*} [Fintype τ] (P : FiniteLaw σ τ) (a : Node (Fin n)) (b : Bool)

-- signed
example : (averageRange b P a).1 ≤ meanAtom P a ∧ meanAtom P a ≤ (averageRange b P a).2 :=
  moment_average b P a

-- endpoints
example : (averageRange b P a).2 < 0 → meanAtom P a < 0 :=
  (moment_sign b P a).2.1

-- zero
example : (averageRange b P a).1 = 0 → (averageRange b P a).2 = 0 → meanAtom P a = 0 :=
  (moment_sign b P a).2.2

-- tail
example {x : ℝ} (h : 0 ≤ x) (hu : x < 1) :
    halfError n x ≤ x^(2*n+1)/((2*(n:ℝ)+1)*(1-x^2)) :=
  (odd_error n h hu).2.1

-- relative
example {θ L W : ℝ} (h : logBand 5 θ L W) (hp : 0 < θ) :
    |(L+(L+W))/2-θ|/θ ≤ 4/1000000 :=
  ppm_guarantee h hp

-- exactWidth
example : 1/100 < certificateAtTwo 1 := one_term

-- short
example : 4/1000000 < certificateAtTwo 4 := four_terms

-- positiveMean
example {α : Type*} (s : Finset α) (hn : 0 < n)
    (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) (e : α → ℕ) (h : α → ℝ)
    (hh : ∀ i ∈ s, 1 ≤ h i ∧ h i ≤ 2) :
    logBand n (∑ i ∈ s, w i*Real.log (2^(e i)*h i))
      (∑ i ∈ s, w i*logStart n (e i) (h i)) (∑ i ∈ s, w i*logWidth n (e i) (h i)) :=
  weighted_log s hn w hw e h hh

end Accuracy

-- emptyAxis
example {k : ℕ} (hk : 0 < k) {C u μ v m : ℝ} (hC : 0 < C) (hu : 0 < u)
    (hμ : 0 < μ) (hv : 0 < v) (hm : 0 ≤ m) :
    (k = 1 → 5*m = 9*v^2) → m ≤ 3*v^2 →
    min (min (C/u^k) (upperFour k C u μ v m)) (upperTwo k C u μ v) =
      min (C/u^k) (upperFour k C u μ v m) :=
  two_redundant hk hC hu hμ hv hm

-- absent
example {ι : Type*} [Fintype ι] {p : Finset ι → ℝ} (hp : ∑ i, p i = 1) (h0 : ∀ i, 0 ≤ p i) :
    0 < p univ → ∀ a : Node ι,
      atoms (exclusions p) a = 0 ↔ ∃ i ∈ gaps a, p i = 0 :=
  component_zero hp h0

-- zeroScale
example {c : ℝ} (k : ℕ) :
    0 < c → ∃! d : ℝ, 0 < d ∧ comparison k c d = 0 :=
  unique_threshold k
