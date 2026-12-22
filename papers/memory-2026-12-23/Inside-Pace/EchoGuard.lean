import Pace
import Mathlib.Analysis.SpecialFunctions.Trigonometric.DerivHyp
noncomputable section
open Real
namespace EchoGuard

theorem growth (u : ℝ) : u^2 ≤ 2*(cosh u - 1) := by
  have z := pow_le_pow_left₀ (by positivity : 0 ≤ |u|/2)
    (Real.self_le_sinh_iff.mpr (by positivity : 0 ≤ |u|/2)) 2
  rw [div_pow,sq_abs] at z
  have e := cosh_two_mul (|u|/2)
  rw [mul_div_cancel₀ _ (by norm_num : (2:ℝ) ≠ 0),cosh_abs,cosh_sq] at e
  linarith

theorem cap (u s : ℝ) :
    cosh u * sin (s*u)^2 ≤ (1+2*s^2)*(cosh u-1) := by
  have a := pow_le_pow_left₀ (abs_nonneg _) (abs_sin_le_one (s*u)) 2
  have b := pow_le_pow_left₀ (abs_nonneg _) (Real.abs_sin_le_abs (x:=s*u)) 2
  rw [sq_abs] at a
  rw [sq_abs,sq_abs,mul_pow] at b
  have e := growth u
  have h := mul_le_mul_of_nonneg_left a (by nlinarith : 0 ≤ cosh u - 1)
  have k := mul_le_mul_of_nonneg_left e (sq_nonneg s)
  linarith

theorem coordinates {p q : ℝ} (hp : 0 < p) (hq : 0 < q) :
    p+q = 2*√p*√q*cosh ((log p-log q)/2) := by
  have a {x : ℝ} (h : 0 < x) : exp (log x / 2) = √x := by
    rw [← Real.sqrt_sq (exp_pos _).le,← Real.exp_natCast_mul,show (↑(2:ℕ):ℝ)*(log x/2)=log x by push_cast; ring,exp_log h]
  rw [cosh_eq,show -( (log p-log q)/2) = log q/2-log p/2 by ring,
    show (log p-log q)/2=log p/2-log q/2 by ring,exp_sub,exp_sub,a hp,a hq]
  have mp := sqrt_pos.mpr hp
  have mq := sqrt_pos.mpr hq
  field_simp
  nlinarith [sq_sqrt hp.le,sq_sqrt hq.le]

theorem scalar {p q : ℝ} (hp : 0 < p) (hq : 0 < q) (s : ℝ) :
    (p+q)*sin (s*((log p-log q)/2))^2 ≤ (1+2*s^2)*(√p-√q)^2 := by
  have e := coordinates hp hq
  have f : (√p-√q)^2=2*√p*√q*(cosh ((log p-log q)/2)-1) := by
    rw [sub_sq,sq_sqrt hp.le,sq_sqrt hq.le]
    linarith
  rw [f,e,mul_assoc (2*√p*√q),mul_left_comm (1+2*s^2) (2*√p*√q)]
  exact mul_le_mul_of_nonneg_left (cap _ _) (by positivity)

variable {ι : Type*} [Fintype ι]
def loss (p : ι → ℝ) (w : ι → ι → ℝ) :=
  ∑ i, ∑ j, w i j * (√(p i)-√(p j))^2 / 2

def signal (p E : ι → ℝ) (w : ι → ι → ℝ) (t : ℝ) :=
  ∑ i, ∑ j, w i j * (p i+p j) * sin (t*(E j-E i)/2)^2 / 2

theorem uniform {p E : ι → ℝ} {w : ι → ι → ℝ} {c d : ℝ}
    (hp : ∀ i, 0 < p i) (hw : ∀ i j, 0 ≤ w i j)
    (law : ∀ i, E i = d - c*log (p i)) (t : ℝ) :
    signal p E w t ≤ (1+2*(c*t)^2)*loss p w := by
  simp only [signal,loss,Finset.mul_sum]
  refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
  rw [law i,law j,show t*(d-c*log (p j)-(d-c*log (p i)))/2 =
      (c*t)*((log (p i)-log (p j))/2) by ring]
  linarith only [mul_le_mul_of_nonneg_left (scalar (hp i) (hp j) (c*t)) (hw i j)]

end EchoGuard

#print axioms EchoGuard.growth
#print axioms EchoGuard.cap
#print axioms EchoGuard.coordinates
#print axioms EchoGuard.scalar
#print axioms EchoGuard.uniform
