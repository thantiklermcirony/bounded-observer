import Mathlib.MeasureTheory.Integral.IntervalIntegral.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp

/- Equal deposits, inverse calibration and a scalar phase cost.
   The full matching and gauge arguments are in Matching.md and README.md. -/
namespace Deposit
open Set Real

theorem squared_composition (b a k G t f y : ℝ)
    (h : t^2=b+a*k^2*(y+G*f)^2) :
    t^2-b-a*k^2*y^2 = a*k^2*G*f*(2*y+G*f) := by
  linear_combination h

theorem deeper (b c r R S k K : ℝ) (r0 : 0<r) (_R0 : 0<R)
    (S0 : 0<S) (h : R<S) (k0 : 0<k) (K0 : 0<K)
    (s : c=1-R/S+R/S*k^2*b) :
    b / (r/R*K^2) < c / (r/S*(K*k)^2) := by
  rw [s]
  have eq : (1-R/S+R/S*k^2*b)/(r/S*(K*k)^2) =
      b/(r/R*K^2)+(S-R)/(r*(K*k)^2) := by
    field_simp
    ring
  rw [eq]
  exact lt_add_of_pos_right _ (div_pos (by linarith) (by positivity))

theorem two_partitions (X D : ℝ → ℝ) (p : ℝ) (hp : 0<p)
    (hx : ∀ x : ℝ, HasDerivAt X (D x) x)
    (hd : StrictMono D) (zero : X 0=0) :
    ∃! q : ℝ, q ∈ Icc 0 p ∧ X (q+p)-X q=X (2*p)/2 := by
  let F : ℝ → ℝ := fun x => X (x+p)-X x
  have der (x : ℝ) : HasDerivAt F (D (x+p)-D x) x := by
    exact ((hx (x+p)).comp x ((hasDerivAt_id' x).add_const p) |>.sub (hx x))
      |>.congr_deriv (by simp)
  have inc : StrictMono F := by
    apply strictMono_of_deriv_pos
    intro x
    rw [(der x).deriv]
    exact sub_pos.mpr (hd (show x < x+p by linarith))
  have c : Continuous F := continuous_iff_continuousAt.mpr fun x => (der x).continuousAt
  have s : F 0 < F p := inc hp
  have eq : F 0 + F p = X (2*p) := by
    dsimp [F]
    rw [zero,zero_add,two_mul]
    ring
  obtain ⟨q,h,e⟩ := intermediate_value_Icc hp.le c.continuousOn
    (show X (2*p)/2 ∈ Icc (F 0) (F p) from ⟨by linarith,by linarith⟩)
  exact ⟨q,⟨h,e⟩,fun x t => inc.injective (t.2.trans e.symm)⟩

theorem midpoint (m l u v h L : ℝ) (pos : 0<l)
    (x : u^2=L+(m+l/2)^2) (y : v^2=L+(m-l/2)^2)
    (k : u-v=h*l) : 2*m=h*(u+v) := by
  apply mul_right_cancel₀ pos.ne'
  linear_combination -x+y+(u+v)*k

theorem chord_identity (m l u v h L : ℝ) (pos : 0<l)
    (x : u^2=L+(m+l/2)^2) (y : v^2=L+(m-l/2)^2)
    (k : u-v=h*l) :
    (1-h^2)*(m^2-h^2*l^2/4)=h^2*L := by
  have e := midpoint m l u v h L pos x y k
  linear_combination (2*m+h*(u+v))/4*e + h^2/2*x+h^2/2*y -
    h^2*(u-v+h*l)/4*k

theorem matched_shift (m δ h L : ℝ) (p : 0 < h) (s : h < 1)
    (t : 0 < m) (u : 0 < m-δ)
    (x : (1-h^2)*(m^2-h^2*1^2/4)=h^2*L)
    (y : (1-h^2)*((m-δ)^2-h^2*(1/2)^2/4)=h^2*L) :
    0 < δ ∧ m = δ/2+3*h^2/(32*δ) := by
  have d : 1-h^2 ≠ 0 := ne_of_gt (by nlinarith)
  have j : 2*m*δ-δ^2 = 3*h^2/16 := by
    apply mul_left_cancel₀ d
    linear_combination x-y
  have e : 0 < δ := by
    have v : 0 < (m+(m-δ))*δ := by
      nlinarith only [j, show 0<h^2 by positivity]
    exact pos_of_mul_pos_right v (by linarith)
  refine ⟨e, ?_⟩
  field_simp
  linarith

theorem gain_unique (g k p r a L : ℝ) (a0 : 0<a)
    (p0 : 0<p) (L0 : 0<L) (g0 : 0<g) (k0 : 0<k)
    (x : a*(g*p)^2*L=(1-a)*r^2) (y : a*(k*p)^2*L=(1-a)*r^2) :
    g=k := by
  have e : g^2=k^2 := by
    apply mul_left_cancel₀ (show a*p^2*L ≠ 0 by positivity)
    linear_combination x-y
  nlinarith

theorem paired_totals (x y z p : ℝ)
    (h : 2*x-2*y+2*z-p=0) :
    x+(z-y)=p/2 ∧ y-x+(p-z)=p/2 := by
  constructor <;> linarith

theorem veto (s h q : ℝ) (lo : 151/1000 < q) (hi : q < 161/1000)
    (r : s ≤ 151/1000) (t : 161/1000 ≤ h) :
    s < q ∧ q < h := by constructor <;> linarith

theorem bell_value (x y : ℝ) (circle : x^2+y^2=1) :
    ((1-x)/2)^2+(y/2)^2=(1-x)/2 := by
  linear_combination circle/4

theorem speed_limit (u v : ℝ) (p : ℝ → ℝ) (o : u≤v)
    (a : IntervalIntegrable p MeasureTheory.volume u v)
    (e : (∫ s in u..v, p s)=π)
    (K : ℝ) (b : ∀ s ∈ Icc u v, p s ≤ K) :
    π ≤ (v-u)*K := by
  have j := intervalIntegral.integral_mono_on o a intervalIntegrable_const b
  rw [e, intervalIntegral.integral_const,smul_eq_mul] at j
  exact j

theorem spread_price (u v : ℝ) (p : ℝ → ℝ)
    (e : (∫ q in u..v, p q)=π) :
    (∫ q in u..v, p q/2)=π/2 := by
  rw [intervalIntegral.integral_div,e]

#print axioms squared_composition
#print axioms deeper
#print axioms two_partitions
#print axioms midpoint
#print axioms chord_identity
#print axioms matched_shift
#print axioms gain_unique
#print axioms paired_totals
#print axioms veto
#print axioms bell_value
#print axioms speed_limit
#print axioms spread_price
end Deposit
