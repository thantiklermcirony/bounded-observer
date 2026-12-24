import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- Selected implications. The differential expressions use
   velocity v, derivatives a,b,c, field T and central term C.
   Operator domains, support dynamics and curvature are in the notes. -/
namespace Recoil

theorem local_energy (v a b c T Tx Tt C : ℝ)
    (h : Tt + v*Tx + 2*a*T = C*c) :
    v*Tt + (2*v*a*T + v^2*Tx - C*(a*b+v*c-a*b)) = 0 := by
  linear_combination v*h

theorem local_force (v a c T Tx Tt C : ℝ)
    (h : Tt + v*Tx + 2*a*T = C*c) :
    v^2*Tt + (3*v^2*a*T + v^3*Tx) = v^2*a*T+C*v^2*c := by
  linear_combination v^2*h

theorem reaction (v a c T C : ℝ) :
    (a*T) + (-(1+v^2)*a*T-C*v^2*c) = -(v^2*a*T+C*v^2*c) := by
  ring

theorem wrong_direction (u : ℝ) (p : 0 < u) (q : u < 1) :
    1-1/u < -(1-u) := by
  have r : 0 < (1-u)^2 := sq_pos_of_pos (by linarith)
  have s : 1 < (1/u)*u + (1-u)^2 := by
    rw [one_div, inv_mul_cancel₀ p.ne']
    linarith
  apply (mul_lt_mul_iff_left₀ p).mp
  rw [sub_mul,one_div,inv_mul_cancel₀ p.ne']
  nlinarith

theorem hidden_current (u : ℝ) :
    (1-1/u) + (1/u-u) = 1-u := by ring

theorem mass_energy (M e p : ℝ) (hm : 0 < M)
    (he : M ≤ e) (h : e^2=M^2+p^2) :
    0 ≤ e-M ∧ e-M ≤ p^2/(2*M) := by
  constructor
  · linarith
  · apply (le_div_iff₀ (by positivity : 0<2*M)).mpr
    nlinarith [sq_nonneg (e-M)]

theorem velocity_residual (M e q : ℝ) (hm : 0 < M)
    (he : M ≤ e) (h : e^2=M^2+q^2) (hq : 0 ≤ q) :
    q-M*q/e ≤ q^2/M := by
  have hp : 0 < e := hm.trans_le he
  have t : e ≤ M+q := by
    by_contra bad
    nlinarith [mul_nonneg hm.le hq]
  have f := mul_le_mul_of_nonneg_left (show e-M ≤ q by linarith) hq
  field_simp
  nlinarith [mul_le_mul_of_nonneg_left f hm.le,
    mul_nonneg (sq_nonneg q) (sub_nonneg.mpr he)]

theorem moving_bound (a b s t M : ℝ) (hm : 0 < M)
    (h : 2*M*b ≤ t*s) : a+b ≤ a+t*s/(2*M) := by
  apply add_le_add le_rfl
  exact (le_div_iff₀ (by positivity : 0 < 2*M)).mpr (by linarith)

theorem mean_difference (x y z g h : ℝ)
    (a : x-y ≤ g) (b : y-z ≤ h) : x-z ≤ g+h := by linarith

theorem elastic_support (rho ct rt rx f : ℝ)
    (h : rho*(rt-ct*rx) = -f) :
    f + rho*rt + (-rho*ct*rx) = 0 := by linarith

theorem record_recoil (p d r : ℝ) (he : 3.14 < p)
    (h : p/2-d ≤ r) (hd : d < 0.102) : 1.46 < r := by linarith

theorem null_tail (z a y r : ℝ) (hz : 0 < z) (hr : 0 < r)
    (hy : 2*z^2*y = z^2+a) (hf : 2*z*r = z^2+a) :
    y/r=1/z := by
  field_simp
  have h : z*(z*y-r)=0 := by
    linear_combination hy/2-hf/2
  rw [mul_comm y z]
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_left hz.ne')

theorem energy_centroid (E d x c : ℝ)
    (h : E*(x-d) + c = E*x) : c=E*d := by linarith

#print axioms local_energy
#print axioms local_force
#print axioms reaction
#print axioms wrong_direction
#print axioms hidden_current
#print axioms mass_energy
#print axioms velocity_residual
#print axioms moving_bound
#print axioms mean_difference
#print axioms elastic_support
#print axioms record_recoil
#print axioms null_tail
#print axioms energy_centroid

end Recoil

