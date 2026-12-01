prelude
import WholeModel
import Fixtures

namespace D1Whole

theorem literal_iff (p w r : Bytes) : takeLit p w = some r ↔ w = p ++ r := by
  unfold takeLit
  constructor
  · intro h
    split at h
    next ht =>
      have hd : w.drop p.length = r := Option.some.inj h
      have he := List.take_append_drop p.length w
      rw [ht, hd] at he
      exact he.symm
    next => contradiction
  · rintro rfl
    simp

theorem before_exact {α : Type} (p : Bytes) (f : Field α) (h : D1Array.Exact f) :
    D1Array.Exact (before p f) := by
  intro w a r
  change (takeLit p w).bind f.read = some (a,r) ↔ f.allowed a ∧ w = (p ++ f.emit a) ++ r
  rw [Option.bind_eq_some_iff]
  constructor
  · rintro ⟨s, hp, hf⟩
    rcases (h s a r).mp hf with ⟨ha, hs⟩
    rw [(literal_iff p w s).mp hp, hs, List.append_assoc]
    exact ⟨ha,rfl⟩
  · rintro ⟨ha, rfl⟩
    refine ⟨f.emit a ++ r, ?_, (h _ _ _).mpr ⟨ha,rfl⟩⟩
    exact (literal_iff _ _ _).mpr (List.append_assoc _ _ _)

theorem after_exact {α : Type} (f : Field α) (p : Bytes) (h : D1Array.Exact f) :
    D1Array.Exact (after f p) := by
  intro w a r
  simp only [after, Option.bind_eq_some_iff, Option.map_eq_some_iff]
  constructor
  · rintro ⟨⟨b, s⟩, hb, z, hz, he⟩
    cases he
    rcases (h w b s).mp hb with ⟨ha, hw⟩
    change takeLit p s = some r at hz
    rw [hw, (literal_iff p s r).mp hz, List.append_assoc]
    exact ⟨ha,rfl⟩
  · rintro ⟨ha,rfl⟩
    exact ⟨(a,p ++ r), (h _ _ _).mpr ⟨ha, List.append_assoc _ _ _⟩, r, (literal_iff _ _ _).mpr rfl, rfl⟩

theorem seq_exact {α β : Type} (f : Field α) (g : Field β)
    (hf : D1Array.Exact f) (hg : D1Array.Exact g) : D1Array.Exact (seq f g) := by
  intro w a r
  rcases a with ⟨a,b⟩
  simp only [seq, Option.bind_eq_some_iff, Option.map_eq_some_iff]
  constructor
  · rintro ⟨⟨c,s⟩, hc, ⟨d,z⟩, hd, he⟩
    cases he
    rcases (hf w c s).mp hc with ⟨ha,hw⟩
    rcases (hg s d z).mp hd with ⟨hb,hs⟩
    rw [hw, hs, List.append_assoc]
    exact ⟨⟨ha,hb⟩,rfl⟩
  · rintro ⟨⟨ha,hb⟩,rfl⟩
    exact ⟨(a,g.emit b ++ r), (hf _ _ _).mpr ⟨ha,List.append_assoc _ _ _⟩, (b,r), (hg _ _ _).mpr ⟨hb,rfl⟩,rfl⟩

theorem quote_complete (ds r : Bytes) (h : quoteFree ds) :
    endQuote (ds ++ 34 :: r) = some (ds, r) := by
  induction ds
  case nil =>
    simp [endQuote]
  case cons b ds ih =>
    have hb : b ≠ 34 := h b List.mem_cons_self
    have ht : quoteFree ds := fun z hz => h z (List.mem_cons_of_mem b hz)
    simp [endQuote, hb, ih ht]

theorem quote_sound (w ds r : Bytes) (h : endQuote w = some (ds, r)) :
    quoteFree ds ∧ w = ds ++ 34 :: r := by
  induction w generalizing ds r
  case nil =>
    simp [endQuote] at h
  case cons b w ih =>
    by_cases hb : b = 34
    · subst b
      simp [endQuote] at h
      rcases h with ⟨rfl,rfl⟩
      simp [quoteFree]
    · simp only [endQuote, ite_eq_right hb, Option.map_eq_some_iff] at h
      rcases h with ⟨⟨ts,ss⟩, hs, he⟩
      cases he
      rcases ih ts ss hs with ⟨ht,hw⟩
      constructor
      · intro x hx
        rcases List.mem_cons.mp hx with ha | ha
        · subst x
          exact hb
        · exact ht x ha
      · simp [hw]

theorem quoted_exact : D1Array.Exact quoted := by
  apply before_exact
  intro w a r
  constructor
  · intro h
    simpa [throughQuote, List.append_assoc] using quote_sound w a r h
  · rintro ⟨ha,rfl⟩
    simpa [throughQuote, List.append_assoc] using quote_complete a r ha

theorem decimal_char (n : Nat) (c : Char) (h : c ∈ Nat.toDigits 10 n) :
    charOf (byteOf c) = c ∧ 48 ≤ (byteOf c).toNat ∧ (byteOf c).toNat ≤ 57 := by
  have hd := Char.isDigit_iff_toNat.mp (Nat.isDigit_of_mem_toDigits (by decide) (by decide) h)
  change 48 ≤ c.toNat ∧ c.toNat ≤ 57 at hd
  have hs : c.toNat < 256 := (by omega)
  have hv : (byteOf c).toNat = c.toNat := UInt8.toNat_ofNat_of_lt' hs
  change Char.ofNat (byteOf c).toNat = c ∧ 48 ≤ (byteOf c).toNat ∧ (byteOf c).toNat ≤ 57
  rw [hv, Char.ofNat_toNat]
  exact ⟨rfl, hd⟩

theorem decimal_value (n : Nat) : number (digits n) = n := by
  unfold number digits
  rw [List.map_map]
  have eqs : (Nat.toDigits 10 n).map (fun c => charOf (byteOf c)) = (Nat.toDigits 10 n).map id := List.map_congr_left (fun c hc => (decimal_char n c hc).1)
  change Nat.ofDigitChars 10 ((Nat.toDigits 10 n).map (fun c => charOf (byteOf c))) 0 = n
  rw [eqs]
  simp

theorem decimal_quote_free (n : Nat) : quoteFree (digits n) := by
  intro b hb hq
  obtain ⟨c, hc, rfl⟩ := List.mem_map.mp hb
  have hn := (decimal_char n c hc).2.1
  rw [hq] at hn
  change 48 ≤ 34 at hn
  omega

theorem count_length_bound (n : Nat) (h : n < 2^8192) : (digits n).length ≤ 4096 := by
  rw [digits, List.length_map]
  apply (Nat.length_toDigits_le_iff (by decide) (by decide)).mpr
  apply Nat.lt_of_lt_of_le h
  have hp := Nat.pow_mul 2 2 4096
  have hb : 2 * 4096 = 8192 := rfl
  rw [hb] at hp
  rw [hp]
  exact Nat.pow_le_pow_left (show HPow.hPow (2 : Nat) (2 : Nat) ≤ (10 : Nat) from (by decide)) 4096

theorem count_exact : D1Array.Exact positiveCount := by
  intro w n r
  simp only [positiveCount, Option.bind_eq_some_iff]
  constructor
  · rintro ⟨⟨ds,s⟩, hd, hn⟩
    split at hn
    next hok =>
      have he := Option.some.inj hn
      have hv := congrArg Prod.fst he
      have hz := congrArg Prod.snd he
      change number ds = n at hv
      change s = r at hz
      obtain ⟨hfree,hw⟩ := (quoted_exact w ds s).mp hd
      rw [← hv, ← hz]
      constructor
      · refine ⟨hok.1,?_⟩
        rw [← hok.2.2]
        exact hok.2.1
      · rw [← hok.2.2]
        exact hw
    next => contradiction
  · rintro ⟨⟨hn,hl⟩,rfl⟩
    refine ⟨(digits n,r),(quoted_exact _ _ _).mpr ⟨decimal_quote_free n,rfl⟩,?_⟩
    simp [decimal_value,hn,hl]

theorem state_exact : D1Array.Exact state := by
  intro w ts r
  change D1Array.read D1Array.token 64 w = some (ts,r) ↔ (ts ≠ [] ∧ ts.length ≤ 64 ∧ (∀ t ∈ ts, D1Token.Admissible t)) ∧ w = D1Array.put D1Array.token ts ++ r
  simpa only [and_assoc] using D1Array.state_iff w ts r

theorem row_exact : D1Array.Exact row := by
  unfold row
  apply before_exact
  apply seq_exact _ _ count_exact
  apply before_exact
  apply seq_exact _ _ state_exact
  apply before_exact
  apply seq_exact _ _ state_exact
  apply before_exact
  apply seq_exact _ _ state_exact
  apply before_exact
  exact after_exact state _ state_exact

theorem shape_exact : D1Array.Exact shape := by
  unfold shape
  apply after_exact
  apply before_exact
  intro w rs r
  change D1Array.read row 1024 w = some (rs,r) ↔ (rs ≠ [] ∧ rs.length ≤ 1024 ∧ D1Array.All row rs) ∧ w = D1Array.put row rs ++ r
  simpa only [and_assoc] using D1Array.array_iff row row_exact 1024 w rs r

theorem prefix_iff (w : Bytes) (rs : Table) (r : Bytes) :
    readPrefix w = some (rs, r) ↔ admitted rs ∧ w = emit rs ++ r := by
  unfold readPrefix
  rw [Option.bind_eq_some_iff]
  constructor
  · rintro ⟨⟨xs,s⟩, hs, e⟩
    split at e
    next hb =>
      cases Option.some.inj e
      obtain ⟨ha,hw⟩ := (shape_exact _ _ _).mp hs
      exact ⟨⟨ha.1,ha.2.1,ha.2.2,hb⟩,hw⟩
    next => contradiction
  · rintro ⟨⟨hne,hl,ha,hb⟩,rfl⟩
    refine ⟨(rs,r),(shape_exact _ _ _).mpr ⟨⟨hne,hl,ha⟩,rfl⟩,?_⟩
    simp [hb]

theorem file_iff (w : Bytes) (rs : Table) :
    readFile w = some rs ↔ admitted rs ∧ w = emit rs := by
  unfold readFile
  constructor
  · intro h
    split at h
    next hl =>
      rw [Option.bind_eq_some_iff] at h
      rcases h with ⟨⟨xs,r⟩,hp,he⟩
      split at he
      next hr =>
        change r = [] at hr
        subst r
        cases Option.some.inj he
        simpa using (prefix_iff w _ []).mp hp
      next => contradiction
    next => contradiction
  · rintro ⟨ha,rfl⟩
    have hb : (emit rs).length ≤ 4194304 := ha.2.2.2.2.2
    rw [ite_eq_left hb,Option.bind_eq_some_iff]
    refine ⟨(rs,[]),?_,?_⟩
    · apply (prefix_iff _ _ _).mpr
      simp [ha]
    · simp

theorem prefix_unique (xs ys : Table) (s : Bytes) (hx : admitted xs) (hy : admitted ys)
    (e : emit xs ++ s = emit ys) : xs = ys ∧ s = [] := by
  have h1 := (prefix_iff (emit xs ++ s) xs s).mpr ⟨hx,rfl⟩
  have h2 := (prefix_iff (emit ys ++ []) ys []).mpr ⟨hy,rfl⟩
  rw [e] at h1
  rw [List.append_nil] at h2
  rw [h1] at h2
  simpa using h2

theorem prefix_size (w r : Bytes) (rs : Table) (h : readPrefix w = some (rs, r)) :
    (emit rs).length ≤ 4194304 ∧ w.length = (emit rs).length + r.length := by
  obtain ⟨ha,hw⟩ := (prefix_iff w rs r).mp h
  refine ⟨ha.2.2.2.2.2,?_⟩
  rw [hw, List.length_append]

theorem state_min_size (s : State) (h : validState s) : 5 ≤ (state.emit s).length := by
  have he := (state_exact (state.emit s ++ []) s []).mpr ⟨h,rfl⟩
  exact (D1Array.consumed_size _ _ _ he).1

theorem row_min_size (q : Row) (h : validRow q) : 70 ≤ (row.emit q).length := by
  have ha := state_min_size _ h.2.1
  have hb := state_min_size _ h.2.2.1
  have hc := state_min_size _ h.2.2.2.1
  have ht := state_min_size _ h.2.2.2.2
  have hd := Nat.length_toDigits_pos (b := 10) (n := q.1)
  have hl : (digits q.1).length = (Nat.toDigits 10 q.1).length := List.length_map byteOf
  simp only [row, before, after, seq, positiveCount, quoted, throughQuote, List.length_append, List.length_cons, List.length_nil]
  change 70 ≤ 9 + (1 + ((digits q.1).length + 1) + (18 + ((state.emit q.2.1).length + (1 + ((state.emit q.2.2.1).length + (1 + ((state.emit q.2.2.2.1).length + (17 + ((state.emit q.2.2.2.2).length + 1)))))))))
  omega

theorem file_min_size (rs : Table) (h : admitted rs) : 239 ≤ (emit rs).length := by
  have headLength : fileHead.length = 86 := rfl
  have tailLength : ending.length = 81 := rfl
  cases rs
  case nil => exact False.elim (h.1 rfl)
  case cons a as =>
    have hl := row_min_size a (h.2.2.1 _ List.mem_cons_self)
    cases as
    case nil =>
      simp only [emit, shape, after, before, nonemptyArray, D1Array.put, D1Array.putTail, List.length_append, List.length_cons, List.length_nil]
      omega
    case cons b bs =>
      simp only [emit, shape, after, before, nonemptyArray, D1Array.put, D1Array.putTail, List.length_append, List.length_cons]
      omega

theorem weight_of_member (rs : Table) (h : rs.Pairwise earlier)
    (k : Key) (n : Nat) (hm : (n,k) ∈ rs) : weight rs k = n := by
  induction rs
  case nil => simp at hm
  case cons a as ih =>
    rcases a with ⟨av,ak⟩
    rcases List.mem_cons.mp hm with e | hm
    · cases e
      simp [weight]
    · by_cases ek : k = ak
      · subst k
        have he := List.rel_of_pairwise_cons h hm
        exact False.elim (List.lt_irrefl _ he)
      · simp [weight,ek,ih h.tail hm]

theorem member_of_weight (rs : Table) (k : Key) (hp : 0 < weight rs k) :
    (weight rs k, k) ∈ rs := by
  induction rs
  case nil => simp [weight] at hp
  case cons a as ih =>
    rcases a with ⟨v,ak⟩
    by_cases hk : k = ak
    · subst k
      simp [weight]
    · simp [weight,hk] at hp
      simp [weight,hk,ih hp]

theorem map_graph (rs : Table) (h : admitted rs) (k : Key) (n : Nat) :
    (n,k) ∈ rs ↔ 0 < n ∧ weight rs k = n := by
  constructor
  · intro hm
    exact ⟨(h.2.2.1 (n,k) hm).1.1,weight_of_member _ h.2.2.2.1 _ _ hm⟩
  · rintro ⟨hp,hr⟩
    rw [← hr] at hp
    rw [← hr]
    exact member_of_weight _ _ hp

theorem sorted_map_ext (xs ys : Table) (hx : admitted xs) (hy : admitted ys)
    (hw : ∀ k, weight xs k = weight ys k) : xs = ys := by
  have h1 := hx.2.2.2.1
  have h2 := hy.2.2.2.1
  refine List.Perm.eq_of_pairwise ?_ h1 h2 ?_
  · intro a b _ _ hab hba
    exact False.elim (List.lt_asymm hab hba)
  · refine (List.perm_ext_iff_of_nodup ?_ ?_).mpr ?_
    · apply h1.imp
      intro a b he eq
      subst b
      exact List.lt_irrefl _ he
    · apply h2.imp
      intro a b he eq
      subst b
      exact List.lt_irrefl _ he
    · rintro ⟨n,k⟩
      rw [map_graph _ hx, map_graph _ hy, hw k]

theorem map_wire_iff (xs ys : Table) (hx : admitted xs) (hy : admitted ys) :
    emit xs = emit ys ↔ ∀ k, weight xs k = weight ys k := by
  constructor
  · intro e k
    have he := prefix_unique xs ys [] hx hy (List.append_nil _ |>.trans e)
    rw [he.1]
  · intro hw
    rw [sorted_map_ext xs ys hx hy hw]

theorem two_tables_admitted : admitted Fixtures.unitRows ∧ admitted Fixtures.prefixRows := by
  refine (fun rowUpper : ∀ q, validRow q → (row.emit q).length ≤ 40000 => ?_) ?_
  · have large := Nat.pow_le_pow_right (show 0 < 2 from (by decide)) (show 5 ≤ 8192 from (by decide))
    have headLength : fileHead.length = 86 := rfl
    have tailLength : ending.length = 81 := rfl
    constructor
    · refine ⟨(by decide),(by decide),?_,?_,?_,?_⟩
      · intro q hq
        simp [Fixtures.unitRows] at hq
        subst q
        simp [validRow, validState, D1Token.Admissible, digits, ascii, D1Token.tokenByte]
        decide
      · decide
      · exact Nat.lt_of_lt_of_le (by decide) large
      · simp [Fixtures.unitRows, shape, before, after, nonemptyArray, row, seq, positiveCount, state, D1Array.put, D1Array.putTail, D1Array.token, D1Token.emit, quoted, throughQuote, ascii, headLength, tailLength, digits]
        decide
    · refine (fun allGood : ∀ q ∈ Fixtures.prefixRows, validRow q => ?_) ?_
      · refine ⟨(by decide),(by decide),allGood,?_,?_,?_⟩
        · decide
        · exact Nat.lt_of_lt_of_le (by decide) large
        · have bounds : ∀ q ∈ Fixtures.prefixRows, (row.emit q).length ≤ 40000 := fun q hq => rowUpper q (allGood q hq)
          have r0 := bounds _ List.mem_cons_self
          have r1 := bounds _ (List.mem_cons_of_mem _ List.mem_cons_self)
          have r2 := bounds _ (List.mem_cons_of_mem _ (List.mem_cons_of_mem _ List.mem_cons_self))
          simp only [Fixtures.prefixRows, shape, after, before, nonemptyArray, D1Array.put, D1Array.putTail, List.length_append, List.length_cons, List.length_nil, headLength, tailLength]
          omega
      · intro q hq
        simp [Fixtures.prefixRows] at hq
        rcases hq with e | e | e
        · subst q
          simp [validRow, validState, D1Token.Admissible, digits, ascii, D1Token.tokenByte]
          decide
        · subst q
          simp [validRow, validState, D1Token.Admissible, digits, ascii, D1Token.tokenByte]
          decide
        · subst q
          simp [validRow, validState, D1Token.Admissible, digits, ascii, D1Token.tokenByte]
          decide
  · refine (fun stateUpper : ∀ s, validState s → (state.emit s).length ≤ 8385 => ?_) ?_
    · intro q h
      have ha := stateUpper _ h.2.1
      have hb := stateUpper _ h.2.2.1
      have hc := stateUpper _ h.2.2.2.1
      have ht := stateUpper _ h.2.2.2.2
      have hd := h.1.2
      simp only [row, before, after, seq, positiveCount, quoted, throughQuote, List.length_append, List.length_cons, List.length_nil]
      change 9 + (1 + ((digits q.1).length + 1) + (18 + ((state.emit q.2.1).length + (1 + ((state.emit q.2.2.1).length + (1 + ((state.emit q.2.2.2.1).length + (17 + ((state.emit q.2.2.2.2).length + 1))))))))) ≤ 40000
      omega
    · intro s h
      have he := (state_exact (state.emit s ++ []) s []).mpr ⟨h,rfl⟩
      exact (D1Array.consumed_size _ _ _ he).2.1

end D1Whole
