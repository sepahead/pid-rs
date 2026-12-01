prelude
import StateProof
import Init.Data.Nat.ToString
import Init.Data.Char.Lemmas
import Init.Data.UInt.Lemmas
import Init.Data.Option.Lemmas
import Init.Data.List.Perm
import Init.Data.List.Lex
import Init.Data.Order.Lemmas

namespace D1Whole

abbrev Bytes := List UInt8
abbrev State := List Bytes
abbrev Key := State × State × State × State
abbrev Row := Nat × Key
abbrev Table := List Row
abbrev Field := D1Array.Field
abbrev Exact := @D1Array.Exact

def ascii (s : String) : Bytes := s.toList.map (fun c => UInt8.ofNat c.toNat)

def takeLit (p w : Bytes) : Option Bytes :=
  if w.take p.length = p then some (w.drop p.length) else none

def before {α : Type} (p : Bytes) (f : Field α) : Field α where
  emit := fun a => p ++ f.emit a
  read := fun w => (takeLit p w).bind f.read
  allowed := f.allowed

def after {α : Type} (f : Field α) (p : Bytes) : Field α where
  emit := fun a => f.emit a ++ p
  read := fun w => (f.read w).bind fun h => (takeLit p h.2).map fun r => (h.1, r)
  allowed := f.allowed

def seq {α β : Type} (f : Field α) (g : Field β) : Field (α × β) where
  emit := fun h => f.emit h.1 ++ g.emit h.2
  read := fun w => (f.read w).bind fun h => (g.read h.2).map fun z => ((h.1, z.1), z.2)
  allowed := fun x => f.allowed x.1 ∧ g.allowed x.2

def nonemptyArray {α : Type} (f : Field α) (limit : Nat) : Field (List α) where
  emit := D1Array.put f
  read := D1Array.read f limit
  allowed := fun xs => xs ≠ [] ∧ xs.length ≤ limit ∧ D1Array.All f xs

def quoteFree (ds : Bytes) : Prop := ∀ b ∈ ds, b ≠ 34

def endQuote : Bytes → Option (Bytes × Bytes)
  | [] => none
  | b :: ws =>
    if b = 34 then some ([], ws)
    else (endQuote ws).map fun h => (b :: h.1, h.2)

def throughQuote : Field Bytes where
  emit := fun bs => bs ++ [34]
  read := endQuote
  allowed := quoteFree

def quoted : Field Bytes := before [34] throughQuote

def byteOf (c : Char) : UInt8 := UInt8.ofNat c.toNat
def charOf (b : UInt8) : Char := Char.ofNat b.toNat
def digits (n : Nat) : Bytes := (Nat.toDigits 10 n).map byteOf
def number (ds : Bytes) : Nat := Nat.ofDigitChars 10 (ds.map charOf) 0

def positiveCount : Field Nat where
  emit := fun n => quoted.emit (digits n)
  read := fun w => (quoted.read w).bind fun h =>
    let n := number h.1
    if 0 < n ∧ h.1.length ≤ 4096 ∧ h.1 = digits n then some (n, h.2) else none
  allowed := fun n => 0 < n ∧ (digits n).length ≤ 4096

def state : Field State := nonemptyArray D1Array.token 64

def row : Field Row :=
  before (ascii "{\"count\":") (seq positiveCount
    (before (ascii ",\"source_states\":[") (seq state
      (before (ascii ",") (seq state
        (before (ascii ",") (seq state
          (before (ascii "],\"target_state\":") (after state (ascii "}"))))))))))

def fileHead : Bytes := ascii "{\"definition_revision\":\"makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1\",\"rows\":"
def ending : Bytes := ascii ",\"schema\":\"pid-rs/categorical-sxpid3-count-table/v1\",\"sources\":3,\"units\":\"nats\"}\n"

def shape : Field Table := after (before fileHead (nonemptyArray row 1024)) ending

def keyStates (k : Key) : List State := [k.1, k.2.1, k.2.2.1, k.2.2.2]
def earlier (a b : Row) : Prop := keyStates a.2 < keyStates b.2
instance (a b : Row) : Decidable (earlier a b) :=
  inferInstanceAs (Decidable (keyStates a.2 < keyStates b.2))

def total (rs : Table) : Nat := (rs.map Prod.fst).sum
def bounded (rs : Table) : Prop :=
  rs.Pairwise earlier ∧ total rs < 2^8192 ∧ (shape.emit rs).length ≤ 4194304
instance (rs : Table) : Decidable (bounded rs) :=
  inferInstanceAs (Decidable (rs.Pairwise earlier ∧ total rs < 2^8192 ∧ (shape.emit rs).length ≤ 4194304))

def validState (s : State) : Prop :=
  s ≠ [] ∧ s.length ≤ 64 ∧ ∀ t ∈ s, D1Token.Admissible t

def validRow (q : Row) : Prop :=
  (0 < q.1 ∧ (digits q.1).length ≤ 4096) ∧ validState q.2.1 ∧
  validState q.2.2.1 ∧ validState q.2.2.2.1 ∧ validState q.2.2.2.2

def admitted (rs : Table) : Prop :=
  rs ≠ [] ∧ rs.length ≤ 1024 ∧ (∀ x ∈ rs, validRow x) ∧ bounded rs

def emit (rs : Table) : Bytes := shape.emit rs

def readPrefix (w : Bytes) : Option (Table × Bytes) :=
  (shape.read w).bind fun h => if bounded h.1 then some h else none

def readFile (w : Bytes) : Option Table :=
  if w.length ≤ 4194304 then
    (readPrefix w).bind fun h => if h.2 = [] then some h.1 else none
  else none

def weight : Table → Key → Nat
  | [], _ => 0
  | (n,k) :: rs, other => if other = k then n else weight rs other

end D1Whole
