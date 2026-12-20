import Mathlib.Algebra.Polynomial.Div
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Diamond.md and CrossRead.md state the operational and geometric premises. -/
namespace Diamond
open Polynomial

section Generation
variable {R : Type*} [CommRing R] [IsDomain R]

theorem remove_shift {a c : R} (hac : a ≠ c) {p q : R[X]}
    (h : (X-C a)*p = (X-C c)*q) : (X-C a) ∣ q := by
  have e := congrArg (eval a) h
  simp only [eval_mul, eval_sub, eval_X, eval_C, sub_self, zero_mul] at e
  exact dvd_iff_isRoot.mpr ((mul_eq_zero.mp e.symm).resolve_left (sub_ne_zero.mpr hac))

/-- This holds in particular with Laurent polynomials in one spatial shift
as coefficients. The indeterminate in this proof is time. -/
theorem generate (a b c : R) (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c)
    (p m v : R[X]) (h : (X-C a)*p = (X-C c)*v) (g : (X-C b)*m = (X-C c)*v) :
    ∃! w : R[X], v = (X-C a)*(X-C b)*w ∧
      p = (X-C c)*(X-C b)*w ∧ m = (X-C c)*(X-C a)*w := by
  obtain ⟨u, hu⟩ := remove_shift hac h
  obtain ⟨t, ht⟩ := remove_shift hbc g
  obtain ⟨w, hw⟩ := remove_shift (Ne.symm hab) (ht.symm.trans hu)
  have hv : v = (X-C a)*(X-C b)*w := by rw [hu, hw, mul_assoc]
  refine ⟨w, ⟨hv, ?_, ?_⟩, ?_⟩
  · apply mul_left_cancel₀ (X_sub_C_ne_zero a)
    rw [h, hv]
    ring
  · apply mul_left_cancel₀ (X_sub_C_ne_zero b)
    rw [g, hv]
    ring
  · intro w' j
    exact mul_left_cancel₀ (mul_ne_zero (X_sub_C_ne_zero a) (X_sub_C_ne_zero b))
      (j.1.symm.trans hv)

omit [IsDomain R] in
theorem converse (a b c w : R[X]) :
    a*(c*b*w) = c*(a*b*w) ∧ b*(c*a*w) = c*(a*b*w) := by
  constructor <;> ring

end Generation

theorem balance (p m v : ℝ) :
    (p+m+2*v=0 ∧ p-m=0) ↔ (p= -v ∧ m= -v) := by
  constructor <;> rintro ⟨h,g⟩ <;> constructor <;> linarith

theorem read_energy (d l : ℝ) : (d/2)*l+(d/2)*l = d*l ∧
    (d/2)*l-(d/2)*l = 0 := by constructor <;> ring

/-- Arguments are the indicated second derivatives of the metric entries.
The vector labels are time, positive light, negative light. -/
theorem tidal (att axx atx btt btx ctt ctx : ℝ) :
    -(att-axx)/2 + ((att-atx)+2*(btt-btx)+(ctt-ctx))/4 +
      ((att+atx)-2*(btt+btx)+(ctt+ctx))/4 = (axx+ctt)/2-btx := by ring

theorem pure_coordinate (a b : ℝ) :
    (2*a+2*b)/2-(a+b) = 0 := by ring

theorem conformal (ftt fxx : ℝ) :
    (-2*fxx+2*ftt)/2 = ftt-fxx := by ring

theorem polarization (u v w a b c : ℝ) :
    u*(v*c-w*b) + v*(w*a-u*c) + w*(u*b-v*a) = 0 := by ring

theorem witness_bound (x y e : ℝ) (h : x ≤ e) (k : y ≤ 10/3*e) :
    x + y ≤ 13/3*e := by linarith

theorem store_trace (h s a q : ℝ) (hk : 2*q*(1+s)=h+s) :
    (-1+2*q-a)*(1+s) = -(1-h)-a*(1+s) := by linarith

/-- Any additive mixture of the two travelling profiles is invisible.
No smoothness or moment assumption on the sampled profiles. -/
theorem planar_loss (f g : ℤ → ℝ) (t x d : ℤ) :
    let v := fun (i j : ℤ) => f (i-j) + g (i+j)
    v t x + v (t+2*d) x - v (t+d) (x-d) - v (t+d) (x+d) = 0 := by
  dsimp
  rw [show t+d-(x-d)=t+2*d-x by ring, show t+d+(x-d)=t+x by ring,
      show t+d-(x+d)=t-x by ring, show t+d+(x+d)=t+2*d+x by ring]
  ring

theorem spherical_signal (x y z a b c : ℝ) :
    a*x+a*(z-y)-b*(z-y)-c*x = (a-c)*x+(a-b)*(z-y) := by ring

theorem transfer (x y : ℝ) (hx : 736764/1000000 < x ∧ x < 736765/1000000)
    (hy : -5/1000000 ≤ y ∧ y ≤ 5/1000000) :
    73675/100000 < x+y ∧ x+y < 73678/100000 := by
  rcases hx with ⟨a,b⟩
  rcases hy with ⟨c,d⟩
  constructor <;> linarith

theorem radar_endpoint (v : ℝ) :
    v*(1+v)+(1-v^2) = 1+v := by ring

theorem radar_force (v t x : ℝ) :
    x+v*t = (1+v)*(t+x)-(t+v*x) := by ring

theorem two_observables (a b : ℝ)
    (ha : 73675/100000 ≤ a ∧ a ≤ 73678/100000)
    (hb : 211569/1000000 ≤ b ∧ b ≤ 211573/1000000) :
    3482/1000*b < a ∧ a < 3483/1000*b := by
  rcases ha with ⟨p,q⟩
  rcases hb with ⟨r,s⟩
  constructor <;> linarith

/-- In MoversAgree, B is the alternating spatial Hessian of the velocity
Hessian. X,Y,Z contain third and fourth velocity derivatives. -/
theorem alternating_hessian (b x y z : ℝ) :
    (b+2*x-y+z/2)+(b+2*y-x+z/2)-2*(-b/2+(x+y)/2+z/2) = 3*b := by ring

theorem diagonal_polarization (a m : ℝ) (h : 2*a + 4*m = 0) :
    2*m = -a := by linarith

theorem common_hessian (b x y z a : ℝ) (hu : b+2*x-y+z/2 = 2*a)
    (hv : b+2*y-x+z/2 = 2*a) (hm : -b/2+(x+y)/2+z/2 = -a) :
    b/2 = a := by linarith

theorem anchor_sum (a b c d : ℝ) :
    a*(2*a-1)+b*(2*b-1)+c*(2*c-1)+d*(2*d-1)
    +4*(a*b+a*c+a*d+b*c+b*d+c*d) =
    (a+b+c+d)*(2*(a+b+c+d)-1) := by ring

theorem negative_lobe (x : ℝ) : x*(2*x-1) ≥ -(1/8) := by
  nlinarith [sq_nonneg (x-1/4)]

theorem polarization_loss (e a b : ℝ) (he : 0 ≤ e)
    (ha : a ≤ 4*e) (hb : 24*b ≤ 2*e*(4+6*16+4*81+256)) :
    a+b ≤ 61*e := by linarith

theorem narrow_blind (a b t : ℝ) :
    a^2*(-6*t^2*b^2)/2 + a*(a*t)*(6*t*b^2) - a*b*(3*a*t^2*b) = 0 := by ring

theorem finite_opening (s : ℝ) :
    (-(s^4)/2-s*s^3 + -((-s)^4)/2+s*(-s)^3)/2 = -(3/2)*s^4 := by ring
end Diamond
