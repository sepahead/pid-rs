import A2Proof
import Layers

open A2 CountOrder Finset
set_option autoImplicit false
namespace OrderOnly

private theorem product (w : Word) (q : Vec) (hw : w.Nodup) :
    eval w q = ∏ t ∈ w.toFinset, factor t q := by
  induction w with
  | nil => simp [eval]
  | cons t ts ih =>
    rw [List.nodup_cons] at hw
    rw [eval, ih hw.2, List.toFinset_cons, prod_insert (by simpa using hw.1)]

private theorem distinct : ∀ i : A2.Node, (zeta i).Nodup := by decide

/-- This bridge refers to the original rows. The recursive solver does not. -/
theorem mask_product (q : Vec) (i : A2.Node) :
    ∏ j ∈ down i, q j = act zeta q i := by
  unfold act
  rw [product _ q (distinct i)]
  refine prod_bij (fun j _ => (true,j)) ?_ ?_ ?_ ?_
  · intro j hj
    exact List.mem_toFinset.mpr ((semantic_zeta i j).mpr (mem_filter.mp hj).2)
  · intro j _ k _ h
    exact (Prod.mk.inj h).2
  · rintro ⟨sgn,j⟩ h
    have ht := List.mem_toFinset.mp h
    cases sgn
    · exact False.elim ((literal_zeta i j).2 ht)
    · exact ⟨j, mem_filter.mpr ⟨mem_univ _, (semantic_zeta i j).mp ht⟩, rfl⟩
  · intros
    rfl

theorem seven (q : Vec) (h : ∀ j, 0 < q j) (i : A2.Node) :
    solve q 7 i = act mobius q i :=
  unique q (act mobius q) (fun j => eval_positive (mobius j) q h)
    (fun j => (mask_product _ j).trans (recover_cumulatives q h j)) 7 i (limits i).2

end OrderOnly
