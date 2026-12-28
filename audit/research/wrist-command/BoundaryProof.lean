import BoundaryModel
import PolicyProof
import ProjectionProof

set_option autoImplicit false
namespace ExportCheck

theorem answerSet (D : Domain) (r : Field → Nat) (absent : r .label = 0) (q : Nat) :
    Supplies D r q ↔
      (Sent D r ∧ r .request = q) ∨
      (Calculable D r ∧ level (r .first) (r .second) = q) := by
  constructor
  · rintro ⟨s,a,h,rfl⟩
    cases a with
    | east =>
      exact Or.inl ⟨⟨s, Or.inl (h .west trivial), h .request trivial⟩, h .request trivial⟩
    | drive | journal =>
      exact Or.inl ⟨⟨s, Or.inr (h .first trivial), h .request trivial⟩, h .request trivial⟩
    | request =>
      have x : r .first = s.u := h .first trivial
      have y : r .second = s.v := h .second trivial
      have z : r .west = s.v := h .west trivial
      exact Or.inr ⟨⟨y.trans z.symm, by rw [x,y]; exact s.valid⟩, by rw [x,y]; rfl⟩
  · rintro (⟨⟨s,hw|hu,hr⟩,hq⟩|⟨⟨he,hv⟩,hq⟩)
    · refine ⟨s,.east,?_,hr.symm.trans hq⟩
      intro i
      cases i <;> simp [kept, fields, hw, hr, absent]
    · refine ⟨s,.drive,?_,hr.symm.trans hq⟩
      intro i
      cases i <;> simp [kept, fields, hu, hr, absent]
    · refine ⟨⟨r .first,r .second,hv⟩,.request,?_,hq⟩
      intro i
      cases i <;> simp [kept, fields, he, absent]

theorem partialRecovery (D : Domain) (r : Field → Nat) (absent : r .label = 0)
    (sent eligible : Bool) (hs : sent = true ↔ Sent D r) (hc : eligible = true ↔ Calculable D r)
    (q : Nat) :
    selectAnswer (r .request) (level (r .first) (r .second)) sent eligible = some q ↔
    OnlyAnswer D r q := by
  unfold OnlyAnswer
  simp only [answerSet D r absent, ← hs, ← hc]
  constructor
  · intro h
    cases sent <;> cases eligible <;> simp [selectAnswer] at h ⊢ <;> grind
  · rintro ⟨someQ, unique⟩
    have left (h : sent = true) : r .request = q := unique _ (.inl ⟨h, rfl⟩)
    have right (h : eligible = true) : level (r .first) (r .second) = q :=
      unique _ (.inr ⟨h, rfl⟩)
    cases sent <;> cases eligible <;> simp [selectAnswer] at someQ left right ⊢ <;> grind

theorem differentCopies {D : Domain} (s : State D) (a : Group) (r : Field → Nat)
    (h : Fits s a r) (ok : CheckRow r ∨ r .second ≠ r .west) : r .request = command s := by
  rcases ok with agrees | distinct
  · exact accepted s a r h agrees
  cases a with
  | request =>
    have same : r .second = r .west := (h .second trivial).trans (h .west trivial).symm
    exact False.elim (distinct same)
  | east | drive | journal => exact h .request trivial

theorem twoInputUpper : (∀ u v : Nat, residue u v < 51) ∧ TwoInput residue := by
  refine ⟨fun _ _ => Nat.mod_lt _ (by decide), ?_⟩
  unfold TwoInput
  rw [survivors]
  intro s t a b same
  have hu := same .first
  have hv := same .second
  have hw := same .west
  have hr := same .request
  have hc := same .label
  have agree (u : s.u = t.u) (v : s.v = t.v) : command s = command t := by
    simp [command, u, v]
  have latin (fixed : s.u = t.u ∨ s.v = t.v)
      (equal : residue s.u s.v = residue t.u t.v) : command s = command t := by
    obtain ⟨x,y⟩ := s.valid
    obtain ⟨u,v⟩ := t.valid
    unfold residue at equal
    apply agree <;> omega
  cases a <;> cases b <;> simp only [kept, flexible, fields] at hu hv hw hr hc <;> grind

theorem twoInputLower (g : Nat → Nat → Nat) (h : TwoInput g) :
    ∀ i j : Fin 51, g i.val 0 = g j.val 0 → i = j := by
  unfold TwoInput at h
  rw [survivors] at h
  intro i j he
  let s : State broad := ⟨i.val,0,by unfold broad; omega⟩
  let t : State broad := ⟨j.val,0,by unfold broad; omega⟩
  have eq : command s = command t := by
    apply h s t .east .request
    intro k
    cases k <;> simp [kept, flexible, fields, s, t, he]
  change level i.val 0 = level j.val 0 at eq
  unfold level at eq
  apply Fin.ext
  omega

theorem moreThanCommand : ¬ ∃ f : Nat → Nat, ∀ s : State broad, residue s.u s.v = f (command s) := by
  rintro ⟨f,h⟩
  have s : 5 = f 100 := h ⟨0,5,by unfold broad; decide⟩
  have t : 6 = f 100 := h ⟨0,6,by unfold broad; decide⟩
  omega

theorem attainableEnvelope : upper 20 = 15466 ∧ Refires 0 40 := by
  have k : upper 20 = 15466 := by decide
  exact ⟨k,20,upper,by decide,rfl,fun _ _ => Nat.le_refl _,by omega⟩

end ExportCheck
