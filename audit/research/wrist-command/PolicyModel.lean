import ProjectionModel

/- Simpler policies when rejection is permitted or missing fields are visible. -/
set_option autoImplicit false
namespace ExportCheck

def Fits {D : Domain} (s : State D) (a : Group) (r : Field → Nat) : Prop :=
  ∀ i, kept a i → r i = fields (fun _ => 0) s i

def CheckRow (r : Field → Nat) : Prop :=
  r .request = level (r .first) (r .second)

def Erased {D : Domain} (s : State D) (a : Group) (r : Field → Option Nat) : Prop :=
  ∀ i, (kept a i → r i = some (fields (fun _ => 0) s i)) ∧
       (r i = none ∨ r i = some (fields (fun _ => 0) s i))

def fill (r : Field → Option Nat) : Option Nat :=
  match r .request with
  | some q => some q
  | none => do pure (level (← r .first) (← r .second))

end ExportCheck
