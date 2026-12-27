import FaultScore
import Availability

/- Direct applications of the stated conclusions. Each altered copy
   changes the mathematical obligation at the indicated example. -/
set_option autoImplicit false
open PidOrder FaultTolerantInformation PidDecision Finset
open scoped Classical

section Logical

variable {ι : Type*} (a b : Family ι) {σ : ι → Type*} {τ : Type*}
variable (z : Row σ τ) (d : Set (Row σ τ))

-- A4
example : before a b ↔ ∀ e, accepts b e → accepts a e := before_iff a b

-- A5
example (ha : minimal a) (hb : minimal b) (h : before a b) (g : before b a) :
    a = b := before_antisymm ha hb h g

-- A6
example (h : before a b) : matchEvent b z ⊆ matchEvent a z := event_subset h z

-- A7
example (hd : realizes z d) :
    before a b ↔ ∀ x ∈ d, x ∈ matchEvent b z → x ∈ matchEvent a z :=
  order_on_domain hd a b

end Logical

section Fault

variable {n : ℕ} {σ : Fin n → Type*} [∀ i, DecidableEq (σ i)]
variable (a : Family (Fin n)) (r s : ∀ i, σ i) (f : ℕ) (hf : f < n)

-- J1
example : mgwEvent a r s ↔ Tolerates a (disagree r s) := mgwEvent_iff_tolerates a r s

-- J2
example (hf : f < n) :
    mgwEvent (univ.powersetCard (n - f)) r s ↔ (disagree r s).card ≤ f :=
  mgwEvent_powersetCard_iff f hf r s

variable [∀ i, Fintype (σ i)] {τ : Type*} [Fintype τ] [DecidableEq τ]
variable (P : FiniteLaw σ τ) (t : τ)

-- J4
example (h : Tolerates a (disagree r s)) (hp : 0 < P.mass (s, t)) :
    P.mass (s, t) ≤ eventTargetMass P a r t / eventMass P a r :=
  forecast_valid_under_tolerated_faults P a r s t h hp

end Fault

section Value

variable {n : ℕ} {σ : Fin n → Type*} [∀ i, Fintype (σ i)] {τ : Type*} [Fintype τ]
variable (P : FiniteLaw σ τ) (a : Node (Fin n)) (z : Row σ τ)

-- J3-local
example (hp : 0 < P.mass z) :
    localNet P z a = Real.log (forecast P a.val z.1 z.2) - Real.log (marginal P z.2) :=
  local_gain P a z hp

-- J3-score
example : cumulative P a = entropy P - logLoss P a := score_identity P a

-- J3-full
example (hn : 0 < n) : cumulative P (threshold 0 hn) = information P := no_fault P hn

-- J3-cost
example (f : ℕ) (hf : f < n) :
    information P - cumulative P (threshold f hf) =
      ∑ b with ¬b ≤ threshold f hf, (∑ w, P.mass w * atoms (localNet P w) b) :=
  information_cost P f hf

end Value

section Forecast

variable {Y : Type*} [Fintype Y] (r q : Y → ℝ)

-- A1
example (hr : distribution r) (hq : distribution q) (hs : ∀ y, 0 < r y → 0 < q y) :
    0 ≤ kl r q ∧ (kl r q = 0 ↔
      (∀ y, 0 < r y → q y = r y) ∧ (∀ y, r y = 0 → q y = 0)) := gibbs r q hr hq hs

variable {K : Type*} [Fintype K] {O : Type*} [Fintype O] {V : Type*} [Fintype V]
variable (P : Law K) (T : K → Y) (A : K → O) (B : K → V)

-- G3
example (w : O → Y → ℝ) (hw : admissible P T A w) :
    loss P T A w = conditional P T A + penalty P T A w := decomposition P T A w hw

-- G3-minimum
example (w : O → Y → ℝ) (hw : admissible P T A w) :
    risk P T A ≤ loss P T A w := bayes P T A w hw

-- G4
example : cmi P T A B = conditional P T A - conditional P T (both A B) ∧
    cmi P T A B = mi P T (both A B) - mi P T A ∧ 0 ≤ cmi P T A B :=
  conditional_gain P T A B

omit [Fintype O] [Fintype Y] [Fintype V] in
-- G9
example (f : O → V) (hf : ∀ k, 0 < P.p k → B k = f (A k)) :
    cmi P T A B = 0 := deterministic P T A B f hf

omit [Fintype O] [Fintype Y] [Fintype V] in
-- J5
example (U : Law Mask) : saving P T U A B =
    U.p (false, true) * mi P T B + U.p (true, true) * cmi P T A B := mask_gain P T U A B

omit [Fintype O] [Fintype Y] [Fintype V] in
-- J5-atoms
example (U : Law Mask) (x : ℝ) : saving P T U A B =
    U.p (false, true) * x +
    (U.p (false, true) + U.p (true, true)) * uniqueTo P T B x +
    U.p (true, true) * PidDecision.synergy P T A B x := weighted_atoms P T U A B x

omit [Fintype O] [Fintype Y] [Fintype V] in
-- J5-independent
example (U : Law Mask) (x : ℝ) (hi : separate U) :
    saving P T U A B =
    weight U Prod.snd true * ((1 - weight U Prod.fst true) * x +
      uniqueTo P T B x + weight U Prod.fst true * PidDecision.synergy P T A B x) :=
  separate_gain P T U A B x hi

end Forecast
