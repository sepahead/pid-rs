import BoundaryModel
import ReadoutModel
import MixModel

set_option autoImplicit false

namespace Application
open ExportCheck

/-- The extra field may use both inputs, even when two inputs give the same request. -/
def report (g : Nat → Nat → Nat) (s : State limited) : Field → Nat
  | .label => g s.u s.v
  | i => fields (fun _ => 0) s i

def stored (u v : Nat) := code (level u v)

abbrev Samples := List (Nat × Nat)

def inTable (rows : Samples) (u v : Nat) : Prop := (u,v) ∈ rows

/-- This particular evaluation never reads a fifth field from a user. -/
def received (u v w q : Nat) : Field → Nat
  | .first => u
  | .second => v
  | .west => w
  | .request => q
  | .label => 0

def possible (rows : Samples) (u w q : Nat) : Bool :=
  rows.any fun p => (w == p.2 || u == p.1) && q == level p.1 p.2

def available (rows : Samples) (u v w : Nat) : Bool :=
  v == w && rows.contains (u,v)

def decode (rows : Samples) (u v w q : Nat) : Option Nat :=
  selectAnswer q (level u v) (possible rows u w q) (available rows u v w)

open Readout Label

def classify (i j h : Nat) (p q : Int) : Label :=
  let z := i*p + j*q
  if z > (h : Int) then pos else if z < -(h : Int) then neg else idle

abbrev Setting := Nat × Nat × Nat

def grid : List Setting := (0,0,0) ::
  ((List.range 5).flatMap fun i =>
   (List.range 5).flatMap fun j =>
     if Nat.gcd i j = 1 then
       (List.range (6 * max i j + 1)).map fun h => (i,j,h)
     else [])

def constant (k : Setting) : Bool :=
  classify k.1 k.2.1 k.2.2 (-1) 0 == classify k.1 k.2.1 k.2.2 1 0

open Price Case

/-- Costs at (1,22,1), (15,1,5), (1,1,1) before taking an average.
    x weights the test without gaps. y weights each test with a gap. -/
def combined (g : Rule) (x y : Nat) :=
  x * g clean 1 22 1 + y * (g drop 15 1 5 + g mask 1 1 1)

end Application
