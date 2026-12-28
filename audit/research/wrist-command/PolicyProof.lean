import PolicyModel

set_option autoImplicit false
namespace ExportCheck

theorem unchanged {D : Domain} (s : State D) :
    CheckRow (fields (fun _ => 0) s) := by
  rfl

theorem accepted {D : Domain} (s : State D) (a : Group) (r : Field → Nat)
    (h : Fits s a r) (ok : CheckRow r) : r .request = command s := by
  cases a with
  | request =>
    have u := h .first trivial
    have v := h .second trivial
    unfold CheckRow at ok
    rw [u, v] at ok
    exact ok
  | east | drive | journal => exact h .request trivial

theorem erasure {D : Domain} (s : State D) (a : Group) (r : Field → Option Nat)
    (h : Erased s a r) : fill r = some (command s) := by
  cases a with
  | request =>
    have u := (h .first).1 trivial
    have v := (h .second).1 trivial
    rcases (h .request).2 with missing | present
    · rw [fill, missing, u, v]
      rfl
    · rw [fill, present]
      rfl
  | east | drive | journal =>
    rw [fill, (h .request).1 trivial]
    rfl

theorem jointError : ∃ (s : State limited) (r : Field → Nat),
    r .west = s.v ∧ CheckRow r ∧ r .request ≠ command s := by
  let s : State limited := ⟨0, 0, by unfold limited; decide⟩
  let t : State limited := ⟨1, 0, by unfold limited; decide⟩
  exact ⟨s, fields (fun _ => 0) t, rfl, unchanged t, by change 49 ≠ 50; decide⟩

end ExportCheck
