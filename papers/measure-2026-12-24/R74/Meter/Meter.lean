import Mathlib.Analysis.SpecialFunctions.Trigonometric.Chebyshev.Extremal
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Chebyshev.RootsExtrema
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

open Polynomial Polynomial.Chebyshev Real
namespace PhaseMeter
noncomputable section

def share (x y : ℝ) := 2*x/(x+y)
def phase (g x y a C : ℝ) := g*(a*x + (C-a)*y)

theorem budget (a C B : ℝ) (hc : a≤C) (hB : C≤B) :
    0≤C-a ∧ 0≤B-C ∧ a+(C-a)+(B-C)=B := by
  exact ⟨sub_nonneg.mpr hc,sub_nonneg.mpr hB,by ring⟩

theorem nonnegative (g x y a C : ℝ)
    (hg : 0≤g) (hx : 0≤x) (hy : 0≤y) (ha : 0≤a) (hc : a≤C) :
    0≤phase g x y a C :=
  mul_nonneg hg (add_nonneg (mul_nonneg ha hx) (mul_nonneg (sub_nonneg.mpr hc) hy))

theorem baseCancels (x y C B : ℝ) :
    (x+C+(B-C))-(y+C+(B-C))=x-y := by ring

theorem positiveShares (x y : ℝ) (hx : 0<x) (hy : 0<y) :
    0<share x y ∧ 0<share y x ∧ share x y+share y x=2 := by
  unfold share
  refine ⟨by positivity, by positivity, ?_⟩
  rw [add_comm y x,← add_div]
  field_simp

theorem commonRedshift (x y c : ℝ) (hc : 0<c) :
    share (c*x) (c*y)=share x y := by
  unfold share
  rw [← mul_add, mul_left_comm, mul_div_mul_left _ _ hc.ne']

theorem composition (x y z : ℝ) (hx : 0<x) (hy : 0<y) (hz : 0<z) :
    (x-z)/(x+z)*(1+(x-y)/(x+y)*((y-z)/(y+z)))=
      (x-y)/(x+y)+(y-z)/(y+z) := by
  field_simp
  ring

theorem phaseSplit (g x y C a : ℝ) :
    phase g x y a C = g*C*y+g*a*(x-y) := by unfold phase; ring

theorem compensated (g x C a b : ℝ) :
    phase g x x a C=phase g x x b C := by unfold phase; ring

theorem partlyBlind (g x y C a b r : ℝ) :
    phase g x ((1-r)*x+r*y) a C-phase g x ((1-r)*x+r*y) b C=
      g*(a-b)*r*(x-y) := by unfold phase; ring

theorem calibrated (g C P u n x y s : ℝ)
    (hn : 0<n) (hs : 0<s) (hp : 0<P)
    (h : g*C*s=2*π*n/P) :
    phase g x y (C*u/n) C-g*C*y = 2*π*u*((x-y)/s)/P := by
  rw [phaseSplit]
  field_simp at h ⊢
  linear_combination u*(x-y)*h

theorem overlap (x y e : ℝ) (h : |x-y|≤2*e) :
    |(x+y)/2-x|≤e ∧ |(x+y)/2-y|≤e := by
  rw [abs_le] at h
  rw [abs_le, abs_le]
  constructor <;> constructor <;> linarith

theorem commonFailure (x y z e : ℝ) (h : 2*e < |x-y|)
    (hx : |z-x|≤e) : e < |z-y| := by
  have t := abs_add_le (x-z) (z-y)
  rw [sub_add_sub_cancel,abs_sub_comm x z] at t
  linarith

theorem biasBudget (estimate input actual : ℝ)
    (hh : |estimate-input| ≤ 475/10^9)
    (hk : |input-actual| ≤ 25/10^9) :
    |estimate-actual| ≤ 5/10^7 := by
  have h := abs_add_le (estimate-input) (input-actual)
  rw [sub_add_sub_cancel] at h
  linarith

theorem affineRange (a b z : ℝ) (hab : a<b) (hz : z ∈ Set.Icc (-1:ℝ) 1) :
    ((b-a)*z+(a+b))/2 ∈ Set.Icc a b := by
  rcases hz with ⟨l,h⟩
  constructor <;> nlinarith

theorem outsidePoint (a b : ℝ) (hab : a<b) (hb : b<1) :
    1 ≤ (2-a-b)/(b-a) ∧ ((b-a)*((2-a-b)/(b-a))+(a+b))/2=1 := by
  have hd : 0<b-a := sub_pos.mpr hab
  constructor
  · apply (le_div_iff₀ hd).mpr
    linarith
  · field_simp
    ring

theorem lowerDegree (n : ℕ) (p : ℝ[X]) (a b δ : ℝ)
    (hab : a<b) (hb : b<1) (hd : 0<δ)
    (deg : p.degree ≤ n)
    (band : ∀ t ∈ Set.Icc a b, 0 ≤ p.eval t ∧ p.eval t ≤ δ)
    (peak : 1-δ≤p.eval 1) :
    2/δ-3 ≤ (T ℝ n).eval ((2-a-b)/(b-a)) := by
  let aff : ℝ[X] := C ((b-a)/2)*X + C ((a+b)/2)
  let r : ℝ[X] := C (2/δ) * p.comp aff - 1
  have ad : aff.natDegree ≤ 1 := by
    unfold aff
    exact natDegree_add_le_of_degree_le
      ((natDegree_C_mul_le _ _).trans (by simp)) (by simp)
  have deg' : r.degree ≤ n := by
    have np : p.natDegree≤n := natDegree_le_iff_degree_le.mpr deg
    have hcomp : (p.comp aff).natDegree≤n := by
      rw [natDegree_comp]
      simpa using Nat.mul_le_mul np ad
    apply natDegree_le_iff_degree_le.mp
    unfold r
    exact natDegree_sub_le _ _ |>.trans (max_le ((natDegree_C_mul_le _ _).trans hcomp) (by simp))
  have ev (u : ℝ) : r.eval u=2/δ*p.eval (((b-a)*u+(a+b))/2)-1 := by
    simp only [r,aff,eval_sub,eval_mul,eval_C,eval_comp,eval_add,eval_X,eval_one]
    rw [show (b-a)/2*u+(a+b)/2=((b-a)*u+(a+b))/2 by ring]
  have aperture : ∀ z ∈ Set.Icc (-1:ℝ) 1, |r.eval z| ≤ 1 := by
    intro z hz
    rw [ev,abs_le]
    rcases band _ (affineRange a b z hab hz) with ⟨low,high⟩
    constructor <;> field_simp <;> linarith
  have outside := outsidePoint a b hab hb
  have cert := eval_iterate_derivative_le_of_forall_abs_le_one (k:=0) outside.1 deg' aperture
  simp only [Function.iterate_zero_apply, ev, outside.2] at cert
  apply le_trans _ cert
  field_simp
  linarith

theorem chebyshevResponse (n : ℕ) (θ : ℝ) :
    (T ℝ n).eval (Real.cosh θ) = Real.cosh ((n:ℝ)*θ) := by
  simp

theorem sideLobe (n : ℕ) (x : ℝ) (hx : |x|≤1) :
    |(T ℝ n).eval x|≤1 := abs_eval_T_real_le_one n hx

theorem bridgeScale (h a g p n : ℝ) (ha : 0<a) (hp : 0<p)
    (hbudget : g*(h^3/2)*(h/a)=2*π*n/p) :
    g*h^4=4*π*n*a/p := by
  field_simp at hbudget ⊢
  linear_combination hbudget

/-- The ratio of two prices appears as the phase response per unit of cost. -/
theorem responsePerCost (a b c u v x y s t : ℝ)
    (ha : 0<a) (hb : 0<b) (hx : a*x+b*s=c) (hy : a*y+b*t=c) :
    (u*x+v*s)-(u*y+v*t)=(u/a-v/b)*(a*x-a*y) := by
  field_simp
  linear_combination v*(hx-hy)

theorem responseCap (g C x y a : ℝ)
    (hg : 0≤g) (hx : x≤2) (hy : y≤2)
    (ha : 0≤a) (hh : a≤C) :
    phase g x y a C ≤ 2*g*C := by
  have h : a*x+(C-a)*y≤2*C := by
    linarith [mul_le_mul_of_nonneg_left hx ha, mul_le_mul_of_nonneg_left hy (sub_nonneg.mpr hh)]
  unfold phase
  linarith [mul_le_mul_of_nonneg_left h hg]

theorem concentration (m J n peak norm bad : ℝ)
    (hm : 0<m) (hj : 0<J) (hn : 0<n+1) (hp : 0<peak)
    (henergy : (m*peak)^2 ≤ (n+1)*norm)
    (hoff : bad ≤ J*m) :
    bad/(J*norm) ≤ (n+1)/(m*peak^2) := by
  have hnorm : 0<norm := by
    by_contra! h
    linarith [mul_nonpos_of_nonneg_of_nonpos hn.le h, pow_pos (mul_pos hm hp) 2]
  rw [div_le_div_iff₀ (mul_pos hj hnorm) (by positivity)]
  linarith [mul_le_mul_of_nonneg_right hoff (by positivity : 0 ≤ m*peak^2),
    mul_le_mul_of_nonneg_left henergy hj.le]

theorem referenceError (p t e : ℝ)
    (hp : 0<p) (ht : |t|≤p/3) (he : |e|≤3*(24/10^9)/p) :
    |e*t|≤24/10^9 := by
  rw [abs_mul]
  apply le_trans (mul_le_mul he ht (abs_nonneg _) (by positivity))
  field_simp
  linarith

/-- Two distinguishable pure readouts force the retained control coherence down. -/
theorem coherenceBudget (δ event distance overlapSq : ℝ)
    (he : 1-2*δ≤event) (hδ : δ≤1/2) (hd : event≤distance)
    (h : distance^2+overlapSq=1) : overlapSq≤4*δ*(1-δ) := by
  have hp : 0≤1-2*δ := by linarith
  have hsq := mul_self_le_mul_self hp (he.trans hd)
  nlinarith

end
end PhaseMeter

#print axioms PhaseMeter.budget
#print axioms PhaseMeter.nonnegative
#print axioms PhaseMeter.baseCancels
#print axioms PhaseMeter.positiveShares
#print axioms PhaseMeter.commonRedshift
#print axioms PhaseMeter.composition
#print axioms PhaseMeter.phaseSplit
#print axioms PhaseMeter.compensated
#print axioms PhaseMeter.partlyBlind
#print axioms PhaseMeter.calibrated
#print axioms PhaseMeter.overlap
#print axioms PhaseMeter.commonFailure
#print axioms PhaseMeter.biasBudget
#print axioms PhaseMeter.affineRange
#print axioms PhaseMeter.outsidePoint
#print axioms PhaseMeter.lowerDegree
#print axioms PhaseMeter.chebyshevResponse
#print axioms PhaseMeter.sideLobe
#print axioms PhaseMeter.bridgeScale
#print axioms PhaseMeter.responsePerCost
#print axioms PhaseMeter.responseCap
#print axioms PhaseMeter.concentration
#print axioms PhaseMeter.referenceError
#print axioms PhaseMeter.coherenceBudget
