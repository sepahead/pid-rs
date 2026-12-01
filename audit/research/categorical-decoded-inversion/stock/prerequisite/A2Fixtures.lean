prelude
import A2Model
import A1Fixtures
namespace A2.Examples
open D1Whole (Table)
open CountedEvent.Fixtures (key)
def copy : Table := [(1,key "0" "0" "0" "0"),(1,key "1" "1" "1" "1")]
def values (rs : Table) : Option (List Rat) :=
  (read108 (D1Whole.emit rs)).map (fun xs => xs.map (fun x => x.2.2.2))
def projected (rs : Table) (j : Nat) : Option Rat := do
  let xs ← values rs
  xs[j]?
def zeroAt (j : Node) : Vec := fun i => if i = j then 0 else 2
end A2.Examples
