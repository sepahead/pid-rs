prelude
import A2Model
set_option maxHeartbeats 10000000
set_option maxRecDepth 16000
namespace A2.Incidence
theorem no_duplicate : ∀ i : Node, (zeta i).Nodup := by
  decide
theorem exact_count : ∀ i j : Node,
    (zeta i).count (true,j) = (if CountOrder.bitOrder i j then 1 else 0) ∧
    (zeta i).count (false,j) = 0 := by
  decide
end A2.Incidence
