import Std

/- A field in a kept set is exact. Each other field can take any value.
   A state can itself be a subtype, for example the set of possible input pairs.
   Validity here means unique target among all explanations of an attainable row. -/
set_option autoImplicit false
namespace ExportCheck

def UniqueTarget {S I V G T : Type} (read : S → I → V) (target : S → T)
    (keep : G → I → Prop) : Prop :=
  ∀ (s t : S) (a b : G) (row : I → V),
    (∀ i, keep a i → row i = read s i) →
    (∀ i, keep b i → row i = read t i) → target s = target t

def Intersections {S I V G T : Type} (read : S → I → V) (target : S → T)
    (keep : G → I → Prop) : Prop :=
  ∀ (s t : S) (a b : G),
    (∀ i, keep a i → keep b i → read s i = read t i) → target s = target t

/-- Integer upper bound for a free update, measured in microvolts above rest.
    It is an assumption about the update, not a definition of a NEST cell. -/
def step (m : Nat) : Nat := (991 * m + 999) / 1000 + 841

def upper : Nat → Nat
  | 0 => 0
  | n + 1 => step (upper n)

/-- After a reset at a, allow at least 20 skipped grid steps before charging.
    A spike at b must reach threshold after n active updates. -/
def Refires (a b : Nat) : Prop :=
  ∃ (n : Nat) (m : Nat → Nat), a + 20 + n ≤ b ∧ m 0 = 0 ∧
    (∀ i, i < n → m (i+1) ≤ step (m i)) ∧ 15000 ≤ m n

inductive Group where
  | east | drive | request | journal
inductive Field where
  | first | second | west | request | label

def kept : Group → Field → Prop
  | .east, .first | .east, .second | .drive, .second | .drive, .west
  | .request, .request | .journal, .label => False
  | _, _ => True

abbrev Domain := Nat → Nat → Prop
def broad (u v : Nat) := u ≤ 50 ∧ v ≤ 10
def limited (u v : Nat) := u ≤ 50 ∧ u % 10 ≤ 5 ∧ v ≤ 5

structure State (D : Domain) where
  u : Nat
  v : Nat
  valid : D u v

def level (u v : Nat) := min 100 (50 + 10*v - u)
def command {D : Domain} (s : State D) := level s.u s.v

def fields {D : Domain} (f : Nat → Nat) (s : State D) : Field → Nat
  | .first => s.u
  | .second | .west => s.v
  | .request => command s
  | .label => f (command s)

def Recovers (D : Domain) (f : Nat → Nat) : Prop :=
  UniqueTarget (fields (D := D) f) command kept

def TestBoth (D : Domain) (f : Nat → Nat) : Prop :=
  ∀ s t : State D, (s.u = t.u ∨ s.v = t.v) →
    f (command s) = f (command t) → command s = command t

/-- Number the possible shifted commands from zero. Use only on the limited domain. -/
def index (q : Nat) := q - 4 * ((q + 9) / 10)
def code (q : Nat) := index q % 31
def input (i : Nat) := 10 * (i / 6) + i % 6
def reserve (q : Nat) := if q = 100 then 51 else q % 51

end ExportCheck
