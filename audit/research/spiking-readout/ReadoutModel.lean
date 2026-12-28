/- The two possible feature inputs give labels i and j.
   The teacher for the first input is negative twice and positive once.
   For the second input the teacher is negative twice and positive five times.
   The zero teacher column is empty. All three readout rows are possible. -/
set_option autoImplicit false
namespace Readout

inductive Label | neg | idle | pos deriving DecidableEq
open Label

def atRow (x i j : Label) (a b : Nat) : Nat :=
  (if i = x then a else 0) + (if j = x then b else 0)

def left (x i j : Label) : Nat := atRow x i j 2 2
def right (x i j : Label) : Nat := atRow x i j 1 5
def size (x i j : Label) : Nat := left x i j + right x i j

/- Contribution to exp(nD) in row x, column with total b and count c.
   Both powers with exponent 0 equal one, including for an empty row. -/
def top (a b c : Nat) := ((a+b-c)^2)^c
def bottom (a b c : Nat) := (a*b)^c

def rowFactor (f : Nat → Nat → Nat → Nat) (x i j : Label) : Nat :=
  f (size x i j) 4 (left x i j) * f (size x i j) 6 (right x i j)

def factor (f : Nat → Nat → Nat → Nat) (i j : Label) : Nat :=
  rowFactor f neg i j * rowFactor f idle i j * rowFactor f pos i j

def num := factor top
def den := factor bottom

abbrev below (i j k l : Label) : Prop :=
  num i j * den k l < num k l * den i j

abbrev band (k : Nat) (i j : Label) : Prop :=
  den i j > 0 ∧ 4^k * den i j ≤ num i j ∧ num i j < 4^(k+1) * den i j

/- For a permutation it suffices to specify two different row labels:
   the row mapped to the negative action and the row mapped to the positive action. -/
def kept (i j x y : Label) : Nat := left x i j + right y i j

def errors (i j : Label) : Nat :=
  let n := kept i j
  10 - max (max (n neg idle) (n neg pos))
        (max (max (n idle neg) (n idle pos)) (max (n pos neg) (n pos idle)))

def cost (miss falseMove reverse p q : Nat) : Nat :=
  (miss + falseMove) * q + reverse * p

end Readout
