import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Filter Topology
namespace Repeat
noncomputable section

-- Addition of two independently available readings.
theorem copies (S : Set ℝ) (zero : 0 ∈ S)
    (add : ∀ x ∈ S, ∀ y ∈ S, x+y ∈ S)
    {x : ℝ} (hx : x ∈ S) (n : ℕ) : (n : ℝ)*x ∈ S := by
  induction n with
  | zero => simpa using zero
  | succ n ih =>
    rw [Nat.cast_succ,add_mul,one_mul]
    exact add _ ih x hx

theorem stable (S : Set ℝ) (zero : 0 ∈ S)
    (add : ∀ x ∈ S, ∀ y ∈ S, x+y ∈ S) :
    BddBelow S ↔ ∀ x ∈ S, 0 ≤ x := by
  constructor
  · rintro ⟨b,hb⟩ x hx
    by_contra! h
    obtain ⟨n,hn⟩ := exists_nat_gt ((-b)/(-x))
    have k := (div_lt_iff₀ (neg_pos.mpr h)).mp hn
    have l : b ≤ (n : ℝ)*x := hb (copies S zero add hx n)
    linarith
  · intro h
    exact ⟨0,fun _ hx => h _ hx⟩

-- An edge displacement cannot be both fixed and genuinely rescaled.
theorem edge {V : Type} [AddCommGroup V] [Module ℝ V] {a : ℝ}
    (ne : a ≠ 1) (u : V) (h : a • u = u) : u = 0 := by
  have eq : (a-1) • u = 0 := by rw [sub_smul,one_smul,h,sub_self]
  exact (smul_eq_zero.mp eq).resolve_left (sub_ne_zero.mpr ne)

variable {ι : Type} {s : Finset ι}

-- The endpoint coefficient has one sign. Limits are taken on an integer orbit.
theorem endpoint (d : ι → ℝ) (f : ι → ℕ → ℝ)
    (sign : ∀ i ∈ s, 0 ≤ d i)
    (each : ∀ i ∈ s, Tendsto (f i) atTop (𝓝 (d i)))
    (total : Tendsto (fun n => ∑ i ∈ s, f i n) atTop (𝓝 0)) :
    ∀ i ∈ s, d i = 0 := by
  have eq := tendsto_nhds_unique (tendsto_finsetSum s each) total
  exact (Finset.sum_eq_zero_iff_of_nonneg sign).mp eq

-- On the remaining indices every term either exceeds any bound or goes to zero.
theorem residue (f : ι → ℕ → ℝ) (c : ℝ)
    (pos : ∀ i ∈ s, ∀ n, 0 < f i n)
    (kind : ∀ i ∈ s, (∀ M : ℝ, ∃ n, M < f i n) ∨ Tendsto (f i) atTop (𝓝 0))
    (fix : ∀ n, ∑ i ∈ s, f i n = c) : s = ∅ := by
  have van : ∀ i ∈ s, Tendsto (f i) atTop (𝓝 ((fun _ : ι => (0 : ℝ)) i)) := by
    intro i hi
    rcases kind i hi with big | small
    · obtain ⟨n,hn⟩ := big c
      have k : f i n ≤ ∑ j ∈ s, f j n :=
        Finset.single_le_sum (fun j hj => (pos j hj n).le) hi
      rw [fix n] at k
      exact False.elim (not_lt_of_ge k hn)
    · exact small
  have l := tendsto_finsetSum s van
  simp only [fix,Finset.sum_const_zero] at l
  have eq : c = 0 := tendsto_nhds_unique tendsto_const_nhds l
  apply Finset.eq_empty_of_forall_notMem
  intro i hi
  have h := (Finset.sum_eq_zero_iff_of_nonneg
    (f := fun j => f j 0) (s := s) (fun j hj => (pos j hj 0).le)).mp
      ((fix 0).trans eq) i hi
  exact (pos i hi 0).ne' h

end
end Repeat

#print axioms Repeat.copies
#print axioms Repeat.stable
#print axioms Repeat.edge
#print axioms Repeat.endpoint
#print axioms Repeat.residue
