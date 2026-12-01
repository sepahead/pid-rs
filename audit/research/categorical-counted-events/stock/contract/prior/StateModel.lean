prelude
import Proof
import Init.Omega

namespace D1Array

abbrev Bytes := List UInt8

structure Field (α : Type) where
  emit : α → Bytes
  read : Bytes → Option (α × Bytes)
  allowed : α → Prop

def Exact {α : Type} (f : Field α) : Prop :=
  ∀ w x r, f.read w = some (x, r) ↔ f.allowed x ∧ w = f.emit x ++ r

def All {α : Type} (f : Field α) (xs : List α) : Prop :=
  ∀ x ∈ xs, f.allowed x

def putTail {α : Type} (f : Field α) : List α → Bytes
  | [] => [93]
  | a :: as => 44 :: (f.emit a ++ putTail f as)

def put {α : Type} (f : Field α) : List α → Bytes
  | [] => [91, 93]
  | a :: as => 91 :: (f.emit a ++ putTail f as)

def readTail {α : Type} (f : Field α) : Nat → Bytes → Option (List α × Bytes)
  | 0, [] => none
  | 0, d :: w => if d = 93 then some ([], w) else none
  | _ + 1, [] => none
  | n + 1, d :: w =>
      if d = 93 then some ([], w)
      else if d = 44 then
        match f.read w with
        | none => none
        | some (a, wa) =>
          match readTail f n wa with
          | none => none
          | some (as, r) => some (a :: as, r)
      else none

def read {α : Type} (f : Field α) : Nat → Bytes → Option (List α × Bytes)
  | 0, _ => none
  | _ + 1, [] => none
  | n + 1, d :: w =>
      if d = 91 then
        match f.read w with
        | none => none
        | some (a, wa) =>
          match readTail f n wa with
          | none => none
          | some (as, r) => some (a :: as, r)
      else none

def token : Field Bytes where
  emit := D1Token.emit
  read := D1Token.read
  allowed := D1Token.Admissible

def size (ts : List Bytes) : Nat := (ts.map List.length).sum

end D1Array
