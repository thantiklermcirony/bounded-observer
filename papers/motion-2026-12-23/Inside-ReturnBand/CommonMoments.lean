import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Algebra.Polynomial.BigOperators
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Finset.Sigma
import Mathlib.Tactic.Ring
open Finset Polynomial

noncomputable section
namespace ReturnBand

def ladder (d : ℕ) (x : ℝ) : ℝ[X] :=
  ∏ j ∈ range d, (X - C (x - (j : ℝ)))

theorem ladder_monic (d : ℕ) (x : ℝ) : (ladder d x).Monic :=
  monic_prod_of_monic _ _ fun _ _ => monic_X_sub_C _

theorem ladder_degree (d : ℕ) (x : ℝ) : (ladder d x).natDegree = d := by
  unfold ladder
  rw [natDegree_prod_of_monic _ _ (fun _ _ => monic_X_sub_C _)]
  simp only [natDegree_X_sub_C]
  simp

def witness (d k : ℕ) (a : ℝ) (w : ℕ → ℝ) : ℝ[X] :=
  ∑ j ∈ range k, C (w j) * ladder d (a + j)

theorem witness_degree (d k : ℕ) (a : ℝ) (w : ℕ → ℝ) :
    (witness d k a w).natDegree ≤ d := by
  apply natDegree_sum_le_of_forall_le
  intro i _
  exact (natDegree_C_mul_le _ _).trans (ladder_degree _ _).le

theorem witness_nonzero (d k : ℕ) (a : ℝ) (w : ℕ → ℝ)
    (h : ∑ j ∈ range k, w j = 1) : witness d k a w ≠ 0 := by
  have lead : ∀ x, (ladder d x).coeff d = 1 := by
    intro x
    simpa only [ladder_degree] using (ladder_monic d x).coeff_natDegree
  have top : (witness d k a w).coeff d = 1 := by
    unfold witness
    rw [finsetSum_coeff]
    simpa only [coeff_C_mul, lead, mul_one] using h
  intro hn
  simp [hn] at top

theorem witness_zero (d k b : ℕ) (a : ℝ) (w : ℕ → ℝ)
    (h : b < d+1-k) : eval (a - b) (witness d k a w) = 0 := by
  unfold witness
  rw [eval_finsetSum]
  apply sum_eq_zero
  intro j hj
  have hj' := mem_range.mp hj
  rw [eval_mul, ladder, eval_prod]
  have hz : eval (a - (b:ℝ)) (X - C (a + j - ((b+j:ℕ):ℝ))) = 0 := by
    rw [eval_sub,eval_X,eval_C,Nat.cast_add]; ring
  rw [prod_eq_zero (mem_range.mpr (show b+j<d by omega)) hz,mul_zero]

def test (d : ℕ) (t : ℝ) : ℝ[X] :=
  ∏ j ∈ range d, (C (t + (j:ℝ)) - X)

theorem test_degree (d : ℕ) (t : ℝ) : (test d t).natDegree ≤ d := by
  refine (natDegree_prod_le _ _).trans ?_
  have h : ∀ x : ℝ, (C x - X).natDegree = 1 := by
    intro x
    rw [← neg_sub X (C x),natDegree_neg,natDegree_X_sub_C]
  simp only [h]
  simp

theorem test_identity (d k : ℕ) (a t : ℝ) (w : ℕ → ℝ) :
    eval t (witness d k a w) = ∑ j ∈ range k, w j * eval (a+j) (test d t) := by
  rw [witness,eval_finsetSum]
  apply sum_congr rfl
  intro j _
  rw [eval_mul,eval_C,ladder,test,eval_prod,eval_prod]
  congr 1
  apply prod_congr rfl
  intro i _
  simp only [eval_sub,eval_X,eval_C]
  ring

-- Agreement on all test polynomials of degree at most d, with arbitrary real weights.
-- Lattice starts are distinct modulo one, expressed as disjoint backward strings.
theorem required_nodes {ι : Type} [Fintype ι] [Nonempty ι]
    (d : ℕ) (k : ι → ℕ) (a : ι → ℝ) (w : ι → ℕ → ℝ)
    (sep : ∀ i j (b c : ℕ), a i - b = a j - c → i = j)
    (norm : ∀ i, ∑ j ∈ range (k i), w i j = 1)
    (mom : ∀ i h (p : ℝ[X]), p.natDegree ≤ d →
      (∑ j ∈ range (k i), w i j * eval (a i+j) p) =
      ∑ j ∈ range (k h), w h j * eval (a h+j) p) :
    Fintype.card ι * (d+1) ≤ (∑ i, k i) + d := by
  classical
  obtain ⟨z⟩ := ‹Nonempty ι›
  let p := witness d (k z) (a z) (w z)
  have nz : p ≠ 0 := witness_nonzero _ _ _ _ (norm z)
  have eq : ∀ i, p = witness d (k i) (a i) (w i) := by
    intro i
    let _ : Infinite ℝ := Infinite.of_injective (fun j : ℕ => (j:ℝ)) Nat.cast_injective
    apply Polynomial.funext
    intro t
    unfold p
    rw [test_identity,test_identity]
    exact mom z i _ (test_degree d t)
  let f : (Σ _ : ι, ℕ) → ℝ := fun v => a v.1 - v.2
  let S := (univ : Finset ι).sigma fun i => range (d+1-k i)
  have into : Set.MapsTo f ↑S ↑p.roots.toFinset := by
    intro v hv
    have hh := mem_range.mp (mem_sigma.mp hv).2
    rw [mem_coe,Multiset.mem_toFinset,mem_roots nz,IsRoot.def,eq v.1]
    exact witness_zero _ _ _ _ _ hh
  have inj : Set.InjOn f ↑S := by
    rintro ⟨i,b⟩ _ ⟨j,c⟩ _ hh
    change a i - (b:ℝ) = a j - (c:ℝ) at hh
    have ij := sep i j b c hh
    subst j
    have bc : b = c := Nat.cast_injective (R:=ℝ) (sub_right_inj.mp hh)
    rw [bc]
  have count : S.card ≤ d :=
    (card_le_card_of_injOn f into inj).trans
      (p.roots.toFinset_card_le.trans ((card_roots' p).trans (witness_degree _ _ _ _)))
  unfold S at count
  rw [card_sigma] at count
  simp only [card_range] at count
  have hsum : (∑ _i : ι, (d+1)) ≤ ∑ i, (k i + (d+1-k i)) :=
    sum_le_sum (fun i _ => by omega)
  rw [sum_const, card_univ, smul_eq_mul, sum_add_distrib] at hsum
  omega

end ReturnBand

#print axioms ReturnBand.ladder_monic
#print axioms ReturnBand.ladder_degree
#print axioms ReturnBand.witness_degree
#print axioms ReturnBand.witness_nonzero
#print axioms ReturnBand.witness_zero
#print axioms ReturnBand.test_degree
#print axioms ReturnBand.test_identity
#print axioms ReturnBand.required_nodes

