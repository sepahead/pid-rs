prelude
import EventProof
import Init.Data.Nat.Lemmas
import Init.Data.List.Range

namespace A1
open D1Whole (Key Row Table Bytes)
open CountedEvent (Counts Mask)

inductive Part where
  | informative | misinformative | net
  deriving DecidableEq, Repr

abbrev Ratio := Nat × Nat
abbrev Entry := Row × Counts
abbrev Coordinate := Part × List Mask × Ratio

def positive (x : Ratio) : Prop := 0 < x.1 ∧ 0 < x.2
def sameRatio (x y : Ratio) : Prop := x.1 * y.2 = y.1 * x.2
def mul (x y : Ratio) : Ratio := (x.1 * y.1, x.2 * y.2)
def div (x y : Ratio) : Ratio := (x.1 * y.2, x.2 * y.1)
def power (x : Ratio) (k : Nat) : Ratio := (x.1 ^ k, x.2 ^ k)
def localFactor : Part → Counts → Ratio
  | .informative, a => (a.n, a.u)
  | .misinformative, a => (a.t, a.v)
  | .net, a => (a.n * a.v, a.u * a.t)

def terms (rs : Table) (ms : List Mask) : List Entry :=
  rs.map fun r => (r, CountedEvent.observe rs ms r.2)

def readTerms (w : Bytes) (i : Nat) : Option (Table × List Entry) := do
  let rs ← D1Whole.readFile w
  let ms ← CountedEvent.registry[i]?
  pure (rs, terms rs ms)

def fold (c : Part) : List Entry → Ratio
  | [] => (1,1)
  | e :: es => mul (power (localFactor c e.2) e.1.1) (fold c es)

def cumulative (rs : Table) (ms : List Mask) (c : Part) : Ratio :=
  fold c (terms rs ms)

def readCumulative (w : Bytes) (c : Part) (i : Nat) : Option Ratio :=
  (readTerms w i).map fun x => fold c x.2

-- Separate scalar products over the mathematically defined events. Equal pairs need not be reduced.
def natFold (factor : Row → Nat) : Table → Nat
  | [] => 1
  | r :: rs => factor r ^ r.1 * natFold factor rs

def fourProducts (get : Key → Counts) (rs : Table) : Counts :=
  ⟨natFold (fun r => (get r.2).n) rs, natFold (fun r => (get r.2).u) rs,
   natFold (fun r => (get r.2).t) rs, natFold (fun r => (get r.2).v) rs⟩

noncomputable def reference (rs : Table) (ms : List Mask) (c : Part) : Ratio :=
  localFactor c (fourProducts (CountedEvent.mathematicalCounts rs ms) rs)

def partAt (j : Nat) : Part :=
  if j < 18 then .informative else if j < 36 then .misinformative else .net

def offset : Part → Nat
  | .informative => 0
  | .misinformative => 18
  | .net => 36

def node (i : Fin 18) : List Mask :=
  CountedEvent.registry[i.val]'(by simpa only [CountedEvent.registry_facts.1] using i.isLt)

def indexed (j : Nat) : Part × List Mask :=
  (partAt j, node ⟨j % 18, Nat.mod_lt _ (by decide)⟩)

def item (rs : Table) (j : Nat) : Coordinate :=
  let id := indexed j
  (id.1, id.2, cumulative rs id.2 id.1)

def pack (rs : Table) : List Coordinate :=
  (List.range 54).map (item rs)

def read54 (w : Bytes) : Option (List Coordinate) :=
  (D1Whole.readFile w).map pack

end A1
