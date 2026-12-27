import LogSeries

/- Write a ratio at least one as a power of two times h. The power
   is an input with an explicit range obligation. Repeated occurrences
   of log 2 carry the same interval and the same width guarantee. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

def logOffset (h : ℝ) : ℝ := (h-1)/(h+1)

def logStart (n : ℕ) (e : ℕ) (h : ℝ) : ℝ :=
  2*halfOdd n (logOffset h) + e*(2*halfOdd n (logOffset 2))

def logWidth (n : ℕ) (e : ℕ) (h : ℝ) : ℝ :=
  2*oddCap n (logOffset h) + e*(2*oddCap n (logOffset 2))

def logBand (n : ℕ) (θ L W : ℝ) : Prop :=
  0 ≤ L ∧ L ≤ θ ∧ θ ≤ L+W ∧ W ≤ 2*widthBudget n*L

theorem single_scale {n : ℕ} (hn : 0 < n) {h : ℝ} (hl : 1 ≤ h) (hu : h ≤ 2) :
    logBand n (Real.log h) (2*halfOdd n (logOffset h)) (2*oddCap n (logOffset h)) := by
  have hp : 0 < h+1 := by linarith
  have h0 : 0 ≤ logOffset h := div_nonneg (by linarith) hp.le
  have h1 : logOffset h ≤ 1/3 := (div_le_iff₀ hp).mpr (by linarith)
  have he : (1+logOffset h)/(1-logOffset h) = h := by
    have hc : 1-logOffset h = 2/(h+1) := by unfold logOffset; field_simp; ring
    rw [hc,logOffset]
    field_simp
    ring
  obtain ⟨hb,ht,_⟩ := odd_error n h0 (by linarith)
  unfold halfError at hb ht
  rw [he] at hb ht
  have hs := lower_first h0 hn
  have hw := odd_width hn h0 h1
  unfold logBand
  refine ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem combine_band {n : ℕ} {a b L U V W t : ℝ}
    (hl : logBand n a L V) (hr : logBand n b U W) (ht : 0 ≤ t) :
    logBand n (a+t*b) (L+t*U) (V+t*W) := by
  obtain ⟨h0,h1,h2,h3⟩ := hl
  obtain ⟨k0,k1,k2,k3⟩ := hr
  exact ⟨add_nonneg h0 (mul_nonneg ht k0), add_le_add h1 (mul_le_mul_of_nonneg_left k1 ht),
    by linarith [mul_le_mul_of_nonneg_left k2 ht],
    by linarith [mul_le_mul_of_nonneg_left k3 ht]⟩

theorem log_interval {n : ℕ} (hn : 0 < n) (e : ℕ) {h : ℝ} (hl : 1 ≤ h) (hu : h ≤ 2) :
    logBand n (Real.log (2^e*h)) (logStart n e h) (logWidth n e h) := by
  have he : Real.log (2^e*h) = Real.log h + e*Real.log 2 := by
    have hp : 0 < h := by linarith
    rw [Real.log_mul (by positivity) hp.ne', Real.log_pow, add_comm]
  rw [he]
  exact combine_band (single_scale hn hl hu) (single_scale hn (by norm_num) le_rfl)
    (Nat.cast_nonneg e)

theorem weighted_log {α : Type*} (s : Finset α) {n : ℕ} (hn : 0 < n)
    (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) (e : α → ℕ) (h : α → ℝ)
    (hh : ∀ i ∈ s, 1 ≤ h i ∧ h i ≤ 2) :
    logBand n (∑ i ∈ s, w i*Real.log (2^(e i)*h i))
      (∑ i ∈ s, w i*logStart n (e i) (h i)) (∑ i ∈ s, w i*logWidth n (e i) (h i)) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [logBand]
  | @insert i t hi ih =>
    have hp := ih (fun j hj => hw j (mem_insert_of_mem hj)) (fun j hj => hh j (mem_insert_of_mem hj))
    obtain ⟨hl,hu⟩ := hh i (mem_insert_self ..)
    have he := combine_band hp (log_interval hn (e i) hl hu) (hw i (mem_insert_self ..))
    rw [sum_insert hi, sum_insert hi, sum_insert hi]
    simpa only [add_comm] using he

theorem log_relative {n : ℕ} {θ L W : ℝ} (h : logBand n θ L W) (hp : 0 < θ) :
    |(L+(L+W))/2-θ|/θ ≤ widthBudget n := by
  obtain ⟨h0,h1,h2,h3⟩ := h
  have he : 0 < L := by
    rcases h0.eq_or_lt with hn | hn
    · rw [← hn] at h2 h3
      linarith
    exact hn
  apply midpoint_relative he h1 h2
  rw [div_le_iff₀ (by positivity)]
  linarith

end PidOrder
