import PairOrder
import TargetChain

/- Counterexamples on the exact finite outcomes used in the mask
   comparisons. These do not assert independence of any recording. -/
set_option autoImplicit false
open PidDecision Finset
open scoped Classical
noncomputable section

namespace PidOrder

def fair : Law Bool where
  p _ := 1/2
  nonneg _ := by norm_num
  total := by norm_num [Fintype.sum_bool]

def allHere : Law Mask where
  p m := if m = (true,true) then 1 else 0
  nonneg _ := by split <;> norm_num
  total := by simp

def together : Law Mask where
  p m := if m.1 = m.2 then 1/2 else 0
  nonneg _ := by split <;> norm_num
  total := by norm_num [Fintype.sum_prod_type, Fintype.sum_bool]

theorem fair_information : mi fair id id = Real.log 2 := by
  simp only [mi, joint, weight, sum_filter, Fintype.sum_bool]
  norm_num [fair]
  ring

theorem always_copies :
    saving fair id allHere id id = 0 ∧ mi fair id (both id id) = Real.log 2 := by
  have hd : cmi fair id id id = 0 := deterministic fair id id id id (fun _ _ => rfl)
  have hg := (conditional_gain fair id id id).2.1
  constructor
  · rw [mask_gain, hd]; norm_num [allHere]
  · rw [fair_information, hd] at hg
    exact (sub_eq_zero.mp hg.symm)

theorem tied_masks :
    weight together Prod.fst true = 1/2 ∧ weight together Prod.snd true = 1/2 ∧
    ¬separate together ∧ saving fair id together id id = 0 := by
  have h1 : weight together Prod.fst true = 1/2 := by
    norm_num [weight, together, sum_filter, Fintype.sum_prod_type, Fintype.sum_bool]
  have h2 : weight together Prod.snd true = 1/2 := by
    norm_num [weight, together, sum_filter, Fintype.sum_prod_type, Fintype.sum_bool]
  refine ⟨h1, h2, ?_, ?_⟩
  · intro h
    have e := h true true
    rw [h1,h2] at e
    norm_num [together] at e
  · rw [mask_gain, deterministic fair id id id id (fun _ _ => rfl)]
    norm_num [together]

theorem independent_masks :
    saving fair id (independent fair fair) id id = (1/4) * Real.log 2 := by
  rw [mask_gain, deterministic fair id id id id (fun _ _ => rfl), fair_information]
  norm_num [independent, fair]

def constantGuess (y : Bool) : ℝ := if y then 1 else 0

/-- Without support, total division at zero gives a false negative
    expression for KL. Such a prediction has infinite true loss. -/
theorem excluded_prediction :
    distribution fair.p ∧ distribution constantGuess ∧
    ¬(∀ y, 0 < fair.p y → 0 < constantGuess y) ∧ kl fair.p constantGuess < 0 := by
  refine ⟨⟨fair.nonneg, fair.total⟩, ?_, ?_, ?_⟩
  · constructor
    · intro y; cases y <;> norm_num [constantGuess]
    · simp [constantGuess]
  · intro h
    have e := h false (by norm_num [fair])
    simp [constantGuess] at e
  · have hh := Real.log_pos (show (1:ℝ) < 2 by norm_num)
    norm_num [kl, fair, constantGuess, Fintype.sum_bool, Real.log_div]
    linarith

def pairBits (i : Bool) (x : Bool × Bool) : Bool := if i then x.2 else x.1

def xorTarget (x : Bool × Bool) := xor x.1 x.2

theorem xor_low :
    let P := independent fair fair
    let k := (false,false)
    pool P pairBits low k = 3/4 ∧ poolTarget P xorTarget pairBits low k = 1/4 ∧
    weight P xorTarget false = 1/2 ∧
    pool P pairBits high k = 1/4 ∧ poolTarget P xorTarget pairBits high k = 1/4 := by
  simp only [pool, poolTarget, weight, sum_filter, Fintype.sum_prod_type, Fintype.sum_bool]
  norm_num [sameGroup, pairBits, low, high, picked, xorTarget, independent, fair]

theorem xor_ratio :
    let P := independent fair fair
    let k := (false,false)
    let ratio := fun a => poolTarget P xorTarget pairBits a k /
      (pool P pairBits a k * weight P xorTarget false)
    ratio low = 2/3 ∧ ratio high = 2 ∧ ratio low ≠ ratio high := by
  obtain ⟨hl, ht, hy, hh, hv⟩ := xor_low
  norm_num [hl, ht, hy, hh, hv]

def reveal (k : Bool) : Mask := (false,k)

/-- This outcome-dependent mask already reveals the target. -/
theorem reveal_target :
    risk fair id reveal - risk fair id (both reveal id) = 0 ∧
    weight fair reveal (false,true) * mi fair id id > 0 := by
  refine ⟨?_, ?_⟩
  · rw [additional_gain, deterministic fair id reveal id Prod.snd (fun _ _ => rfl)]
  · rw [fair_information]
    apply mul_pos _ (Real.log_pos (by norm_num))
    exact weight_pos fair reveal true (by norm_num [fair])


/-- Conditioning can remove all the information in the second copy.
    Keeping its unconditional information would count the bit twice. -/
theorem repeated_target :
    mi fair (both id id) id = Real.log 2 ∧
    mi fair id id + mi fair id id ≠ mi fair (both id id) id := by
  have he : mi fair (both id id) id = Real.log 2 := by
    simp only [mi, joint, weight, sum_filter, Fintype.sum_bool]
    norm_num [fair, both]
    ring
  have hp := Real.log_pos (show (1:ℝ) < 2 by norm_num)
  exact ⟨he, by rw [he, fair_information]; linarith⟩

/-- An unused symbol is legal. The total is evaluated only on the support. -/
theorem unused_symbol :
    weight fair (fun _ => false) true = 0 ∧
    posterior fair id (fun _ => false) true = weight fair id ∧
    risk fair id (fun _ => false) = surprise (weight fair id) := by
  have he : weight fair (fun _ => false) true = 0 := by simp [weight]
  refine ⟨he, ?_, constant_risk fair id false⟩
  ext y
  simp [posterior, he]

end PidOrder
