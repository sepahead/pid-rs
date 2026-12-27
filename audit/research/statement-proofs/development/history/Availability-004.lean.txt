import Decision

/- A mask is observed before the prediction. The product distribution
   imposes independence between data and mask. The two bits of a mask
   need not be independent of each other. -/
set_option autoImplicit false
open Finset
open scoped Classical
noncomputable section

namespace PidDecision

variable {K : Type*} [Fintype K] {M : Type*} [Fintype M]
variable {Y : Type*} {O : Type*} {V : Type*}
variable (P : Law K) (W : Law M) (T : K → Y) (A : M → K → O)

def independent : Law (M × K) where
  p z := W.p z.1 * P.p z.2
  nonneg z := mul_nonneg (W.nonneg z.1) (P.nonneg z.2)
  total := by
    rw [Fintype.sum_prod_type]
    simp only [← mul_sum, P.total, mul_one, W.total]

def revealed (z : M × K) := (z.1, A z.1 z.2)

def answer (z : M × K) := T z.2

omit [Fintype K] [Fintype M] in
theorem revealed_eq (m j : M) (k l : K) :
    revealed A (j, l) = revealed A (m, k) ↔ j = m ∧ A m l = A m k := by
  simp [revealed]
  rintro rfl
  rfl

theorem selected_weight (m : M) (k : K) :
    weight (independent P W) (revealed A) (revealed A (m, k)) =
    W.p m * weight P (A m) (A m k) := by
  simp only [weight, sum_filter, Fintype.sum_prod_type, revealed_eq, independent]
  rw [sum_comm, mul_sum]
  refine sum_congr rfl ?_
  intro l _
  by_cases h : A m l = A m k <;> simp [h]

omit [Fintype M] in
theorem expand_joint (t : K → Y) (a : K → O) (o : O) (y : Y) :
    joint P t a o y = ∑ k, if a k = o ∧ t k = y then P.p k else 0 := by
  exact sum_filter _ _

theorem selected_joint (m : M) (k : K) (y : Y) :
    joint (independent P W) (answer T) (revealed A) (revealed A (m, k)) y =
    W.p m * joint P T (A m) (A m k) y := by
  simp only [expand_joint, Fintype.sum_prod_type, revealed_eq, independent, answer]
  rw [sum_comm, mul_sum]
  refine sum_congr rfl ?_
  intro l _
  by_cases h : A m l = A m k <;> by_cases ht : T l = y <;> simp [h, ht]

theorem selected_posterior (m : M) (k : K) (hm : 0 < W.p m) (hk : 0 < P.p k) (y : Y) :
    posterior (independent P W) (answer T) (revealed A) (revealed A (m, k)) y =
    posterior P T (A m) (A m k) y := by
  have ha := weight_pos P (A m) k hk
  rw [posterior, selected_weight, selected_joint, ite_eq_left (mul_pos hm ha),
    mul_div_mul_left _ _ hm.ne', posterior, ite_eq_left ha]

theorem selected_risk :
    risk (independent P W) (answer T) (revealed A) =
      ∑ m, W.p m * risk P T (A m) := by
  unfold risk loss
  rw [Fintype.sum_prod_type]
  refine sum_congr rfl ?_
  intro m _
  rw [mul_sum]
  refine sum_congr rfl ?_
  intro k _
  change (W.p m * P.p k) * _ = _
  rcases (W.nonneg m).eq_or_lt with hm | hm
  · rw [← hm, zero_mul, zero_mul, zero_mul]
  rcases (P.nonneg k).eq_or_lt with hk | hk
  · rw [← hk, mul_zero, zero_mul, zero_mul, mul_zero]
  · rw [selected_posterior P W T A m k hm hk, mul_assoc]
    rfl

abbrev Mask := Bool × Bool

variable (U : Law Mask) (X : K → O) (Z : K → V)

def firstOnly (m : Mask) (k : K) := if m.1 then some (X k) else none

def secondToo (m : Mask) (k : K) :=
  (firstOnly X m k, if m.2 then some (Z k) else none)

def saving : ℝ :=
  risk (independent P U) (answer T) (revealed (firstOnly X)) -
  risk (independent P U) (answer T) (revealed (secondToo X Z))

theorem when_absent (b : Bool) :
    risk P T (firstOnly X (b, false)) = risk P T (secondToo X Z (b, false)) := by
  apply risk_congr
  intro j k _ _
  simp [secondToo]

theorem when_second_only :
    risk P T (firstOnly X (false, true)) - risk P T (secondToo X Z (false, true)) =
      mi P T Z := by
  have h : risk P T (secondToo X Z (false, true)) = risk P T Z := by
    apply risk_congr
    intro j k _ _
    simp [secondToo, firstOnly]
  have g : risk P T (firstOnly X (false, true)) = risk P T (fun _ => ()) := by
    apply risk_congr
    intro j k _ _
    simp [firstOnly]
  rw [g, h, constant_gain]

theorem when_both :
    risk P T (firstOnly X (true, true)) - risk P T (secondToo X Z (true, true)) =
      cmi P T X Z := by
  have h : risk P T (secondToo X Z (true, true)) = risk P T (both X Z) := by
    apply risk_congr
    intro j k _ _
    simp [secondToo, firstOnly, both]
  have g : risk P T (firstOnly X (true, true)) = risk P T X := by
    apply risk_congr
    intro j k _ _
    simp [firstOnly]
  rw [g, h, additional_gain]

theorem mask_gain : saving P T U X Z =
    U.p (false, true) * mi P T Z + U.p (true, true) * cmi P T X Z := by
  unfold saving
  rw [selected_risk, selected_risk, ← sum_sub_distrib, Fintype.sum_prod_type]
  simp only [Fintype.sum_bool, ← mul_sub, when_both, when_second_only, when_absent P T X Z,
    sub_self, mul_zero, add_zero]
  exact add_comm _ _

/-- The categorical shared match at world k. Worlds satisfying both
    equalities appear only once. -/
def eitherMass (k : K) : ℝ := ∑ j with X j = X k ∨ Z j = Z k, P.p j

def eitherTarget (k : K) : ℝ :=
  ∑ j with (X j = X k ∨ Z j = Z k) ∧ T j = T k, P.p j

def redundancy : ℝ :=
  ∑ k, P.p k * Real.log (eitherTarget P T X Z k /
    (eitherMass P X Z k * weight P T (T k)))

theorem either_positive (k : K) (hk : 0 < P.p k) :
    0 < eitherMass P X Z k ∧ 0 < eitherTarget P T X Z k ∧ 0 < weight P T (T k) := by
  refine ⟨?_, ?_, weight_pos P T k hk⟩
  · exact hk.trans_le (single_le_sum (fun j _ => P.nonneg j)
      (mem_filter.mpr ⟨mem_univ _, Or.inl rfl⟩))
  · exact hk.trans_le (single_le_sum (fun j _ => P.nonneg j)
      (mem_filter.mpr ⟨mem_univ _, Or.inl rfl, rfl⟩))

/-- The two-source lower sums specify three further atoms once the
    bottom cumulative value r is chosen. -/
def uniqueTo (r : ℝ) : ℝ := mi P T X - r

def synergy (r : ℝ) : ℝ :=
  mi P T (both X Z) - r - uniqueTo P T X r - uniqueTo P T Z r

theorem two_source (r : ℝ) :
    mi P T Z = r + uniqueTo P T Z r ∧
    cmi P T X Z = uniqueTo P T Z r + synergy P T X Z r := by
  unfold synergy uniqueTo
  rw [← constant_gain P T (both X Z), ← constant_gain P T X, ← additional_gain]
  constructor <;> ring

theorem weighted_atoms (r : ℝ) : saving P T U X Z =
    U.p (false, true) * r +
    (U.p (false, true) + U.p (true, true)) * uniqueTo P T Z r +
    U.p (true, true) * synergy P T X Z r := by
  obtain ⟨h, g⟩ := two_source P T X Z r
  rw [mask_gain, h, g]
  ring

theorem mgw_gain : saving P T U X Z =
    U.p (false, true) * redundancy P T X Z +
    (U.p (false, true) + U.p (true, true)) * uniqueTo P T Z (redundancy P T X Z) +
    U.p (true, true) * synergy P T X Z (redundancy P T X Z) :=
  weighted_atoms P T U X Z _

def separate : Prop :=
  ∀ i j, U.p (i,j) = weight U Prod.fst i * weight U Prod.snd j

theorem separate_gain (r : ℝ) (h : separate U) :
    saving P T U X Z =
    weight U Prod.snd true * ((1 - weight U Prod.fst true) * r +
       uniqueTo P T Z r + weight U Prod.fst true * synergy P T X Z r) := by
  have he := (weight_dist U Prod.fst).2
  rw [Fintype.sum_bool] at he
  have hc : weight U Prod.fst false = 1 - weight U Prod.fst true := by linarith
  rw [weighted_atoms P T U X Z r, h false true, h true true, hc]
  ring

end PidDecision
