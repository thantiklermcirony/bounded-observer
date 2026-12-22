import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NormNum

namespace Reading

/- Scalar identities used after the geometric arguments. -/
theorem bandSquare (a h c : ℝ) (hc : 0 < c) :
    -c*a^2+h*a/2-3*h^2/4 =
    -c*(a-h/(4*c))^2-(3/4-1/(16*c))*h^2 := by
  field_simp
  ring

theorem bandConstant (g : ℝ) (hg : 0 < g) (hr : g < 3) :
    3/4-1/(16*(1/g-1/4))=(3-g)/(4-g) := by
  have hn : 4-g ≠ 0 := by linarith
  have ht : 1/g-1/4 ≠ 0 := by
    intro e
    field_simp at e
    linarith
  field_simp
  ring

theorem endpoint (x y b r : ℝ) (hr : r^2=6) :
    (r*x+b*y)^2+(1-b^2)*y^2=6*x^2+y^2+2*b*r*x*y := by
  linear_combination x^2 * hr

theorem capSlack (b T y : ℝ) (hb : 1 ≤ b) (hy : y ≤ T) :
    0 ≤ (b^2-1)*(T-y) := by
  exact mul_nonneg (by nlinarith) (by linarith)

theorem dualGap (x b t : ℝ) (ht : 0 < t) :
    t+x^2/t-(2*b*x-(b^2-1)*t)=(x-b*t)^2/t := by
  field_simp
  ring

theorem tightPrice (x t : ℝ) (ht : 0 < t) :
    2*(x/t)*x-((x/t)^2-1)*t=t+x^2/t := by
  field_simp
  ring

theorem loosePrice (x : ℝ) (hx : 0 < x) :
    x+x^2/x=2*x := by
  field_simp
  ring

theorem costGap (t x m : ℝ) (ht : 0 < t) (hm : 0 < m) :
    t+x^2/t-(m+x^2/m) =
      (x/m)^2*(t-m)^2/t+(m-t)*((x/m)^2-1) := by
  field_simp
  ring

theorem strictCost (t x m : ℝ) (ht : 0 < t) (hm : 0 < m)
    (hx : 0 < x) (ha : m=x ∨ (t ≤ m ∧ m ≤ x)) (hn : t ≠ m) :
    m+x^2/m < t+x^2/t := by
  apply sub_pos.mp
  rw [costGap t x m ht hm]
  have h1 : 0 < (x/m)^2*(t-m)^2/t := by
    have h2 : t-m ≠ 0 := sub_ne_zero.mpr hn
    positivity
  apply add_pos_of_pos_of_nonneg h1
  rcases ha with h | ⟨h,h'⟩
  · rw [h, div_self hx.ne']
    norm_num
  · have hu : 1 ≤ x/m := (le_div_iff₀ hm).mpr (by linarith)
    exact mul_nonneg (by linarith) (by nlinarith)

theorem strainGap (u a : ℝ) (hu : 0 < u) :
    u^2+2*a^3/u-3*a^2=(u-a)^2*(u+2*a)/u := by
  field_simp
  ring

theorem scalarPenalty (u p q : ℝ) :
    -2*u^2*(p^2+p*q+q^2) = -3*(u*(p+q))^2/2-u^2*(p-q)^2/2 := by
  ring

theorem exactPenalty (u p q t s : ℝ) (ht : 0 < t)
    (hs : t*(u*(p+q))^2=s^2) :
    u^2*(p^2+p*q+q^2)/3=s^2/(4*t)+u^2*(p-q)^2/12 := by
  rw [← hs]
  field_simp
  ring

theorem traceP (v l D R : ℝ) (h : R=6*(v-l)+D) :
    -R-2*l-2*v+3*(2*v-l+D/2)=l-2*v+D/2 := by linarith

theorem bochnerPair (x y b : ℝ)
    (hs : x+y=2*b) (hq : x^2+y^2=2*b^2) : x=b ∧ y=b := by
  have h : x=y := by
    have hd : (x-y)^2=0 := by
      linear_combination 2*hq - (x+y+2*b)*hs
    nlinarith
  constructor <;> linarith

theorem radialMonotone (z j l dj : ℝ) (hd : z*dj=2*(l-j)) :
    z*(-2*j*dj)+2*(1-j^2)=2*((j-l)^2+1-l^2) := by
  linear_combination -2*j*hd

theorem radialShortfall (v H t e a u r : ℝ)
    (ht : 6*v*(t-v)=3*(H^2-v^2+e-a*u)+r) :
    2*v*(H-t)=a*u-(H-v)^2-e-r/3 := by
  linear_combination (-1/3)*ht

theorem margin (e f x : ℝ) (hx : 0 < x) (he : e ≤ x/8) (hf : f ≤ 3*x/5) :
    x/4 < x-f-e := by linarith

theorem twoHeights (w z r : ℝ) :
    w*r*(z^2-1)=w*r*(z-1)*(z+1) := by ring

theorem ratioRecover (l h z : ℝ) (hl : l ≠ 0) (hh : h=l*(z+1)) :
    h/l-1=z := by
  rw [hh]
  field_simp
  ring

theorem traceRead (x : ℝ) : ((1+2*x)-(1-2*x))/4=x := by ring

theorem traceError (x a b d : ℝ)
    (ha : |a-(1+2*x)| ≤ d) (hb : |b-(1-2*x)| ≤ d) :
    |(a-b)/4-x| ≤ d/2 := by
  rw [abs_le] at ha hb ⊢
  constructor <;> linarith [ha.1,ha.2,hb.1,hb.2]

theorem clockContrast (u p q : ℝ) :
    u^2*(p-q)^2/2=6*(u^2*(p-q)^2/12) := by ring

theorem clockSpeed (s r : ℝ) (hp : 0 ≤ s) (hr : r^2=7) (hrp : 0 < r)
    (hs : s < (1+r)/3) : 3*s^2/(2*(1+s)) < 1 := by
  apply (div_lt_iff₀ (by linarith : 0 < 2*(1+s))).mpr
  have ha : 1 < r := by nlinarith
  nlinarith [mul_pos (show 0 < 1+r-3*s by linarith) (show 0 < 3*s+r-1 by linarith)]


theorem optimalDualBound (T x h : ℝ) (hT : 0 < T) (hx : 0 < x)
    (bound : ∀ b : ℝ, 1 ≤ b → 2*b*x-(b^2-1)*T ≤ h) :
    min T x + x^2 / min T x ≤ h := by
  rcases le_total T x with ht | ht
  · rw [min_eq_left ht, ← tightPrice x T hT]
    exact bound (x/T) ((le_div_iff₀ hT).mpr (by linarith))
  · rw [min_eq_right ht, loosePrice x hx]
    linarith [bound 1 le_rfl]

theorem capOptimum (T x : ℝ) (hT : 0 < T) (hx : 0 < x) :
    ∀ t : ℝ, 0 < t → t ≤ T →
       (t+x^2/t ≤ min T x + x^2/min T x ↔ t = min T x) := by
  intro t ht hb
  constructor
  · intro h
    by_contra hn
    have ha : min T x = x ∨ (t ≤ min T x ∧ min T x ≤ x) := by
      rcases le_total x T with hl|hl
      · exact Or.inl (min_eq_right hl)
      · rw [min_eq_left hl]
        exact Or.inr ⟨hb,hl⟩
    exact (not_lt.mpr h) (strictCost t x (min T x) ht (lt_min hT hx) hx ha hn)
  · rintro rfl
    exact le_rfl

theorem signedReading (u p q a : ℝ) :
    u^2*((q-p)*(p+q)*(u^2-a)+(p+q)*(p-q)*u^2)=
    ((u*p)^2-(u*q)^2)*a := by ring

theorem signDetects (u p q a : ℝ) (hu : 0 < u) (hs : 0 < p+q) (ha : 0 < a) :
    ((u*p)^2-(u*q)^2)*a=0 ↔ p=q := by
  have eq : ((u*p)^2-(u*q)^2)*a=(p-q)*(u^2*(p+q)*a) := by ring
  have hg : 0 < u^2*(p+q)*a := by positivity
  rw [eq,mul_eq_zero,or_iff_left hg.ne',sub_eq_zero]

theorem relativeParameter (a b s t c d : ℝ) (hc : c ≠ 0) (hs : s ≠ 0)
    (ha : a = 0) :
    ((b*c^2+a*d)*(s*c)-(a*c)*(t*c^2+s*d))/(s*c)^3=b/s^2 := by
  rw [ha]
  field_simp
  ring

theorem costFromSigned (m n Y a h : ℝ) (ha : 0 < a) (hs : 0 < m+n)
    (hy : h*Y=(m^2-n^2)*a) :
    (h*Y/((m+n)*a))^2/12=(m-n)^2/12 := by
  rw [hy]
  field_simp
  ring

theorem clockForce (H w eta b v f : ℝ) (hw : 0 < w) :
    -(f+3*H^2+w^2+b/2-v)+(-3*H)*(-3*H*w-eta)/w =
       6*H^2-w^2-b/2+v-f+3*H*eta/w := by
  field_simp
  ring

theorem overlapCost (B D : ℝ)
    (hd : D^2 ≤ 1-(1-B)^2) : D^2 ≤ 2*B := by nlinarith

theorem levelBound (x y E : ℝ) (hx : 0 < x) (hy : x ≤ y)
    (hz : x < 1) (he : 0 ≤ E) :
    E*(1-y*x)/(1-x^2) ≤ E := by
  apply (div_le_iff₀ (by nlinarith : 0 < 1-x^2)).mpr
  apply mul_le_mul_of_nonneg_left _ he
  nlinarith


theorem relayMismatch (x y H r f : ℝ) (h : 9*H^2*r=(x+y)*(x-y)+f) :
    9*H^2*r-(x^2-y^2)=f := by linarith

theorem sameDensityDifferentSignal (a h R S b : ℝ)
    (hr : 9*h^2*R=a) (hs : 9*h^2*S=a-b^2) (hb : b ≠ 0) :
    R ≠ S := by
  intro he
  rw [he] at hr
  nlinarith [sq_pos_of_ne_zero hb]

theorem finiteRoute (a b c d D e : ℝ)
    (h : 0 < D) (ha : |a-b| ≤ e) (hc : |c-d| ≤ e) :
    |(a-c)/(2*D)-(b-d)/(2*D)| ≤ e/D := by
  rw [← sub_div, abs_div,abs_of_pos (by positivity : 0 < 2*D)]
  rw [abs_le] at ha hc
  rw [div_le_div_iff₀ (by positivity : 0 < 2*D) h]
  have ht : |a-c-(b-d)| ≤ 2*e := by
    rw [abs_le]
    constructor <;> linarith [ha.1,ha.2,hc.1,hc.2]
  nlinarith [mul_le_mul_of_nonneg_right ht h.le]

end Reading

#print axioms Reading.bandSquare
#print axioms Reading.bandConstant
#print axioms Reading.endpoint
#print axioms Reading.capSlack
#print axioms Reading.dualGap
#print axioms Reading.tightPrice
#print axioms Reading.loosePrice
#print axioms Reading.costGap
#print axioms Reading.strictCost
#print axioms Reading.strainGap
#print axioms Reading.scalarPenalty
#print axioms Reading.exactPenalty
#print axioms Reading.traceP
#print axioms Reading.bochnerPair
#print axioms Reading.radialMonotone
#print axioms Reading.radialShortfall
#print axioms Reading.margin
#print axioms Reading.twoHeights
#print axioms Reading.ratioRecover
#print axioms Reading.traceRead
#print axioms Reading.traceError
#print axioms Reading.clockContrast
#print axioms Reading.clockSpeed
#print axioms Reading.optimalDualBound
#print axioms Reading.capOptimum
#print axioms Reading.signedReading
#print axioms Reading.signDetects
#print axioms Reading.relativeParameter
#print axioms Reading.costFromSigned
#print axioms Reading.clockForce
#print axioms Reading.overlapCost
#print axioms Reading.levelBound
#print axioms Reading.relayMismatch
#print axioms Reading.sameDensityDifferentSignal
#print axioms Reading.finiteRoute
