import SymmetricModel

set_option autoImplicit false

namespace SymmetricResponse

noncomputable def slope (u : ℝ) : ℝ := (Real.log (1 + u) - Real.log (1 - u)) / 2

theorem swap (q x h : ℝ) : gap q x h = gap (1 - q) h x := by
  have he : J (x - h) = J (h - x) := by
    unfold J
    rw [show 1 + (x - h) = 1 - (h - x) by ring, show 1 - (x - h) = 1 + (h - x) by ring]
    ring
  unfold gap
  rw [he, sub_sub_cancel]
  ring

theorem slope_le {u v : ℝ} (a : -1 < u) (b : u ≤ v) (c : v < 1) :
    slope u ≤ slope v := by
  unfold slope
  have hp := Real.log_le_log (show 0 < 1 + u by linarith) (show 1 + u ≤ 1 + v by linarith)
  have hm := Real.log_le_log (show 0 < 1 - v by linarith) (show 1 - v ≤ 1 - u by linarith)
  linarith

theorem derivativeJ {x h : ℝ} (a : -1 < x - h) (b : x - h < 1) :
    HasDerivAt (fun v => J (v - h)) (slope (x - h)) x := by
  have hp : 1 + (x - h) ≠ 0 := by linarith
  have hm : 1 - (x - h) ≠ 0 := by linarith
  have hu := (hasDerivAt_id' x).sub_const h
  have hi := hu.const_add 1
  have hj := hu.const_sub 1
  have hd := ((hi.mul (hi.log hp)).add (hj.mul (hj.log hm))).div_const 2
  convert hd using 1
  · rfl
  unfold slope
  field_simp
  ring

noncomputable def increment (s z : ℝ) : ℝ :=
  2 * (1 - s) * z / ((2 - s) * (1 - z) * (1 + z))

theorem derivativeL {s x : ℝ} (b : s < 1) (c : x ∈ Set.Icc 0 s) :
    HasDerivAt (L s) (slope (x / (2 - s)) + increment s (x / (2 - s))) x := by
  have hd : 0 < 2 - s := by linarith
  have hz : 0 ≤ x / (2 - s) := div_nonneg c.1 hd.le
  have hu : x / (2 - s) < 1 := (div_lt_one hd).mpr (by linarith [c.2])
  have hp : 1 + x / (2 - s) ≠ 0 := by linarith
  have hm : 1 - x / (2 - s) ≠ 0 := by linarith
  have hi := hasDerivAt_id' x
  have hj := hi.div_const (2 - s)
  have h1 := (hi.const_add s).mul ((hj.const_add 1).log hp)
  have h2 := (hi.const_sub s).mul ((hj.const_sub 1).log hm)
  have h3 := (h1.add h2).div_const 2
  convert h3 using 1
  · rfl
  unfold slope increment
  generalize he : x / (2 - s) = z at hp hm ⊢
  have he' : z * (2 - s) = x := by rw [← he, div_mul_cancel₀ _ hd.ne']
  rw [← he']
  field_simp
  ring

theorem improve {s x : ℝ} (b : s < 1) (c : 0 < x) (d : x < s) :
    slope x < slope (x / (2 - s)) + increment s (x / (2 - s)) := by
  let z := x / (2 - s)
  have hd : 0 < 2 - s := by linarith
  have hz : 0 < z := div_pos c hd
  have he : z * (2 - s) = x := div_mul_cancel₀ _ hd.ne'
  have hu : z < x := by nlinarith
  have xp : 0 < 1 + x := by linarith
  have xm : 0 < 1 - x := by linarith
  have zp : 0 < 1 + z := by linarith
  have zm : 0 < 1 - z := by linarith
  have gt : 1 < (1 + x) * (1 - z) / ((1 - x) * (1 + z)) := by
    rw [one_lt_div (mul_pos xm zp)]
    nlinarith
  have hl := Real.log_lt_sub_one_of_pos (lt_trans zero_lt_one gt) gt.ne'
  rw [Real.log_div (mul_pos xp zm).ne' (mul_pos xm zp).ne', Real.log_mul xp.ne' zm.ne',
      Real.log_mul xm.ne' zp.ne'] at hl
  have hc : (1 + x) * (1 - z) / ((1 - x) * (1 + z)) - 1 =
      2 * (1 - s) * z / ((1 - x) * (1 + z)) := by
    field_simp
    nlinarith
  rw [hc] at hl
  have ht : 2 * (1 - s) * z / ((1 - x) * (1 + z)) ≤ 2 * increment s z := by
    unfold increment
    have hs : 0 < 1 - s := by linarith
    rw [← mul_div_assoc]
    field_simp
    nlinarith
  change slope x < slope z + increment s z
  unfold slope
  linarith

theorem strict_first {q h : ℝ} (a : 0 < q) (b : q < 1) (c : h ∈ Set.Icc 0 (1 - q)) :
    StrictMonoOn (fun x => gap q x h) (Set.Icc 0 q) := by
  have hd (x : ℝ) (p : x ∈ Set.Icc 0 q) :
      HasDerivAt (fun v => gap q v h)
        (slope (x / (2 - q)) + increment q (x / (2 - q)) - slope (x - h)) x := by
    exact ((derivativeL b p).add_const (L (1 - q) h)).sub
      (derivativeJ (by linarith [p.1, c.2]) (by linarith [p.2, c.1]))
  apply strictMonoOn_of_deriv_pos (convex_Icc 0 q)
  · exact fun x p => (hd x p).continuousAt.continuousWithinAt
  intro x p
  rw [interior_Icc] at p
  rw [(hd x ⟨p.1.le, p.2.le⟩).deriv]
  exact sub_pos.mpr (lt_of_le_of_lt (slope_le (by linarith [c.2, p.1])
    (sub_le_self x c.1) (p.2.trans b)) (improve b p.1 p.2))

theorem strict_second {q x : ℝ} (a : 0 < q) (b : q < 1) (c : x ∈ Set.Icc 0 q) :
    StrictMonoOn (gap q x) (Set.Icc 0 (1 - q)) := by
  intro h p k r lt
  rw [swap q x h, swap q x k]
  exact strict_first (by linarith : 0 < 1 - q) (by linarith) (by simpa using c) p r lt

theorem sharp {q x h : ℝ} (a : 0 < q) (b : q < 1) (c : x ∈ Set.Icc 0 q)
    (d : h ∈ Set.Icc 0 (1 - q)) :
    (0 ≤ gap q x h ∧ gap q x h ≤ gap q q (1 - q)) ∧
    (gap q x h = 0 ↔ x = 0 ∧ h = 0) ∧
    (gap q x h = gap q q (1 - q) ↔ x = q ∧ h = 1 - q) := by
  have p : (0 : ℝ) ∈ Set.Icc 0 q := ⟨le_rfl, a.le⟩
  have u : q ∈ Set.Icc 0 q := ⟨a.le, le_rfl⟩
  have r : (0 : ℝ) ∈ Set.Icc 0 (1 - q) := ⟨le_rfl, by linarith⟩
  have v : 1 - q ∈ Set.Icc 0 (1 - q) := ⟨by linarith, le_rfl⟩
  have g : gap q 0 0 = 0 := by simp [gap, J, L]
  have l : gap q 0 0 ≤ gap q x 0 := (strict_first a b r).monotoneOn p c c.1
  have m : gap q x 0 ≤ gap q x h := (strict_second a b c).monotoneOn r d d.1
  have n : gap q x h ≤ gap q q h := (strict_first a b d).monotoneOn c u c.2
  have o : gap q q h ≤ gap q q (1 - q) := (strict_second a b u).monotoneOn d v d.2
  refine ⟨⟨g ▸ l.trans m, n.trans o⟩, ⟨?_, ?_⟩, ⟨?_, ?_⟩⟩
  · intro w
    exact ⟨(strict_first a b r).injOn c p (by linarith),
           (strict_second a b c).injOn d r (by linarith)⟩
  · rintro ⟨rfl, rfl⟩
    exact g
  · intro w
    exact ⟨(strict_first a b d).injOn c u (by linarith),
           (strict_second a b u).injOn d v (by linarith)⟩
  · rintro ⟨rfl, rfl⟩
    rfl

end SymmetricResponse
