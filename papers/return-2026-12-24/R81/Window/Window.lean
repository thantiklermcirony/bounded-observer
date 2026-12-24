import Mathlib.Analysis.SpecialFunctions.Trigonometric.Chebyshev.Extremal
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Chebyshev.RootsExtrema
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Window
noncomputable section
open Polynomial Polynomial.Chebyshev Real

-- P is the real return polynomial, already scaled to the query interval.
theorem extension {n : ℕ} {P : ℝ[X]} {a b : ℝ}
    (deg : P.degree ≤ n) (norm : P.eval (cosh a)=1)
    (hb : 0 < b) (bound : ∀ x ∈ Set.Icc (-1:ℝ) 1, |P.eval x| ≤ b) :
    1 / cosh (n*a) ≤ b := by
  let Q := Polynomial.C (1/b)*P
  have dq : Q.degree ≤ n := by
    unfold Q
    rw [degree_C_mul (one_div_ne_zero hb.ne')]
    exact deg
  have good : ∀ x ∈ Set.Icc (-1:ℝ) 1, |Q.eval x| ≤ 1 := by
    intro x hx
    unfold Q
    rw [eval_C_mul, abs_mul, abs_of_pos (one_div_pos.mpr hb), one_div, inv_mul_le_iff₀ hb, mul_one]
    exact bound x hx
  have e := eval_iterate_derivative_le_of_forall_abs_le_one (k:=0) (one_le_cosh a) dq good
  change (Polynomial.C (1/b)*P).eval (cosh a) ≤ (T ℝ n).eval (cosh a) at e
  rw [eval_C_mul,norm,mul_one,T_real_cosh,Int.cast_natCast] at e
  rw [div_le_iff₀ (cosh_pos _),mul_comm]
  exact (div_le_iff₀ hb).mp e

theorem probability (x : ℝ) : 1-(1/cosh x)^2=(tanh x)^2 := by
  rw [tanh_eq_sinh_div_cosh]
  have e := (cosh_pos x).ne'
  field_simp
  linarith only [cosh_sq_sub_sinh_sq x]

theorem optimal {n : ℕ} {P : ℝ[X]} {a q : ℝ}
    (deg : P.degree ≤ n) (norm : P.eval (cosh a)=1)
    (guarantee : ∀ x ∈ Set.Icc (-1:ℝ) 1, q ≤ 1-(P.eval x)^2) :
    q ≤ (tanh (n*a))^2 := by
  rw [← probability]
  have h : 0 ≤ 1-q := by
    linarith only [guarantee 0 (by constructor <;> norm_num),sq_nonneg (P.eval 0)]
  by_contra! bad
  let s := Real.sqrt (1-q)
  let t := 1/cosh (n*a)
  have st : s<t := by
    apply (sq_lt_sq₀ (sqrt_nonneg _) (one_div_pos.mpr (cosh_pos _)).le).mp
    rw [sq_sqrt h]
    linarith only [bad]
  have tp : 0<t := one_div_pos.mpr (cosh_pos _)
  have sp : 0 ≤ s := sqrt_nonneg _
  have hp : 0<(s+t)/2 := by linarith
  have e : t ≤ (s+t)/2 := by
    apply extension deg norm hp
    intro x hx
    have r : |P.eval x| ≤ s := by
      apply (sq_le_sq₀ (abs_nonneg _) sp).mp
      unfold s
      rw [sq_abs,sq_sqrt h]
      linarith only [guarantee x hx]
    linarith
  linarith

theorem attainable (n : ℕ) (a : ℝ) :
    ∃ P : ℝ[X], P.degree ≤ n ∧ P.eval (cosh a)=1 ∧
      ∀ x ∈ Set.Icc (-1:ℝ) 1, (tanh (n*a))^2 ≤ 1-(P.eval x)^2 := by
  have hp := cosh_pos (n*a)
  refine ⟨Polynomial.C (1/cosh (n*a)) * T ℝ n, ?_, ?_, ?_⟩
  · rw [degree_C_mul (one_div_ne_zero hp.ne'),degree_T]
    simp
  · rw [eval_C_mul,T_real_cosh,Int.cast_natCast,one_div,inv_mul_cancel₀ hp.ne']
  intro x hx
  rw [eval_C_mul,← probability]
  have b := abs_eval_T_real_le_one (n:ℤ) (abs_le.mpr hx)
  have w := (sq_le_sq₀ (abs_nonneg _) (show (0:ℝ) ≤ 1 by norm_num)).mpr b
  rw [sq_abs,one_pow] at w
  rw [mul_pow]
  exact sub_le_sub_left (mul_le_of_le_one_right (sq_nonneg _) w) _

def join (u v : ℝ) := (u+v)/(1+u*v)

theorem compose (x y : ℝ) : tanh (x+y) = join (tanh x) (tanh y) := by
  unfold join
  simp only [tanh_eq_sinh_div_cosh]
  have u := (cosh_pos x).ne'
  have v := (cosh_pos y).ne'
  have w := (cosh_pos (x+y)).ne'
  rw [cosh_add] at w
  rw [cosh_add,sinh_add]
  field_simp

theorem ladder (n m : ℕ) (a : ℝ) :
    tanh (((n+m:ℕ):ℝ)*a) = join (tanh (n*a)) (tanh (m*a)) := by
  rw [Nat.cast_add,add_mul,compose]

theorem product (x y : ℝ) (hx : 0<x) (hy : 0<y) (ux : x<1) (uy : y<1) :
    x*y < join x y := by
  unfold join
  have pos : 0 < x*y := mul_pos hx hy
  have a : x*y<x := mul_lt_of_lt_one_right hx uy
  have b : x*y<y := mul_lt_of_lt_one_left hy ux
  apply (lt_div_iff₀ (by linarith : 0<1+x*y)).mpr
  nlinarith only [a,b,mul_lt_of_lt_one_right pos (a.trans ux)]

theorem pair : join (1/2) (1/2) = 4/5 := by unfold join; norm_num

theorem eight : let x := join (1/2) (1/2)
                let y := join x x
                join y y = 3280/3281 := by
  unfold join
  norm_num

end
end Window

#print axioms Window.extension
#print axioms Window.probability
#print axioms Window.optimal
#print axioms Window.attainable
#print axioms Window.compose
#print axioms Window.ladder
#print axioms Window.product
#print axioms Window.pair
#print axioms Window.eight
