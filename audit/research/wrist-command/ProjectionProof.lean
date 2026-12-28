import ProjectionModel

set_option autoImplicit false
namespace ExportCheck

theorem survivors {S I V G T : Type} (read : S → I → V) (target : S → T)
    (keep : G → I → Prop) :
    UniqueTarget read target keep ↔ Intersections read target keep := by
  constructor
  · intro unique s t a b agree
    classical
    apply unique s t a b (fun i => if keep a i then read s i else read t i)
    · intro i hi
      exact if_pos hi
    · intro i hi
      by_cases k : keep a i
      · exact (if_pos k).trans (agree i k hi)
      · exact if_neg k
  · intro separate s t a b row left right
    apply separate s t a b
    intro i hi hj
    exact (left i hi).symm.trans (right i hj)

private theorem stepMono {a b : Nat} (h : a ≤ b) : step a ≤ step b := by
  unfold step
  omega

private theorem grows (n : Nat) : upper n ≤ upper (n + 1) := by
  induction n with
  | zero => decide
  | succ _ ih => exact stepMono ih

theorem recharge (n : Nat) (m : Nat → Nat) (h0 : m 0 = 0)
    (hs : ∀ i, i < n → m (i+1) ≤ step (m i)) (h : 15000 ≤ m n) :
    20 ≤ n := by
  have bound : ∀ k, k ≤ n → m k ≤ upper k := by
    intro k
    induction k with
    | zero => intro _; simp [h0, upper]
    | succ k ih =>
      intro hk
      exact Nat.le_trans (hs k hk) (stepMono (ih (by omega)))
  apply Classical.byContradiction
  intro short
  have earlier : ∀ j, n ≤ j → upper n ≤ upper j := by
    intro j hj
    induction hj with
    | refl => exact Nat.le_refl _
    | step _ ih => exact Nat.le_trans ih (grows _)
  have at19 : upper 19 = 14757 := by decide
  have ha := bound n (Nat.le_refl _)
  have hb := earlier 19 (by omega)
  omega

private theorem spacing {a b : Nat} (h : Refires a b) : a + 40 ≤ b := by
  obtain ⟨n, m, time, reset, updates, fired⟩ := h
  have hp := recharge n m reset updates fired
  omega

theorem noSix (a b c d e f lo hi : Nat) (hl : lo < a) (hh : f ≤ hi)
    (hw : hi ≤ lo + 200) (p : Refires a b) (q : Refires b c)
    (r : Refires c d) (s : Refires d e) (t : Refires e f) : False := by
  have ab := spacing p
  have bc := spacing q
  have cd := spacing r
  have de := spacing s
  have ef := spacing t
  omega

theorem ordered (x y z : Nat) :
    min 100 (50 - 10*z - x + 10*y) = level (min 50 (x + 10*z)) (min 10 y) := by
  unfold level
  omega

theorem possiblePairs (u v : Nat) :
    limited u v ↔ ∃ x y z : Nat, x ≤ 5 ∧ y ≤ 5 ∧ z ≤ 10 ∧
      u = min 50 (x + 10*z) ∧ v = min 10 y := by
  unfold limited
  constructor
  · rintro ⟨hu, hx, hv⟩
    exact ⟨u % 10, v, u / 10, hx, hv, by omega, by omega, by omega⟩
  · rintro ⟨x, y, z, hx, hy, hz, rfl, rfl⟩
    by_cases h : x + 10*z < 50
    · rw [Nat.min_eq_right (by omega : x + 10*z ≤ 50)]
      omega
    · rw [Nat.min_eq_left (by omega : 50 ≤ x + 10*z)]
      omega

theorem twoTests (D : Domain) (f : Nat → Nat) :
    Recovers D f ↔ TestBoth D f := by
  unfold Recovers
  rw [survivors]
  constructor
  · intro h s t same hc
    rcases same with hu | hv
    · apply h s t .drive .request
      intro i
      cases i <;> simp [kept, fields, hu, hc]
    · apply h s t .east .request
      intro i
      cases i <;> simp [kept, fields, hv, hc]
  · intro criterion s t a b same
    have hu := same .first
    have hv := same .second
    have hw := same .west
    have hr := same .request
    have hc := same .label
    have h := criterion s t
    have inputs (u : s.u = t.u) (v : s.v = t.v) : command s = command t := by
      simp [command, u, v]
    cases a <;> cases b <;> simp only [kept, fields] at hu hv hw hr hc <;> grind

theorem ranking (s : State limited) :
    command s = 50 + 10*s.v - s.u ∧
    index (command s) = 30 + 6*s.v - (6*(s.u / 10) + s.u % 10) ∧
    index (command s) ≤ 60 ∧ input (60 - index (command s)) = 100 - command s := by
  obtain ⟨hu, hx, hv⟩ := s.valid
  have first : command s = 50 + 10*s.v - s.u := by
    unfold command level
    omega
  have ceil : (command s + 9) / 10 = 5 + s.v - s.u / 10 := by omega
  have eq : index (command s) = 30 + 6*s.v - (6*(s.u / 10) + s.u % 10) := by
    unfold index
    rw [ceil]
    omega
  refine ⟨first, eq, by omega, ?_⟩
  unfold input
  have k : (60 - index (command s)) / 6 = 5 - s.v + s.u / 10 := by omega
  omega

private theorem atMostThirty (s : State limited) : 6*(s.u / 10) + s.u % 10 ≤ 30 := by
  obtain ⟨hu, hx, _⟩ := s.valid
  by_cases he : s.u = 50 <;> omega

theorem thirtyOne : (∀ q : Nat, code q < 31) ∧ Recovers limited code := by
  refine ⟨fun q => Nat.mod_lt _ (by decide), (twoTests _ _).mpr ?_⟩
  intro s t same hc
  obtain ⟨hs, es, bs, invs⟩ := ranking s
  obtain ⟨ht, et, bt, invt⟩ := ranking t
  have us := atMostThirty s
  have ut := atMostThirty t
  have vs := s.valid.2.2
  have vt := t.valid.2.2
  unfold code at hc
  have eq : index (command s) = index (command t) := by
    rcases same with h | h
    · rw [h] at es
      omega
    · rw [h] at es
      omega
  rw [eq] at invs
  omega

private def atZero (i : Fin 31) : State limited :=
  ⟨input i.val, 0, by
    unfold limited input
    omega⟩

private theorem fromZero (i : Fin 31) : command (atZero i) = 50 - input i.val := by
  simp only [command, atZero, level]
  omega

theorem needThirtyOne (f : Nat → Nat) (h : Recovers limited f) :
    ∀ i j : Fin 31, f (50 - input i.val) = f (50 - input j.val) → i = j := by
  intro i j equal
  have same := (twoTests _ _).mp h (atZero i) (atZero j) (.inr rfl)
  rw [fromZero, fromZero] at same
  have eq := same equal
  apply Fin.ext
  unfold input at eq
  omega

theorem lowBits : Recovers limited (fun n => n % 64) ∧
    ¬ Recovers limited (fun n => n % 32) := by
  constructor
  · apply (twoTests _ _).mpr
    intro s t same hc
    have hs := (ranking s).1
    have ht := (ranking t).1
    obtain ⟨us, _, vs⟩ := s.valid
    obtain ⟨ut, _, vt⟩ := t.valid
    change command s % 64 = command t % 64 at hc
    omega
  · intro h
    have falseEq := (twoTests _ _).mp h
      ⟨0, 0, by unfold limited; decide⟩ ⟨32, 0, by unfold limited; decide⟩
      (.inr rfl) (by decide)
    exact (by decide : ¬ level 0 0 = level 32 0) falseEq

theorem fiftyTwo : (∀ q : Nat, reserve q < 52) ∧ Recovers broad reserve := by
  constructor
  · intro q
    unfold reserve
    split <;> omega
  · apply (twoTests _ _).mpr
    intro s t same hc
    obtain ⟨us, vs⟩ := s.valid
    obtain ⟨ut, vt⟩ := t.valid
    unfold reserve at hc
    unfold command level at hc ⊢
    split at hc <;> split at hc <;> omega

private def low (i : Fin 51) : State broad :=
  ⟨50 - i.val, 0, by unfold broad; omega⟩
private def high (i : Fin 51) : State broad :=
  ⟨50 - i.val, 10, by unfold broad; omega⟩

private theorem fromLow (i : Fin 51) : command (low i) = i.val := by
  simp only [command, low, level]
  omega
private theorem fromHigh (i : Fin 51) : command (high i) = 100 := by
  simp only [command, high, level]
  omega

theorem needFiftyTwo (f : Nat → Nat) (h : Recovers broad f) :
    (∀ i j : Fin 51, f i.val = f j.val → i = j) ∧ (∀ i : Fin 51, f i.val ≠ f 100) := by
  have rule := (twoTests _ _).mp h
  constructor
  · intro i j
    have e := rule (low i) (low j) (.inr rfl)
    rw [fromLow, fromLow] at e
    exact fun h' => Fin.ext (e h')
  · intro i eq
    have e := rule (low i) (high i) (.inl rfl)
    rw [fromLow, fromHigh] at e
    have := e eq
    omega

theorem outside : ¬ Recovers broad (fun n => n % 64) ∧ ¬ Recovers broad code := by
  constructor
  · intro h
    have falseEq := (twoTests _ _).mp h
      ⟨14, 0, by unfold broad; decide⟩ ⟨14, 7, by unfold broad; decide⟩
      (.inl rfl) (by decide)
    exact (by decide : ¬ level 14 0 = level 14 7) falseEq
  · intro h
    have falseEq := (twoTests _ _).mp h
      ⟨1, 0, by unfold broad; decide⟩ ⟨1, 6, by unfold broad; decide⟩
      (.inl rfl) (by decide)
    exact (by decide : ¬ level 1 0 = level 1 6) falseEq

end ExportCheck
