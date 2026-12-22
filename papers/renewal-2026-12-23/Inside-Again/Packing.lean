import Mathlib

/-! A subgroup H translates the two energy labels in opposite directions.
For any fixed first label, an admissible second label occupies its entire H-coset
in the counting argument, even though only one member can be admissible. -/
namespace Packing
open scoped Classical
variable {G : Type*} [AddCommGroup G] [Fintype G]

def Good (a : G → ℤ) (H : AddSubgroup G) (x y : G) :=
  ∀ t : H, a (x-(t:G))+a (y+(t:G))=a x+a y

omit [Fintype G] in
theorem pairUnique (a : G → ℤ) (inj : Function.Injective a)
    (H : AddSubgroup G) [Fintype H] (x y z : G)
    (u : Good a H x y) (v : Good a H x z) (s : H) (hs : z=y+(s:G)) :
    z=y := by
  have h1 : (∑ i : H, a (z+(i:G))) = ∑ i : H, a (y+(i:G)) := by
    rw [hs]
    simpa only [show ∀ i : H, (Equiv.addLeft s) i = s+i from fun _ => rfl,AddSubgroup.coe_add,add_assoc] using
      (Equiv.sum_comp (Equiv.addLeft s) (fun i : H => a (y+(i:G))))
  have h2 : ∑ i : H, (a (z+(i:G))-a (y+(i:G))) = ∑ _ : H, (a z-a y) := by
    apply Finset.sum_congr rfl
    intro i _
    linarith [u i,v i]
  rw [Finset.sum_sub_distrib,h1,sub_self,Finset.sum_const,Finset.card_univ,nsmul_eq_mul] at h2
  have hn : (Fintype.card H:ℤ) ≠ 0 := by positivity
  exact inj (sub_eq_zero.mp ((mul_eq_zero.mp h2.symm).resolve_left hn))

noncomputable def choices (a : G → ℤ) (H : AddSubgroup G) :=
  Finset.univ.filter (fun p : G × G => Good a H p.1 p.2)

theorem pack (a : G → ℤ) (inj : Function.Injective a) (H : AddSubgroup G) [Fintype H] :
    (choices a H).card * Fintype.card H ≤ (Fintype.card G)^2 := by
  let F : ↥(choices a H) × H → G × G := fun q => (q.1.val.1,q.1.val.2+(q.2:G))
  have inject : Function.Injective F := by
    rintro ⟨⟨⟨x,y⟩,hp⟩,i⟩ ⟨⟨⟨u,z⟩,hq⟩,j⟩ e
    change (x,y+(i:G))=(u,z+(j:G)) at e
    obtain ⟨rfl,h⟩ := Prod.mk.inj e
    have h1 : Good a H x y := (Finset.mem_filter.mp hp).2
    have h2 : Good a H x z := (Finset.mem_filter.mp hq).2
    have hz : z=y+((i-j:H):G) := by rw [AddSubgroup.coe_sub,←add_sub_assoc,h,add_sub_cancel_right]
    have eq := pairUnique a inj H x y z h1 h2 (i-j) hz
    clear hz
    subst z
    have eij : i=j := Subtype.ext (add_left_cancel h)
    subst j
    rfl
  simpa only [Fintype.card_prod,Fintype.card_coe,sq] using Fintype.card_le_of_injective F inject

end Packing

#print axioms Packing.pairUnique
#print axioms Packing.pack
