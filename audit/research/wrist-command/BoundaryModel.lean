import PolicyModel

/- The fifth field is identically zero for partial recovery. A and B permit
   arbitrary changes on their two respective fields. Correctness is relative
   to the declared clean domain, even if it is only a list of observed pairs. -/
set_option autoImplicit false
namespace ExportCheck

def Supplies (D : Domain) (r : Field → Nat) (q : Nat) : Prop :=
  ∃ (s : State D) (a : Group), Fits s a r ∧ command s = q

def Sent (D : Domain) (r : Field → Nat) : Prop :=
  ∃ t : State D, (r .west = t.v ∨ r .first = t.u) ∧ r .request = command t

def Calculable (D : Domain) (r : Field → Nat) : Prop :=
  r .second = r .west ∧ D (r .first) (r .second)

def OnlyAnswer (D : Domain) (r : Field → Nat) (q : Nat) : Prop :=
  Supplies D r q ∧ ∀ p : Nat, Supplies D r p → p = q

def selectAnswer (received recomputed : Nat) (sent eligible : Bool) : Option Nat :=
  if sent then
    if eligible && received != recomputed then none else some received
  else if eligible then some recomputed else none

def flexible (g : Nat → Nat → Nat) (s : State broad) : Field → Nat
  | .label => g s.u s.v
  | i => fields (fun _ => 0) s i

def TwoInput (g : Nat → Nat → Nat) : Prop :=
  UniqueTarget (flexible g) command kept

def residue (u v : Nat) := (u+v) % 51

end ExportCheck
