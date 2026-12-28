import Prices
set_option autoImplicit false

/- Counts in Prices.lean. All arithmetic here uses nonnegative integers.
   Effective prices in each triple are (miss, extra, opposite).
   A rule is fixed across all conditions unless the loss specifies a choice. -/
namespace Price
open Case

abbrev Rule := Case → Nat → Nat → Nat → Nat

def pooled (g : Rule) (x y z m f r : Nat) : Nat :=
  x * g clean m f r + y * g drop m f r + z * g mask m f r

def atPrices (g : Rule) (a b c m f r u v w : Nat) : Nat :=
  g clean a b c + g drop m f r + g mask u v w

def fixedWin (a b c m f r u v w : Nat) : Prop :=
  atPrices small a b c m f r u v w < atPrices variation a b c m f r u v w ∧
  atPrices small a b c m f r u v w < atPrices lookup a b c m f r u v w

def feasible (m f r : Nat) : Prop :=
  110*f + 288*r < 270*m ∧ 274*f + 432*r < 594*m

def knowSensor (a b c m f r u v w : Nat) : Nat :=
  min (variation drop m f r) (lookup drop m f r) +
  min (variation clean a b c + variation mask u v w) (lookup clean a b c + lookup mask u v w)

def s (x y z : Nat) := 60*x + 50*y + 38*z
def t (x y z : Nat) := 38*x + 28*y + 24*z

def rest (x y z m r : Nat) :=
  x*x*(288*m + 1828*r) + z*z*(424*m + 316*r) +
  x*y*(8*m + 2004*r) + x*z*(848*m + 1656*r) + y*z*(544*m + 744*r)

end Price
