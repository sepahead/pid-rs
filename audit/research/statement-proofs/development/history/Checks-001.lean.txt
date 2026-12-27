import MaskChecks

/- Test the hypotheses and conclusions as applied to arbitrary laws,
   then test the concrete witnesses. -/
set_option autoImplicit false
open PidDecision Finset PidOrder FaultTolerantInformation
open scoped Classical

section Components
variable {n : ℕ} {σ : Fin n → Type*} [∀ i, Fintype (σ i)]
variable {τ υ : Type*} [Fintype τ] [Fintype υ] (P : FiniteLaw σ τ)
variable (z : Row σ τ) (a : Node (Fin n)) (Q : FiniteLaw σ υ) (L : FiniteLaw σ (τ × υ))

-- difference
example : 0 < P.mass z →
    localNet P z a = positivePart P z a - negativePart P z a := difference P z a

-- cost
example (f : ℕ) (hf : f < n) :
    information P - cumulative P (threshold f hf) =
      ∑ b with ¬b ≤ threshold f hf, (meanPositive P b - meanNegative P b) :=
  component_cost P f hf

-- reconstruction
example : 0 < n → ∑ b, (meanPositive P b - meanNegative P b) = information P :=
  full_sum P

-- sources
example : sourceMass P = sourceMass Q →
    (∑ x, P.mass x * positivePart P x a) = (∑ x, Q.mass x * positivePart Q x a) ∧
    meanPositive P a = meanPositive Q a :=
  same_sources P a Q

-- conditional
example (s : ∀ i, σ i) (t : τ) (u : υ) : 0 < L.mass (s,t,u) →
    localNet L (s,t,u) a =
      localNet (firstLaw L) (s,t) a + localNet (given L t) (s,u) a :=
  chain_local L a s t u

-- chain
example : meanAtom L a = meanAtom (firstLaw L) a +
    ∑ t with 0 < prior L t, prior L t * meanAtom (given L t) a := PidOrder.chain L a

end Components

section Availability
variable {ι : Type*} [Fintype ι] {σ : ι → Type*}
variable {K : Type*} [Fintype K] {Y : Type*}
variable (P : Law K) (T : K → Y) (X : ∀ i, K → σ i)
variable {M : Type*} [Fintype M] (W : Law M) (f g : M → Finset ι)

-- subset
example (m : Finset ι) :
    mi P T (readings X m) = ∑ a with acceptsSet a m, atoms (shared P T X) a :=
  subset_sum P T X m

-- total
example : totalValue P T X W f = ∑ a, coverage W f a * atoms (shared P T X) a :=
  total_atoms P T X W f

-- increment
example : (∀ m, f m ⊆ g m) → increment P T X W f g =
    ∑ a, additional W f g a * atoms (shared P T X) a :=
  incremental_atoms P T X W f g

-- removal
example (i : ι) : increment P T X W (fun m => (g m).erase i) g =
    ∑ a, (∑ m with acceptsSet a (g m) ∧ ¬acceptsSet a ((g m).erase i), W.p m) *
      atoms (shared P T X) a := one_more P T X W g i

variable {ρ : Bool → Type*} (Z : ∀ i, K → ρ i) (U : Law Mask)

-- pool
example (k : K) :
    pool P Z low k = eitherMass P (Z false) (Z true) k ∧
    poolTarget P T Z low k = eitherTarget P T (Z false) (Z true) k :=
  pair_pool P T Z k

-- pair
example : saving P T U (Z false) (Z true) =
    U.p (false,true) * atoms (shared P T Z) low +
    (U.p (false,true) + U.p (true,true)) * atoms (shared P T Z) right +
    U.p (true,true) * atoms (shared P T Z) high := pair_increment P T Z U

-- separate
example : separate U → saving P T U (Z false) (Z true) =
    weight U Prod.snd true * ((1 - weight U Prod.fst true) * atoms (shared P T Z) low +
      atoms (shared P T Z) right + weight U Prod.fst true * atoms (shared P T Z) high) :=
  pair_separate P T Z U

end Availability

-- copies
example : saving fair id allHere id id = 0 ∧ mi fair id (both id id) = Real.log 2 :=
  always_copies

-- support
example : distribution fair.p ∧ distribution constantGuess ∧
    ¬(∀ y, 0 < fair.p y → 0 < constantGuess y) ∧ kl fair.p constantGuess < 0 :=
  excluded_prediction

-- reveal
example : risk fair id reveal - risk fair id (both reveal id) = 0 ∧
    weight fair reveal (false,true) * mi fair id id > 0 := reveal_target

-- unused
example : weight fair (fun _ => false) true = 0 ∧
    posterior fair id (fun _ => false) true = weight fair id ∧
    risk fair id (fun _ => false) = surprise (weight fair id) := unused_symbol
