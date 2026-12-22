import Mathlib
import Packing
namespace Factor
open Packing
open scoped Classical
variable {G : Type*} [AddCommGroup G] [Fintype G]

/-- When the counting bound is tight every first label finds a reflecting partner
in every coset. This is a statement about the actual energy list. -/
theorem partner (a : G → ℤ) (inj : Function.Injective a) (H : AddSubgroup G) [Fintype H]
    (tight : (choices a H).card * Fintype.card H = (Fintype.card G)^2)
    (x y : G) : ∃ z, z-y ∈ H ∧ Good a H x z := by
  let F : ↥(choices a H) × H → G × G := fun q => (q.1.val.1,q.1.val.2+(q.2:G))
  have inject : Function.Injective F := by
    rintro ⟨⟨⟨b,c⟩,hp⟩,i⟩ ⟨⟨⟨u,z⟩,hq⟩,j⟩ e
    change (b,c+(i:G))=(u,z+(j:G)) at e
    obtain ⟨rfl,h⟩ := Prod.mk.inj e
    have h1 : Good a H b c := (Finset.mem_filter.mp hp).2
    have h2 : Good a H b z := (Finset.mem_filter.mp hq).2
    have hz : z=c+((i-j:H):G) := by rw [AddSubgroup.coe_sub,←add_sub_assoc,h,add_sub_cancel_right]
    have eq := pairUnique a inj H b c z h1 h2 (i-j) hz
    clear hz
    subst z
    have eij : i=j := Subtype.ext (add_left_cancel h)
    subst j
    rfl
  have size : Fintype.card (↥(choices a H) × H) = Fintype.card (G × G) := by
    simpa only [Fintype.card_prod,Fintype.card_coe,sq] using tight
  have onto := (Fintype.bijective_iff_injective_and_card F).mpr ⟨inject,size⟩
  obtain ⟨⟨⟨⟨b,z⟩,hz⟩,i⟩,hi⟩ := onto.2 (x,y)
  change (b,z+(i:G))=(x,y) at hi
  obtain ⟨rfl,rfl⟩ := Prod.mk.inj hi
  exact ⟨z, by simp, (Finset.mem_filter.mp hz).2⟩

theorem translated (a : G → ℤ) (inj : Function.Injective a) (H : AddSubgroup G) [Fintype H]
    (tight : (choices a H).card * Fintype.card H = (Fintype.card G)^2)
    (u v : G) :
    ∃ z w, z-u ∈ H ∧ w-v ∈ H ∧
      ∀ t : H, a (z+(t:G)) - a z = a (w+(t:G)) - a w := by
  obtain ⟨z,hz,p⟩ := partner a inj H tight 0 u
  obtain ⟨w,hw,q⟩ := partner a inj H tight 0 v
  exact ⟨z,w,hz,hw,fun t => by linarith [p t,q t]⟩

theorem digit (a : G → ℤ) (inj : Function.Injective a) (H : AddSubgroup G) [Fintype H]
    (tight : (choices a H).card * Fintype.card H = (Fintype.card G)^2)
    (u : G) :
    ∃ b, b-u ∈ H ∧ ∀ t : H, a (b+(t:G)) = (a b - a 0) + a (t:G) := by
  obtain ⟨z,w,hz,hw,h⟩ := translated a inj H tight u 0
  simp only [sub_zero] at hw
  let q : H := ⟨w,hw⟩
  refine ⟨z-w, ?_, ?_⟩
  · rw [show z-w-u = z-u-w by abel]
    exact H.sub_mem hz hw
  · intro t
    have hh := h (t-q)
    have he := h (-q)
    simp only [q,AddSubgroup.coe_sub,AddSubgroup.coe_neg,add_neg_cancel,
      ←sub_eq_add_neg,show z+((t:G)-w)=z-w+(t:G) by abel,
      show w+((t:G)-w)=(t:G) by abel] at hh he
    linarith

end Factor

#print axioms Factor.partner
#print axioms Factor.translated
#print axioms Factor.digit
