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
namespace Record248
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


open Finset

theorem arrival (t j a : ℕ) (hj : j ≤ t) (ha : a ≤ t) :
    2*t-a ≤ 2*j+(t-j) ↔ t-a ≤ j := by omega

theorem count_escapes (s l : ℕ → ℝ) (split : ∀ i, l i + s (i+1) = s i)
    (n a : ℕ) : s (n+a) + ∑ i ∈ range a, l (n+i) = s n := by
  induction a with
  | zero => simp
  | succ a ih =>
    rw [Finset.sum_range_succ, ← Nat.add_assoc]
    linarith [split (n+a)]

/-- Positive vector certificate for any real symmetric nonnegative kernel. -/
theorem test_vector {ι : Type*} [Fintype ι] (K : ι → ι → ℝ) (v x : ι → ℝ)
    (sym : ∀ i j, K i j = K j i) (pos : ∀ i j, 0 ≤ K i j)
    (good : ∀ i, 0 < v i) (b : ℝ) (bound : ∀ i, ∑ j, K i j * v j ≤ b*v i) :
    ∑ i, ∑ j, K i j * x i * x j ≤ b * ∑ i, x i ^ 2 := by
  let Q := fun i j => (K i j * v j) * (x i ^ 2 / v i)
  have step : ∀ i j, 2 * (K i j * x i * x j) ≤ Q i j + Q j i := by
    intro i j
    unfold Q
    rw [sym j i]
    have ha := good i
    have hb := good j
    field_simp
    nlinarith only [mul_nonneg (pos i j) (sq_nonneg (x i * v j - x j * v i))]
  have cap : ∑ i, ∑ j, Q i j ≤ b * ∑ i, x i ^ 2 := by
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro i _
    unfold Q
    rw [← Finset.sum_mul]
    refine (mul_le_mul_of_nonneg_right (bound i)
      (div_nonneg (sq_nonneg _) (good i).le)).trans_eq ?_
    have := good i
    field_simp
  have both := Finset.sum_le_sum (s := Finset.univ) fun i _ =>
    Finset.sum_le_sum (s := Finset.univ) fun j _ => step i j
  simp_rw [← Finset.mul_sum, Finset.sum_add_distrib] at both
  have rev : (∑ i, ∑ j, Q j i) = ∑ i, ∑ j, Q i j := Finset.sum_comm
  linarith

theorem lower_certificate {ι : Type*} [Fintype ι] (K : ι → ι → ℝ) (v : ι → ℝ)
    (good : ∀ i, 0 < v i) (a : ℝ) (bound : ∀ i, a*v i ≤ ∑ j, K i j * v j) :
    a * ∑ i, v i ^ 2 ≤ ∑ i, ∑ j, K i j * v i * v j := by
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  have h := mul_le_mul_of_nonneg_left (bound i) (good i).le
  rw [Finset.mul_sum] at h
  convert h using 1
  · ring
  · apply Finset.sum_congr rfl
    intro j _
    ring

theorem corrected_mode {E : Type*} [NormedAddCommGroup E]
    (A : E → E) (u v : ℕ → E) (d : ℝ)
    (contraction : ∀ x y, dist (A x) (A y) ≤ dist x y)
    (evol : ∀ i, u (i+1) = A (u i))
    (localErr : ∀ i, dist (A (v i)) (v (i+1)) ≤ d) (n : ℕ) :
    dist (u n) (v n) ≤ dist (u 0) (v 0) + n*d := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Nat.cast_succ, evol n]
    refine (dist_triangle _ (A (v n)) _).trans ?_
    linarith [localErr n, contraction (u n) (v n)]


/-- Amplitude after full blocks with a lag allowance. -/
theorem lag_estimate (p : ℕ → ℕ → ℝ) (a r : ℝ) (ha : 0 ≤ a)
    (hr : 0 < r) (one : r ≤ 1)
    (init : ∀ j, p 0 j ≤ 1)
    (edge : ∀ m, p (m+1) 0 ≤ a * p m 0)
    (inside : ∀ m j, p (m+1) (j+1) ≤ a*p m (j+1) + 2*p m j)
    (m j : ℕ) : p m j * r^j ≤ (a+2*r)^m := by
  induction m generalizing j with
  | zero =>
    rw [pow_zero]
    refine (mul_le_mul_of_nonneg_right (init j) (pow_nonneg hr.le _)).trans ?_
    rw [one_mul]
    exact pow_le_one₀ hr.le one
  | succ m ih =>
    rw [pow_succ]
    cases j with
    | zero =>
      rw [pow_zero,mul_one]
      have h := ih 0
      rw [pow_zero,mul_one] at h
      apply (edge m).trans
      rw [mul_comm]
      exact mul_le_mul h (by linarith) ha (by positivity)
    | succ j =>
      refine (mul_le_mul_of_nonneg_right (inside m j) (pow_nonneg hr.le _)).trans ?_
      calc
        _ = a*(p m (j+1)*r^(j+1)) + 2*r*(p m j*r^j) := by ring
        _ ≤ a*(a+2*r)^m + 2*r*(a+2*r)^m :=
            add_le_add (mul_le_mul_of_nonneg_left (ih _) ha)
              (mul_le_mul_of_nonneg_left (ih _) (by positivity))
        _ = _ := by ring

/-- First-order correction of a phased eigenmode gives a quadratic residual. -/
theorem mode_cancellation {E : Type*} [AddCommGroup E] [Module ℂ E]
    (K D : E →ₗ[ℂ] E) (lam μ q : ℂ) (v w : E)
    (eig : K v = lam • v) (correct : K w + D v = lam • w + μ • v) :
    K (v + q • w) + q • D (v + q • w) -
      (lam + q*μ) • (v + q • w) = q^2 • (D w - μ • w) := by
  simp only [map_add, map_smul, eig, smul_add, add_smul, mul_smul, smul_sub, pow_two]
  rw [show K w = lam • w + μ • v - D v by exact eq_sub_of_add_eq correct]
  simp only [smul_add, smul_sub, smul_comm lam q, smul_comm μ q]
  abel

/-- Scalar survival under independently repeated phase averaging. -/
theorem phase_loss (p : ℕ → ℝ) (a : ℝ) (ha : 0 ≤ a) (start : p 0 ≤ 1)
    (step : ∀ n, p (n+1) ≤ a * p n) (n : ℕ) : p n ≤ a^n := by
  induction n with
  | zero => simpa
  | succ n ih =>
    rw [pow_succ, mul_comm]
    exact (step n).trans (mul_le_mul_of_nonneg_left ih ha)

/-- Separating uncertainty in phase from the finite width penalty. -/
theorem endpoints {ι : Type*} [Fintype ι] (p y c : ι → ℝ)
    (total : ∑ i, p i = 1) :
    (1 - ∑ i, p i * (c i * y i)) =
      (1 - ∑ i, p i * y i) + (1 - ∑ i, p i * c i) -
        ∑ i, p i * ((1-c i)*(1-y i)) := by
  have h : ∑ i, p i * ((1-c i)*(1-y i)) =
      ∑ i, (p i - p i*y i - p i*c i + p i*(c i*y i)) := by
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [h, Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_sub_distrib,total]
  ring

theorem paired_loss (p a : ℝ) (small : 1-p ≤ a) :
    1-p^2 ≤ 2*a := by nlinarith [sq_nonneg (1-p)]


/-- An integer pair representing each nontrivial Gaussian integer power. -/
theorem gaussian_residue (n : ℕ) :
    ∃ a b : ℤ, ((3:ℂ)+4*Complex.I)^(n+1) = (a:ℂ)+b*Complex.I ∧
      (a+2*b)%5=1 := by
  induction n with
  | zero => exact ⟨3,4,by norm_num,by norm_num⟩
  | succ n ih =>
    obtain ⟨a,b,e,h⟩ := ih
    refine ⟨3*a-4*b,4*a+3*b,?_,by omega⟩
    rw [pow_succ,e]
    push_cast
    linear_combination 4*(b:ℂ)*Complex.I_sq

theorem no_exact_plane (n : ℕ) :
    (((3:ℂ)+4*Complex.I)/5)^(n+1) ≠ 1 := by
  obtain ⟨a,b,e,h⟩ := gaussian_residue n
  intro hyp
  rw [div_pow,e, div_eq_iff (by norm_num : (5:ℂ)^(n+1) ≠ 0),one_mul] at hyp
  have ha := congrArg Complex.re hyp
  have hb := congrArg Complex.im hyp
  rw [show (5:ℂ)^(n+1) = (((5:ℤ)^(n+1):ℤ):ℂ) by norm_cast] at ha hb
  simp at ha hb
  have A : a = (5:ℤ)^(n+1) := by exact_mod_cast ha
  have B : b = 0 := by exact_mod_cast hb
  rw [A,B,pow_succ] at h
  omega


/-- A common rebasing at the input and at each step transports through the full run. -/
theorem shared_reference {X : Type*} (f g : ℕ → X) (U V : ℕ → X → X) (D : X → X)
    (launch : g 0 = D (f 0)) (run : ∀ j, f (j+1) = U j (f j))
    (other : ∀ j, g (j+1) = V j (g j))
    (same : ∀ j x, V j (D x) = D (U j x)) (t : ℕ) :
    g t = D (f t) := by
  induction t with
  | zero => exact launch
  | succ t ih => rw [other,run,ih,same]

theorem shifted_link (u v a b : ℂ) :
    (v*u*b+v*(u*a))/2 = v*u*((b+a)/2) := by ring

theorem centered_variance (t : ℕ) :
    12 * ∑ j ∈ range t, ((j:ℝ) - ((t:ℝ)-1)/2)^2 = (t:ℝ)*((t:ℝ)^2-1) := by
  have h : (∑ j ∈ range t, (j:ℝ)) = (t:ℝ)*((t:ℝ)-1)/2 ∧
      (∑ j ∈ range t, (j:ℝ)^2) = (t:ℝ)*((t:ℝ)-1)*(2*(t:ℝ)-1)/6 := by
    induction t with
    | zero => norm_num
    | succ t ih =>
      rw [sum_range_succ,sum_range_succ,ih.1,ih.2]
      push_cast
      constructor <;> ring
  simp_rw [sub_sq,Finset.sum_add_distrib,Finset.sum_sub_distrib, ← Finset.sum_mul,
    ← Finset.mul_sum, h.1,h.2,Finset.sum_const,Finset.card_range,nsmul_eq_mul]
  ring

theorem paired_cosines (z a : ℝ) (hz : -1 ≤ z) (bound : z ≤ 1) (pos : 0 ≤ a) :
    ((z+a)/2)^2 ≤ ((1+a)/2)^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr bound) (show 0 ≤ 1+z+2*a by linarith)]


end

#print axioms arrival
#print axioms count_escapes
#print axioms test_vector
#print axioms lower_certificate
#print axioms corrected_mode
#print axioms lag_estimate
#print axioms mode_cancellation
#print axioms phase_loss
#print axioms endpoints
#print axioms paired_loss
#print axioms gaussian_residue
#print axioms no_exact_plane
#print axioms shared_reference
#print axioms shifted_link
#print axioms centered_variance
#print axioms paired_cosines
end Record248
