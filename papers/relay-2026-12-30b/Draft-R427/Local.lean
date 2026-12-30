import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Basic.Real.Basic

namespace Local427

variable {ι : Type}

theorem separatingEdge (edges : Set (Set ι)) (S : Set ι) (i j : ι)
    (hi : i ∈ S) (hj : j ∈ S) (diff : ∃ F ∈ edges, i ∈ F ∧ j ∉ F)
    (allow : ∃ G ∈ edges, S ⊆ G)
    (maximal : ∀ F ∈ edges, ∀ G ∈ edges, F ⊆ G → G ⊆ F) :
    ∃ T : Set ι, (∃ F ∈ edges, T ⊆ F) ∧ S ∩ T = {i} ∧
       (∃ k ∈ T, k ∉ S) ∧ (∀ G ∈ edges, ¬ S ∪ T ⊆ G) := by
  obtain ⟨F, hf, hif, hjf⟩ := diff
  obtain ⟨G, hg, hs⟩ := allow
  refine ⟨{i} ∪ (F \ S), ⟨F, hf, ?_⟩, ?_, ?_, ?_⟩
  · rintro k (h|h)
    · rw [Set.mem_singleton_iff.mp h]
      exact hif
    · exact h.1
  · ext k
    exact ⟨fun h => h.2.elim id (fun p => (p.2 h.1).elim), fun h =>
      ⟨by rw [Set.mem_singleton_iff.mp h]; exact hi, Or.inl h⟩⟩
  · by_contra h
    have hsub : F ⊆ G := by
      intro k hk
      by_cases hks : k ∈ S
      · exact hs hks
      · exact (h ⟨k, Or.inr ⟨hk, hks⟩, hks⟩).elim
    exact hjf (maximal F hf G hg hsub (hs hj))
  · intro H hh hall
    have hsub : F ⊆ H := by
      intro k hk
      by_cases hks : k ∈ S
      · exact hall (Or.inl hks)
      · exact hall (Or.inr (Or.inr ⟨hk, hks⟩))
    exact hjf (maximal F hf H hh hsub (hall (Or.inl hj)))

variable {A : Type} [Ring A]

def bracket (P : A →+ A) (x y : A) := P (x*y-y*x)

def jac (P : A →+ A) (x y z : A) :=
  bracket P x (bracket P y z) + bracket P y (bracket P z x) + bracket P z (bracket P x y)

theorem ordinary (x y z : A) : x*(y*z-z*y)-(y*z-z*y)*x +
    (y*(z*x-x*z)-(z*x-x*z)*y) + (z*(x*y-y*x)-(x*y-y*x)*z) = 0 := by
  noncomm_ring

theorem localDirection (P : A →+ A) (x y z : A)
    (proj : ∀ a, P (P a) = P a) (comm : ∀ a, x*P a-P a*x = P (x*a-a*x))
    (hy : P y = y) (hz : P z = z) : jac P x y z = 0 := by
  have hxy := comm y
  have hxz := comm z
  rw [hy] at hxy
  rw [hz] at hxz
  have hzx : P (z*x-x*z) = z*x-x*z := by
    rw [← neg_sub, map_neg, ← hxz, neg_sub]
  unfold jac bracket
  rw [comm, proj, hzx, ← hxy, ← map_add, ← map_add, ordinary, map_zero]

theorem defectWitness (P : A →+ A) (x y z : A)
    (hxy : bracket P x y = 0) (hzx : bracket P z x = 0)
    (hyz : bracket P y z = y*z-z*y)
    (hfinal : P (x*(y*z-z*y)-(y*z-z*y)*x) = x*(y*z-z*y)-(y*z-z*y)*x) :
    jac P x y z = x*(y*z-z*y)-(y*z-z*y)*x := by
  unfold jac
  rw [hxy, hzx, hyz]
  simp [bracket, hfinal]

theorem gap (d r : ℝ) (hd : 2 ≤ d) (hr : 3 ≤ r) : 24^2 ≤ 12*d^4*r := by
  have hh := pow_le_pow_left₀ (by norm_num : (0:ℝ) ≤ 2) hd 4
  nlinarith

theorem stability (x measured err dist : ℝ) (hl : 24*dist ≤ x)
    (hu : x ≤ measured+err) (hm : measured ≤ err) : dist ≤ err/12 := by linarith

end Local427

#print axioms Local427.separatingEdge
#print axioms Local427.ordinary
#print axioms Local427.localDirection
#print axioms Local427.defectWitness
#print axioms Local427.gap
#print axioms Local427.stability
