import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Linarith

/-! R400. Information available to one of two alternating writers.
    The sign-dependent records differ for a given message since the
    writer has no access to the unknown initial sign at the first use. -/

namespace Records400

variable {M W : Type*} [Fintype M] [Fintype W]

omit [Fintype M] in
theorem pack (recPos recNeg : M → W) (decode : W → M)
    (diff : ∀ i, recPos i ≠ recNeg i) (A B : Finset M)
    (okA : ∀ i ∈ A, decode (recPos i) = i)
    (okB : ∀ i ∈ B, decode (recNeg i) = i) :
    A.card + B.card ≤ Fintype.card W := by
  classical
  have ia : Set.InjOn recPos (↑A : Set M) := by
    intro i hi j hj h
    exact (okA i hi).symm.trans ((congrArg decode h).trans (okA j hj))
  have ib : Set.InjOn recNeg (↑B : Set M) := by
    intro i hi j hj h
    exact (okB i hi).symm.trans ((congrArg decode h).trans (okB j hj))
  have hd : Disjoint (A.image recPos) (B.image recNeg) := by
    apply Finset.disjoint_left.mpr
    intro w ha hb
    obtain ⟨i, hi, rfl⟩ := Finset.mem_image.mp ha
    obtain ⟨j, hj, he⟩ := Finset.mem_image.mp hb
    have h : j = i := (okB j hj).symm.trans ((congrArg decode he).trans (okA i hi))
    subst j
    exact diff i he.symm
  have h := Finset.card_le_univ (A.image recPos ∪ B.image recNeg)
  rwa [Finset.card_union_of_disjoint hd, Finset.card_image_iff.mpr ia,
    Finset.card_image_iff.mpr ib] at h

theorem perfect (recPos recNeg : M → W) (decode : W → M)
    (diff : ∀ i, recPos i ≠ recNeg i)
    (okA : ∀ i, decode (recPos i) = i) (okB : ∀ i, decode (recNeg i) = i) :
    2 * Fintype.card M ≤ Fintype.card W := by
  have h := pack recPos recNeg decode diff Finset.univ Finset.univ
    (fun i _ => okA i) (fun i _ => okB i)
  simpa [two_mul] using h

theorem weighted (A B m n p : ℝ) (hp : 1 ≤ 2*p) (hp' : p ≤ 1)
    (hA : A ≤ m) (hB : B ≤ m) (h : A+B ≤ n) :
    p*A + (1-p)*B ≤ p*m + (1-p)*min m (n-m) := by
  rcases le_total m (n-m) with hle | hle
  · rw [min_eq_left hle]
    have hpos : 0 ≤ p := by linarith
    linarith [mul_le_mul_of_nonneg_left hA hpos, mul_le_mul_of_nonneg_left hB (sub_nonneg.mpr hp')]
  · rw [min_eq_right hle]
    linarith [mul_le_mul_of_nonneg_left hA (sub_nonneg.mpr hp),
      mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hp')]

theorem echo (K x b : Bool) :
    ((b.xor (x.xor K)).xor K).xor x = b := by
  cases K <;> cases x <;> cases b <;> rfl

end Records400

#print axioms Records400.pack
#print axioms Records400.perfect
#print axioms Records400.weighted
#print axioms Records400.echo
