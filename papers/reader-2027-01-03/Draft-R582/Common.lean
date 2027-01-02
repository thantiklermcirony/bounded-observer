import Mathlib

/-! A common generator from degree tests on the columns of left multiplication. -/
namespace CommonTime
open Matrix Module
variable {ι J L : Type*} [Fintype ι] [DecidableEq ι]
local notation "M" => Matrix ι ι ℂ

omit [DecidableEq ι] in
theorem extend (b : Basis J ℂ M) (D : M →ₗ[ℂ] M) (G : M) (w : ℂ)
    (h : ∀ j, D (G*b j) = w • (G*b j) + G*D (b j)) (Y : M) :
    D (G*Y) = w • (G*Y) + G*D Y := by
  have f : D.comp (LinearMap.mulLeft ℂ G) =
      w • LinearMap.mulLeft ℂ G + (LinearMap.mulLeft ℂ G).comp D := by
    apply b.ext
    intro j
    exact h j
  exact DFunLike.congr_fun f Y

theorem column (o j : ι) (A : M) :
    A * single j o 1 = ∑ k, A k j • (single k o 1 : M) := by
  ext i l
  by_cases e : l = o
  · subst l
    rw [mul_single_apply_same]
    simp [Matrix.sum_apply, single_apply]
  · rw [mul_single_apply_of_ne _ _ _ _ _ e]
    simp [Matrix.sum_apply, Ne.symm e]

def extract (D : M →ₗ[ℂ] M) (o : ι) : M :=
  Matrix.of (fun i j => D (single j o 1) i o)

theorem intertwines (D : M →ₗ[ℂ] M) (G : M) (o : ι) (w : ℂ)
    (h : ∀ Y, D (G*Y) = w • (G*Y) + G*D Y) :
    extract D o * G - G * extract D o = w • G := by
  ext i j
  have t := congrArg (fun Z : M => Z i o) (h (single j o 1))
  rw [Matrix.add_apply, Matrix.smul_apply, mul_single_apply_same,
      mul_one, column, map_sum] at t
  simp only [Matrix.sum_apply, map_smul, Matrix.smul_apply,
    smul_eq_mul, Matrix.mul_apply] at t
  rw [Matrix.sub_apply, Matrix.smul_apply, Matrix.mul_apply, Matrix.mul_apply]
  simp only [extract, of_apply, smul_eq_mul]
  rw [sub_eq_iff_eq_add, ← t]
  exact Finset.sum_congr rfl fun k _ => mul_comm _ _

omit [DecidableEq ι] in
theorem adjointPartner (K G : M) (r : ℝ)
    (h : K*G.conjTranspose-G.conjTranspose*K=(- (r:ℂ)) • G.conjTranspose) :
    K.conjTranspose*G-G*K.conjTranspose=(r:ℂ) • G := by
  have t := congrArg Matrix.conjTranspose h
  simp [conjTranspose_smul] at t
  rw [← neg_sub, t, neg_neg]
  simp

theorem recover (b : Basis J ℂ M) (D : M →ₗ[ℂ] M) (o : ι)
    (G : L → M) (w : L → ℝ)
    (h : ∀ k j, D (G k*b j) = (w k:ℂ) • (G k*b j) + G k*D (b j))
    (adj : ∀ k, ∃ l, G l = (G k).conjTranspose ∧ w l = -w k) :
    ∃ H : M, H.conjTranspose=H ∧ ∀ k, H*G k-G k*H=(w k:ℂ) • G k := by
  let K := extract D o
  have hk (k : L) : K * G k - G k * K = (w k:ℂ) • G k :=
    intertwines D _ o _ (extend b D _ _ (h k))
  refine ⟨(2:ℂ)⁻¹ • (K+K.conjTranspose), ?_, ?_⟩
  · simp [add_comm]
  intro k
  obtain ⟨l,t,u⟩ := adj k
  have kl := hk l
  rw [t,u,Complex.ofReal_neg] at kl
  have s := adjointPartner _ _ _ kl
  rw [smul_mul_assoc, mul_smul_comm, ← smul_sub, add_mul, mul_add,
      show K * G k + K.conjTranspose * G k - (G k*K+G k*K.conjTranspose) =
        (K*G k-G k*K)+(K.conjTranspose*G k-G k*K.conjTranspose) by abel,
      hk k,s, ← two_smul ℂ, inv_smul_smul₀ (by norm_num : (2:ℂ) ≠ 0)]


theorem fromTable [Fintype J] (b : Basis J ℂ M) (o : ι) (G : L → M)
    (w : L → ℝ) (q : J → ℝ)
    (support : ∀ k j l, (b.repr (G k * b j)) l ≠ 0 → q l = w k + q j)
    (adj : ∀ k, ∃ l, G l = (G k).conjTranspose ∧ w l = -w k) :
    ∃ H : M, H.conjTranspose=H ∧ ∀ k, H*G k-G k*H=(w k:ℂ) • G k := by
  let D : M →ₗ[ℂ] M := b.constr ℂ (fun j => (q j:ℂ) • b j)
  have step (j) : D (b j) = (q j:ℂ) • b j := by
    exact b.constr_basis ℂ _ j
  apply recover b D o G w _ adj
  intro k j
  rw [step, mul_smul_comm, ← add_smul]
  generalize hx : G k * b j = x
  conv_lhs => rw [← b.sum_repr x, map_sum]
  conv_rhs => rw [← b.sum_repr x, Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro l _
  rw [map_smul,step,smul_smul,smul_smul]
  by_cases h : b.repr x l = 0
  · simp [h]
  · have he := support k j l (by rw [hx]; exact h)
    rw [he,Complex.ofReal_add,mul_comm]

end CommonTime
#print axioms CommonTime.extend
#print axioms CommonTime.column
#print axioms CommonTime.intertwines
#print axioms CommonTime.adjointPartner
#print axioms CommonTime.recover
#print axioms CommonTime.fromTable
