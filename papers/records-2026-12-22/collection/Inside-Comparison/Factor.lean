import Physical
noncomputable section
open Matrix Motion NormedSpace Physical Compare
open scoped Kronecker
namespace InsideRun

set_option synthInstance.maxSize 4096
set_option maxHeartbeats 800000
variable {R I D X : Type} [Fintype R] [Fintype D] [DecidableEq R] [DecidableEq D]

omit [Fintype R] [DecidableEq R] [DecidableEq D] in
def embed (U : Matrix R I ℂ) : Matrix D D ℂ →L[ℂ] Matrix (R × D) (I × D) ℂ where
  toFun Y := U ⊗ₖ Y
  map_add' _ _ := kronecker_add _ _ _
  map_smul' _ _ := kronecker_smul _ _ _
  cont := by
    apply continuous_matrix
    intro i j
    simp only [kroneckerMap_apply]
    exact continuous_const.mul (continuous_apply_apply _ _)

omit [DecidableEq R] in
theorem more [Fintype I] (L : Sq (R × D)) (U : Matrix R I ℂ) (M : Sq D)
    (h : L * (U ⊗ₖ (1 : Sq D)) = U ⊗ₖ M)
    (Y : Matrix D X ℂ) : L * (U ⊗ₖ Y) = U ⊗ₖ (M * Y) := by
  classical
  rw [show U ⊗ₖ Y = (U ⊗ₖ (1 : Sq D)) * ((1 : Sq I) ⊗ₖ Y) by
    rw [← mul_kronecker_mul,Matrix.mul_one,Matrix.one_mul]]
  rw [← Matrix.mul_assoc,h,← mul_kronecker_mul,Matrix.mul_one]

variable [Fintype I]
theorem powers (L : Sq (R × D)) (U : Matrix R I ℂ) (M : Sq D)
    (h : L * (U ⊗ₖ (1 : Sq D)) = U ⊗ₖ M)
    (k : ℕ) : L^k * (U ⊗ₖ (1 : Sq D)) = U ⊗ₖ (M^k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ',Matrix.mul_assoc,ih,more L U M h,pow_succ']

open scoped Matrix.Norms.Operator in
theorem dynamics (L : Sq (R × D)) (U : Matrix R I ℂ) (M : Sq D)
    (h : L * (U ⊗ₖ (1 : Sq D)) = U ⊗ₖ M)
    (z : ℂ) : exp (z • L) * (U ⊗ₖ (1 : Sq D)) = U ⊗ₖ exp (z • M) := by
  have l := (expSeries_hasSum_exp (𝕂 := ℂ) (z • L)).mapL (Motion.right (U ⊗ₖ (1 : Sq D)))
  have r := (expSeries_hasSum_exp (𝕂 := ℂ) (z • M)).mapL (embed U)
  have t (k : ℕ) : Motion.right (U ⊗ₖ (1 : Sq D)) (expSeries ℂ _ k fun _ => z • L) =
      embed U (expSeries ℂ _ k fun _ => z • M) := by
    rw [expSeries_apply_eq,expSeries_apply_eq]
    rw [map_smul,map_smul]
    congr 1
    exact powers (z • L) U (z • M) (by rw [Matrix.smul_mul,h,kronecker_smul]) k
  refine l.tsum_eq.symm.trans (Eq.trans ?_ r.tsum_eq)
  exact congrArg (fun f : ℕ → Matrix (R × D) (I × D) ℂ => ∑' i, f i) (funext t)

variable {n m : ℕ} {H K J : Type}
  [Fintype H] [Fintype K] [DecidableEq H] [DecidableEq K] [Fintype J]

theorem preserved (hn : 0 < n) (hm : 0 < m)
    (B : Sq H) (A : Sq K) (C : Matrix K H ℂ) (z : ℂ)
    (a b : Reuse.In n Unit I) (c d : Reuse.In m Unit J)
    (Y : Matrix (Device H K) X ℂ) :
    let F := place a b ⊗ₖ place c d
    exp (z • system n m B A C) * (F ⊗ₖ Y) =
      F ⊗ₖ (exp (z • gen n m B A C) * Y) := by
  dsimp only
  apply more
  exact dynamics _ _ _ (Physical.reduce B A C a b c d hn hm) z

end InsideRun

#print axioms InsideRun.more
#print axioms InsideRun.powers
#print axioms InsideRun.dynamics
#print axioms InsideRun.preserved
