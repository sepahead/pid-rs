import MixProof
set_option autoImplicit false
open Price Case

example (x y z m f r : Nat) :
  (s x y z + t x y z) * pooled small x y z m f r + y*y*(120*m) =
    s x y z * pooled lookup x y z m f r + t x y z * pooled variation x y z m f r +
    rest x y z m r + y*y*(436*r) := expandPrices x y z m f r

example (x y z m f r : Nat)
    (beatsB : pooled small x y z m f r < pooled variation x y z m f r)
    (beatsL : pooled small x y z m f r < pooled lookup x y z m f r) :
  0 < y ∧ 109*r < 30*m := commonLimit x y z m f r beatsB beatsL

example (m r : Nat) :
  wins drop (109*m) (189*m) (109*r) ↔ 109*r < 30*m := commonWitness m r

example (a b c m f r u v w : Nat) (bound : 15*m ≤ 16*r) :
  (atPrices small a b c m f r u v w ≤ atPrices variation a b c m f r u v w ∧
   atPrices small a b c m f r u v w ≤ atPrices lookup a b c m f r u v w) ↔
  a = 0 ∧ c = 0 ∧ f = 0 ∧ u = 0 ∧ v = 0 ∧ w = 0 ∧ 16*r = 15*m ∧ 16*b = 21*m := tieFamily a b c m f r u v w bound

example (m r : Nat) :
  fixedWin 0 (21*m) 0 (16*m) 0 (16*r) 0 0 0 ↔ 16*r < 15*m := variableWitness m r

example (a b c m f r u v w : Nat) (h : fixedWin a b c m f r u v w) :
  feasible m f r := sensorNeeded a b c m f r u v w h

example (m f r : Nat) (h : feasible m f r) :
  ∃ k a b : Nat, 0 < k ∧ fixedWin a b 0 (k*m) (k*f) (k*r) 0 0 0 := sensorEnough m f r h

example (a b c m f r u v w : Nat)
    (h : atPrices small a b c m f r u v w < knowSensor a b c m f r u v w) :
  wins drop m f r ∧ 109*r < 30*m := recognition a b c m f r u v w h

example (a b c m f r u v w : Nat) (cleanPrice : 28*b ≤ 55*c)
    (sensorPrice : 28*f ≤ 55*r) (controlPrice : 28*v ≤ 55*w) :
  ¬ fixedWin a b c m f r u v w := extraLimit a b c m f r u v w cleanPrice sensorPrice controlPrice

example (v w : Nat) :
  fixedWin 0 0 0 (79*v) 0 0 0 (165*v) (165*w) ↔ 55*w < 28*v := extraWitness v w

example :
  fixedWin 1 22 1 15 1 5 1 1 1 ∧
  atPrices small 1 22 1 15 1 5 1 1 1 = 9812 ∧ knowSensor 1 22 1 15 1 5 1 1 1 = 7890 ∧
  ¬ fixedWin 1 28 1 20 1 10 1 1 1 := positiveExample

#print axioms Price.expandPrices
#print axioms Price.commonLimit
#print axioms Price.commonWitness
#print axioms Price.tieFamily
#print axioms Price.variableWitness
#print axioms Price.sensorNeeded
#print axioms Price.sensorEnough
#print axioms Price.recognition
#print axioms Price.extraLimit
#print axioms Price.extraWitness
#print axioms Price.positiveExample
