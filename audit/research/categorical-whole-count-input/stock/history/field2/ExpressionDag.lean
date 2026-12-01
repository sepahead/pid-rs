prelude
import Lean

namespace ReceiptDag
open Lean

inductive WName where
  | anon
  | text (parent : WName) (v : String)
  | index (parent : WName) (v : Nat)
  deriving ToJson, FromJson, Inhabited

def wName : Name → WName
  | .anonymous => .anon
  | .str n s => .text (wName n) s
  | .num n k => .index (wName n) k

def rName : WName → Name
  | .anon => .anonymous
  | .text n s => .str (rName n) s
  | .index n k => .num (rName n) k

inductive WLevel where
  | zero
  | succ (a : WLevel)
  | max (a b : WLevel)
  | imax (a b : WLevel)
  | param (n : WName)
  | metavariable (n : WName)
  deriving ToJson, FromJson, Inhabited

def wLevel : Level → WLevel
  | .zero => .zero
  | .succ a => .succ (wLevel a)
  | .max a b => .max (wLevel a) (wLevel b)
  | .imax a b => .imax (wLevel a) (wLevel b)
  | .param n => .param (wName n)
  | .mvar x => .metavariable (wName x.name)

def rLevel : WLevel → Level
  | .zero => .zero
  | .succ a => .succ (rLevel a)
  | .max a b => .max (rLevel a) (rLevel b)
  | .imax a b => .imax (rLevel a) (rLevel b)
  | .param n => .param (rName n)
  | .metavariable n => .mvar ⟨rName n⟩

inductive WB where
  | explicit
  | implicit
  | strictImplicit
  | instanceImplicit
  deriving ToJson, FromJson, Inhabited

def wb : BinderInfo → WB
  | .default => .explicit
  | .implicit => .implicit
  | .strictImplicit => .strictImplicit
  | .instImplicit => .instanceImplicit

def rb : WB → BinderInfo
  | .explicit => .default
  | .implicit => .implicit
  | .strictImplicit => .strictImplicit
  | .instanceImplicit => .instImplicit

inductive WData where
  | str (s : String)
  | boolean (b : Bool)
  | name (n : WName)
  | nat (n : Nat)
  | int (z : Int)
  deriving ToJson, FromJson, Inhabited

def wData : DataValue → Except String WData
  | .ofString x => pure (.str x)
  | .ofBool x => pure (.boolean x)
  | .ofName x => pure (.name (wName x))
  | .ofNat x => pure (.nat x)
  | .ofInt x => pure (.int x)
  | .ofSyntax _ => throw "metadata contains unsupported syntax; exact transfer refused"

def rData : WData → DataValue
  | .str x => .ofString x
  | .boolean x => .ofBool x
  | .name x => .ofName (rName x)
  | .nat x => .ofNat x
  | .int x => .ofInt x

inductive Entry where
  | bvar (i : Nat)
  | sort (u : WLevel)
  | const (n : WName) (us : List WLevel)
  | app (fn arg : Nat)
  | lam (n : WName) (ty body : Nat) (i : WB)
  | forallE (n : WName) (ty body : Nat) (i : WB)
  | letE (n : WName) (ty value body : Nat) (nondep : Bool)
  | natLit (v : Nat)
  | strLit (s : String)
  | mdata (items : List (WName × WData)) (body : Nat)
  | proj (n : WName) (i body : Nat)
  deriving ToJson, FromJson, Inhabited

structure State where
  ids : ExprStructMap Nat := {}
  rows : Array Entry := #[]
abbrev Encode := StateT State (Except String)

partial def visit (e : Expr) : Encode Nat := do
  if let some id := (← get).ids.get? ⟨e⟩ then return id
  let entry : Entry ← match e with
    | .bvar i => pure (.bvar i)
    | .fvar _ | .mvar _ => throw "unbound expression variable"
    | .sort u => pure (.sort (wLevel u))
    | .const n us => pure (.const (wName n) (us.map wLevel))
    | .app f a => pure (.app (← visit f) (← visit a))
    | .lam n t b i => pure (.lam (wName n) (← visit t) (← visit b) (wb i))
    | .forallE n t b i => pure (.forallE (wName n) (← visit t) (← visit b) (wb i))
    | .letE n t v b nd => pure (.letE (wName n) (← visit t) (← visit v) (← visit b) nd)
    | .lit (.natVal x) => pure (.natLit x)
    | .lit (.strVal x) => pure (.strLit x)
    | .mdata md e => do
      let entries ← md.entries.mapM fun (n,v) => do
        let val ← match wData v with
          | .ok a => pure a
          | .error err => throw err
        pure (wName n,val)
      pure (.mdata entries (← visit e))
    | .proj n i b => pure (.proj (wName n) i (← visit b))
  let st ← get
  let id := st.rows.size
  set ({ids:=st.ids.insert ⟨e⟩ id, rows:=st.rows.push entry} : State)
  return id

structure Frame where
  nodes : Array Entry
  typeRoot : Nat
  proofRoot : Nat
  deriving ToJson, FromJson, Inhabited

def pack (t v : Expr) : Except String Frame := do
  let (tr,s) ← (visit t).run {}
  let (pr,s) ← (visit v).run s
  return ⟨s.rows,tr,pr⟩

def prior (done : Array Expr) (id : Nat) : Except String Expr :=
  match done[id]? with
  | some x => pure x
  | none => throw "invalid future or absent expression index"

def add (done : Array Expr) (node : Entry) : Except String (Array Expr) := do
  let e : Expr ← match node with
    | .bvar i => pure (.bvar i)
    | .sort u => pure (.sort (rLevel u))
    | .const n us => pure (.const (rName n) (us.map rLevel))
    | .app f a => pure (.app (← prior done f) (← prior done a))
    | .lam n t b i => pure (.lam (rName n) (← prior done t) (← prior done b) (rb i))
    | .forallE n t b i => pure (.forallE (rName n) (← prior done t) (← prior done b) (rb i))
    | .letE n t v b nd => pure (.letE (rName n) (← prior done t) (← prior done v) (← prior done b) nd)
    | .natLit x => pure (.lit (.natVal x))
    | .strLit x => pure (.lit (.strVal x))
    | .mdata entries i => pure (.mdata ⟨entries.map (fun (n,v) => (rName n,rData v))⟩ (← prior done i))
    | .proj n i b => pure (.proj (rName n) i (← prior done b))
  return done.push e

def recover (f : Frame) : Except String (Expr × Expr) := do
  let nodes ← f.nodes.foldlM add #[]
  return (← prior nodes f.typeRoot, ← prior nodes f.proofRoot)

def wire (t v : Expr) : Except String String := do
  let f ← pack t v
  let s := (toJson f).compress
  let raw ← Json.parse s
  let received ← (fromJson? raw : Except String Frame)
  let (rt,rv) ← recover received
  if !(Expr.equal rt t && Expr.equal rv v) then throw "restored expression differs from the stock algebraic object"
  let canonical ← pack rt rv
  if (toJson canonical).compress != s then throw "received expression has changed canonical bytes"
  return s

end ReceiptDag
