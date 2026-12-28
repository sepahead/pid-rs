import DecisionProof
set_option autoImplicit false
open Application ExportCheck Readout Readout.Label Price Price.Case

example :
    (∀ u v : Nat, stored u v < 31) ∧ UniqueTarget (report stored) command kept := rankSuffices

example (g : Nat → Nat → Nat) (h : UniqueTarget (report g) command kept) :
    ∀ i j : Fin 31, g (input i.val) 0 = g (input j.val) 0 → i = j := needDistinct g h

example (rows : Samples) (u v w q : Nat) :
    possible rows u w q = true ↔ Sent (inTable rows) (received u v w q) := sentTest rows u v w q

example (rows : Samples) (u v w q : Nat) :
    available rows u v w = true ↔ Calculable (inTable rows) (received u v w q) := recomputeTest rows u v w q

example (rows : Samples) (u v w q a : Nat) :
    decode rows u v w q = some a ↔ OnlyAnswer (inTable rows) (received u v w q) a := onlyOne rows u v w q a

example (rows : Samples) (u v w q : Nat) :
    decode rows u v w q = none ↔
      (¬ ∃ a : Nat, Supplies (inTable rows) (received u v w q) a) ∨
      ∃ a b : Nat, Supplies (inTable rows) (received u v w q) a ∧
        Supplies (inTable rows) (received u v w q) b ∧ a ≠ b := sharpRetention rows u v w q

example :
    grid.length = 224 ∧ (grid.filter constant).length = 198 ∧
    (grid.filter (fun k => !constant k)).length = 26 := gridSize

example (i j h : Nat) :
    (classify i j h (-1) 0 = classify i j h 1 0 ↔ i ≤ h) ∧
    (i > h → classify i j h (-1) 0 = neg ∧ classify i j h 1 0 = pos) := threshold i j h

example (i j h : Nat) :
    let a := classify i j h (-1) 0
    let b := classify i j h 1 0
    ((∀ k l, ¬ below k l a b) ↔ i ≤ h) ∧
    ((∀ k l, errors a b ≤ errors k l) ↔ h < i) := differentOptima i j h

example (i j h : Nat) :
    i ≤ h →
    let a := classify i j h (-1) 0
    let b := classify i j h 1 0
    band 4 a b ∧ errors a b = 4 := earlier i j h

example (i j h : Nat) :
    h < i →
    let a := classify i j h (-1) 0
    let b := classify i j h 1 0
    band 5 a b ∧ errors a b = 3 := later i j h

example (x y : Nat) :
    (combined small x y < combined variation x y ∧ combined small x y < combined lookup x y) ↔
      187*y < 191*x ∧ 631*x < 641*y := weightInterval x y

example (x y : Nat) :
    (combined small x y = combined lookup x y ↔ 191*x = 187*y) ∧
    (combined small x y = combined variation x y ↔ 631*x = 641*y) := ties x y

example :
    combined small 1 1 = 9812 ∧ combined variation 1 1 = 9832 ∧
    combined lookup 1 1 = 9828 ∧ combined small 1 1 < combined lookup 1 1 ∧
    combined small 1 1 < combined variation 1 1 ∧
    9*3600 = 32400 ∧ 10*3240 = 32400 ∧
    combined small 9 10 = 96232 ∧ combined variation 9 10 = 97694 ∧
    combined lookup 9 10 = 95628 ∧ combined lookup 9 10 < combined small 9 10 ∧
    combined lookup 9 10 < combined variation 9 10 := changeOfOrder

#print axioms Application.rankSuffices
#print axioms Application.needDistinct
#print axioms Application.sentTest
#print axioms Application.recomputeTest
#print axioms Application.onlyOne
#print axioms Application.sharpRetention
#print axioms Application.gridSize
#print axioms Application.threshold
#print axioms Application.differentOptima
#print axioms Application.earlier
#print axioms Application.later
#print axioms Application.weightInterval
#print axioms Application.ties
#print axioms Application.changeOfOrder
