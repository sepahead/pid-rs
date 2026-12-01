prelude
import A2Model
import Init.Omega
set_option maxRecDepth 16000
set_option maxHeartbeats 9000000
namespace A2

theorem interchange (a b c : Rat) : a * (b * c) = b * (a * c) := by
  rw [← Rat.mul_assoc, Rat.mul_comm a b, Rat.mul_assoc]

theorem four_mul (a b c d : Rat) : (a*b)*(c*d) = (a*c)*(b*d) := by
  rw [Rat.mul_assoc, Rat.mul_assoc, interchange b c d]

theorem factor_flip (t : Term) (q : Vec) : factor (flip t) q = (factor t q)⁻¹ := by
  rcases t with ⟨s,i⟩
  cases s <;> simp [flip, factor, Rat.inv_inv]

theorem factor_positive (t : Term) (q : Vec) (h : ∀ i, 0 < q i) : 0 < factor t q := by
  rcases t with ⟨s,i⟩
  cases s <;> simp [factor, Rat.inv_pos, h]

theorem eval_positive (w : Word) (q : Vec) (h : ∀ i, 0 < q i) : 0 < eval w q := by
  induction w
  case nil => exact (Rat.natCast_pos (a := 1)).2 (by decide)
  case cons t w ih => exact Rat.mul_pos (factor_positive t q h) ih

theorem eval_append (a b : Word) (q : Vec) : eval (a ++ b) q = eval a q * eval b q := by
  induction a
  case nil => simp [A2.eval]
  case cons t a ih => simp [A2.eval, ih, Rat.mul_assoc]

theorem eval_flipped (w : Word) (q : Vec) : eval (w.map flip) q = (eval w q)⁻¹ := by
  induction w
  case nil => exact (Rat.inv_eq_of_mul_eq_one (Rat.one_mul (1:Rat))).symm
  case cons t w ih =>
    simp only [List.map_cons, A2.eval, factor_flip, ih, Rat.inv_mul_rev]
    rw [Rat.mul_comm]

theorem eval_removed (t : Term) (w rest : Word) (q : Vec) (h : takeOut t w = some rest) : eval w q = factor t q * eval rest q := by
  induction w generalizing rest
  case nil => simp [takeOut] at h
  case cons b bs ih =>
    by_cases eq : t = b
    · subst b
      simp [takeOut] at h
      subst rest
      rfl
    · cases drop : takeOut t bs
      case none => simp [takeOut, eq, drop] at h
      case some tail =>
        simp [takeOut, eq, drop] at h
        subst rest
        simp only [A2.eval]
        rw [ih tail drop, interchange]

theorem eval_normal (w : Word) (q : Vec) (h : ∀ i, 0 < q i) : eval (normal w) q = eval w q := by
  induction w
  case nil => rfl
  case cons t ts ih =>
    cases drop : takeOut (flip t) (normal ts)
    case none => simp [normal, drop, A2.eval, ih]
    case some r =>
      have hx := eval_removed (flip t) (normal ts) r q drop
      rw [factor_flip] at hx
      simp only [normal, drop, A2.eval]
      rw [← ih, hx, ← Rat.mul_assoc, Rat.mul_inv_cancel _ (Rat.ne_of_gt (factor_positive t q h)), Rat.one_mul]

theorem eval_substitute (rule : Node → Word) (w : Word) (q : Vec) : eval (substitute rule w) q = eval w (act rule q) := by
  induction w
  case nil => rfl
  case cons t ts ih =>
    rcases t with ⟨s,i⟩
    cases s <;> simp [substitute, eval_append, eval_flipped, A2.eval, factor, act, ih]

theorem literal_zeta : ∀ i j : Node, ((true,j) ∈ zeta i ↔ CountOrder.Literals.expectedZeta i j = true) ∧ (false,j) ∉ zeta i := by
  decide

theorem semantic_zeta (i j : Node) : (true,j) ∈ zeta i ↔ CountOrder.bitOrder i j := by
  exact (literal_zeta i j).1.trans (CountOrder.row_bits i j)

theorem registry_agrees : ∀ i : Node, A1.node i = CountOrder.node i := by
  decide

theorem both_integer_inverses : ∀ i : Node, normal (substitute mobius (zeta i)) = [(true,i)] ∧ normal (substitute zeta (mobius i)) = [(true,i)] := by
  decide

theorem recover_cumulatives (q : Vec) (h : ∀ i, 0 < q i) (i : Node) : act zeta (act mobius q) i = q i := by
  change A2.eval (zeta i) (act mobius q) = q i
  rw [← eval_substitute, ← eval_normal _ q h, (both_integer_inverses i).1]
  simp [A2.eval, factor]

theorem recover_atoms (q : Vec) (h : ∀ i, 0 < q i) (i : Node) : act mobius (act zeta q) i = q i := by
  change A2.eval (mobius i) (act zeta q) = q i
  rw [← eval_substitute, ← eval_normal _ q h, (both_integer_inverses i).2]
  simp [A2.eval, factor]

theorem eval_one (w : Word) : eval w (fun _ => 1) = 1 := by
  have inv1 : (1:Rat)⁻¹ = 1 := Rat.inv_eq_of_mul_eq_one (Rat.one_mul (1:Rat))
  induction w
  case nil => rfl
  case cons t ts ih =>
    rcases t with ⟨s,i⟩
    cases s <;> simp [A2.eval, factor, ih, inv1]

theorem factor_mul (t : Term) (a b : Vec) : factor t (fun i => a i * b i) = factor t a * factor t b := by
  rcases t with ⟨s,i⟩
  cases s <;> simp [factor, Rat.inv_mul_rev, Rat.mul_comm]

theorem eval_mul (w : Word) (a b : Vec) : eval w (fun i => a i * b i) = eval w a * eval w b := by
  induction w
  case nil => simp [A2.eval]
  case cons t w ih => simp [A2.eval, factor_mul, ih, four_mul]

theorem eval_reciprocal (w : Word) (q : Vec) : eval w (fun i => (q i)⁻¹) = (eval w q)⁻¹ := by
  induction w
  case nil => exact (Rat.inv_eq_of_mul_eq_one (Rat.one_mul (1:Rat))).symm
  case cons t w ih =>
    rcases t with ⟨s,i⟩
    cases s <;> simp [A2.eval, factor, ih, Rat.inv_inv, Rat.inv_mul_rev, Rat.mul_comm]

theorem eval_quotient (w : Word) (a b : Vec) : eval w (fun i => a i / b i) = eval w a / eval w b := by
  simp only [Rat.div_def, eval_mul, eval_reciprocal]

theorem eval_power (w : Word) (q : Vec) (k : Nat) : eval w (fun i => q i ^ k) = eval w q ^ k := by
  induction k
  case zero => simp [eval_one]
  case succ k ih => simp only [Rat.pow_succ, eval_mul, ih]

theorem weighted_commutes (w : Word) (xs : Weighted) : eval w (weighted xs) = localAction w xs := by
  induction xs
  case nil => exact eval_one w
  case cons x xs ih =>
    rcases x with ⟨k,q⟩
    change A2.eval w (fun i => q i ^ k * weighted xs i) = A2.eval w q ^ k * localAction w xs
    rw [eval_mul, eval_power, ih]

theorem ratio_mul (a b : A1.Ratio) : asRat (A1.mul a b) = asRat a * asRat b := by
  rcases a with ⟨m,n⟩
  rcases b with ⟨u,v⟩
  simp [asRat, A1.mul, Rat.mkRat_mul_mkRat, Int.natCast_mul]

theorem ratio_power (a : A1.Ratio) (k : Nat) : asRat (A1.power a k) = asRat a ^ k := by
  rcases a with ⟨m,n⟩
  induction k
  case zero =>
    simp [A1.power, asRat]
    exact Rat.mkRat_self 1
  case succ k ih =>
    change asRat (A1.mul (A1.power (m,n) k) (m,n)) = asRat (m,n) ^ (k+1)
    rw [ratio_mul, ih, Rat.pow_succ]

theorem ratio_div (a b : A1.Ratio) : asRat (A1.div a b) = asRat a / asRat b := by
  have rev : (asRat b)⁻¹ = asRat (b.2,b.1) := by
    rcases b with ⟨m,n⟩
    change (mkRat (m:Int) n)⁻¹ = mkRat (n:Int) m
    rw [← Rat.divInt_ofNat, Rat.inv_divInt, Rat.divInt_ofNat]
  change asRat (A1.mul a (b.2,b.1)) = asRat a / asRat b
  rw [ratio_mul, Rat.div_def, rev]

theorem ratio_cross (a b : A1.Ratio) (ha : A1.positive a) (hb : A1.positive b) : asRat a = asRat b ↔ A1.sameRatio a b := by
  rcases a with ⟨m,n⟩
  rcases b with ⟨u,v⟩
  rcases ha with ⟨hm,hn⟩
  rcases hb with ⟨hu,hv⟩
  change mkRat (m:Int) n = mkRat (u:Int) v ↔ m*v = u*n
  rw [Rat.mkRat_eq_iff (Nat.ne_of_gt hn) (Nat.ne_of_gt hv)]
  simp only [← Int.natCast_mul, Int.natCast_inj]

theorem ratio_positive (a : A1.Ratio) (h : A1.positive a) : 0 < asRat a := by
  rcases a with ⟨m,n⟩
  rcases h with ⟨hm,hn⟩
  change 0 < mkRat (m:Int) n
  rw [Rat.mkRat_eq_div, Rat.div_def]
  exact Rat.mul_pos (Rat.natCast_pos.mpr hm) (Rat.inv_pos.mpr (Rat.natCast_pos.mpr hn))

theorem weighted_original_fold (base rs : D1Whole.Table) (c : A1.Part) (i : Node) : weighted (observationRows base c rs) i = asRat (A1.fold c (rs.map fun r => (r, CountedEvent.observe base (A1.node i) r.2))) := by
  induction rs
  case nil => exact (Rat.mkRat_self 1).symm
  case cons r rs ih =>
    change asRat (A1.localFactor c (CountedEvent.observe base (A1.node i) r.2)) ^ r.1 * weighted (observationRows base c rs) i = asRat (A1.mul (A1.power (A1.localFactor c (CountedEvent.observe base (A1.node i) r.2)) r.1) (A1.fold c (rs.map fun z => (z,CountedEvent.observe base (A1.node i) z.2))))
    rw [ratio_mul, ratio_power, ih]

theorem cumulative_from_rows (rs : D1Whole.Table) (c : A1.Part) : cumulative rs c = weighted (observationRows rs c rs) := by
  funext i
  exact (weighted_original_fold rs rs c i).symm

theorem atom_from_rows (rs : D1Whole.Table) (c : A1.Part) (i : Node) : atom rs c i = localAction (mobius i) (observationRows rs c rs) := by
  change A2.eval (mobius i) (cumulative rs c) = localAction (mobius i) (observationRows rs c rs)
  rw [cumulative_from_rows, weighted_commutes]

theorem signed_local_fold (es : List A1.Entry) : asRat (A1.fold .net es) = asRat (A1.fold .informative es) / asRat (A1.fold .misinformative es) := by
  have raw : A1.fold .net es = A1.div (A1.fold .informative es) (A1.fold .misinformative es) := by
    induction es
    case nil => rfl
    case cons e es ih =>
      simp only [A1.fold, ih, A1.localFactor, A1.mul, A1.div, A1.power, Nat.mul_pow, Prod.mk.injEq]
      constructor
      all_goals simp [Nat.mul_assoc, Nat.mul_comm, Nat.mul_left_comm]
  rw [raw, ratio_div]

theorem signed_atom_quotient (rs : D1Whole.Table) (i : Node) : atom rs .net i = atom rs .informative i / atom rs .misinformative i := by
  change A2.eval (mobius i) (cumulative rs .net) = A2.eval (mobius i) (cumulative rs .informative) / A2.eval (mobius i) (cumulative rs .misinformative)
  have h : cumulative rs .net = fun j => cumulative rs .informative j / cumulative rs .misinformative j := by
    funext j
    exact signed_local_fold (A1.terms rs (A1.node j))
  rw [h, eval_quotient]

theorem empirical_recovery (rs : D1Whole.Table) (c : A1.Part) (h : ∀ i, A1.positive (A1.cumulative rs (A1.node i) c)) (i : Node) : act zeta (atom rs c) i = cumulative rs c i ∧ 0 < atom rs c i := by
  have hp : ∀ j, 0 < cumulative rs c j := by
    intro j
    exact ratio_positive _ (h j)
  exact ⟨recover_cumulatives _ hp i, eval_positive _ _ hp⟩

theorem locations (l : Layer) (c : A1.Part) (i : Node) : locate (layerOffset l + A1.offset c + i.val) = (l,c,i) ∧ layerOffset l + A1.offset c + i.val < 108 := by
  revert i
  cases l <;> cases c <;> decide

theorem location_complete (j : Fin 108) : let id := locate j.val; layerOffset id.1 + A1.offset id.2.1 + id.2.2.val = j.val := by
  revert j
  decide

theorem decoded_layout (w : D1Whole.Bytes) (rs : D1Whole.Table) (ok : D1Whole.readFile w = some rs) (l : Layer) (c : A1.Part) (i : Node) : ∃ xs, read108 w = some xs ∧ xs.length = 108 ∧ xs[layerOffset l + A1.offset c + i.val]? = some (make rs l c i) := by
  refine ⟨pack rs, ?_, ?_, ?_⟩
  · simp [read108, ok]
  · simp [pack]
  · simp [pack, (locations l c i).2, coord, (locations l c i).1]

theorem bad_wire (w : D1Whole.Bytes) (bad : D1Whole.readFile w = none) : read108 w = none := by
  simp [read108, bad]

end A2
