import TrigFit
import TrigCount
import RolleBound
import NodeAverage
import LapPrice
noncomputable section
open Real TrigFit NodeAverage LapPrice
namespace FitNodes
variable {k : ℕ}

def nodes (k : ℕ) := Finset.univ.image (node k)

theorem number (k : ℕ) : (nodes k).card = k := by
  rw [nodes,Finset.card_image_of_injective _ (NodeAverage.strictMono k).injective]
  simp

theorem kernel (hk : 0 < k) (p : Table k) (h : evaluate (node k) p = 0) : p = 0 := by
  have both : ∀ x ∈ nodes k, value p x = 0 ∧ slope p x = 0 := by
    intro x hx
    obtain ⟨j,_,rfl⟩ := Finset.mem_image.mp hx
    exact ⟨congrArg Prod.fst (congrFun h j),congrArg Prod.snd (congrFun h j)⟩
  obtain ⟨T,nT,bT⟩ := RolleBound.gaps (first p) (nodes k) (fun x hx => (both x hx).1)
  have dj : Disjoint (nodes k) T :=
    Finset.disjoint_left.mpr fun x a b => (bT x b).2.1 a
  have many : 2*k-2 < (nodes k ∪ T).card := by
    rw [Finset.card_union_of_disjoint dj,number]
    rw [number] at nT
    omega
  have inside : ∀ x ∈ nodes k, x ∈ Set.Ioo (-π) π := by
    intro x hx
    obtain ⟨j,_,rfl⟩ := Finset.mem_image.mp hx
    exact interior _ _
  have allIn : ∀ x ∈ nodes k ∪ T, x ∈ Set.Ioo (-π) π := by
    intro x hx
    rcases Finset.mem_union.mp hx with h1|h2
    · exact inside x h1
    obtain ⟨_,_,⟨a,ha,l⟩,b,hb,r⟩ := bT x h2
    exact ⟨lt_trans (inside a ha).1 l,lt_trans r (inside b hb).2⟩
  have allZero : ∀ x ∈ nodes k ∪ T,
      TrigCount.wave k (im p 0) (co (im p)) (si (re p)) x = 0 := by
    intro x hx
    rcases Finset.mem_union.mp hx with h1|h2
    · exact (both x h1).2
    · exact (bT x h2).1
  obtain ⟨b,z⟩ := TrigCount.unique _ (by linarith) allIn allZero many
  have mode0 : ∀ m ∈ Finset.Ico 1 k, re p m = 0 ∧ im p m = 0 := by
    intro m hm
    have pos : (m:ℝ) ≠ 0 := by exact_mod_cast (show m ≠ 0 from Nat.ne_of_gt (Finset.mem_Ico.mp hm).1)
    obtain ⟨u,v⟩ := z m hm
    exact ⟨(mul_eq_zero.mp v).resolve_left (neg_ne_zero.mpr pos),
      (mul_eq_zero.mp u).resolve_left pos⟩
  have a : re p 0 = 0 := by
    let j : Fin k := ⟨0,hk⟩
    have u := (both (node k j) (Finset.mem_image.mpr ⟨j,Finset.mem_univ _,rfl⟩)).1
    have w : wave k (re p) (im p) (node k j) = 0 := by
      apply Finset.sum_eq_zero
      intro m hm
      simp [(mode0 m hm).1,(mode0 m hm).2]
    simpa only [value,w,b,zero_mul,add_zero] using u
  funext j
  have pair : re p j.val = 0 ∧ im p j.val = 0 := by
    by_cases e : j.val = 0
    · rw [e]
      exact ⟨a,b⟩
    · exact mode0 _ (Finset.mem_Ico.mpr ⟨Nat.pos_of_ne_zero e,j.isLt⟩)
  simpa [re,im,takeAt,j.isLt,Prod.ext_iff] using pair

theorem fit (hk : 0 < k) (s : ℝ) :
    ∃ p : Table k, ∀ j, value p (node k j) = exp (-s * node k j) ∧
      slope p (node k j) = -s * exp (-s * node k j) := by
  have inj : Function.Injective (evaluate (node k)) := by
    intro p q h
    exact sub_eq_zero.mp (kernel hk _ (by rw [map_sub,h,sub_self]))
  obtain ⟨p,hp⟩ := LinearMap.surjective_of_injective inj
    (fun j => (exp (-s*node k j),-s*exp (-s*node k j)))
  exact ⟨p,fun j => ⟨congrArg Prod.fst (congrFun hp j),congrArg Prod.snd (congrFun hp j)⟩⟩

end FitNodes

#print axioms FitNodes.number
#print axioms FitNodes.kernel
#print axioms FitNodes.fit
