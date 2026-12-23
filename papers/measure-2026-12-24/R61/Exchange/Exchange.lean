import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R61. Pointwise equalities for the dynamical target metric.
M,B are the plane coordinates, A = K dC, D = d - A J, J(M,B)=(-B,M).
Derivatives and contractions are scalar components supplied as inputs.
No Cauchy problem, covariant calculus or Einstein evolution is formalized.
-/
namespace DriveExchange

/-- Velocity Legendre transform at one orthonormal frame.
c and k are controller velocities, x and y are covariant field velocities.
The canonical C momentum is c-K*(M*y-B*x). -/
theorem legendre (M B K c k x y : ℝ) :
    (c-K*(M*y-B*x))*c + k*k + x*(x-K*c*B) + y*(y+K*c*M)
      - (c^2+k^2+x^2+y^2)/2 =
    ((c-K*(M*y-B*x)+K*(M*y-B*x))^2+k^2+x^2+y^2)/2 := by
  ring

/-- The derivatives of a rotated field include the extra angular velocity r.
Changing A by r restores covariant transformation. -/
theorem frame_change (M B p q a c s r : ℝ) :
    c*p-s*q-r*(s*M+c*B)+(a+r)*(s*M+c*B) =
      c*(p+a*B)-s*(q-a*M) ∧
    s*p+c*q+r*(c*M-s*B)-(a+r)*(c*M-s*B) =
      s*(p+a*B)+c*(q-a*M) := by
  constructor <;> ring

theorem current_invariant {c s : ℝ} (h : c^2+s^2 = 1) (M B x y : ℝ) :
    (c*M-s*B)*(s*x+c*y) - (s*M+c*B)*(c*x-s*y) = M*y-B*x := by
  calc
    _ = (c^2+s^2)*(M*y-B*x) := by ring
    _ = _ := by rw [h,one_mul]

/-- One diagonal direction in normal coordinates. p,q are first partials,
r,s are the corresponding second partials, a and z are A and its derivative.
The product rule for the current yields JF dotted with D²F. -/
theorem current_derivative (M B p q r s a z : ℝ) :
    p*(q-a*M) + M*(s-z*M-a*p) - q*(p+a*B) - B*(r+z*B+a*q) =
    M*(s-z*M-2*a*p-a^2*B)-B*(r+z*B+2*a*q-a^2*M) := by
  ring

/-- Two partial derivatives, with mixed second derivatives already canceled.
w is dA in the ordered directions. -/
theorem commutator (M B mt bt mx bx at₁ ax w : ℝ) :
    w*B + ax*bt-at₁*bx + at₁*(bx-ax*M)-ax*(bt-at₁*M) = w*B ∧
    -w*M-ax*mt+at₁*mx-at₁*(mx+ax*B)+ax*(mt+at₁*B) = -w*M := by
  constructor <;> ring

/-- One term in a field stress divergence and the opposite controller term.
x,y denote the mu covariant derivative pair. w = ku*cv-kv*cu. -/
theorem stress_exchange (M B x y ku kv cu cv : ℝ) :
    let j := M*y-B*x
    let w := ku*cv-kv*cu
    x*(w*B)+y*(-w*M) = -w*j ∧
    x*(w*B)+y*(-w*M) + (ku*j)*cv + (-cu*j)*kv = 0 := by
  dsimp only
  constructor <;> ring

/-- With j^t = -jt, j^x = jx, these are the two wave sources.
The controller matrix maps them back to the exchanged covector. -/
theorem power (ct cx kt kx jt jx : ℝ) :
    let u := -kt*jt+kx*jx
    let v := ct*jt-cx*jx
    let w := kt*cx-kx*ct
    ct*u+kt*v = -w*jx ∧ cx*u+kx*v = -w*jt := by
  dsimp only
  constructor <;> ring

/-- Quantitative control of both current components from the sources. -/
theorem source_coercive (ct cx kt kx jt jx : ℝ) :
    let u := -kt*jt+kx*jx
    let v := ct*jt-cx*jx
    (kt*cx-kx*ct)^2*(jt^2+jx^2) ≤
      (ct^2+cx^2+kt^2+kx^2)*(u^2+v^2) := by
  dsimp only
  let u := -kt*jt+kx*jx
  let v := ct*jt-cx*jx
  have he : (kt*cx-kx*ct)^2*(jt^2+jx^2) +
      (kt*u-ct*v)^2 + (kx*u-cx*v)^2 =
      (ct^2+cx^2+kt^2+kx^2)*(u^2+v^2) := by
    unfold u v
    ring
  exact le_trans (le_add_of_nonneg_right (sq_nonneg _))
    ((le_add_of_nonneg_right (sq_nonneg _)).trans he.le)

theorem zero_sources {ct cx kt kx jt jx : ℝ} (hw : kt*cx-kx*ct ≠ 0)
    (hu : -kt*jt+kx*jx = 0) (hv : ct*jt-cx*jx = 0) :
    jt = 0 ∧ jx = 0 := by
  obtain ⟨ht,hx⟩ := power ct cx kt kx jt jx
  have wn : -(kt*cx-kx*ct) ≠ 0 := neg_ne_zero.mpr hw
  constructor
  · apply (mul_eq_zero.mp (show -(kt*cx-kx*ct)*jt = 0 from ?_)).resolve_left wn
    rw [← hx,hu,hv]
    ring
  · apply (mul_eq_zero.mp (show -(kt*cx-kx*ct)*jx = 0 from ?_)).resolve_left wn
    rw [← ht,hu,hv]
    ring

/-- Curl of j/R where R=M²+B², with denominators cleared.
This equality also holds at zeros, but division there is not allowed. -/
theorem curl (M B mt bt mx bx a b w : ℝ) :
    let R := M^2+B^2
    let Rt := 2*(M*mt+B*bt)
    let Rx := 2*(M*mx+B*bx)
    let jt := M*bt-B*mt-a*R
    let jx := M*bx-B*mx-b*R
    let dj := 2*(mt*bx-mx*bt)-w*R-b*Rt+a*Rx
    R*dj-Rt*jx+Rx*jt = -w*R^2 := by
  dsimp only
  ring

theorem angular_bound (M B x y : ℝ) :
    (M*y-B*x)^2 ≤ (M^2+B^2)*(x^2+y^2) := by
  nlinarith only [sq_nonneg (M*x+B*y)]

/-- Holonomy rotates a two-component vector. -/
theorem chord {c s : ℝ} (h : c^2+s^2 = 1) (M B : ℝ) :
    (c*M-s*B-M)^2+(s*M+c*B-B)^2 = 2*(1-c)*(M^2+B^2) := by
  linarith only [congrArg (fun x : ℝ => x*(M^2+B^2)) h]

#print axioms legendre
#print axioms frame_change
#print axioms current_invariant
#print axioms current_derivative
#print axioms commutator
#print axioms stress_exchange
#print axioms power
#print axioms source_coercive
#print axioms zero_sources
#print axioms curl
#print axioms angular_bound
#print axioms chord

end DriveExchange
