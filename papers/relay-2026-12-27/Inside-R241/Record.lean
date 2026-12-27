import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

open Filter Topology
namespace Record241
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/-! Along a ray in the symmetric Gram matrix V is the response,
(p,r,s) are its three matrix-gradient entries in trace pairing. -/
theorem constant_zero_slope {I : Set ℝ} (hI : Convex ℝ I)
    (f : ℝ → ℝ) (D : ∀ t ∈ I, HasDerivAt f 0 t)
    {x y : ℝ} (hx : x ∈ I) (hy : y ∈ I) : f x = f y := by
  have hc : ContinuousOn f I := fun t ht => (D t ht).continuousAt.continuousWithinAt
  have hd : DifferentiableOn ℝ f (interior I) := fun t ht =>
    (D t (interior_subset ht)).differentiableAt.differentiableWithinAt
  have up := monotoneOn_of_deriv_nonneg hI hc hd
    (fun t ht => (D t (interior_subset ht)).deriv.ge)
  have dn := antitoneOn_of_deriv_nonpos hI hc hd
    (fun t ht => (D t (interior_subset ht)).deriv.le)
  rcases le_total x y with h | h
  · exact le_antisymm (up hx hy h) (dn hx hy h)
  · exact le_antisymm (dn hy hx h) (up hy hx h)

def rate (x y z p r s : ℝ) := x*p + 2*y*r + z*s
def pp (x y z p r s : ℝ) := rate x y z p r s*p - 2*(x*p*p + 2*y*r*p + z*r*r)
def pr (x y z p r s : ℝ) := rate x y z p r s*r - 2*(x*r*p + y*(p*s+r*r) + z*r*s)
def ps (x y z p r s : ℝ) := rate x y z p r s*s - 2*(x*r*r + 2*y*s*r + z*s*s)

theorem oblique (V k m w : ℝ) (hV : 0 < V) (hk : k < 0)
    (h : 0 ≤ -(1+V*k)) (hm : 0 ≤ m) (hw : 0 ≤ w) (nz : 0 < m+w)
    (wave : -(1+V*k)*w + (-V*k)*m = 0) : V*k = -1 := by
  have z : m = 0 := by
    by_contra ne
    have mp := lt_of_le_of_ne hm (Ne.symm ne)
    have c : 0 < -V*k := mul_pos_of_neg_of_neg (neg_lt_zero.mpr hV) hk
    linarith [mul_nonneg h hw, mul_pos c mp]
  rw [z,mul_zero,add_zero] at wave
  have hn : w ≠ 0 := by linarith
  have := (mul_eq_zero.mp wave).resolve_right hn
  linarith

theorem determinant_response
    (I : Set ℝ) (hi : Convex ℝ I) (zero : 0 ∈ I)
    (T x y z : ℝ) (V p r s : ℝ → ℝ)
    (base : V 0 = T) (basep : p 0 = -(1/2))
    (baser : r 0 = 0) (bases : s 0 = -(1/2))
    (pos : ∀ t ∈ I, 0 < V t)
    (dv : ∀ t ∈ I, HasDerivAt V (rate x y z (p t) (r t) (s t)) t)
    (dp : ∀ t ∈ I, HasDerivAt p (pp x y z (p t) (r t) (s t)/V t) t)
    (dr : ∀ t ∈ I, HasDerivAt r (pr x y z (p t) (r t) (s t)/V t) t)
    (ds : ∀ t ∈ I, HasDerivAt s (ps x y z (p t) (r t) (s t)/V t) t)
    (t : ℝ) (ht : t ∈ I) :
    V t = Real.sqrt ((T - t*x)*(T - t*z) - (t*y)^2) := by
  have detD : ∀ u ∈ I, HasDerivAt (fun v => p v*s v - r v*r v) 0 u := by
    intro u hu
    apply (((dp u hu).mul (ds u hu)).sub ((dr u hu).mul (dr u hu))).congr_deriv
    have hn := (pos u hu).ne'
    unfold pp pr ps rate
    field_simp
    ring
  have det : ∀ u ∈ I, p u*s u - r u*r u = 1/4 := by
    intro u hu
    have eq := constant_zero_slope hi _ detD hu zero
    rw [eq,basep,baser,bases]
    norm_num
  let d := fun u => rate x y z (p u) (r u) (s u)
  let c := x*z-y*y
  have fix : ∀ u ∈ I, HasDerivAt (fun v => V v*d v - v*c) 0 u := by
    intro u hu
    have dd := (((dp u hu).const_mul x).add ((dr u hu).const_mul (2*y))).add
      ((ds u hu).const_mul z)
    apply (((dv u hu).mul dd).sub ((hasDerivAt_id' u).mul_const c)).congr_deriv
    have hn := (pos u hu).ne'
    dsimp [c]
    unfold pp pr ps rate
    field_simp
    linear_combination 4 * (x*z-y*y) * det u hu
  let f := fun u => V u*V u + (T*(x+z))*u - c*(u*u)
  have df : ∀ u ∈ I, HasDerivAt f 0 u := by
    intro u hu
    have de := constant_zero_slope hi _ fix hu zero
    dsimp [d] at de
    rw [base,basep,baser,bases] at de
    apply ((((dv u hu).mul (dv u hu)).add ((hasDerivAt_id' u).const_mul (T*(x+z)))).sub
      (((hasDerivAt_id' u).mul (hasDerivAt_id' u)).const_mul c)).congr_deriv
    unfold rate at *
    linear_combination 2*de
  have eq := constant_zero_slope hi f df ht zero
  dsimp [f,c] at eq
  rw [base] at eq
  have sqr : (T - t*x)*(T - t*z) - (t*y)^2 = (V t)^2 := by
    linear_combination -eq
  rw [sqr, Real.sqrt_sq (pos t ht).le]

/-- For a concave response squared, one saturated tangent fixes the
whole interval between calibration and the observed point. -/
theorem tangent_test (G D : ℝ → ℝ) (b t : ℝ)
    (at0 : G 0 = 1) (slope : D 0 = -1)
    (top : G (t*b) ≤ G 0 + D 0*(t*b-0))
    (chord : (1-t)*G 0 + t*G b ≤ G (t*b))
    (observed : G b - b*D b = 1)
    (diff : HasDerivAt G (-1) 0)
    (near : ∀ᶠ x in nhds (0:ℝ), G x ≤ G b + D b*(x-b)) :
    G (t*b) = 1-t*b := by
  have h : IsLocalMax (fun x => G x - (G b + D b*(x-b))) 0 := by
    filter_upwards [near] with x hx
    show G x - (G b + D b*(x-b)) ≤ G 0 - (G b + D b*(0-b))
    rw [at0]
    linarith
  have d := diff.sub ((((hasDerivAt_id' (0:ℝ)).sub_const b).const_mul (D b)).const_add (G b))
  have eq : D b = -1 := by
    have hh := h.hasDerivAt_eq_zero d
    linarith
  rw [at0,slope] at top
  rw [eq] at observed
  rw [at0, show G b = 1-b by linarith] at chord
  linarith

/-- In signal coordinates d and e are the two positive cross factors.
   E is the oriented geometric area density times tension,
   H the focusing density with the pure rod contribution removed. -/
theorem crossing_identity (T d e F G : ℝ)
    (product : T^2*d*e = F^2*G^2) :
    (T*(d+e)/2)^2 = (T*(d-e)/2)^2 + (F*G)^2 := by
  linear_combination product

/-- A lower speed threshold recovers a geometric area floor. -/
theorem speed_cost (T x y c L : ℝ) (t : 0 < T) (y0 : 0 ≤ y) (xy : y < x)
    (load : L = T*x*y) (c0 : 0 ≤ c) (c1 : c < 1)
    (speed : c ≤ (x-y)/(x+y)) :
    2*c*L/(1-c^2) ≤ T*(x^2-y^2)/2 := by
  have xp : 0 < x+y := by linarith
  have mp := (le_div_iff₀ xp).mp speed
  have den : 0 < 1-c^2 := by nlinarith
  rw [div_le_iff₀ den]
  rw [load]
  have h := mul_nonneg t.le (mul_nonneg (sub_nonneg.mpr mp)
    (show 0 ≤ x+y + c*(x-y) by nlinarith))
  linarith

theorem speed_splits (d : ℝ) (lo : 0 < d) (hi : d < 1) :
    ((1-d)/(1+d))^2 < (1-d)/(1+d) ∧ (1-d)/(1+d) < 1 := by
  have h : (1-d)/(1+d) < 1 := (div_lt_one (by linarith)).mpr (by linarith)
  have h0 : 0 < (1-d)/(1+d) := div_pos (by linarith) (by linarith)
  exact ⟨by nlinarith, h⟩

/-- The coefficients of the oblique rank polynomial on the branch
    connected to a vacuum with positive transverse coefficient. -/
theorem oblique_rank (A B D c : ℝ) (hb : 0 < B) (hc : 0 < c)
    (e1 : (A-c)*B = 0) (e2 : (D-c)*B = 0)
    (e3 : (A-c)*(D-c)+B^2=c^2) :
    A=c ∧ B=c ∧ D=c := by
  have h1 := sub_eq_zero.mp ((mul_eq_zero.mp e1).resolve_right hb.ne')
  have h2 := sub_eq_zero.mp ((mul_eq_zero.mp e2).resolve_right hb.ne')
  rw [h1,h2] at e3
  exact ⟨h1,by nlinarith,h2⟩

theorem coherent_deficit (x y a b : ℝ)
    (unitarity : x^2+y^2+a^2+b^2 ≤ 1) :
    a^2 + b^2 + (1-x)^2 + y^2 ≤ 2*(1-x) := by
  linarith

/-- Real finite prefix test. R is the measured residual. C is the
correlation with the part of the output driven by future data. -/
theorem prefix_cost (xx xf ff exchange residual future : ℝ)
    (passive : ff + exchange ≤ xx)
    (split : residual = 2*(xx-xf-future)) :
    exchange + (xx-2*xf+ff) ≤ residual + 2*future := by
  linarith

theorem forbidden_swap (xx xf ff exchange residual future : ℝ)
    (passive : ff + exchange ≤ xx)
    (split : residual = 2*(xx-xf-future))
    (normsq : 0 ≤ xx - 2*xf + ff)
    (causal : future = 0) (test : residual < exchange) : False := by
  linarith [prefix_cost xx xf ff exchange residual future passive split]

/-- Weighted angular bounds with matched reference and tested capacity.
    The coefficients are normalized to T = 1. -/
theorem split_budget (g h : ℝ) (p : 0 < g) (q : 0 < h)
    (budget : g + h ≤ g*h) (upper : g+h ≤ 4) :
    g=2 ∧ h=2 := by
  have lo : 4 ≤ g+h := by
    by_contra! bad
    have := mul_pos (add_pos p q) (sub_pos.mpr bad)
    nlinarith [sq_nonneg (g-h)]
  have eq : h=4-g := by linarith
  rw [eq] at budget
  have sol : g=2 := by nlinarith [sq_nonneg (g-2)]
  exact ⟨sol,by linarith⟩

/-- The two positive and two negative spectral entries can be padded
with zeros. The norm gap is a sum of two squares and a cross term. -/
theorem rank_two_gap (p q r s : ℝ)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r) (hs : 0 ≤ s) :
    (p+q-r-s)^2 ≤ 2*(p^2+q^2+r^2+s^2) := by
  have cross := mul_nonneg (add_nonneg hp hq) (add_nonneg hr hs)
  nlinarith [sq_nonneg (p-q),sq_nonneg (r-s)]

theorem rank_three_failure :
    (1:ℝ)/2 * (1^2+1^2+1^2) - (1+1+1)^2/4 = -(3/4) := by norm_num

theorem mixed_identity (H c η f a : ℝ) (speed : c=1-η)
    (phase : 4*H*f=η) (swap : 8*H*a=η-1) :
    4*H*f-8*H*a=1 ∧ 8*H*a = -c ∧ (a=0 → c=0) := by
  refine ⟨by linarith,by linarith,?_⟩
  intro h
  rw [h] at swap
  linarith

end

#print axioms constant_zero_slope
#print axioms oblique
#print axioms determinant_response
#print axioms tangent_test
#print axioms crossing_identity
#print axioms speed_cost
#print axioms speed_splits
#print axioms oblique_rank
#print axioms coherent_deficit
#print axioms prefix_cost
#print axioms forbidden_swap
#print axioms split_budget
#print axioms rank_two_gap
#print axioms rank_three_failure
#print axioms mixed_identity
end Record241
