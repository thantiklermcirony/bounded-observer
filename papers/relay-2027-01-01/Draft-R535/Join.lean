import InsideKernel.Law
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Module

open scoped RealInnerProductSpace
open Finset

namespace Inside535.Join

noncomputable def top : ℝ := (5+Real.sqrt 21)/8

theorem root : (top-1)*(top-1/4) = (3:ℝ)/16 := by
  unfold top
  linarith [Real.sq_sqrt (show (0:ℝ) ≤ 21 by norm_num)]

theorem above : 1 < top := by
  unfold top
  nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 21 by norm_num),Real.sqrt_nonneg 21]

theorem cross (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (overlap : c^2 ≤ 3/4*a*b) :
    a + c/2 + b/16 ≤ top*(a+b/4) := by
  let x := (top-1)*a
  let y := (top-1/4)*(b/4)
  have hx : 0 ≤ x := mul_nonneg (sub_nonneg.mpr above.le) ha
  have hy : 0 ≤ y := mul_nonneg (by linarith [above]) (by positivity)
  have eq : x*y = 3/64*a*b := by
    dsimp [x,y]
    linear_combination (a*b/4)*root
  have h : c/2 ≤ x+y := by
    by_contra! h
    have step := mul_self_lt_mul_self (add_nonneg hx hy) h
    nlinarith [sq_nonneg (x-y)]
  dsimp [x,y] at h
  linarith

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

theorem compression (t p q : V) (h : ⟪t,p⟫ = ⟪q,p⟫)
    (k : ‖q‖^2 ≤ 3/4*‖t‖^2) : ⟪t,p⟫^2 ≤ 3/4*‖t‖^2*‖p‖^2 := by
  rw [h]
  have bound := abs_real_inner_le_norm q p
  have hs := (sq_le_sq₀ (abs_nonneg _) (by positivity)).mpr bound
  rw [sq_abs,mul_pow] at hs
  exact hs.trans (mul_le_mul_of_nonneg_right k (sq_nonneg _))

theorem joint (x t p : V) (unit : ‖x‖ = 1)
    (ht : ⟪x,t⟫ = ‖t‖^2) (hp : ⟪x,p⟫ = ‖p‖^2)
    (overlap : ⟪t,p⟫^2 ≤ 3/4*‖t‖^2*‖p‖^2) :
    ‖t + (1/4:ℝ) • p‖ ≤ top := by
  let z := t + (1/4:ℝ) • p
  have h : ‖z‖^2 ≤ top*⟪x,z⟫ := by
    have k := cross _ _ _ (sq_nonneg _) (sq_nonneg _) overlap
    dsimp [z]
    rw [← real_inner_self_eq_norm_sq,inner_add_left,inner_add_right,inner_add_right,
      real_inner_smul_left,real_inner_smul_right,real_inner_smul_left,real_inner_smul_right,
      real_inner_self_eq_norm_sq,real_inner_self_eq_norm_sq,real_inner_comm t p,
      inner_add_right,real_inner_smul_right,ht,hp]
    linarith
  have hl : ⟪x,z⟫ ≤ ‖z‖ := by
    simpa only [unit,one_mul] using real_inner_le_norm x z
  have b := mul_le_mul_of_nonneg_left hl (show 0 ≤ top by linarith [above])
  change ‖z‖ ≤ top
  nlinarith [above]

theorem single (x t p : V) (unit : ‖x‖ = 1)
    (ht : ⟪x,t⟫ = ‖t‖^2) (hp : ⟪x,p⟫ = ‖p‖^2)
    (overlap : ⟪t,p⟫^2 ≤ 3/4*‖t‖^2*‖p‖^2) (w : ℝ)
    (accept : w ≤ ‖(3/4:ℝ) • x + (t + (1/4:ℝ) • p)‖^2/4) :
    w ≤ ((11+Real.sqrt 21)/16)^2 := by
  have h := joint x t p unit ht hp overlap
  have a := norm_add_le ((3/4:ℝ) • x) (t + (1/4:ℝ) • p)
  rw [norm_smul,unit,Real.norm_eq_abs,abs_of_pos (by norm_num : (0:ℝ)<3/4)] at a
  have c := a.trans (add_le_add le_rfl h)
  have k := (sq_le_sq₀ (norm_nonneg _) ((norm_nonneg _).trans c)).mpr c
  unfold top at k
  linarith

theorem separation : ((11+Real.sqrt 21)/16)^2 < ((281:ℝ)/288)^2 := by
  have h : Real.sqrt 21 < 23/5 := by
    nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 21 by norm_num)]
  linarith [Real.sq_sqrt (show (0:ℝ) ≤ 21 by norm_num)]

end Inside535.Join

namespace Inside535.Loops

open InsideKernel.Reconstruction Matrix
variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ}

noncomputable def vec (Q : QuantumWeb M n) (x : M) :
    EuclideanSpace ℂ (Fin n × Fin n) :=
  WithLp.toLp 2 fun t => Q.act x t.1 t.2

theorem pair (W : M → ℂ) (Q : QuantumWeb M n)
    (t : ∀ x, W x = (Q.act x).trace) (x y : M) :
    ⟪vec Q x, vec Q y⟫ = (W (y * star x)).re := by
  have h : inner ℂ (vec Q x) (vec Q y) = W (y * star x) := by
    rw [t,map_mul,Q.echo,EuclideanSpace.inner_eq_star_dotProduct]
    simp [vec,dotProduct,Fintype.sum_prod_type,trace,Matrix.mul_apply]
  have k := norm_add_sq (𝕜 := ℂ) (vec Q x) (vec Q y)
  rw [h] at k
  change ‖vec Q x + vec Q y‖^2 = ‖vec Q x‖^2 + 2*(W (y * star x)).re + ‖vec Q y‖^2 at k
  linarith [norm_add_sq_real (vec Q x) (vec Q y)]

noncomputable def weight (W : M → ℂ) (x t p : M) : ℝ :=
  (9*(W (x*star x)).re + 16*(W (t*star t)).re + (W (p*star p)).re +
    24*(W (t*star x)).re + 6*(W (p*star x)).re + 8*(W (p*star t)).re)/64

theorem fromLaw (W : M → ℂ) (law : Law W) (x t p : M)
    (unit : (W (x*star x)).re = 1)
    (ht : (W (t*star x)).re = (W (t*star t)).re)
    (hp : (W (p*star x)).re = (W (p*star p)).re)
    (overlap : (W (p*star t)).re^2 ≤ 3/4*(W (t*star t)).re*(W (p*star p)).re) :
    weight W x t p ≤ ((11+Real.sqrt 21)/16)^2 := by
  obtain ⟨n,Q,rep⟩ := (one_law_iff_quantum W).mp law
  have e := pair W Q (fun j => (rep j).symm)
  have mass (j : M) : ‖vec Q j‖^2 = (W (j*star j)).re := by
    rw [← real_inner_self_eq_norm_sq,e]
  apply Join.single (vec Q x) (vec Q t) (vec Q p)
  · nlinarith [norm_nonneg (vec Q x),mass x]
  · rw [e,mass,ht]
  · rw [e,mass,hp]
  · rw [e,mass,mass]
    exact overlap
  · unfold weight
    rw [← real_inner_self_eq_norm_sq]
    simp only [inner_add_left,inner_add_right,real_inner_smul_left,real_inner_smul_right]
    rw [real_inner_comm (vec Q x) (vec Q p),real_inner_comm (vec Q x) (vec Q t),
      real_inner_comm (vec Q t) (vec Q p)]
    simp only [e]
    linarith

end Inside535.Loops

#print axioms Inside535.Loops.pair
#print axioms Inside535.Loops.fromLaw

#print axioms Inside535.Join.root
#print axioms Inside535.Join.above
#print axioms Inside535.Join.cross
#print axioms Inside535.Join.compression
#print axioms Inside535.Join.joint
#print axioms Inside535.Join.single
#print axioms Inside535.Join.separation
