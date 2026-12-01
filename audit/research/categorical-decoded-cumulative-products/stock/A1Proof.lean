prelude
import A1Model
import Init.Omega
namespace A1
open D1Whole (Key Row Table Bytes)
open CountedEvent (Counts Mask)

theorem terms_exact (rs : Table) (ms : List Mask) :
    terms rs ms = rs.map (fun r => (r, CountedEvent.mathematicalCounts rs ms r.2)) := by
  simp only [terms, CountedEvent.observed_exact]

theorem terms_rows (rs : Table) (ms : List Mask) : (terms rs ms).map Prod.fst = rs := by
  simp [terms, List.map_map, Function.comp_def]

theorem term_iff (w : Bytes) (i : Nat) (rs : Table) (es : List Entry) (r : Row) (v : Counts)
    (ok : readTerms w i = some (rs,es)) :
    (r,v) ∈ es ↔ r ∈ rs ∧ CountedEvent.readCounts w i r.2 = some (rs,v) := by
  unfold readTerms at ok
  cases hw : D1Whole.readFile w
  case none => simp [hw] at ok
  case some rows =>
    cases hm : CountedEvent.registry[i]?
    case none => simp [hw, hm] at ok
    case some ms =>
      simp [hw, hm] at ok
      rcases ok with ⟨rfl,rfl⟩
      constructor
      · intro h
        rcases List.mem_map.mp h with ⟨a,ha,eq⟩
        cases eq
        refine ⟨ha,?_⟩
        simp [CountedEvent.readCounts, hw, hm]
      · rintro ⟨hr,hv⟩
        simp [CountedEvent.readCounts, hw, hm] at hv
        subst v
        exact List.mem_map_of_mem hr

theorem accepted_terms (w : Bytes) (i : Nat) (rs : Table) (es : List Entry)
    (ok : readTerms w i = some (rs,es)) :
    D1Whole.admitted rs ∧ es.map Prod.fst = rs ∧
    ∀ r v, (r,v) ∈ es → 0 < r.1 ∧ D1Whole.weight rs r.2 = r.1 ∧
      r.1 ≤ v.v ∧ v.v ≤ v.u ∧ v.u ≤ v.n ∧ v.v ≤ v.t ∧ v.t ≤ v.n := by
  have saved := ok
  unfold readTerms at ok
  cases hw : D1Whole.readFile w
  case none => simp [hw] at ok
  case some rows =>
    cases hm : CountedEvent.registry[i]?
    case none => simp [hw, hm] at ok
    case some ms =>
      simp [hw, hm] at ok
      rcases ok with ⟨rfl,rfl⟩
      have ha := ((D1Whole.file_iff w rows).mp hw).1
      refine ⟨ha, terms_rows _ _, ?_⟩
      intro r v h
      obtain ⟨hr,hv⟩ := (term_iff w i rows _ r v saved).mp h
      have hrw := (D1Whole.map_graph rows ha r.2 r.1).mp hr
      have hp : 0 < D1Whole.weight rows r.2 := by
        rw [hrw.2]
        exact hrw.1
      have hb := CountedEvent.decoded_bounds w i r.2 rows v hv hp
      refine ⟨hrw.1,hrw.2,?_⟩
      simpa only [hrw.2] using hb.2

theorem fold_net (es : List Entry) :
    fold .net es = div (fold .informative es) (fold .misinformative es) := by
  induction es
  case nil => rfl
  case cons e es ih =>
    simp [fold, ih, localFactor, mul, div, power, Nat.mul_pow, Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]

theorem factor_positive (c : Part) (v : Counts)
    (hn : 0 < v.n) (hu : 0 < v.u) (ht : 0 < v.t) (hv : 0 < v.v) :
    positive (localFactor c v) := by
  cases c
  case informative => exact ⟨hn,hu⟩
  case misinformative => exact ⟨ht,hv⟩
  case net => exact ⟨Nat.mul_pos hn hv, Nat.mul_pos hu ht⟩

theorem fold_positive (c : Part) (es : List Entry)
    (h : ∀ e ∈ es, positive (localFactor c e.2)) : positive (fold c es) := by
  induction es
  case nil => exact ⟨Nat.zero_lt_one,Nat.zero_lt_one⟩
  case cons e es ih =>
    have he := h e List.mem_cons_self
    have htail : ∀ a ∈ es, positive (localFactor c a.2) := by
      intro a ha
      exact h a (List.mem_cons_of_mem e ha)
    have ht := ih htail
    exact ⟨Nat.mul_pos (Nat.pow_pos he.1) ht.1, Nat.mul_pos (Nat.pow_pos he.2) ht.2⟩

theorem fold_scalar (c : Part) (get : Key → Counts) (rs : Table) :
    fold c (rs.map fun r => (r, get r.2)) = localFactor c (fourProducts get rs) := by
  cases c <;> induction rs
  case informative.nil => rfl
  case informative.cons r rs ih =>
    simp [fold, localFactor, fourProducts, natFold, power, mul, ih]
  case misinformative.nil => rfl
  case misinformative.cons r rs ih =>
    simp [fold, localFactor, fourProducts, natFold, power, mul, ih]
  case net.nil => rfl
  case net.cons r rs ih =>
    simp [fold, localFactor, fourProducts, natFold, power, mul, ih, Nat.mul_pow, Nat.mul_assoc, Nat.mul_left_comm]

theorem cumulative_reference (rs : Table) (ms : List Mask) (c : Part) :
    cumulative rs ms c = reference rs ms c := by
  unfold cumulative reference
  rw [terms_exact]
  exact fold_scalar _ _ _

theorem decoded_product_iff (w : Bytes) (i : Nat) (c : Part) (q : Ratio) :
    readCumulative w c i = some q ↔
    ∃ rs ms, D1Whole.admitted rs ∧ w = D1Whole.emit rs ∧
      CountedEvent.registry[i]? = some ms ∧ q = reference rs ms c := by
  constructor
  · intro ok
    cases hw : D1Whole.readFile w
    case none => simp [readCumulative, readTerms, hw] at ok
    case some rs =>
      cases hm : CountedEvent.registry[i]?
      case none => simp [readCumulative, readTerms, hw, hm] at ok
      case some ms =>
        have hq : cumulative rs ms c = q := by
          simpa [readCumulative, readTerms, hw, hm, cumulative] using ok
        have hf := (D1Whole.file_iff w rs).mp hw
        exact ⟨rs,ms,hf.1,hf.2,rfl,hq.symm.trans (cumulative_reference _ _ _)⟩
  · rintro ⟨rs,ms,ha,hw,hm,rfl⟩
    have hf := (D1Whole.file_iff w rs).mpr ⟨ha,hw⟩
    simpa [readCumulative, readTerms, hf, hm, cumulative] using congrArg some (cumulative_reference rs ms c)

theorem decoded_positive (w : Bytes) (i : Nat) (c : Part) (q : Ratio)
    (ok : readCumulative w c i = some q) : positive q := by
  cases hx : readTerms w i
  case none => simp [readCumulative, hx] at ok
  case some xs =>
    rcases xs with ⟨rs,es⟩
    have hq : fold c es = q := by
      simpa [readCumulative, hx] using ok
    rw [← hq]
    apply fold_positive
    intro e he
    rcases e with ⟨r,v⟩
    obtain ⟨hp,hw,hv,hu,hn,ht,hnt⟩ := (accepted_terms w i rs es hx).2.2 r v he
    have goodV : 0 < v.v := Nat.lt_of_lt_of_le hp hv
    have goodU : 0 < v.u := Nat.lt_of_lt_of_le goodV hu
    exact factor_positive c v (Nat.lt_of_lt_of_le goodU hn) goodU (Nat.lt_of_lt_of_le goodV ht) goodV

theorem local_fold_quotient (rs : Table) (ms : List Mask) :
    cumulative rs ms .net = div (cumulative rs ms .informative) (cumulative rs ms .misinformative) := by
  exact fold_net _

theorem index_components (c : Part) (i : Fin 18) :
    indexed (offset c + i.val) = (c, node i) ∧ offset c + i.val < 54 := by
  have hi := i.isLt
  have par : partAt (offset c + i.val) = c := by
    cases c
    case informative => simp [offset,partAt,hi]
    case misinformative =>
      have h1 : ¬ 18 + i.val < 18 := by
        omega
      have h2 : 18 + i.val < 36 := by
        omega
      simp [offset,partAt,h1,h2]
    case net =>
      have h1 : ¬ 36 + i.val < 18 := by
        omega
      have h2 : ¬ 36 + i.val < 36 := by
        omega
      simp [offset,partAt,h1,h2]
  have hmod : (offset c + i.val) % 18 = i.val := by
    cases c <;> simp only [offset] <;> omega
  have he : (⟨(offset c+i.val)%18,Nat.mod_lt _ (by decide)⟩ : Fin 18) = i := Fin.ext hmod
  have hb : offset c + i.val < 54 := by
    cases c <;> simp only [offset] <;> omega
  refine ⟨?_,hb⟩
  unfold indexed
  rw [par,he]

theorem every_slot (j : Fin 54) :
    offset (partAt j.val) + j.val % 18 = j.val := by
  have hj := j.isLt
  unfold partAt
  split
  next h => simp only [offset] <;> omega
  next h => split <;> simp only [offset] <;> omega

theorem slot_unique (c d : Part) (i j : Fin 18)
    (same : offset c + i.val = offset d + j.val) : c = d ∧ i = j := by
  have hi := i.isLt
  have hj := j.isLt
  cases c <;> cases d <;> simp_all [offset, Fin.ext_iff] <;> omega

theorem exact_pack_length (rs : Table) : (pack rs).length = 54 := by
  simp [pack]

theorem decoded_54 (w : Bytes) (rs : Table) (ok : D1Whole.readFile w = some rs)
    (c : Part) (i : Fin 18) :
    ∃ xs, read54 w = some xs ∧ xs.length = 54 ∧
      xs[offset c + i.val]? = some (c, node i, reference rs (node i) c) ∧
      positive (reference rs (node i) c) := by
  have hh := index_components c i
  have file := (D1Whole.file_iff w rs).mp ok
  have hi : i.val < CountedEvent.registry.length := by
    simpa only [CountedEvent.registry_facts.1] using i.isLt
  have here : CountedEvent.registry[i.val]? = some (node i) := List.getElem?_eq_getElem hi
  have got := (decoded_product_iff w i.val c (reference rs (node i) c)).mpr ⟨rs,node i,file.1,file.2,here,rfl⟩
  refine ⟨pack rs,?_,exact_pack_length rs,?_,decoded_positive w i.val c _ got⟩
  · simp [read54,ok]
  · simp only [pack,List.getElem?_map,List.getElem?_range hh.2,Option.map_some,item,hh.1,cumulative_reference]

theorem bad_input (w : Bytes) (h : D1Whole.readFile w = none) :
    read54 w = none ∧ ∀ c i, readCumulative w c i = none := by
  simp [read54,readCumulative,readTerms,h]

theorem bad_node (w : Bytes) (c : Part) (i : Nat) (h : 18 ≤ i) :
    readCumulative w c i = none := by
  have hi : CountedEvent.registry.length ≤ i := by
    simpa only [CountedEvent.registry_facts.1] using h
  have hm := List.getElem?_eq_none hi
  cases hw : D1Whole.readFile w <;> simp [readCumulative,readTerms,hw,hm]

end A1
