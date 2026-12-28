import ReadoutProof
set_option autoImplicit false
open Readout Label

example (i j : Label) :
    (i = j → band 4 i j ∧ errors i j = 4 ∧
       num i j * 11664 = den i j * 9765625) ∧
    (i ≠ j → band 5 i j ∧ errors i j = 3 ∧
       num i j * 2470629 = den i j * 2621440000) := tenRows i j

example (i j k l : Label) :
    below i j k l ↔ errors k l < errors i j := reversed i j k l

example (i j : Label) :
    ((∀ k l, ¬ below k l i j) ↔ i = j) ∧
    ((∀ k l, errors i j ≤ errors k l) ↔ i ≠ j) := optima i j

example (p q : Nat) :
    (cost 542 60 26 p q < cost 626 0 0 p q ↔ 13*p < 12*q) ∧
    (cost 542 60 26 p q = cost 626 0 0 p q ↔ 13*p = 12*q) := clean p q

example (p q : Nat) :
    (cost 482 58 12 p q < cost 572 8 0 p q ↔ 3*p < 10*q) ∧
    (cost 482 58 12 p q = cost 572 8 0 p q ↔ 3*p = 10*q) := sensor p q

example (p q : Nat) :
    (cost 522 44 10 p q < cost 612 6 0 p q ↔ 5*p < 26*q) ∧
    (cost 522 44 10 p q = cost 612 6 0 p q ↔ 5*p = 26*q) := mask p q

#print axioms Readout.tenRows
#print axioms Readout.reversed
#print axioms Readout.optima
#print axioms Readout.clean
#print axioms Readout.sensor
#print axioms Readout.mask
