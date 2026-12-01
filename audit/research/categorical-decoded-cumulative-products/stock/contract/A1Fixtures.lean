prelude
import A1Model
import EventFixtures

namespace A1.Examples
open D1Whole (Bytes Key Table)
open CountedEvent.Fixtures (key)

def uneven : Table := [(2,key "0" "0" "0" "0"),(1,key "0" "1" "0" "0")]
def revealing : Table := [(2,key "0" "0" "0" "0"),(1,key "0" "1" "0" "1")]
def replicated : Table := [(4,key "0" "0" "0" "0"),(2,key "0" "1" "0" "0")]
def negative : Table := [(1,key "1" "0" "1" "1"),(1,key "1" "1" "0" "1"),(1,key "1" "1" "1" "0")]
def degenerate : Table := [(3,key "a.a" "y" "k" "t")]
def measured (rs : Table) (c : Part) (i : Nat) : Option Ratio :=
  readCumulative (D1Whole.emit rs) c i

def ratioIs (q : Option Ratio) (n d : Nat) : Bool :=
  match q with
  | some a => a.1 > 0 && a.2 > 0 && a.1 * d == n * a.2
  | none => false

def serialAt (rs : Table) (k : Nat) : Option Coordinate := do
  let vals ← read54 (D1Whole.emit rs)
  vals[k]?
end A1.Examples
