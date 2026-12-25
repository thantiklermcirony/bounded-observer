import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Algebra.Basic
import Mathlib.LinearAlgebra.Basis.Defs
import Mathlib.Algebra.Module.End
import Mathlib.Tactic.NoncommRing
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

import Mathlib.Analysis.InnerProductSpace.Basic

namespace Triples
open Set

theorem crossing {P : Type*} [AddCommGroup P] (u l v : P → ℝ) (p : P) (a : ℝ → P)
    (h0 : a 0 = 0)
    (cont : ContinuousOn (fun t => u (p+a t)+l (p-a t)+v p) (Icc (0:ℝ) 1))
    (down : u p+l p+v p < u (p+p+p))
    (up : u (p+p+p) < u (p+a 1)+l (p-a 1)+v p) :
    ∃ t ∈ Ioo (0:ℝ) 1, (p+a t)+(p-a t)+p = p+p+p ∧
      u (p+a t)+l (p-a t)+v p = u (p+p+p) := by
  have lo : u (p+a 0)+l (p-a 0)+v p < u (p+p+p) := by simpa [h0] using down
  obtain ⟨t,ht,he⟩ := intermediate_value_Ioo (show (0:ℝ) ≤ 1 by norm_num)
    cont (show u (p+p+p) ∈ Ioo _ _ from ⟨lo,up⟩)
  refine ⟨t,ht,?_,he⟩
  rw [sub_eq_add_neg, add_add_add_comm p (a t) p (-(a t))]
  simp

theorem firstBound {u₃ u l v a b c r d e : ℝ}
    (h₃ : 3*r*a-d ≤ u₃) (h : u ≤ r*a+d)
    (hl : l ≤ r*b+e) (hv : v ≤ r*c+e) :
    r*(2*a-b-c)-2*d-2*e ≤ u₃-u-l-v := by linarith

theorem slope {a b c D : ℝ}
    (h : ∀ T : ℝ, ∃ r ≥ T, r*(2*a-b-c) ≤ D) : 2*a ≤ b+c := by
  by_contra! hn
  have hd : 0 < 2*a-b-c := by linarith
  obtain ⟨r,hr,le⟩ := h ((D+1)/(2*a-b-c))
  have := (div_le_iff₀ hd).mp hr
  linarith

variable {I : Type*}
theorem along (E : I → I → Prop) (f : I → ℝ)
    (step : ∀ i j, E i j → f i ≤ f j) {i j : I}
    (p : Relation.ReflTransGen E i j) : f i ≤ f j := by
  induction p with
  | refl => exact le_rfl
  | tail _ h ih => exact le_trans ih (step _ _ h)

theorem network (E : I → I → Prop) (top left right : I → ℝ)
    (paths : ∀ i j, Relation.ReflTransGen E i j)
    (incoming : ∀ j, ∃ i, E i j)
    (a : ∀ j, left j ≤ top j) (b : ∀ j, right j ≤ top j)
    (test : ∀ i j, E i j → 2*top i ≤ left j+right j) :
    (∀ i j, top i = top j) ∧ ∀ j, left j = top j ∧ right j = top j := by
  have step : ∀ i j, E i j → top i ≤ top j := by
    intro i j e
    linarith [test i j e,a j,b j]
  have flat : ∀ i j, top i = top j := fun i j =>
    le_antisymm (along E top step (paths i j)) (along E top step (paths j i))
  refine ⟨flat, ?_⟩
  intro j
  obtain ⟨i,e⟩ := incoming j
  constructor <;> linarith [test i j e,flat i j,a j,b j]

theorem ranks {n k u v : ℕ} (a : k ≤ u) (b : n-k ≤ u)
    (c : k ≤ v) (d : n-k ≤ v) (e : u+v ≤ n) :
    n = k+k ∧ u = k ∧ v = k := by omega

theorem spreadBound {u₃ u l v a r s b c x y : ℝ}
    (h₃ : 3*r*a+s ≤ u₃) (h : u ≤ r*a+s+x)
    (hl : l ≤ r*a+b+y) (hv : v ≤ r*a-c+y) :
    c-b-x-2*y ≤ u₃-u-l-v := by linarith

theorem vanishing {b c : ℝ} (h : b ≤ c)
    (small : ∀ e : ℝ, 0 < e → c-b ≤ e) : b = c := by
  by_contra! hn
  have lt := lt_of_le_of_ne h hn
  have := small ((c-b)/2) (by linarith)
  linarith

/-- A basis with two opposite eigenvalues forces a scalar square. -/
theorem scalarSquare {V ι : Type*} [AddCommGroup V] [Module ℝ V]
    (b : Module.Basis ι ℝ V) (A : Module.End ℝ V) (r : ℝ)
    (h : ∀ i, A (b i) = r • b i ∨ A (b i) = (-r) • b i) :
    A * A = (r*r) • (1 : Module.End ℝ V) := by
  apply b.ext
  intro i
  change A (A (b i)) = (r*r) • b i
  rcases h i with hi|hi <;> rw [hi, map_smul, hi, smul_smul]
  rw [neg_mul_neg]

/-- Polarization of the scalar-square law. -/
theorem clifford {R : Type*} [Ring R] (a b u v w : R)
    (ha : a*a=u) (hb : b*b=v) (hab : (a+b)*(a+b)=w) :
    a*b+b*a=w-u-v := by
  rw [← ha, ← hb, ← hab]
  noncomm_ring

open Finset
/-- Basis and pair sums suffice for all real linear combinations.
    Apply with S the subspace of scalar matrices. -/
theorem allRays {R J : Type*} [Ring R] [Algebra ℝ R]
    (S : Submodule ℝ R) (a : J → R) (u : J → ℝ) (s : Finset J)
    (axis : ∀ i, a i * a i ∈ S)
    (pair : ∀ i j, (a i+a j)*(a i+a j) ∈ S) :
    (∑ i ∈ s, u i • a i)*(∑ i ∈ s, u i • a i) ∈ S := by
  classical
  let b := fun i => u i • a i
  have cross : ∀ i j, b i*b j+b j*b i ∈ S := by
    intro i j
    have h := S.sub_mem (S.sub_mem (pair i j) (axis i)) (axis j)
    rw [show (a i+a j)*(a i+a j)-a i*a i-a j*a j =
        a i*a j+a j*a i by noncomm_ring] at h
    have e : b i*b j+b j*b i = (u i*u j) • (a i*a j+a j*a i) := by
      unfold b
      rw [smul_mul_assoc, mul_smul_comm, smul_mul_assoc, mul_smul_comm,
          smul_smul, smul_smul, mul_comm (u j) (u i), smul_add]
    rw [e]
    exact S.smul_mem _ h
  change (∑ i ∈ s, b i)*(∑ i ∈ s, b i) ∈ S
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    have e : b i*b i ∈ S := by
      unfold b
      rw [smul_mul_assoc, mul_smul_comm]
      exact S.smul_mem _ (S.smul_mem _ (axis i))
    have f : b i*(∑ j ∈ s,b j)+(∑ j ∈ s,b j)*b i ∈ S := by
      rw [mul_sum, sum_mul, ← sum_add_distrib]
      exact S.sum_mem (fun j _ => cross i j)
    rw [sum_insert hi, add_mul, mul_add, mul_add, ← add_assoc, add_assoc (b i*b i)]
    exact S.add_mem (S.add_mem e f) ih

/-- Equal scalar compressions of the centered block imply a scalar anticommutator. -/
theorem compressed {R : Type*} [Ring R] [Algebra ℝ R]
    (x b s : R)
    (hp : (1+x)*b*(1+x) = 2 • (s+s*x))
    (hm : (1-x)*b*(1-x) = 2 • (s*x-s)) :
    x*b+b*x = s+s := by
  have a : (2:ℝ) • (x*b+b*x-(s+s)) = 0 := by
    rw [two_smul]
    have z := congrArg₂ (· - ·) hp hm
    simp only [two_smul] at z
    rw [show x*b+b*x-(s+s)+(x*b+b*x-(s+s)) =
      ((1+x)*b*(1+x)-(1-x)*b*(1-x)) -
      ((s+s*x+(s+s*x))-(s*x-s+(s*x-s))) by noncomm_ring, z, sub_self]
  exact sub_eq_zero.mp ((smul_eq_zero.mp a).resolve_left (by norm_num))

theorem offset {R : Type*} [Ring R] (x b y s : R)
    (hb : x*b+b*x=s) (hy : x*y+y*x=s) :
    x*(b-y)+(b-y)*x=0 := by
  rw [show x*(b-y)+(b-y)*x=x*b+b*x-(x*y+y*x) by noncomm_ring, hb, hy, sub_self]

theorem mass {R : Type*} [Ring R] (x m : R) (h : x*m+m*x=0) :
    (x+m)*(x+m)=x*x+m*m ∧ x*(m*m)=m*m*x := by
  constructor
  · rw [show (x+m)*(x+m)=x*x+(x*m+m*x)+m*m by noncomm_ring, h, add_zero]
  · have a := eq_neg_of_add_eq_zero_left h
    rw [← mul_assoc,a,neg_mul,mul_assoc,a,mul_neg,neg_neg,mul_assoc]

open scoped RealInnerProductSpace
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- The even part of the quartic of the traceless square. -/
theorem evenPart (b l q : V) (t : ℝ) :
    ‖b + t • l + (t*t) • q‖^2 + ‖b - t • l + (t*t) • q‖^2 =
    2*‖b‖^2 + 2*t^2*(‖l‖^2 + 2*⟪b,q⟫) + 2*t^4*‖q‖^2 := by
  simp only [← real_inner_self_eq_norm_sq, inner_add_left, inner_add_right,
      inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right]
  rw [real_inner_comm q b]
  ring

theorem fiveReadings (b l q : V)
    (e : ∀ t : ℝ, t = 1 ∨ t = 2 →
      ‖b + t • l + (t*t) • q‖^2 + ‖b - t • l + (t*t) • q‖^2 = 2*‖b‖^2) :
    q = 0 ∧ l = 0 := by
  have e1 := e 1 (Or.inl rfl)
  have e2 := e 2 (Or.inr rfl)
  rw [evenPart] at e1 e2
  have hq : ‖q‖^2 = 0 := by linarith
  have z : q = 0 := norm_eq_zero.mp (by nlinarith)
  rw [z,inner_zero_right,norm_zero] at e1
  exact ⟨z, norm_eq_zero.mp (by nlinarith)⟩

theorem twoDiagonals (b q : V)
    (e : ‖b+q‖^2 + ‖b-q‖^2 = 2*‖b‖^2) : q = 0 := by
  rw [norm_add_sq_real,norm_sub_sq_real] at e
  exact norm_eq_zero.mp (by nlinarith)

/-- A finite certificate for the entire vector-valued quadratic.
    Each diagonal pair is written as e_i+e_j, e_i-e_j. -/
theorem certify {J : Type*} [LinearOrder J] (b : V) (l : J → V) (q : J → J → V)
    (axis : ∀ i, ∀ t : ℝ, t = 1 ∨ t = 2 →
      ‖b+t • l i+(t*t) • q i i‖^2+‖b-t • l i+(t*t) • q i i‖^2=2*‖b‖^2)
    (pair : ∀ i j, i < j →
      ‖b+l i+l j+q i i+q j j+q i j‖^2 +
      ‖b+l i-l j+q i i+q j j-q i j‖^2 = 2*‖b‖^2) :
    ∀ (s : Finset J) (u : J → ℝ),
      b + (∑ i ∈ s, u i • l i) + (∑ i ∈ s, (u i * u i) • q i i) +
      (∑ i ∈ s, ∑ j ∈ s with i < j, (u i * u j) • q i j) = b := by
  have h (i : J) := fiveReadings b (l i) (q i i) (axis i)
  have hl (i : J) := (h i).2
  have hd (i : J) := (h i).1
  have hp (i j : J) (hij : i < j) : q i j = 0 := by
    apply twoDiagonals b
    simpa only [hl,hd,add_zero,sub_zero] using pair i j hij
  intro s u
  have empty (i : J) : (∑ j ∈ s with i < j, (u i * u j) • q i j) = 0 := by
    apply sum_eq_zero
    intro j hj
    rw [hp i j (mem_filter.mp hj).2, smul_zero]
  simp only [hl,hd,empty,smul_zero,sum_const_zero,add_zero]

/-- The measured even differences control each fourth coefficient. -/
theorem fourthError {d x y a q : ℝ} (p : x = a+q) (r : y = 4*a+16*q)
    (l : -d ≤ x) (h : y ≤ d) : 12*q ≤ 5*d := by linarith

theorem converse {u v p q r : ℝ}
    (one : u-v ≤ r) (two : r ≤ p+q) : u-v-p-q ≤ 0 := by linarith

/-- Squared mismatch at a rebalanced threshold after subtracting the drift. -/
theorem exchange {a b c m : ℝ}
    (eq : (a+b)^2 = m^2 + (a^2+2*c+b^2)) (h : ℝ) :
    m^2 + ((1+h)^2*a^2+2*(1+h)*(1-h)*c+(1-h)^2*b^2) -
    ((1+h)*a+(1-h)*b)^2 = h^2*m^2 := by
  linear_combination (h^2-1)*eq

theorem noSurplus {x y m h : ℝ} (g : 0 ≤ y) (eq : y^2-x^2=h^2*m^2) :
    x ≤ y := by nlinarith [sq_nonneg (h*m)]

end Triples
#print axioms Triples.crossing
#print axioms Triples.firstBound
#print axioms Triples.slope
#print axioms Triples.along
#print axioms Triples.network
#print axioms Triples.ranks
#print axioms Triples.spreadBound
#print axioms Triples.vanishing
#print axioms Triples.scalarSquare
#print axioms Triples.clifford
#print axioms Triples.allRays
#print axioms Triples.compressed
#print axioms Triples.offset
#print axioms Triples.mass
#print axioms Triples.evenPart
#print axioms Triples.fiveReadings
#print axioms Triples.twoDiagonals
#print axioms Triples.certify
#print axioms Triples.fourthError
#print axioms Triples.converse
#print axioms Triples.exchange
#print axioms Triples.noSurplus
