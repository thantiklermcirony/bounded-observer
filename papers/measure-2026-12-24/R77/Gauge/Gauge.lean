import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

namespace Gauge

-- A phase ratio attached to each supported directed transition.
variable {V G : Type} [Group G] (E : V → V → Prop) (g : V → V → G)

inductive Along (a : V) : V → G → Prop
  | start : Along a a 1
  | step {x y : V} {u : G} : Along a x u → E x y → Along a y (g x y * u)

theorem pathProduct (p : V → G)
    (edge : ∀ x y, E x y → g x y = p y * (p x)⁻¹)
    {a b : V} {u : G} (run : Along E g a b u) :
    u = p b * (p a)⁻¹ := by
  induction run with
  | start => simp
  | step _ e ih => rw [edge _ _ e, ih, ← mul_assoc, mul_assoc _ _ (p _), inv_mul_cancel, mul_one]

theorem allPaths (p : V → G)
    (edge : ∀ x y, E x y → g x y = p y * (p x)⁻¹)
    (a b : V) (u v : G) (hu : Along E g a b u) (hv : Along E g a b v) :
    u = v := by
  rw [pathProduct E g p edge hu, pathProduct E g p edge hv]

theorem phaseCriterion (a : V) (reachable : ∀ x, ∃ u, Along E g a x u) :
    (∃ p : V → G, ∀ x y, E x y → g x y = p y * (p x)⁻¹) ↔
      (∀ x u v, Along E g a x u → Along E g a x v → u=v) := by
  constructor
  · rintro ⟨p,h⟩
    exact allPaths E g p h a
  · intro endpoint
    choose p hp using reachable
    refine ⟨p, fun x y e => ?_⟩
    have k := endpoint y _ _ (Along.step (hp x) e) (hp y)
    rw [← k,mul_inv_cancel_right]

theorem phaseSlope (l r a b : ℝ)
    (up : a-b=2) :
    ((l-r)/4)*a - ((l-r)/4)*b = (l-r)/2 := by
  linear_combination (l-r)*up/4

theorem phaseIdle (l r a b : ℝ) (fixed : a=b) :
    ((l-r)/4)*a - ((l-r)/4)*b = 0 := by rw [fixed,sub_self]

theorem parts (l r d u : ℝ) (hd : 2*d=l-r) (hu : 2*u=l+r) :
    -l= -d-u ∧ r= -d+u := by constructor <;> linarith

theorem polar (a b c d : ℝ)
    (single : a^2=c^2) (other : b^2=d^2)
    (joint : (a+b)^2=(c+d)^2) : a*b=c*d := by
  linear_combination (joint-single-other)/2

theorem signPair (a b c d : ℝ) (ha : a≠0)
    (single : a^2=c^2) (joint : a*b=c*d) :
    (a=c ∧ b=d) ∨ (a= -c ∧ b= -d) := by
  have h : (a-c)*(a+c)=0 := by linear_combination single
  rcases mul_eq_zero.mp h with he|he
  · have e := sub_eq_zero.mp he
    rw [← e] at joint
    exact Or.inl ⟨e,mul_left_cancel₀ ha joint⟩
  · have e : a= -c := by linarith
    have k : a*b=a*(-d) := by rw [e] at joint ⊢;linarith
    exact Or.inr ⟨e,mul_left_cancel₀ ha k⟩

theorem normRule (x y a b : ℝ) (a1 : a^2+b^2=1) :
    (x+y*a)^2+(y*b)^2=x^2+y^2+2*x*y*a := by
  linear_combination y^2*a1

theorem equalSplit (l r g : ℝ) (total : l+r=g) (equal : l=r) :
    l=g/2 ∧ r=g/2 := by constructor <;> linarith

theorem scalarCompensation (x y v w : ℝ) :
    x-v=y-w ↔ x-y=v-w := by constructor <;> intro h <;> linarith

-- C = cos(Omega t), u = sin(Omega t)/Omega, a - i*b is the forward element.
noncomputable def fwd (C u a b d : ℝ) : ℝ := ((u*(b+d))^2+(C+u*a)^2)/2
noncomputable def rev (C u a b d : ℝ) : ℝ := ((u*(b-d))^2+(C+u*a)^2)/2

theorem orderDifference (C u a b d : ℝ) :
    fwd C u a b d - rev C u a b d = 2*d*b*u^2 := by unfold fwd rev;ring

theorem staticBlind (x y b d : ℝ) :
    (x^2+y^2)*(b^2+d^2)=(x^2+y^2)*((-b)^2+d^2) := by ring

theorem contrastBound (g d : ℝ) : 2*g*d≤g^2+d^2 := by nlinarith [sq_nonneg (g-d)]

theorem matchOnly (g d : ℝ) (h : 2*g*d=g^2+d^2) : g=d := by
  have e : (g-d)^2=0 := by nlinarith
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp e)

theorem sinRead (C u a g s : ℝ) (h : 2*g^2*u^2=1) :
    fwd C u a (g*s) g - rev C u a (g*s) g = s := by
  rw [orderDifference];linear_combination s*h

theorem ringImag (a b c d : ℝ) :
    (a*c-b*d)-(a*c+b*d) = -2*b*d := by ring

theorem largeLoop (a b c d e f : ℝ)
    (sq1 : a^2+b^2=1) (sq2 : c^2+d^2=1) (sq3 : e^2+f^2=1) :
    ((a*c-b*d)*e-(a*d+b*c)*f)^2+
    ((a*c-b*d)*f+(a*d+b*c)*e)^2=1 := by
  calc
    _=(a^2+b^2)*(c^2+d^2)*(e^2+f^2) := by ring
    _=_ := by rw [sq1,sq2,sq3];ring

theorem loopImaginary (sh ch si co : ℝ) :
    (2*sh*ch*si - sh*(2*si*co))/4 = sh*si*(ch-co)/2 := by ring

theorem loopPositive (sh ch si co : ℝ)
    (hs : 0<sh) (hc : co<ch) (hi : 0<si) :
    0 < (2*sh*ch*si - sh*(2*si*co))/4 := by
  rw [loopImaginary]
  exact div_pos (mul_pos (mul_pos hs hi) (sub_pos.mpr hc)) (by norm_num)

theorem sineFactor (a b c d : ℝ) (p : a^2+b^2=1) (q : c^2+d^2=1) :
    2*a*b+2*c*d-(2*a*b*(d^2-c^2)+(b^2-a^2)*2*c*d) =
    4*a*c*(a*d+b*c) := by
  linear_combination -2*c*d*p - 2*a*b*q

theorem determinant (x y b₀ b₁ b₂ u v w : ℝ)
    (h₀ : x*(x+y)*b₀=1) (h₁ : x*y*b₁= -1) (h₂ : y*(x+y)*b₂=1) :
    x*y*(x+y)*(b₀*b₁*x*u+b₀*b₂*(x+y)*w+b₁*b₂*y*v) = w-u-v := by
  linear_combination (u*x*y*b₁+w*y*(x+y)*b₂)*h₀ +
    (u+v*y*(x+y)*b₂)*h₁ + (w-v)*h₂

theorem signal (b d A B : ℝ)
    (h : d= -A) (k : -b=4*B) :
    4*b*d=16*A*B := by rw [h];linear_combination 4*A*k

theorem relativePhase (a b s : ℝ) :
    (b*s/2-a*s)-(-b*s/2)=(b-a)*s := by ring

theorem timeCross (e f x y u v : ℝ) :
    (x+u)*(e*y+f*v) - (y+v)*(e*x+f*u) =
    (f-e)*(x*v-y*u) := by ring

theorem mismatchZero (c a s : ℝ) (hs : 0<s) (h : (c-a)*s=0) : c=a := by
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right hs.ne')

theorem positiveMargin (d a b x y : ℝ) (ha : 0≤a) (hb : 0≤b)
    (h : a+b≤d) :
    2*(a+b)*x*y ≤ d*(x^2+y^2) := by
  have hu := mul_nonneg (add_nonneg ha hb) (sq_nonneg (x-y))
  have hv := mul_nonneg (sub_nonneg.mpr h) (add_nonneg (sq_nonneg x) (sq_nonneg y))
  linarith

theorem triangleRaise (a b c u v w p q : ℝ) (h : p≤q) :
    a*b*c-a*u-b*v-c*w+2*p ≤ a*b*c-a*u-b*v-c*w+2*q := by linarith

#print axioms pathProduct
#print axioms allPaths
#print axioms phaseCriterion
#print axioms phaseSlope
#print axioms phaseIdle
#print axioms parts
#print axioms polar
#print axioms signPair
#print axioms normRule
#print axioms equalSplit
#print axioms scalarCompensation
#print axioms orderDifference
#print axioms staticBlind
#print axioms contrastBound
#print axioms matchOnly
#print axioms sinRead
#print axioms ringImag
#print axioms largeLoop
#print axioms loopImaginary
#print axioms loopPositive
#print axioms sineFactor
#print axioms determinant
#print axioms signal
#print axioms relativePhase
#print axioms timeCross
#print axioms mismatchZero
#print axioms positiveMargin
#print axioms triangleRaise
end Gauge
