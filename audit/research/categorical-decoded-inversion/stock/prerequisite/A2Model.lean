prelude
import A2Rows
import A1Model
import Init.Data.Rat.Lemmas
import Init.Data.List.Range

namespace A2
abbrev Vec := Node → Rat
abbrev Weighted := List (Nat × Vec)
def flip (t : Term) : Term := (!t.1, t.2)
def factor (t : Term) (q : Vec) : Rat := if t.1 then q t.2 else (q t.2)⁻¹

def eval : Word → Vec → Rat
  | [], _ => 1
  | t :: ts, q => factor t q * eval ts q

def act (rule : Node → Word) (q : Vec) : Vec := fun i => eval (rule i) q

def takeOut (t : Term) : Word → Option Word
  | [] => none
  | b :: bs => if t = b then some bs else (takeOut t bs).map (b :: ·)

def normal : Word → Word
  | [] => []
  | t :: ts =>
    let ys := normal ts
    match takeOut (flip t) ys with
    | some rest => rest
    | none => t :: ys

def substitute (rule : Node → Word) : Word → Word
  | [] => []
  | t :: ts =>
    (if t.1 then rule t.2 else (rule t.2).map flip) ++ substitute rule ts

def weighted : Weighted → Vec
  | [], _ => 1
  | (k,q) :: xs, i => q i ^ k * weighted xs i

def localAction (w : Word) : Weighted → Rat
  | [] => 1
  | (k,q) :: xs => eval w q ^ k * localAction w xs

def asRat (a : A1.Ratio) : Rat := mkRat (a.1 : Int) a.2

def localVec (rs : D1Whole.Table) (c : A1.Part) (r : D1Whole.Row) : Vec :=
  fun i => asRat (A1.localFactor c (CountedEvent.observe rs (A1.node i) r.2))

def observationRows (base : D1Whole.Table) (c : A1.Part) (rs : D1Whole.Table) : Weighted :=
  rs.map fun r => (r.1, localVec base c r)

def cumulative (rs : D1Whole.Table) (c : A1.Part) : Vec :=
  fun i => asRat (A1.cumulative rs (A1.node i) c)

def atom (rs : D1Whole.Table) (c : A1.Part) : Vec := act mobius (cumulative rs c)

inductive Layer where | cumulative | atom deriving DecidableEq, Repr
abbrev Coordinate := Layer × A1.Part × List CountedEvent.Mask × Rat
def make (rs : D1Whole.Table) (l : Layer) (c : A1.Part) (i : Node) : Coordinate :=
  (l,c,A1.node i,match l with | .cumulative => cumulative rs c i | .atom => atom rs c i)
def layerOffset : Layer → Nat | .cumulative => 0 | .atom => 54
def locate (j : Nat) : Layer × A1.Part × Node :=
  (if j < 54 then .cumulative else .atom, A1.partAt (j%54), ⟨j%18, Nat.mod_lt _ (by decide)⟩)
def coord (rs : D1Whole.Table) (j : Nat) : Coordinate :=
  let id := locate j
  make rs id.1 id.2.1 id.2.2
def pack (rs : D1Whole.Table) : List Coordinate := (List.range 108).map (coord rs)
def read108 (w : D1Whole.Bytes) : Option (List Coordinate) := (D1Whole.readFile w).map pack
end A2
