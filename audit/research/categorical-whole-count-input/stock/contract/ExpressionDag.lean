prelude
import Lean.Expr
import Lean.Data.Json.FromToJson.Basic
import Lean.Data.Json.Parser
import Lean.Data.Json.Printer

namespace ReceiptDag
open Lean

def node (tag : String) (args : Array Json := #[]) : Json := .arr (#[.str tag] ++ args)
def natural (v : Nat) : Json := toJson v
def bstr (v : String) : Json := .str v

def wName : Name → Json
  | .anonymous => node "anon"
  | .str n s => node "str" #[wName n,.str s]
  | .num n i => node "num" #[wName n,natural i]

partial def rName (j : Json) : Except String Name := do
  let a ← j.getArr?
  match a.toList with
  | [.str "anon"] => return .anonymous
  | [.str "str", n, .str s] => return .str (← rName n) s
  | [.str "num", n, i] => return .num (← rName n) (← i.getNat?)
  | _ => throw "unknown name"

def wLevel : Level → Json
  | .zero => node "zero"
  | .succ a => node "succ" #[wLevel a]
  | .max a b => node "max" #[wLevel a,wLevel b]
  | .imax a b => node "imax" #[wLevel a,wLevel b]
  | .param n => node "param" #[wName n]
  | .mvar x => node "meta" #[wName x.name]

partial def rLevel (j : Json) : Except String Level := do
  let a ← j.getArr?
  match a.toList with
  | [.str "zero"] => return .zero
  | [.str "succ", v] => return .succ (← rLevel v)
  | [.str "max", v, w] => return .max (← rLevel v) (← rLevel w)
  | [.str "imax", v, w] => return .imax (← rLevel v) (← rLevel w)
  | [.str "param", n] => return .param (← rName n)
  | [.str "meta", n] => return .mvar ⟨← rName n⟩
  | _ => throw "unknown universe"

def wb : BinderInfo → Json
  | .default => .str "explicit"
  | .implicit => .str "implicit"
  | .strictImplicit => .str "strict"
  | .instImplicit => .str "instance"

def rb : Json → Except String BinderInfo
  | .str "explicit" => pure .default
  | .str "implicit" => pure .implicit
  | .str "strict" => pure .strictImplicit
  | .str "instance" => pure .instImplicit
  | _ => throw "unknown binder information"

def wData : DataValue → Except String Json
  | .ofString x => pure (node "string" #[.str x])
  | .ofBool x => pure (node "bool" #[.bool x])
  | .ofName x => pure (node "name" #[wName x])
  | .ofNat x => pure (node "nat" #[natural x])
  | .ofInt x => pure (node "int" #[toJson x])
  | .ofSyntax _ => throw "unsupported syntax metadata"

def rData (j : Json) : Except String DataValue := do
  let a ← j.getArr?
  match a.toList with
  | [.str "string",.str s] => return .ofString s
  | [.str "bool",.bool b] => return .ofBool b
  | [.str "name",n] => return .ofName (← rName n)
  | [.str "nat",n] => return .ofNat (← n.getNat?)
  | [.str "int",z] => return .ofInt (← z.getInt?)
  | _ => throw "unknown metadata"

structure State where
  ids : ExprStructMap Nat := {}
  rows : Array Json := #[]
abbrev Encode := StateT State (Except String)

partial def visit (e : Expr) : Encode Nat := do
  if let some id := (← get).ids.get? ⟨e⟩ then return id
  let entry : Json ← match e with
    | .bvar i => pure (node "bvar" #[natural i])
    | .fvar _ | .mvar _ => throw "unbound expression variable"
    | .sort u => pure (node "sort" #[wLevel u])
    | .const n us => pure (node "const" #[wName n,.arr (us.map wLevel).toArray])
    | .app f a => pure (node "app" #[natural (← visit f),natural (← visit a)])
    | .lam n t b i => pure (node "lam" #[wName n,natural (← visit t),natural (← visit b),wb i])
    | .forallE n t b i => pure (node "forall" #[wName n,natural (← visit t),natural (← visit b),wb i])
    | .letE n t v b nd => pure (node "let" #[wName n,natural (← visit t),natural (← visit v),natural (← visit b),.bool nd])
    | .lit (.natVal x) => pure (node "natLit" #[natural x])
    | .lit (.strVal x) => pure (node "strLit" #[.str x])
    | .mdata md v => do
      let entries ← md.entries.mapM fun (n,d) => do
        let val ← match wData d with
          | .ok a => pure a
          | .error err => throw err
        pure (Json.arr #[wName n,val])
      pure (node "mdata" #[.arr entries.toArray,natural (← visit v)])
    | .proj n i b => pure (node "proj" #[wName n,natural i,natural (← visit b)])
  let st ← get
  let id := st.rows.size
  set ({ids:=st.ids.insert ⟨e⟩ id, rows:=st.rows.push entry} : State)
  return id

def pack (t v : Expr) : Except String Json := do
  let (tr,s) ← (visit t).run {}
  let (pr,s) ← (visit v).run s
  return Json.mkObj [("nodes",.arr s.rows),("typeRoot",natural tr),("proofRoot",natural pr)]

def prior (done : Array Expr) (id : Json) : Except String Expr := do
  let i ← id.getNat?
  match done[i]? with
  | some x => return x
  | none => throw "invalid future or absent expression index"

def readEntry (done : Array Expr) (j : Json) : Except String Expr := do
  let a ← j.getArr?
  match a.toList with
  | [.str "bvar",i] => return .bvar (← i.getNat?)
  | [.str "sort",u] => return .sort (← rLevel u)
  | [.str "const",n,.arr us] => return .const (← rName n) (← us.toList.mapM rLevel)
  | [.str "app",f,b] => return .app (← prior done f) (← prior done b)
  | [.str "lam",n,t,b,i] => return .lam (← rName n) (← prior done t) (← prior done b) (← rb i)
  | [.str "forall",n,t,b,i] => return .forallE (← rName n) (← prior done t) (← prior done b) (← rb i)
  | [.str "let",n,t,v,b,.bool notDep] => return .letE (← rName n) (← prior done t) (← prior done v) (← prior done b) notDep
  | [.str "natLit",x] => return .lit (.natVal (← x.getNat?))
  | [.str "strLit",.str x] => return .lit (.strVal x)
  | [.str "mdata",.arr md,b] =>
    let items ← md.toList.mapM fun val => do
      let ar ← val.getArr?
      match ar.toList with
      | [n,v] => return (← rName n,← rData v)
      | _ => throw "unknown metadata item"
    return .mdata ⟨items⟩ (← prior done b)
  | [.str "proj",n,i,b] => return .proj (← rName n) (← i.getNat?) (← prior done b)
  | _ => throw "unknown expression constructor"

def recover (f : Json) : Except String (Expr × Expr) := do
  let rows ← (← f.getObjVal? "nodes").getArr?
  let nodes ← rows.foldlM (init:=#[]) fun done j => do return done.push (← readEntry done j)
  return (← prior nodes (← f.getObjVal? "typeRoot"),← prior nodes (← f.getObjVal? "proofRoot"))

def wire (t v : Expr) : Except String String := do
  let f ← pack t v
  let s := f.compress
  let raw ← Json.parse s
  let (rt,rv) ← recover raw
  unless Expr.equal rt t && Expr.equal rv v do throw "restored expression differs from actual stock object"
  let again ← pack rt rv
  unless again.compress == s do throw "re-encoded bytes differ"
  return s

end ReceiptDag
