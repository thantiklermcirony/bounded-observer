import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Tauto
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.LinearAlgebra.Charpoly.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Finset.Card
import Mathlib.Tactic.Push
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Label484

noncomputable def tag (d n m : ℕ) : ℝ :=
  ((d:ℝ)^2+1)*(m/n:ℝ)+1/(n:ℝ)^2

theorem sep (d n m a b : ℕ) (u : 0<n) (v : 0<a) (w : n≤d) (z : a≤d)
    (e : m*a < b*n) : tag d n m < tag d a b := by
  have x : (m:ℝ)*a+1 ≤ (b:ℝ)*n := by exact_mod_cast e
  have p : (0:ℝ)<n := by exact_mod_cast u
  have q : (0:ℝ)<a := by exact_mod_cast v
  have r : (n:ℝ)*a ≤ (d:ℝ)^2 := by
    rw [sq]
    exact_mod_cast Nat.mul_le_mul w z
  have s : 1/(n:ℝ)^2 ≤ 1 := by
    have o : (1:ℝ)≤n := by exact_mod_cast u
    exact one_div_le_one_div_of_le (by norm_num : (0:ℝ)<1) (show (1:ℝ)≤(n:ℝ)^2 by nlinarith) |>.trans (by norm_num)
  have gap : 1 < ((d:ℝ)^2+1)*(b/a:ℝ)-((d:ℝ)^2+1)*(m/n:ℝ) := by
    field_simp
    nlinarith [mul_le_mul_of_nonneg_left x (by positivity : 0 ≤ (d:ℝ)^2+1)]
  unfold tag
  linarith [show 0 < 1/(a:ℝ)^2 by positivity]

theorem unique (d n m a b : ℕ) (u : 0<n) (v : 0<a) (w : n≤d) (z : a≤d)
    (h : tag d n m = tag d a b) : n=a ∧ m=b := by
  have t : m*a=b*n := by
    rcases lt_trichotomy (m*a) (b*n) with x|x|x
    · exact ((sep d n m a b u v w z x).ne h).elim
    · exact x
    · exact ((sep d a b n m v u z w x).ne h.symm).elim
  have p : (0:ℝ)<n := by exact_mod_cast u
  have q : (0:ℝ)<a := by exact_mod_cast v
  have e : (m:ℝ)/n=(b:ℝ)/a := by
    field_simp
    exact_mod_cast t.trans (Nat.mul_comm b n)
  unfold tag at h
  rw [e,add_right_inj] at h
  field_simp at h
  have y : (n:ℝ)=a := by nlinarith
  have g : n=a := by exact_mod_cast y
  subst a
  exact ⟨rfl,Nat.eq_of_mul_eq_mul_right u t⟩

variable {ι : Type} [DecidableEq ι]
theorem isolate (s : Finset ι) (x : ι → ℝ)
    (inj : ∀ i ∈ s, ∀ j ∈ s, x i = x j → i=j)
    (w : ι → ℝ)
    (h : ∀ k < s.card, ∑ i ∈ s, w i * x i ^ k = 0) :
    ∀ i ∈ s, w i = 0 := by
  induction s using Finset.strongInductionOn generalizing w with
  | _ s ih =>
    intro i hi
    by_cases same : ∀ j ∈ s, j=i
    · have ss : s={i} := by
        ext j
        rw [Finset.mem_singleton]
        exact ⟨same j,fun e => e.symm ▸ hi⟩
      have y := h 0 (Finset.card_pos.mpr ⟨i,hi⟩)
      simpa [ss] using y
    push Not at same
    obtain ⟨j,hj,ne⟩ := same
    let v := fun a => w a*(x a-x j)
    have sub := Finset.erase_ssubset hj
    have hh : ∀ k < (s.erase j).card, ∑ a ∈ s.erase j, v a * x a ^ k = 0 := by
      intro k hk
      have r : k+1<s.card := by have := Finset.card_lt_card sub; omega
      have remove := Finset.add_sum_erase s (fun a => v a * x a ^ k) hj
      rw [show v j * x j ^ k = 0 by simp [v], zero_add] at remove
      rw [remove]
      have eq : (∑ a ∈ s, v a * x a ^ k) =
          (∑ a ∈ s, w a * x a ^ (k+1))- (∑ a ∈ s, w a * x a ^ k)*x j := by
        rw [Finset.sum_mul,← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun a _ => by dsimp [v]; ring
      rw [eq,h (k+1) r,h k (by omega),zero_mul,sub_zero]
    have vi := ih (s.erase j) sub
      (fun a ha b hb => inj a (Finset.mem_of_mem_erase ha) b (Finset.mem_of_mem_erase hb))
      v hh i (Finset.mem_erase.mpr ⟨ne.symm,hi⟩)
    exact (mul_eq_zero.mp vi).resolve_right
      (sub_ne_zero.mpr fun g => ne (inj i hi j hj g).symm)

theorem histogram (s : Finset ι) (x : ι → ℝ)
    (inj : ∀ i ∈ s, ∀ j ∈ s, x i = x j → i=j)
    (w z : ι → ℝ)
    (h : ∀ k < s.card, ∑ i ∈ s, w i * x i ^ k = ∑ i ∈ s, z i * x i ^ k) :
    ∀ i ∈ s, w i = z i := by
  have e := isolate s x inj (fun i => w i-z i) (by
    intro k hk
    simp only [sub_mul,Finset.sum_sub_distrib,h k hk,sub_self])
  exact fun i hi => sub_eq_zero.mp (e i hi)

end Label484

#print axioms Label484.sep
#print axioms Label484.unique
#print axioms Label484.isolate
#print axioms Label484.histogram
