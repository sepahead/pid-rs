import ReadoutModel
set_option autoImplicit false
namespace Readout
open Label

theorem tenRows (i j : Label) :
    (i = j → band 4 i j ∧ errors i j = 4 ∧
       num i j * 11664 = den i j * 9765625) ∧
    (i ≠ j → band 5 i j ∧ errors i j = 3 ∧
       num i j * 2470629 = den i j * 2621440000) := by
  cases i <;> cases j <;> decide

theorem reversed (i j k l : Label) :
    below i j k l ↔ errors k l < errors i j := by
  cases i <;> cases j <;> cases k <;> cases l <;> decide

theorem optima (i j : Label) :
    ((∀ k l, ¬ below k l i j) ↔ i = j) ∧
    ((∀ k l, errors i j ≤ errors k l) ↔ i ≠ j) := by
  have high : errors neg neg = 4 := by decide
  have low : errors neg pos = 3 := by decide
  have bound (x y : Label) : 3 ≤ errors x y ∧ errors x y ≤ 4 := by
    by_cases h : x = y
    · rw [((tenRows x y).1 h).2.1]
      decide
    · rw [((tenRows x y).2 h).2.1]
      decide
  constructor
  · constructor
    · intro h
      by_cases hn : i = j
      · exact hn
      · have impossible := h neg neg
        rw [reversed, ((tenRows i j).2 hn).2.1, high] at impossible
        omega
    · intro h k l
      rw [reversed, ((tenRows i j).1 h).2.1]
      exact Nat.not_lt_of_ge (bound k l).2
  · constructor
    · intro h hEq
      have impossible := h neg pos
      rw [((tenRows i j).1 hEq).2.1, low] at impossible
      omega
    · intro h k l
      rw [((tenRows i j).2 h).2.1]
      exact (bound k l).1

theorem clean (p q : Nat) :
    (cost 542 60 26 p q < cost 626 0 0 p q ↔ 13*p < 12*q) ∧
    (cost 542 60 26 p q = cost 626 0 0 p q ↔ 13*p = 12*q) := by
  unfold cost
  omega

theorem sensor (p q : Nat) :
    (cost 482 58 12 p q < cost 572 8 0 p q ↔ 3*p < 10*q) ∧
    (cost 482 58 12 p q = cost 572 8 0 p q ↔ 3*p = 10*q) := by
  unfold cost
  omega

theorem mask (p q : Nat) :
    (cost 522 44 10 p q < cost 612 6 0 p q ↔ 5*p < 26*q) ∧
    (cost 522 44 10 p q = cost 612 6 0 p q ↔ 5*p = 26*q) := by
  unfold cost
  omega

end Readout
