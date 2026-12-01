prelude
import StateModel

namespace D1Array

theorem tail_complete {α : Type} (f : Field α) (good : Exact f)
    (xs : List α) (n : Nat) (r : Bytes) (bound : xs.length ≤ n) (ok : All f xs) :
    readTail f n (putTail f xs ++ r) = some (xs, r) := by
  induction xs generalizing n
  case nil =>
    cases n <;> simp [putTail, readTail]
  case cons a xs ih =>
    cases n
    case zero => simp at bound
    case succ n =>
      have ha : f.allowed a := ok a List.mem_cons_self
      have hs : All f xs := (List.forall_mem_cons.mp ok).2
      have hb : xs.length ≤ n := Nat.le_of_succ_le_succ bound
      have hr := (good (f.emit a ++ (putTail f xs ++ r)) a (putTail f xs ++ r)).mpr ⟨ha, rfl⟩
      have dt : (44 : UInt8) ≠ 93 := (by decide)
      simp [putTail, List.append_assoc, readTail, dt, hr, ih n hb hs]

theorem tail_sound {α : Type} (f : Field α) (good : Exact f)
    (n : Nat) (w : Bytes) (xs : List α) (r : Bytes)
    (h : readTail f n w = some (xs, r)) :
    xs.length ≤ n ∧ All f xs ∧ w = putTail f xs ++ r := by
  induction n generalizing w xs r
  case zero =>
    cases w
    case nil => simp [readTail] at h
    case cons d w =>
      by_cases hd : d = 93
      · subst d
        simp [readTail] at h
        rcases h with ⟨rfl, rfl⟩
        simp [All, putTail]
      · simp [readTail, hd] at h
  case succ n ih =>
    cases w
    case nil => simp [readTail] at h
    case cons d w =>
      by_cases hd : d = 93
      · subst d
        simp [readTail] at h
        rcases h with ⟨rfl, rfl⟩
        simp [All, putTail]
      by_cases hc : d = 44
      · subst d
        cases ha : f.read w
        case none => simp [readTail, ha, hd] at h
        case some p =>
          rcases p with ⟨a, wa⟩
          cases ht : readTail f n wa
          case none => simp [readTail, ha, ht, hd] at h
          case some q =>
            rcases q with ⟨as, sf⟩
            simp [readTail, ha, ht, hd] at h
            rcases h with ⟨rfl, rfl⟩
            obtain ⟨hn, hok, hb⟩ := ih wa as sf ht
            obtain ⟨hx, hw⟩ := (good w a wa).mp ha
            constructor
            · exact Nat.succ_le_succ hn
            constructor
            · exact List.forall_mem_cons.mpr ⟨hx, hok⟩
            · simp [putTail, hw, hb, List.append_assoc]
      · simp [readTail, hd, hc] at h

theorem array_iff {α : Type} (f : Field α) (good : Exact f)
    (n : Nat) (w : Bytes) (xs : List α) (r : Bytes) :
    read f n w = some (xs, r) ↔
      xs ≠ [] ∧ xs.length ≤ n ∧ All f xs ∧ w = put f xs ++ r := by
  constructor
  · intro h
    cases n
    case zero => simp [read] at h
    case succ n =>
      cases w
      case nil => simp [read] at h
      case cons d w =>
        by_cases hd : d = 91
        · subst d
          cases ha : f.read w
          case none => simp [read, ha] at h
          case some p =>
            rcases p with ⟨a, wa⟩
            cases ht : readTail f n wa
            case none => simp [read, ha, ht] at h
            case some q =>
              rcases q with ⟨as, sf⟩
              simp [read, ha, ht] at h
              rcases h with ⟨rfl, rfl⟩
              obtain ⟨hn, hok, hb⟩ := tail_sound f good n wa as sf ht
              obtain ⟨hx, hw⟩ := (good w a wa).mp ha
              constructor
              · exact List.cons_ne_nil _ _
              constructor
              · exact Nat.succ_le_succ hn
              constructor
              · exact List.forall_mem_cons.mpr ⟨hx, hok⟩
              · simp [put, hw, hb, List.append_assoc]
        · simp [read, hd] at h
  · rintro ⟨hp, hn, hok, rfl⟩
    cases xs
    case nil => contradiction
    case cons a as =>
      cases n
      case zero => simp at hn
      case succ n =>
        have ha : f.allowed a := hok a List.mem_cons_self
        have hs : All f as := (List.forall_mem_cons.mp hok).2
        have hb : as.length ≤ n := Nat.le_of_succ_le_succ hn
        have hr := (good (f.emit a ++ (putTail f as ++ r)) a (putTail f as ++ r)).mpr ⟨ha, rfl⟩
        simp [put, List.append_assoc, read, hr, tail_complete f good as n r hb hs]

theorem state_iff (w : Bytes) (ts : List Bytes) (r : Bytes) :
    read token 64 w = some (ts, r) ↔
      ts ≠ [] ∧ ts.length ≤ 64 ∧ (∀ t ∈ ts, D1Token.Admissible t) ∧
      w = put token ts ++ r := by
  exact array_iff token D1Token.read_iff 64 w ts r

theorem state_prefix_free (xs ys : List Bytes) (extra : Bytes)
    (hx : xs ≠ [] ∧ xs.length ≤ 64 ∧ All token xs)
    (hy : ys ≠ [] ∧ ys.length ≤ 64 ∧ All token ys)
    (h : put token xs ++ extra = put token ys) : xs = ys ∧ extra = [] := by
  have x := (state_iff (put token xs ++ extra) xs extra).mpr ⟨hx.1, hx.2.1, hx.2.2, rfl⟩
  rw [h] at x
  have y := (state_iff (put token ys) ys []).mpr ⟨hy.1, hy.2.1, hy.2.2, (List.append_nil _).symm⟩
  rw [x] at y
  simpa using y

theorem tail_length (ts : List Bytes) :
    (putTail token ts).length = 1 + 3 * ts.length + size ts := by
  induction ts
  case nil => rfl
  case cons t ts ih =>
    simp [putTail, token, D1Token.emit, size] at *
    omega

theorem state_length (ts : List Bytes) (nonempty : ts ≠ []) :
    (put token ts).length = 1 + 3 * ts.length + size ts := by
  cases ts
  case nil => contradiction
  case cons t ts =>
    have h := tail_length ts
    simp [put, token, D1Token.emit, size] at *
    omega

theorem token_mass_bounds (ts : List Bytes) (ok : All token ts) :
    ts.length ≤ size ts ∧ size ts ≤ 128 * ts.length := by
  induction ts
  case nil => simp [size]
  case cons t ts ih =>
    have ht : D1Token.Admissible t := ok t List.mem_cons_self
    have hs : All token ts := (List.forall_mem_cons.mp ok).2
    have hlow := ht.1
    have hhigh := ht.2.1
    obtain ⟨a, b⟩ := ih hs
    simp [size] at *
    omega

theorem consumed_size (w : Bytes) (ts : List Bytes) (r : Bytes)
    (h : read token 64 w = some (ts, r)) :
    5 ≤ (put token ts).length ∧ (put token ts).length ≤ 8385 ∧
      w.length = (put token ts).length + r.length := by
  obtain ⟨hp, hn, ha, hw⟩ := (state_iff w ts r).mp h
  obtain ⟨slo, shi⟩ := token_mass_bounds ts ha
  have len := state_length ts hp
  have pos : 0 < ts.length := List.length_pos_iff.mpr hp
  constructor
  · omega
  constructor
  · omega
  rw [hw, List.length_append]

end D1Array
