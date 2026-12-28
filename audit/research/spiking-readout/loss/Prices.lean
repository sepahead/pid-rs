/- Column order in each count triple: missed, unsolicited, opposite.
   Integral costs also encode rational costs after common scaling. -/
set_option autoImplicit false
namespace Price

inductive Case | clean | drop | mask deriving DecidableEq
open Case

def small (c : Case) (m f r : Nat) : Nat :=
  match c with
  | clean => 542*m + 60*f + 26*r
  | drop => 482*m + 58*f + 12*r
  | mask => 522*m + 44*f + 10*r

def variation (c : Case) (m f r : Nat) : Nat :=
  match c with
  | clean => 626*m + 0*f + 0*r
  | drop => 572*m + 8*f + 0*r
  | mask => 612*m + 6*f + 0*r

def lookup (c : Case) (m f r : Nat) : Nat :=
  match c with
  | clean => 484*m + 98*f + 12*r
  | drop => 434*m + 86*f + 10*r
  | mask => 454*m + 68*f + 8*r

def certificate (a b l : Nat) : Prop := 7*b + 11*l < 18*a

def wins (c : Case) (m f r : Nat) : Prop :=
  small c m f r < variation c m f r ∧ small c m f r < lookup c m f r

end Price
