import DecisionModel
import BoundaryProof
import ReadoutProof

set_option autoImplicit false
namespace Application
open ExportCheck Readout Readout.Label Price

theorem rankSuffices :
    (∀ u v : Nat, stored u v < 31) ∧ UniqueTarget (report stored) command kept := by
  refine ⟨fun u v => thirtyOne.1 (level u v), ?_⟩
  have eq : report stored = fields (D:=limited) code := by
    funext r i
    cases i <;> rfl
  rw [eq]
  exact thirtyOne.2

theorem needDistinct (g : Nat → Nat → Nat) (h : UniqueTarget (report g) command kept) :
    ∀ i j : Fin 31, g (input i.val) 0 = g (input j.val) 0 → i = j := by
  rw [survivors] at h
  intro i j eq
  let s : State limited := ⟨input i.val, 0, by unfold limited input; omega⟩
  let t : State limited := ⟨input j.val, 0, by unfold limited input; omega⟩
  have same : command s = command t := by
    apply h s t .east .request
    intro k
    cases k <;> simp [ExportCheck.kept, report, fields, s, t, eq]
  change level (input i.val) 0 = level (input j.val) 0 at same
  apply Fin.ext
  unfold level input at same
  omega

theorem sentTest (rows : Samples) (u v w q : Nat) :
    possible rows u w q = true ↔ Sent (inTable rows) (received u v w q) := by
  simp only [possible, List.any_eq_true, Bool.and_eq_true, Bool.or_eq_true, beq_iff_eq]
  constructor
  · rintro ⟨⟨x,y⟩,hp,h,hq⟩
    exact ⟨⟨x,y,hp⟩, h, hq⟩
  · rintro ⟨⟨x,y,hp⟩,h,hq⟩
    exact ⟨(x,y), hp, h, hq⟩

theorem recomputeTest (rows : Samples) (u v w q : Nat) :
    available rows u v w = true ↔ Calculable (inTable rows) (received u v w q) := by
  simp [available, Calculable, inTable, received]

theorem onlyOne (rows : Samples) (u v w q a : Nat) :
    decode rows u v w q = some a ↔ OnlyAnswer (inTable rows) (received u v w q) a := by
  exact partialRecovery (inTable rows) (received u v w q) rfl _ _
    (sentTest rows u v w q) (recomputeTest rows u v w q) a

theorem sharpRetention (rows : Samples) (u v w q : Nat) :
    decode rows u v w q = none ↔
      (¬ ∃ a : Nat, Supplies (inTable rows) (received u v w q) a) ∨
      ∃ a b : Nat, Supplies (inTable rows) (received u v w q) a ∧
        Supplies (inTable rows) (received u v w q) b ∧ a ≠ b := by
  constructor
  · intro hn
    by_cases h : ∃ a : Nat, Supplies (inTable rows) (received u v w q) a
    · obtain ⟨a,ha⟩ := h
      by_cases un : ∀ b : Nat, Supplies (inTable rows) (received u v w q) b → b = a
      · have val := (onlyOne rows u v w q a).mpr ⟨ha,un⟩
        rw [hn] at val
        contradiction
      · apply Or.inr
        apply Classical.byContradiction
        intro miss
        apply un
        intro b hb
        apply Classical.byContradiction
        intro diff
        exact miss ⟨b,a,hb,ha,diff⟩
    · exact Or.inl h
  · intro bad
    cases h : decode rows u v w q with
    | none => rfl
    | some a =>
      obtain ⟨ha,un⟩ := (onlyOne rows u v w q a).mp h
      rcases bad with empty | ⟨b,c,hb,hc,ne⟩
      · exact False.elim (empty ⟨a,ha⟩)
      · exact False.elim (ne ((un b hb).trans (un c hc).symm))

theorem gridSize :
    grid.length = 224 ∧ (grid.filter constant).length = 198 ∧
    (grid.filter (fun k => !constant k)).length = 26 := by
  decide +kernel

theorem threshold (i j h : Nat) :
    (classify i j h (-1) 0 = classify i j h 1 0 ↔ i ≤ h) ∧
    (i > h → classify i j h (-1) 0 = neg ∧ classify i j h 1 0 = pos) := by
  have no : ¬ (-(i : Int) > (h : Int)) := by omega
  have yes : ¬ ((i : Int) < -(h : Int)) := by omega
  by_cases le : i ≤ h
  · have a : ¬ (-(i : Int) < -(h : Int)) := by omega
    have b : ¬ ((i : Int) > (h : Int)) := by omega
    simp [classify, no, yes, a, b, le, Nat.not_lt_of_le le]
  · have a : -(i : Int) < -(h : Int) := by omega
    have b : (i : Int) > (h : Int) := by omega
    simp [classify, no, a, b, le]

theorem differentOptima (i j h : Nat) :
    let a := classify i j h (-1) 0
    let b := classify i j h 1 0
    ((∀ k l, ¬ below k l a b) ↔ i ≤ h) ∧
    ((∀ k l, errors a b ≤ errors k l) ↔ h < i) := by
  dsimp only
  simpa only [ne_eq, (threshold i j h).1, Nat.not_le] using
    optima (classify i j h (-1) 0) (classify i j h 1 0)

theorem earlier (i j h : Nat) :
    i ≤ h →
    let a := classify i j h (-1) 0
    let b := classify i j h 1 0
    band 4 a b ∧ errors a b = 4 := by
  intro hle
  have pair := (tenRows _ _).1 ((threshold i j h).1.mpr hle)
  exact ⟨pair.1,pair.2.1⟩

theorem later (i j h : Nat) :
    h < i →
    let a := classify i j h (-1) 0
    let b := classify i j h 1 0
    band 5 a b ∧ errors a b = 3 := by
  intro hlt
  have diff := mt (threshold i j h).1.mp (Nat.not_le.mpr hlt)
  have pair := (tenRows _ _).2 diff
  exact ⟨pair.1,pair.2.1⟩

theorem weightInterval (x y : Nat) :
    (combined small x y < combined variation x y ∧ combined small x y < combined lookup x y) ↔
      187*y < 191*x ∧ 631*x < 641*y := by
  simp only [combined, small, variation, lookup]
  omega

theorem ties (x y : Nat) :
    (combined small x y = combined lookup x y ↔ 191*x = 187*y) ∧
    (combined small x y = combined variation x y ↔ 631*x = 641*y) := by
  simp only [combined, small, variation, lookup]
  omega

theorem changeOfOrder :
    combined small 1 1 = 9812 ∧ combined variation 1 1 = 9832 ∧
    combined lookup 1 1 = 9828 ∧ combined small 1 1 < combined lookup 1 1 ∧
    combined small 1 1 < combined variation 1 1 ∧
    9*3600 = 32400 ∧ 10*3240 = 32400 ∧
    combined small 9 10 = 96232 ∧ combined variation 9 10 = 97694 ∧
    combined lookup 9 10 = 95628 ∧ combined lookup 9 10 < combined small 9 10 ∧
    combined lookup 9 10 < combined variation 9 10 := by
  decide

end Application
