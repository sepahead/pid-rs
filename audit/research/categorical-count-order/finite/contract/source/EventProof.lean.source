prelude
import EventModel
import Init.Data.List.Lemmas
import Init.Data.List.Find
import Init.Data.Option.Lemmas
import Init.Omega

namespace CountedEvent
open D1Whole (Key Row Table Bytes)

theorem mask_reflects (m : Mask) (z x : Key) :
    matchMask m z x = true ↔ requirement m z x := by
  cases m <;> by_cases a : z.1 = x.1 <;> by_cases b : z.2.1 = x.2.1 <;> by_cases c : z.2.2.1 = x.2.2.1
  all_goals simp_all [matchMask, pattern, code, requirement, columns, coordinate]

theorem union_reflects (ms : List Mask) (z x : Key) :
    matchOne ms z x = true ↔ sourceEvent ms z x := by
  simp only [matchOne, List.any_eq_true, sourceEvent, mask_reflects]

theorem target_reflects (z x : Key) :
    matchTarget z x = true ↔ label z = label x := by
  simp [matchTarget]

theorem joint_reflects (ms : List Mask) (z x : Key) :
    matchBoth ms z x = true ↔ sourceEvent ms z x ∧ label z = label x := by
  simp only [matchBoth, Bool.and_eq_true_iff, union_reflects, target_reflects]

theorem counted_set (rs : Table) (hit : Key → Bool) (p : Key → Prop)
    (h : ∀ x, hit x = true ↔ p x) : massWhere hit rs = setMass p rs := by
  classical
  induction rs
  case nil => rfl
  case cons q rs ih =>
    cases hh : hit q.2
    case false =>
      have hp : ¬p q.2 := fun hq => Bool.noConfusion (hh.symm.trans ((h q.2).mpr hq))
      simpa [massWhere, setMass, hh, hp] using ih
    case true =>
      have hp := (h q.2).mp hh
      simpa [massWhere, setMass, hh, hp] using congrArg (fun k => q.1+k) ih

theorem observed_exact (rs : Table) (ms : List Mask) (z : Key) :
    observe rs ms z = mathematicalCounts rs ms z := by
  unfold observe mathematicalCounts
  rw [counted_set rs _ _ (union_reflects ms z), counted_set rs _ _ (target_reflects z), counted_set rs _ _ (joint_reflects ms z)]

theorem mass_mono (rs : Table) (a b : Key → Bool)
    (h : ∀ x, a x = true → b x = true) : massWhere a rs ≤ massWhere b rs := by
  induction rs
  case nil => exact Nat.le_refl _
  case cons q rs ih =>
    have step := h q.2
    cases ha : a q.2 <;> cases hb : b q.2 <;> simp [massWhere, ha, hb] at step ⊢ <;> omega

theorem mass_all (rs : Table) : massWhere (fun _ => true) rs = D1Whole.total rs := by
  induction rs
  case nil => rfl
  case cons q rs ih => simpa [massWhere, D1Whole.total] using congrArg (fun k => q.1+k) ih

theorem mass_none (rs : Table) : massWhere (fun _ => false) rs = 0 := by
  induction rs
  case nil => rfl
  case cons q rest ih => simp [massWhere, ih]

theorem mass_congr_on (rs : Table) (a b : Key → Bool)
    (h : ∀ q ∈ rs, a q.2 = b q.2) : massWhere a rs = massWhere b rs := by
  induction rs
  case nil => rfl
  case cons q rs ih =>
    have he := h q List.mem_cons_self
    have ht := ih (fun k hk => h k (List.mem_cons_of_mem _ hk))
    simp only [massWhere, he, ht]

theorem member_mass (rs : Table) (q : Row) (hit : Key → Bool)
    (hm : q ∈ rs) (hh : hit q.2 = true) : q.1 ≤ massWhere hit rs := by
  induction rs
  case nil => simp at hm
  case cons a rs ih =>
    rcases List.mem_cons.mp hm with he | ht
    · subst a
      simp [massWhere, hh]
    · have bound := ih ht
      change q.1 ≤ (if hit a.2 then a.1 else 0) + massWhere hit rs
      omega

theorem own_event (ms : List Mask) (hne : ms ≠ []) (z : Key) :
    matchBoth ms z z = true := by
  cases ms
  case nil => contradiction
  case cons a rest =>
    apply (joint_reflects _ _ _).mpr
    exact ⟨⟨a, List.mem_cons_self, fun _ _ => rfl⟩, rfl⟩

theorem source_bounds (rs : Table) (ms : List Mask) (z : Key) (hne : ms ≠ [])
    (positive : 0 < D1Whole.weight rs z) :
    D1Whole.weight rs z ≤ (observe rs ms z).v ∧
    (observe rs ms z).v ≤ (observe rs ms z).u ∧
    (observe rs ms z).u ≤ (observe rs ms z).n ∧
    (observe rs ms z).v ≤ (observe rs ms z).t ∧
    (observe rs ms z).t ≤ (observe rs ms z).n := by
  have lower := member_mass rs (D1Whole.weight rs z,z) (matchBoth ms z) (D1Whole.member_of_weight rs z positive) (own_event ms hne z)
  have vu := mass_mono rs (matchBoth ms z) (matchOne ms z) (fun _ hx => (Bool.and_eq_true_iff.mp hx).1)
  have vt := mass_mono rs (matchBoth ms z) (matchTarget z) (fun _ hx => (Bool.and_eq_true_iff.mp hx).2)
  have un := mass_mono rs (matchOne ms z) (fun _ => true) (fun _ _ => rfl)
  have tn := mass_mono rs (matchTarget z) (fun _ => true) (fun _ _ => rfl)
  rw [mass_all rs] at un tn
  exact ⟨lower, vu, un, vt, tn⟩

theorem target_absent (rs : Table) (ms : List Mask) (z : Key)
    (h : ∀ q ∈ rs, label z ≠ label q.2) :
    (observe rs ms z).t = 0 ∧ (observe rs ms z).v = 0 := by
  constructor
  · refine (mass_congr_on rs (matchTarget z) (fun _ => false) ?_).trans (mass_none rs)
    intro r hr
    simp [matchTarget, h r hr]
  · refine (mass_congr_on rs (matchBoth ms z) (fun _ => false) ?_).trans (mass_none rs)
    intro r hr
    simp [matchBoth, matchTarget, h r hr]

theorem target_constant (rs : Table) (ms : List Mask) (z : Key)
    (h : ∀ q ∈ rs, label z = label q.2) :
    (observe rs ms z).t = (observe rs ms z).n ∧
    (observe rs ms z).v = (observe rs ms z).u := by
  constructor
  · refine (mass_congr_on rs (matchTarget z) (fun _ => true) ?_).trans (mass_all rs)
    intro r hr
    simp [matchTarget, h r hr]
  · apply mass_congr_on rs (matchBoth ms z) (matchOne ms z)
    intro r hr
    simp [matchBoth, matchTarget, h r hr]

theorem repeat_once (rs : Table) (m : Mask) (ms : List Mask) (z : Key) :
    observe rs (m :: m :: ms) z = observe rs (m :: ms) z := by
  refine (fun hu : matchOne (m :: m :: ms) z = matchOne (m :: ms) z => ?_) ?_
  · refine (fun hv : matchBoth (m :: m :: ms) z = matchBoth (m :: ms) z => ?_) ?_
    · simp only [observe, hu, hv]
    · funext x
      change (matchOne (m :: m :: ms) z x && matchTarget z x) = (matchOne (m :: ms) z x && matchTarget z x)
      rw [hu]
  · funext x
    cases hm : matchMask m z x <;> simp [matchOne, hm]

theorem registry_facts : registry.length = 18 ∧ registry.Nodup ∧
    (∀ ms ∈ registry, ms ≠ []) ∧ (∀ ms ∈ registry, ms.Pairwise incomparable) := by
  decide

theorem wire_iff (w : Bytes) (i : Nat) (z : Key) (rs : Table) (result : Counts) :
    readCounts w i z = some (rs,result) ↔
    D1Whole.admitted rs ∧ w = D1Whole.emit rs ∧
    ∃ ms, registry[i]? = some ms ∧ result = mathematicalCounts rs ms z := by
  unfold readCounts
  constructor
  · intro ok
    cases hx : D1Whole.readFile w
    case none => simp [hx] at ok
    case some xs =>
      cases hy : registry[i]?
      case none => simp [hx, hy] at ok
      case some ms =>
        simp [hx, hy] at ok
        rcases ok with ⟨rfl, rfl⟩
        obtain ⟨ha, hw⟩ := (D1Whole.file_iff w _).mp hx
        exact ⟨ha, hw, ms, rfl, observed_exact _ ms z⟩
  · rintro ⟨ha, hw, ms, hms, hr⟩
    have hb := (D1Whole.file_iff w rs).mpr ⟨ha, hw⟩
    simp [hb, hms, hr, observed_exact]

theorem decoded_bounds (w : Bytes) (i : Nat) (z : Key) (rs : Table) (result : Counts)
    (ok : readCounts w i z = some (rs,result)) (positive : 0 < D1Whole.weight rs z) :
    0 < D1Whole.weight rs z ∧ D1Whole.weight rs z ≤ result.v ∧ result.v ≤ result.u ∧
    result.u ≤ result.n ∧ result.v ≤ result.t ∧ result.t ≤ result.n := by
  obtain ⟨ha, hw, ms, hm, he⟩ := (wire_iff w i z rs result).mp ok
  have hn := registry_facts.2.2.1 ms (List.mem_of_getElem? hm)
  have hv : result = observe rs ms z := he.trans (observed_exact rs ms z).symm
  rw [hv]
  exact ⟨positive, source_bounds rs ms z hn positive⟩

theorem rejected_bytes (w : Bytes) (i : Nat) (z : Key) (h : D1Whole.readFile w = none) :
    readCounts w i z = none := by
  simp [readCounts, h]

theorem rejected_node (w : Bytes) (i : Nat) (z : Key) (h : 18 ≤ i) :
    readCounts w i z = none := by
  have he : registry[i]? = none := List.getElem?_eq_none (Eq.mpr (congrArg (fun n : Nat => n ≤ i) registry_facts.1) h)
  cases hf : D1Whole.readFile w <;> simp [readCounts, hf, he]

end CountedEvent
