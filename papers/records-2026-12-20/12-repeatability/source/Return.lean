import Ladder
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Data.Nat.Find

/- A support version of a finite-memory certificate.
   The actual Hilbert space is represented by V over K, normally K = ℂ.
   S i contains the vectors supported by the state at a cut. A test is
   possible exactly when its map does not annihilate all those vectors. -/
namespace Return
open EchoLadder
variable {K V : Type} [Field K] [AddCommGroup V] [Module K V] [Module.Finite K V]

theorem triangular {m : ℕ} (x : Fin m → V) (E : Fin m → V →ₗ[K] V)
    (yes : ∀ i, E i (x i) ≠ 0)
    (no : ∀ i j, i < j → E i (x j) = 0) :
    m ≤ Module.finrank K V := by
  have independent : LinearIndependent K x := by
    rw [Fintype.linearIndependent_iff]
    intro g hg i
    induction i using WellFoundedLT.induction with
    | ind i ih =>
      have eq := congrArg (E i) hg
      simp only [map_sum, map_smul, map_zero] at eq
      rw [Finset.sum_eq_single i] at eq
      · exact (smul_eq_zero.mp eq).resolve_right (yes i)
      · intro j _ hji
        rcases lt_or_gt_of_ne hji with h|h
        · rw [ih j h, zero_smul]
        · rw [no i j h, smul_zero]
      · simp
  simpa using independent.fintype_card_le_finrank

def passes (E : V →ₗ[K] V) (S : Set V) := ∃ x ∈ S, E x ≠ 0

theorem support_bound {m : ℕ} (S : Fin m → Set V) (E : Fin m → V →ₗ[K] V)
    (yes : ∀ i, passes (E i) (S i))
    (no : ∀ i j, i < j → ¬ passes (E i) (S j)) : m ≤ Module.finrank K V := by
  unfold passes at yes
  choose x hx hp using yes
  exact triangular x E hp (fun i j h => by
    by_contra ne
    exact no i j h ⟨x j, hx j, ne⟩)

/-- One shared interface for the prefixes of a possible run L.
   The exhibited suffix must pass. A pass at cut j must imply that
   the total length j+k is possible. No time homogeneity is assumed. -/
def predicts (K V : Type) [Field K] [AddCommGroup V] [Module K V]
    (P : ℕ → Prop) : Prop :=
  ∀ L, P L → ∃ (S : Fin (L+1) → Set V) (E : ℕ → V →ₗ[K] V),
    (∀ i, passes (E (L-i.val)) (S i)) ∧
    (∀ j k, passes (E k) (S j) → P (j.val+k))

theorem last_run {P : ℕ → Prop} (model : predicts K V P)
    {L : ℕ} (ok : P L) (last : ∀ n, P n → n ≤ L) :
    L+1 ≤ Module.finrank K V := by
  obtain ⟨S,E,yes,no⟩ := model L ok
  refine support_bound S (fun i => E (L-i.val)) yes ?_
  intro i j h test
  have b := last _ (no j _ test)
  omega

theorem repeatable {P : ℕ → Prop} (model : predicts K V P)
    (shorter : ∀ n m, m ≤ n → P n → P m)
    (witness : P (Module.finrank K V)) : ∀ n, P n := by
  classical
  intro n
  by_contra hn
  have b : ∀ i, P i → i ≤ n := fun i hi =>
    le_of_not_gt fun h => hn (shorter i n h.le hi)
  have ok := Nat.findGreatest_spec (b _ witness) witness
  have last : ∀ i, P i → i ≤ Nat.findGreatest P n :=
    fun i hi => Nat.le_findGreatest (b i hi) hi
  exact (Nat.not_succ_le_self _) ((last_run model ok last).trans (last _ witness))

/-- End-to-end implication, using the earlier finite echo theorem. -/
theorem same_limit (admitted : ℕ → (ℕ → ℝ) → Prop)
    {c d start a : ℝ} {N : ℕ} (hn : 0 < N)
    (lo : -d < start) (hi : start < c) (le : a ≤ c)
    (bound : ∀ n v, admitted n v → v n ≤ a)
    (valid : ∀ n v, admitted n v → v 0 = start ∧
      (∀ i ≤ n, -d < v i ∧ v i < c) ∧
      (∀ i < n, (N:ℝ)+1 ≤ ratio c d (v i) (v (i+1))*N))
    (model : predicts K V (fun n => ∃ v, admitted n v))
    (shorter : ∀ n m v, m ≤ n → admitted n v → admitted m v)
    (witness : ∃ v, admitted (Module.finrank K V) v) : a = c := by
  apply close_front admitted hn lo hi le bound
  intro n
  have step : ∀ i j, j ≤ i → (∃ v, admitted i v) → ∃ v, admitted j v := by
    rintro i j hj ⟨v,hv⟩
    exact ⟨v,shorter i j v hj hv⟩
  obtain ⟨v,hv⟩ := repeatable model step witness n
  exact ⟨v,hv,valid n v hv⟩

#print axioms triangular
#print axioms support_bound
#print axioms last_run
#print axioms repeatable
#print axioms same_limit
end Return

