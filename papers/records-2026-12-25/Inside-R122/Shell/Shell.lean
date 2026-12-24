import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Junction algebra and inverse identities. Geometry and assumptions in README.md. -/
namespace Shell

theorem power_cancels (x y Li Lo k : ℝ)
    (a : y=k*x) (b : Lo=k*Li) : x*Lo-y*Li=0 := by
  rw [a,b]
  ring

theorem source_limit (y L : ℝ)
    (h : (1-y)*(1-y) + 2*L ≤ 4*y*(1-y)) :
    2*L ≤ (1-y)*(5*y-1) := by
  linarith

theorem receiving_limit (x y L : ℝ)
    (h : -4*x*y*(x-y) ≤ (x-y)*(1-x*y)-2*y*L) :
    2*y*L ≤ (x-y)*(3*x*y+1) := by
  linarith

theorem chain_square (x y k a b d z : ℝ)
    (h : x^2=b+a*z^2)
    (t : y^2=1-d+d*(k*x)^2) :
    y^2=1-d+d*k^2*b+d*k^2*a*z^2 := by
  linear_combination t + (d*k^2)*h

theorem energy_curve (x y k p q : ℝ)
    (a : (x+q)^2-x^2=k*((y+p)^2-y^2)) :
    2*x*q+q^2=k*(2*y*p+p^2) := by
  linear_combination a

theorem direct_scale (a b g C x y : ℝ)
    (h : x^2=1-C+C*y^2)
    (h₁ : g*a=2*y) (h₂ : g*b=2*x) :
    g^2*(b^2-C*a^2)=4*(1-C) := by
  linear_combination 4*h - C*(g*a+2*y)*h₁ + (g*b+2*x)*h₂

theorem missing_mass (K k : ℝ) :
    K*(1-k)+K*k=K := by ring

theorem previous_loss_cancels (K k : ℝ) :
    (K*(1-k)+K*k)*k=K*k := by ring

theorem curvature_id (r R C K f : ℝ) (h : R*C*(K*f)^2=r) :
    R*C*(K^2*f^2)=r := by
  linear_combination h

theorem no_free_split (x y P Q : ℝ) (hx : 0 < P) (ht : 0 < x)
    (a : x<y) (h : Q*y=P*x) : Q<P := by
  have hq : Q*y < P*y := by
    rw [h]
    exact mul_lt_mul_of_pos_left a hx
  exact lt_of_mul_lt_mul_right hq (by linarith)

theorem false_fast :
    (1-27/32 : ℝ)*(5*(27/32)-1) < 2*(9/20) := by norm_num

theorem record_conversion (X Y A B C d : ℝ)
    (h : X^2+A*X=B*Y+C*Y^2) :
    (d*X)^2+(d*A)*(d*X)=(d^2*B)*Y+(d^2*C)*Y^2 := by
  linear_combination d^2*h

theorem positive_gain_unique (u v C c : ℝ)
    (hu : 0 < u) (hv : 0 < v) (hc : 0 < C)
    (a : C*u^2=c) (b : C*v^2=c) : u=v := by
  have t := mul_left_cancel₀ hc.ne' (a.trans b.symm)
  nlinarith

theorem support_scale (G h q x y S : ℝ)
    (a : G*h=x) (b : G*q=x-y) (c : S*x*y=1) :
    G^2*h*(h-q)*S=1 := by
  calc
    _ = S*(G*h)*(G*h-G*q) := by ring
    _ = 1 := by rw [a,b]; linear_combination c

theorem same_clocks (h j y x : ℝ) :
    (h*x)*(j*y)=x*(h*j*y) := by ring

theorem same_curve (r j h x y b : ℝ)
    (a : x^2=b+r*j^2*y^2) (c : h^2*b=1-r) :
    (h*x)^2=1-r+r*(h*j*y)^2 := by
  linear_combination (h^2)*a+c

#print axioms power_cancels
#print axioms source_limit
#print axioms receiving_limit
#print axioms chain_square
#print axioms energy_curve
#print axioms direct_scale
#print axioms missing_mass
#print axioms previous_loss_cancels
#print axioms curvature_id
#print axioms no_free_split
#print axioms false_fast
#print axioms record_conversion
#print axioms positive_gain_unique
#print axioms support_scale
#print axioms same_clocks
#print axioms same_curve
end Shell
