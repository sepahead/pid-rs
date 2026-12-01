prelude
import EventProof
import EventFixtures
import RegistryData
import Init.Data.Fin.Lemmas
import Init.Data.Nat.Lemmas
import Init.Data.List.Lemmas

set_option autoImplicit false
namespace CountOrder
open CountedEvent
open D1Whole (Table Key Bytes)
abbrev Node := Fin 18
abbrev Chain := Fin 3

def node (i : Node) : List Mask := (registry[i.val]?).getD []
def accepts (ms : List Mask) (p : Nat) : Bool := ms.any fun m => (p &&& code m) == code m
def familyCode (ms : List Mask) : Nat :=
  ms.foldl (fun acc m => acc ||| (1 <<< (code m - 1))) 0
def bitOrder (i j : Node) : Prop :=
  ∀ pattern : Fin 8, accepts (node i) pattern.val = true → accepts (node j) pattern.val = true

instance (i j : Node) : Decidable (bitOrder i j) :=
  inferInstanceAs (Decidable (∀ p : Fin 8, accepts (node i) p.val = true → accepts (node j) p.val = true))

def probeKey (a b c t : String) : Key := CountedEvent.Fixtures.key a b c t
def center (t : String) : Key := probeKey "0" "0" "0" t
def probeRows (k : Chain) : Table :=
  match k.val with
  | 0 => [(1,center "0"),(1,probeKey "0" "0" "1" "0"),(1,probeKey "0" "1" "1" "0")]
  | 1 => [(1,center "0"),(1,probeKey "1" "0" "0" "0"),(1,probeKey "1" "0" "1" "0")]
  | _ => [(1,center "0"),(1,probeKey "0" "1" "0" "0"),(1,probeKey "1" "1" "0" "0")]
def combined : Table :=
  [(1,center "1"),(1,center "2"),(1,center "3"),
   (1,probeKey "0" "0" "1" "1"),(1,probeKey "0" "1" "0" "3"),
   (1,probeKey "0" "1" "1" "1"),(1,probeKey "1" "0" "0" "2"),
   (1,probeKey "1" "0" "1" "2"),(1,probeKey "1" "1" "0" "3")]
def stratum (k : Chain) : String :=
  match k.val with | 0 => "1" | 1 => "2" | _ => "3"
def sig (i : Node) (k : Chain) : Nat :=
  (observe (probeRows k) (node i) (center "0")).u
def stratifiedSig (i : Node) (k : Chain) : Nat :=
  (observe combined (node i) (center (stratum k))).v
def SOrder (i j : Node) : Prop := ∀ k : Chain, sig i k ≤ sig j k

instance (i j : Node) : Decidable (SOrder i j) :=
  inferInstanceAs (Decidable (∀ k : Chain, sig i k ≤ sig j k))

def Universal (get : Counts → Nat) (i j : Node) : Prop :=
  ∀ (w : Bytes) (rs : Table) (z : Key), D1Whole.readFile w = some rs →
    0 < D1Whole.weight rs z →
    ∃ ci cj : Counts, readCounts w i.val z = some (rs,ci) ∧
      readCounts w j.val z = some (rs,cj) ∧ get ci ≤ get cj

def low1 : Node := 9
def low2 : Node := 11
def low3 : Node := 12
def high1 : Node := 10
def high2 : Node := 8
def high3 : Node := 7
end CountOrder
