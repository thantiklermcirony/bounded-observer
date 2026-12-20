import InsideKernel.Law
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination

/- Scalar identities and inequalities for the many-clock construction.
   The operator and propagation arguments are in SlowClock.md. -/
namespace SlowClock

theorem shear_difference (ga gb wa wb : ℝ) :
    ga*wa-gb*wb-(ga+gb)/2*(wa-wb) = (ga-gb)/2*(wa+wb) := by ring

theorem pinching_cost (d a b v : ℝ)
    (ha : a ≤ 2*v*b) (hd : 2*d ≤ 4*a) : d ≤ 4*v*b := by linarith

theorem clock_strain (x r w d : ℝ)
    (hs : x/2 ≤ 4*w*d) (hw : w ≤ 2*r) (hd : 0 ≤ d) :
    x ≤ 16*r*d := by
  linarith [mul_le_mul_of_nonneg_right hw hd]

theorem minimum_tilt (a c q p z : ℝ)
    (hz : (1+c)*z=p+a*q) :
    (p+a*q)*z = z^2+c*z^2 := by
  linear_combination -z * hz

theorem scalar_frozen_margin (a b c : ℝ) (h : a^2+b^2=1) :
    (c*a-b)^2+(c*b+a)^2 = c^2+1 := by
  linear_combination (c^2+1)*h

theorem velocity_magnitude (a b x y : ℝ) :
    (a*x+b*y)^2 + (a*y-b*x)^2 = (a^2+b^2)*(x^2+y^2) := by ring

theorem capacity (p du t v : ℝ)
    (hp : p ≤ du) (hm : du ≤ t*v) : p ≤ t*v := hp.trans hm

theorem velocity_budget (k e z : ℝ) (h : k+z ≤ e) :
    k ≤ e-z := by linarith

theorem squared_transit (p t v m k : ℝ) (hp : 0 ≤ p)
    (hm : 0 ≤ m) (h : p ≤ t*v) (hv : m*v^2 ≤ 2*k) :
    m*p^2 ≤ 2*t^2*k := by
  have hh : p^2 ≤ (t*v)^2 := by nlinarith
  nlinarith only [mul_le_mul_of_nonneg_left hh hm,
    mul_le_mul_of_nonneg_left hv (sq_nonneg t)]

theorem sharp_allocation (z k : ℝ) (hk : 0 ≤ k) (hz : 0 ≤ z) :
    27*z^2*k ≤ 4*(z+k)^3 := by
  have h : 0 ≤ (4*z+k)*(z-2*k)^2 := by
    exact mul_nonneg (by linarith) (sq_nonneg _)
  linarith only [h]

theorem clock_trade (m p t k z h : ℝ)
    (hz : 0 ≤ z) (hk : 0 ≤ k) (hh : h^2 ≤ m*z^2)
    (hmove : m*p^2 ≤ 2*t^2*k) :
    27*h^2*p^2 ≤ 8*t^2*(z+k)^3 := by
  have a := mul_le_mul_of_nonneg_right hh (sq_nonneg p)
  have b := mul_le_mul_of_nonneg_right hmove (sq_nonneg z)
  have c := mul_le_mul_of_nonneg_right (sharp_allocation z k hk hz) (sq_nonneg t)
  linarith only [a,b,c]

theorem strip_bound (p s t E : ℝ) (hp : 0 ≤ p)
    (h : p ≤ 2*s) (hs : s^2 ≤ 2*t*E) : p^2 ≤ 8*t*E := by nlinarith

theorem slab_bound (m x y z e : ℝ)
    (h : x^2+y^2 ≤ 2*m*e) (hz : z^2 ≤ x^2+y^2) :
    z^2 ≤ 2*m*e := by linarith

theorem graph_ground_floor (gap w inertia E : ℝ)
    (hg : gap ≤ 2*w*E) (hp : 0 ≤ gap)
    (hm : inertia=w^2) : gap^2 ≤ 4*inertia*E^2 := by
  rw [hm]
  nlinarith [mul_nonneg (sub_nonneg.mpr hg)
    (show 0 ≤ 2*w*E+gap by nlinarith)]

theorem synchronized_cost (q p a b : ℝ) (ha : |q| ≤ 2) (hp : |p| ≤ 1/4)
    (hb : |a| ≤ 1) (h : b = (p+a*q)^2) : b ≤ (9/4)^2 := by
  have m : |a*q| ≤ 2 := by
    rw [abs_mul]
    nlinarith [mul_le_mul_of_nonneg_right hb (abs_nonneg q)]
  have n : |p+a*q| ≤ 9/4 := by linarith [abs_add_le p (a*q)]
  have j := abs_le.mp n
  nlinarith [j.1,j.2]

theorem speed_floor (speed V V0 : ℝ) (hs : 0 ≤ speed)
    (h : 16*speed^2+V=16+V0) (hv : V ≤ 113/16) (hl : 0 ≤ V0) :
    7/10 < speed := by nlinarith

theorem crossed (x d : ℝ) (hd : 21/10 ≤ d) (h : x = -1+d) :
    11/10 ≤ x := by linarith

theorem quadratic_spread (x v k : ℝ) (hk : 0 ≤ k) :
    2*(x*v+k*v*x) ≤ (1+k)*(x^2+v^2) := by
  nlinarith only [mul_nonneg (show 0 ≤ 1+k by linarith) (sq_nonneg (x-v))]

theorem outgoing_margin (e prob leak : ℝ) (he : 0 ≤ e)
    (hp : prob+leak=1) (hl : leak ≤ e^2) (h : e ≤ 1/10) :
    99/100 ≤ prob := by nlinarith

theorem missing_charge (q r rem : ℝ) (h : r=q-rem) (hq : 3/4 ≤ q)
    (hrem : |rem| ≤ 1/4) : 1/2 ≤ r := by linarith [(abs_le.mp hrem).2]

theorem mass_allocation (u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    3*u^2*v ≤ 2*u^3+v^3 := by
  have j := mul_nonneg (show 0 ≤ 2*u+v by linarith) (sq_nonneg (u-v))
  linarith only [j]

theorem threshold_pair (z : ℝ) (hz : 7/10 < z) (hu : z < 71/100) :
    0 < 25/32-z-1/36 ∧ 25/32-z-4/36 < 0 := by
  constructor <;> linarith

theorem packet_budget (q p w err : ℝ) (hq : q ≤ 4) (hp : p ≤ 1/8)
    (hw : w ≤ 16) (he : err ≤ 1/2) : (q+p)/2 + w + err < 19 := by
  linarith

theorem vacuum_motion_cost (signal p step E Z : ℝ)
    (hs : signal ≤ 1/2) (hp : p ≤ 3/128) (hk : step ≤ 16)
    (hz : Z ≤ 1/4) (h : E ≤ signal+p+step+Z+1/8) : E < 17 := by
  linarith

theorem source_shift (u a J r g p : ℝ) :
    p+g*((u-a*J)+r*J) = p+g*(u+(r-a)*J) := by ring

theorem source_band (q J : ℝ) (h : |q| ≤ 1/8) (j : J^2=1) :
    7/8 ≤ J*(q+J) ∧ J*(q+J) ≤ 9/8 := by
  have a := abs_le.mp h
  have b : J=1 ∨ J= -1 := by
    have t : (J-1)*(J+1)=0 := by nlinarith
    rcases mul_eq_zero.mp t with x | x
    · exact Or.inl (by linarith)
    · exact Or.inr (by linarith)
  rcases b with rfl | rfl <;> constructor <;> linarith [a.1,a.2]

theorem field_plateau (q g p : ℝ)
    (hp : -(1/8) ≤ p) (hq : 7/8 ≤ q) (hg : 0 ≤ g) :
    -(1/8) + (7/8)*g ≤ p+g*q := by
  nlinarith [mul_le_mul_of_nonneg_left hq hg]

theorem delayed_read (s u f : ℝ) (hs : 4 ≤ s)
    (hu : u ≤ 20/7) (hf : -(s/8) + (7/8)*(s-u) ≤ f) :
    1/2 ≤ f := by linarith

theorem pointer_separation (q r : ℝ) (hq : 1/2 ≤ q)
    (h : |r-q| < 1/4) : 1/4 < r := by linarith [(abs_lt.mp h).1]

theorem linear_reaction (d x y : ℝ) :
    (d+x*y)^2-d^2-2*d*x*y = x^2*y^2 := by ring

theorem first_order_cancellation (p q b v h s : ℝ)
    (hx : h*b=q) (hy : h*s = -v) :
    p*q-v-h*(p*b+s) = 0 := by
  linear_combination -p * hx - hy

theorem normalized_window (h d w c k : ℝ)
    (hh : 0 ≤ h) (hd : h*d ≤ w) (hk : h^2*k ≤ c) :
    h^2*(k+d) ≤ c+h*w := by
  linarith [mul_le_mul_of_nonneg_left hd hh]

open InsideKernel.Reconstruction

abbrev Lab (n : ℕ) := Matrix (Fin n) (Fin n) ℂ

theorem finite_laboratory (n : ℕ) : Law (Matrix.trace : Lab n → ℂ) := by
  exact (⟨MonoidHom.id _, fun _ => rfl⟩ : QuantumWeb (Lab n) n).law

theorem no_exact_commutator (n : ℕ) [NeZero n] (x p : Lab n) :
    x*p - p*x ≠ 1 := by
  intro h
  have a := congrArg Matrix.trace h
  rw [Matrix.trace_sub, Matrix.trace_mul_comm, sub_self, Matrix.trace_one] at a
  simp at a
  exact (Nat.cast_ne_zero.mpr (NeZero.ne n)) a.symm

theorem complementary_reads (n : ℕ) (e u f : Lab n) (hu : star u * u = 1) :
    e * star u * f * u + e * star u * (1-f) * u = e := by
  rw [← add_mul, ← mul_add, add_sub_cancel, mul_one, mul_assoc, hu, mul_one]

theorem finite_limit_margin (p q d : ℝ) (h : 1-d/2 ≤ p)
    (hclose : |p-q| < d/2) : 1-d < q := by linarith [(abs_lt.mp hclose).2]

end SlowClock
