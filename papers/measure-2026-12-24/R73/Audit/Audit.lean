import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace GravityAudit

-- Centered canonical momentum at a three-link launch.
theorem kick (a b s s1 s2 s3 c : ℝ) (h : s1+s3=2*s2*c) :
    b*s^2/2 * ((a*s2-2*a*s1) + (-2*a*s3+3*a*s2))
      = 2*b*s^2*a*s2*(1-c) := by
  linear_combination -b*s^2*a*h

theorem skewWitness (r l g d : ℝ) (hr : r ≠ 0) (hl : l ≠ 0)
    (hg : g ≠ 0) (hd : d ≠ 0) :
    r*l^2*g*(r*d/2) ≠ 0 := by
  exact mul_ne_zero (mul_ne_zero (mul_ne_zero hr (pow_ne_zero _ hl)) hg)
    (div_ne_zero (mul_ne_zero hr hd) (by norm_num))

noncomputable def partialSum (m : ℕ → ℝ) : ℕ → ℝ
  | 0 => 0
  | n+1 => partialSum m n + m n

theorem ringPeriod (m f : ℕ → ℝ) (h : ∀ i, m i = f (i+1) - f i)
    (n : ℕ) : partialSum m n = f n - f 0 := by
  induction n with
  | zero => simp [partialSum]
  | succ k ih =>
    rw [partialSum,ih,h k]
    ring

theorem noLift (m f : ℕ → ℝ) (n : ℕ) (hp : f n=f 0)
    (hm : partialSum m n ≠ 0) : ¬ (∀ i, m i = f (i+1) - f i) := by
  intro h
  apply hm
  rw [ringPeriod m f h n,hp,sub_self]

-- Per ambient coordinate. Multiply by the metric weights and sum.
theorem kickDot (p g B a b : ℝ) :
    (p+B*(a-b)+g)*(a+b)/2 =
      p*(a+b)/2+B/2*(a^2-b^2)+g*(a+b)/2 := by ring

theorem driftIn (r p l u v : ℝ) (hr : r ≠ 0) :
    ((v-(u-r*p))^2-(l-(u-r*p))^2)/(4*r) =
      p*(v-l)/2 + ((v-u)^2-(u-l)^2)/(4*r) := by
  field_simp
  ring

theorem driftOut (r p l u v : ℝ) (hr : r ≠ 0) :
    (((u+r*p)-l)^2-((u+r*p)-v)^2)/(4*r) =
      p*(v-l)/2 - ((v-u)^2-(u-l)^2)/(4*r) := by
  field_simp
  ring

theorem completeTick (B c r old newP Eright Eleft D nextM : ℝ)
    (hB : B/2 = c+1/(4*r))
    (hk : newP = old+B/2*D)
    (hd : nextM-(Eright-Eleft) = newP-D/(4*r)) :
    nextM = (old+c*D)+Eright-Eleft := by
  rw [hk,hB,show D/(4*r) = 1/(4*r)*D by ring] at hd
  linarith

theorem timeWeight (x : ℝ) :
    x/2 - (x+1/2)/4 = (x-1/2)/4 := by ring

theorem firstWeight (x : ℝ) :
    x/4 - (x+1/2)/4 = -(1/8) := by ring

theorem liftStep (l r m a b m' : ℝ) (h : r-l=m)
    (g : m'=m+b-a) : (r+b)-(l+a)=m' := by linarith

theorem positiveFlux (x y r : ℝ) (hx : 0≤x) (hy : 0≤y) (hr : 0<r) :
    0 ≤ (x+y)/(4*r) := by
  exact div_nonneg (add_nonneg hx hy) (mul_nonneg (by norm_num) hr.le)

theorem projectedNorm (b d e s : ℝ) (hs : s^2 = b^2-d*e) (h : b+s ≠ 0) :
    e+2*b*(-e/(b+s))+d*(-e/(b+s))^2=0 := by
  field_simp
  linear_combination e*hs

theorem orientation (b d e s : ℝ) (hs : s^2 = b^2-d*e) (h : b+s ≠ 0) :
    b+d*(-e/(b+s))=s := by
  field_simp
  linear_combination -hs

theorem diamond (tm tp a s l r n : ℝ) (h : tm*s+tp*n=a*(l+r)) :
    tm*((s-l)^2-(s-r)^2)+tp*((n-l)^2-(n-r)^2)
      = (2*a-tm-tp)*(r^2-l^2) := by
  linear_combination 2*(r-l)*h

theorem wedge (tm tp a s t x y n m : ℝ)
    (hx : tm*s+tp*n=a*x) (hy : tm*t+tp*m=a*y) :
    tp*(x*m-y*n)=tm*(s*y-t*x) := by
  linear_combination x*hy-y*hx

theorem allWedges {ι : Type} (w v : ι → ℝ) (i : ι)
    (h : v i ≠ 0) (hw : ∀ j, v i*w j = v j*w i) :
    ∃ a : ℝ, ∀ j, w j=a*v j := by
  refine ⟨w i / v i, ?_⟩
  intro j
  field_simp
  linarith [hw j]

theorem pathIndependence (hl hr L R u v s : ℝ)
    (left : hl=s+L) (right : hr=s+R)
    (h : L+u=R+v) : hl+u=hr+v := by linarith


theorem chosenRoot (b d e m n : ℝ) (p : e+2*b*m+d*m^2=0)
    (q : e+2*b*n+d*n^2=0) (s : 0<b+d*m) (t : 0<b+d*n) :
    m=n := by
  have h : (m-n)*((b+d*m)+(b+d*n))=0 := by
    linear_combination p-q
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (add_pos s t).ne')

theorem angularSelectsFlat (tm tp a : ℝ) (h : tm*1+tp*1=a*(1+1)) :
    a=(tm+tp)/2 := by linarith

theorem edgeSplit (r a b c d : ℝ) :
    ((a-b)/(4*r))-((a+c)/(4*r)-(d+b)/(4*r)) = (d-c)/(4*r) := by
  ring

theorem sumConservation (m f : ℕ → ℝ) (h : ∀ i, m i=f (i+1)-f i)
    (n : ℕ) (hp : f n=f 0) : partialSum m n=0 := by
  rw [ringPeriod m f h n,hp,sub_self]

end GravityAudit

#print axioms GravityAudit.kick
#print axioms GravityAudit.skewWitness
#print axioms GravityAudit.ringPeriod
#print axioms GravityAudit.noLift
#print axioms GravityAudit.kickDot
#print axioms GravityAudit.driftIn
#print axioms GravityAudit.driftOut
#print axioms GravityAudit.completeTick
#print axioms GravityAudit.timeWeight
#print axioms GravityAudit.firstWeight
#print axioms GravityAudit.liftStep
#print axioms GravityAudit.positiveFlux
#print axioms GravityAudit.projectedNorm
#print axioms GravityAudit.orientation
#print axioms GravityAudit.diamond
#print axioms GravityAudit.wedge
#print axioms GravityAudit.allWedges
#print axioms GravityAudit.pathIndependence
#print axioms GravityAudit.chosenRoot
#print axioms GravityAudit.angularSelectsFlat
#print axioms GravityAudit.edgeSplit
#print axioms GravityAudit.sumConservation
