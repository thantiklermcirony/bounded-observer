import Blind
import Window
noncomputable section
open Module Finset Capacity
namespace Unseen

/-- Match the expected values of every listed statistic with at most
one more supporting word than statistics, simultaneously. -/
theorem reduce {X : Type} [Fintype X] {d : ℕ} (obs : X → Fin d → ℝ)
    (p : X → ℝ) (pos : ∀ x, 0 ≤ p x) (mass : ∑ x, p x = 1) :
    ∃ (ι : Type) (_ : Fintype ι) (word : ι → X) (a : ι → ℝ),
      Fintype.card ι ≤ d+1 ∧ (∀ i, 0 < a i) ∧ ∑ i, a i = 1 ∧
      ∀ j, (∑ i, a i * obs (word i) j) = ∑ x, p x * obs x j := by
  classical
  have h : (∑ i, p i • obs i) ∈ convexHull ℝ (Set.range obs) := by
    exact (convex_convexHull ℝ _).sum_mem (fun i _ => pos i) mass
      (fun i _ => subset_convexHull ℝ _ (Set.mem_range_self i))
  obtain ⟨ι,fi,z,a,sub,ind,hp,hn,he⟩ := eq_pos_convex_span_of_mem_convexHull h
  have arg : ∀ i, ∃ x, obs x = z i := fun i => sub (Set.mem_range_self i)
  choose word hw using arg
  have bound : finrank ℝ (vectorSpan ℝ (Set.range z)) ≤ d := by
    simpa using (Submodule.finrank_le (vectorSpan ℝ (Set.range z)))
  refine ⟨ι,fi,word,a,ind.card_le_finrank_succ.trans (Nat.add_le_add_right bound 1),hp,hn,?_⟩
  intro j
  simpa [Finset.sum_apply,hw] using congrFun he j

/-- Charge tails are controlled by any available even moment, for any supported law. -/
theorem tail {X : Type} [Fintype X] (p q : X → ℝ) (h : ℕ) (R : ℝ)
    (loss : Finset X) (pos : ∀ x, 0 ≤ p x) (r : 0 ≤ R)
    (bad : ∀ i ∈ loss, R ≤ |q i|) :
    R^(2*h) * weight p loss ≤ power p (fun x => q x ^ (2*h)) := by
  refine Capacity.floor _ _ _ _ pos (fun x => by rw [pow_mul]; positivity) ?_
  intro i hi
  rw [← Even.pow_abs (even_two_mul h) (q i)]
  exact pow_le_pow_left₀ r (bad i hi) _

/-- Combine missing mass and a guaranteed time window. -/
theorem record {X : Type} [Fintype X] (p e : X → ℝ) (A : Finset X)
    (b r : ℝ) (hp : ∀ x, 0 ≤ p x) (he : ∀ x, 0 ≤ e x)
    (small : weight p A ≥ 1-b) (risk : r ≤ 1)
    (works : ∀ x ∈ A, 1-r ≤ e x) :
    (1-r) * (1-b) ≤ power p e :=
  (mul_le_mul_of_nonneg_left small (sub_nonneg.mpr risk)).trans
    (Capacity.floor _ _ A _ hp he works)

end Unseen

#print axioms Unseen.reduce
#print axioms Unseen.tail
#print axioms Unseen.record
