prelude
import WholeProof
import Init.Data.List.Lemmas
import Init.Data.Nat.Bitwise.Basic

namespace CountedEvent

open D1Whole (Key Row Table State Bytes)

inductive Axis where
  | first | second | third
  deriving DecidableEq, Repr

inductive Mask where
  | s1 | s2 | s12 | s3 | s13 | s23 | s123
  deriving DecidableEq, Repr

def columns : Mask → List Axis
  | .s1 => [.first]
  | .s2 => [.second]
  | .s12 => [.first,.second]
  | .s3 => [.third]
  | .s13 => [.first,.third]
  | .s23 => [.second,.third]
  | .s123 => [.first,.second,.third]

def code : Mask → Nat
  | .s1 => 1
  | .s2 => 2
  | .s12 => 3
  | .s3 => 4
  | .s13 => 5
  | .s23 => 6
  | .s123 => 7

def incomparable (a b : Mask) : Prop :=
  (code a &&& code b) ≠ code a ∧ (code a &&& code b) ≠ code b

instance (a b : Mask) : Decidable (incomparable a b) :=
  inferInstanceAs (Decidable ((code a &&& code b) ≠ code a ∧ (code a &&& code b) ≠ code b))

def coordinate (key : Key) : Axis → State
  | .first => key.1
  | .second => key.2.1
  | .third => key.2.2.1

def label (key : Key) : State := key.2.2.2

def requirement (mask : Mask) (z x : Key) : Prop :=
  ∀ a ∈ columns mask, coordinate z a = coordinate x a

def sourceEvent (ms : List Mask) (z x : Key) : Prop :=
  ∃ m ∈ ms, requirement m z x

def pattern (z x : Key) : Nat :=
  (if z.1 = x.1 then 1 else 0) +
  (if z.2.1 = x.2.1 then 2 else 0) +
  (if z.2.2.1 = x.2.2.1 then 4 else 0)

def matchMask (m : Mask) (z x : Key) : Bool := (pattern z x &&& code m) == code m
def matchOne (ms : List Mask) (z x : Key) : Bool := ms.any fun m => matchMask m z x
def matchTarget (z x : Key) : Bool := decide (label z = label x)
def matchBoth (ms : List Mask) (z x : Key) : Bool := matchOne ms z x && matchTarget z x

def massWhere (hit : Key → Bool) : Table → Nat
  | [] => 0
  | row :: tail => (if hit row.2 then row.1 else 0) + massWhere hit tail

noncomputable def setMass (pred : Key → Prop) (rows : Table) : Nat := by
  classical
  exact ((rows.filter fun x => decide (pred x.2)).map Prod.fst).sum

structure Counts where
  n : Nat
  u : Nat
  t : Nat
  v : Nat
  deriving DecidableEq, Repr

def observe (rows : Table) (ms : List Mask) (z : Key) : Counts :=
  ⟨D1Whole.total rows, massWhere (matchOne ms z) rows, massWhere (matchTarget z) rows,
    massWhere (matchBoth ms z) rows⟩

noncomputable def mathematicalCounts (rows : Table) (ms : List Mask) (z : Key) : Counts :=
  ⟨D1Whole.total rows, setMass (sourceEvent ms z) rows,
    setMass (fun x => label z = label x) rows,
    setMass (fun x => sourceEvent ms z x ∧ label z = label x) rows⟩

-- Positions in the original certificate conventions, indexed from zero.
def registry : List (List Mask) :=
  [[.s1],[.s2],[.s12],[.s3],[.s13],[.s23],[.s123],
   [.s1,.s2],[.s1,.s3],[.s1,.s23],[.s2,.s3],[.s2,.s13],[.s12,.s3],
   [.s12,.s13],[.s12,.s23],[.s13,.s23],[.s1,.s2,.s3],[.s12,.s13,.s23]]

def readCounts (bytes : Bytes) (position : Nat) (z : Key) : Option (Table × Counts) := do
  let rows ← D1Whole.readFile bytes
  let ms ← registry[position]?
  pure (rows, observe rows ms z)

end CountedEvent
