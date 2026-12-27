import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record249
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


open Finset

/-- The entire embedded trajectory has the scalar clock evolution.
    This is the algebraic intertwining needed by the Hamiltonian construction. -/
theorem clock_powers {E F : Type*} [AddCommGroup E] [Module ℂ E]
    [AddCommGroup F] [Module ℂ F] (J : E →ₗ[ℂ] E) (H : F →ₗ[ℂ] F)
    (U : E →ₗ[ℂ] F) (step : ∀ x, H (U x) = U (J x)) (x : E) (n : ℕ) :
    (H^n) (U x) = U ((J^n) x) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ',pow_succ']
    change H ((H^n) (U x)) = U (J ((J^n) x))
    rw [ih,step]

theorem latch_weight (p : ℝ) (w : ℕ → ℝ) (L M : ℕ) :
    ∑ i ∈ Icc L M, w i * p = (∑ i ∈ Icc L M, w i) * p := by
  rw [sum_mul]

/-- Norm of an edge when translation and emission are counted together. -/
theorem split_flux (x y : ℂ) :
    Complex.normSq ((x+y)/2) + Complex.normSq ((x-y)/2) =
      (Complex.normSq x+Complex.normSq y)/2 := by
  simp only [Complex.normSq_apply]
  simp
  ring

/-- First and second position accelerations, evaluated at each site. -/
def c (j u v : ℝ) := 4*((u+v)+j*(v-u))-8

theorem acceleration_defects (s : ℝ) (m : ℕ) :
    c 0 0 (s^2) = -(8-4*s^2) ∧ c 1 (s^2) s = -8*(1-s) ∧
    c 2 s 1 = 4*(1-s) ∧ c (m:ℝ) 1 1 = 0 ∧ c (m:ℝ) 1 0 = -4*(m+1:ℝ) := by
  unfold c
  constructor
  · ring
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem entrance_residence (s J₀ J₁ J₂ R : ℝ) (hs : 0 < s) (small : s ≤ 1/2)
    (h₀ : 0 ≤ J₀) (h₁ : 0 ≤ J₁) (h₂ : 0 ≤ J₂)
    (flux : s^2*J₀ + (s-s^2)*J₁ + (1-s)*J₂ ≤ 2)
    (coh : s*J₀ ≤ s*J₁ + R + 1/2)
    (cross : R^2 ≤ s*J₀*J₂) :
    J₀ + J₁ ≤ 17 / s := by
  have p : 0 ≤ s^2*J₀ := by positivity
  have pa : s/2*J₁ ≤ (s-s^2)*J₁ :=
    mul_le_mul_of_nonneg_right (by nlinarith) h₁
  have pb : 1/2*J₂ ≤ (1-s)*J₂ :=
    mul_le_mul_of_nonneg_right (by linarith) h₂
  have aa : s*J₁ ≤ 4 := by nlinarith [mul_nonneg hs.le h₁]
  have bb : J₂ ≤ 4 := by nlinarith [mul_nonneg hs.le h₁]
  have cc : 2*R ≤ s*J₀+J₂ := by
    by_contra! h
    nlinarith [sq_nonneg (s*J₀-J₂),mul_nonneg hs.le h₀,
      mul_pos (show 0 < 2*R-(s*J₀+J₂) by linarith)
        (show 0 < 2*R+(s*J₀+J₂) by nlinarith)]
  rw [le_div_iff₀ hs]
  linarith

theorem deficit_to_late (L t m overshoot loss late : ℝ) (hL : 0 < L)
    (slack : L < 2*t) (lc : 0 ≤ late)
    (moment : 4*t^2-loss ≤ m)
    (cut : m ≤ 4*t^2 + overshoot - (4*t^2-L^2)*late) :
    late ≤ (overshoot+loss)/(L*(2*t-L)) := by
  rw [le_div_iff₀ (by nlinarith : 0 < L*(2*t-L))]
  nlinarith [mul_nonneg (show 0 ≤ 2*t*(2*t-L) by nlinarith) lc]

theorem critical_split (a b c x : ℝ) (cs : x^2 ≤ a*b)
    (logconcave : a*b ≤ c^2) (hc : 0 ≤ c) : x ≤ c := by nlinarith

theorem joint_success (p q p0 q0 : ℝ) (a : 0 ≤ p0) (b : 0 ≤ q0)
    (signal : p0 ≤ p) (clock : q0 ≤ q) : p0*q0 ≤ p*q :=
  mul_le_mul signal clock b (a.trans signal)

theorem finite_threshold (p q : ℝ) (signal : 993907885/10^9 ≤ p)
    (clock : 998741802/10^9 ≤ q) : 99265/100000 ≤ p*q := by
  exact le_trans (by norm_num) (joint_success p q _ _ (by norm_num) (by norm_num) signal clock)


theorem piled_history {ι F : Type*} [Fintype ι] [AddCommGroup F] [Module ℂ F]
    (e : ι → F) (J : ι → ι → ℂ) (H : F →ₗ[ℂ] F)
    (step : ∀ j, H (e j) = ∑ i, J i j • e i)
    (x : ι → ℂ) :
    H (∑ j, x j • e j) = ∑ i, (∑ j, J i j * x j) • e i := by
  simp_rw [map_sum,map_smul,step,Finset.smul_sum,Finset.sum_smul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  rw [mul_comm,mul_smul]

theorem energy_floor {ι : Type*} [Fintype ι] (u v h : ι → ℝ)
    (local_bound : ∀ i, 2*h i ≤ u i + v i)
    (s t : ℝ) (left : ∑ i, u i ≤ s) (right : ∑ i, v i ≤ s)
    (shifted : t = 2*s - 2*∑ i, h i) : 0 ≤ t := by
  have q := Finset.sum_le_sum (s := Finset.univ) fun i _ => local_bound i
  rw [← Finset.mul_sum, Finset.sum_add_distrib] at q
  linarith

theorem discretization (p e r : ℕ → ℝ) (f : ℝ) (start : p 0 = 0)
    (step : ∀ j, p (j+1) ≤ p j + e j + r j) (bound : ∀ j, e j + r j ≤ f) (m : ℕ) :
    p m ≤ m*f := by
  induction m with
  | zero => simp [start]
  | succ m ih =>
    rw [Nat.cast_succ]
    linarith [step m,bound m]


/-- Error remaining after the two entrance sites have been integrated out. -/
theorem clock_deficit (x t L m o p : ℝ)
    (scale : x^3 = L) (hx : 0 < x) (ht : 0 ≤ t) (finish : t ≤ L)
    (moment : 4*t^2 - (t^2/x^2 + 136*t*x + L*x) ≤ m)
    (overBound : o ≤ 12*L*x) (slack : L < 2*t)
    (late : 0 ≤ p) (cut : m ≤ 4*t^2 + o - (4*t^2-L^2)*p) :
    p ≤ 150*x/(2*t-L) := by
  have hL : 0 < L := by rw [← scale]; positivity
  have h := deficit_to_late L t m o _ p hL slack late moment cut
  have ratio : t^2/x^2 ≤ L*x := by
    rw [div_le_iff₀ (by positivity : 0 < x^2)]
    calc
      _ ≤ L^2 := by nlinarith
      _ = _ := by rw [← scale]; ring
  refine h.trans ?_
  have pos : 0 < 2*t-L := by linarith
  rw [div_le_div_iff₀ (by positivity) pos, ← mul_assoc]
  apply mul_le_mul_of_nonneg_right _ pos.le
  nlinarith [mul_le_mul_of_nonneg_right finish hx.le]


/-- A weighted geometric-mean inequality for the discarded dimensions. -/
theorem cost_scalar (x y r : ℝ) (hx : 0 ≤ x) (hy : 0 < y) (hr : 0 ≤ r) :
    3*r*x^2 ≤ 2*x^3*y + r^3*(1/y^2) := by
  field_simp
  nlinarith only [mul_nonneg (by positivity : 0 ≤ 2*x*y+r) (sq_nonneg (x*y-r))]

theorem volume_floor {ι : Type*} [Fintype ι] (x y : ι → ℝ)
    (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 < y i) (A B C : ℝ)
    (ha : A = ∑ i, (x i)^3*y i) (hb : B = ∑ i, 1/(y i)^2)
    (hc : C = ∑ i, (x i)^2) (pa : 0 < A) (pc : 0 < C) :
    C^3 ≤ A^2*B := by
  have h := Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    cost_scalar (x i) (y i) (A/C) (hx i) (hy i) (by positivity)
  simp_rw [mul_assoc (2:ℝ) ((x _)^3)] at h
  rw [← Finset.mul_sum, Finset.sum_add_distrib, ← Finset.mul_sum,
    ← Finset.mul_sum,← ha,← hb,← hc] at h
  field_simp at h
  nlinarith

theorem escape_count (w d : ℕ → ℕ) (step : ∀ j, d j + w j ≤ d (j+1)) (n : ℕ) :
    d 0 + ∑ j ∈ Finset.range n, w j ≤ d n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ]
    have := step n
    omega

end

#print axioms clock_powers
#print axioms latch_weight
#print axioms split_flux
#print axioms acceleration_defects
#print axioms entrance_residence
#print axioms deficit_to_late
#print axioms critical_split
#print axioms joint_success
#print axioms finite_threshold
#print axioms piled_history
#print axioms energy_floor
#print axioms discretization
#print axioms clock_deficit
#print axioms cost_scalar
#print axioms volume_floor
#print axioms escape_count
end Record249
