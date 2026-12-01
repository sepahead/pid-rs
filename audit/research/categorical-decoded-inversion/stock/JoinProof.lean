prelude
import A1Proof
import A2Proof
import CountProof
set_option maxHeartbeats 10000000
set_option maxRecDepth 16000
namespace A2.Decoded

theorem base_positive (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (c : A1.Part) (i : Node) :
    A1.positive (A1.cumulative rs (A1.node i) c) := by
  obtain ⟨xs, hx, hn, hi, hp⟩ := A1.decoded_54 w rs ok c i
  rw [A1.cumulative_reference]
  exact hp

theorem exact_recovery (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (c : A1.Part) (i : Node) :
    0 < cumulative rs c i ∧ 0 < atom rs c i ∧
    act zeta (atom rs c) i = cumulative rs c i := by
  have hp := base_positive w rs ok c
  have h := empirical_recovery rs c hp i
  exact ⟨ratio_positive _ (hp i), h.2, h.1⟩

theorem positive_value (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (l : Layer) (c : A1.Part) (i : Node) :
    0 < (make rs l c i).2.2.2 := by
  cases l
  · exact (exact_recovery w rs ok c i).1
  · exact (exact_recovery w rs ok c i).2.1

theorem all_positions (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (j : Fin 108) :
    ∃ xs, read108 w = some xs ∧ xs.length = 108 ∧
      xs[j.val]? = some (coord rs j.val) ∧ 0 < (coord rs j.val).2.2.2 := by
  obtain ⟨xs, hx, hn, hs⟩ := decoded_layout w rs ok (locate j.val).1 (locate j.val).2.1 (locate j.val).2.2
  have hj := location_complete j
  rw [hj] at hs
  exact ⟨xs, hx, hn, hs, positive_value w rs ok (locate j.val).1 (locate j.val).2.1 (locate j.val).2.2⟩

theorem true_lower_interval (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (c : A1.Part) (i : Node) :
    (∀ j : Node, (zeta i).count (true,j) = (if CountOrder.bitOrder i j then 1 else 0) ∧
      (zeta i).count (false,j) = 0) ∧
    act zeta (atom rs c) i = asRat (A1.reference rs (A1.node i) c) := by
  refine ⟨A2.Incidence.exact_count i, ?_⟩
  rw [← A1.cumulative_reference]
  exact (exact_recovery w rs ok c i).2.2

theorem signed_from_counts (w : D1Whole.Bytes) (rs : D1Whole.Table)
    (ok : D1Whole.readFile w = some rs) (i : Node) :
    0 < atom rs .net i ∧ atom rs .net i = atom rs .informative i / atom rs .misinformative i ∧
    atom rs .net i = localAction (mobius i) (observationRows rs .net rs) := by
  exact ⟨(exact_recovery w rs ok .net i).2.1, signed_atom_quotient rs i, atom_from_rows rs .net i⟩

theorem rejected_input (w : D1Whole.Bytes) (bad : D1Whole.readFile w = none) :
    A1.read54 w = none ∧ read108 w = none := by
  exact ⟨(A1.bad_input w bad).1, bad_wire w bad⟩
end A2.Decoded
