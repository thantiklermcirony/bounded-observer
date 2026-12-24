import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Algebra.BigOperators.Ring.Finset

/- Axis. Scalar decision, conservation, finite-sector and reporter
   estimates. The construction of the Hilbert spaces is in the paper. -/
namespace Axis

theorem same_law (a : ℝ) : ((1-a)+a)/2 = 1/2 := by ring

theorem average_min (a b q : ℝ) (ha : a ≤ 1) (hb : 0 ≤ b)
    (hq : q ≤ 1) : q/2 ≤ ((1-a)+q*a+(1-q)*b)/2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr hq) (sub_nonneg.mpr ha),
    mul_nonneg (sub_nonneg.mpr hq) hb]

theorem unique_average (a b q : ℝ) (ha : a ≤ 1) (hb : 0 ≤ b)
    (hq : q < 1) (he : ((1-a)+q*a+(1-q)*b)/2=q/2) : a=1 ∧ b=0 := by
  have z : (1-q)*(1-a+b)=0 := by linarith
  have h := (mul_eq_zero.mp z).resolve_left (sub_pos.mpr hq).ne'
  constructor <;> linarith

theorem minimax (a b q r : ℝ) (hb : 0 ≤ b) (hq : 0 ≤ q)
    (h1 : q ≤ 1) (u : 1-a ≤ r) (v : q*a + (1-q)*b ≤ r) :
    q/(1+q) ≤ r := by
  apply (div_le_iff₀ (by linarith : 0 < 1+q)).mpr
  nlinarith [mul_le_mul_of_nonneg_left u hq, mul_nonneg (sub_nonneg.mpr h1) hb]

theorem minimax_tie (q : ℝ) (h : 0 ≤ q) : 1-1/(1+q)=q*(1/(1+q)) := by
  have a : 0 < 1+q := by linarith
  field_simp
  ring

theorem barrier (u v z : ℝ) (h : z^2=u^2-v^2) : v^2 ≤ 2*u*(u-z) := by
  nlinarith [sq_nonneg (u-z)]

theorem sector_floor {ι : Type*} (s : Finset ι) (p r z k : ι → ℝ) (B : ℝ)
    (hb : 0 < B) (hp : ∀ i ∈ s, 0 < p i)
    (hz : ∀ i ∈ s, z i ^ 2 = p i ^ 2 - r i ^ 2)
    (hm : ∑ i ∈ s, r i * k i = 1)
    (hv : ∑ i ∈ s, p i * k i ^ 2 ≤ B) :
    1/(4*B) ≤ (∑ i ∈ s, (p i-z i))/2 := by
  have ht : ∀ i ∈ s,
      2*B*(r i*k i) ≤ p i*k i ^ 2 + (2*B^2)*(p i-z i) := by
    intro i hi
    apply le_of_mul_le_mul_left _ (hp i hi)
    have w := mul_le_mul_of_nonneg_left (barrier _ _ _ (hz i hi)) (sq_nonneg B)
    nlinarith [sq_nonneg (p i*k i-B*r i)]
  have a := Finset.sum_le_sum ht
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, hm] at a
  apply (div_le_iff₀ (by positivity : 0 < 4*B)).mpr
  apply le_of_mul_le_mul_left _ hb
  linarith

theorem fourth_order (z u : ℝ) (hz : 0 ≤ z) (h : z^2=1-u) :
    u/4 ≤ (1-z)/2 ∧ (1-z)/2 ≤ u/4+u^2/4 := by
  constructor
  · nlinarith [sq_nonneg (1-z)]
  · have y : u=(1-z)*(1+z) := by nlinarith
    have e : 1 ≤ (1+z)^2 := by nlinarith
    have j := mul_le_mul_of_nonneg_left e (sq_nonneg (1-z))
    rw [← mul_pow, ← y] at j
    nlinarith

theorem load_commutes {A : Type*} [Monoid A] (h f g : A)
    (hf : h*f=f*h) (hg : h*g=g*h) : h*(f*g)=(f*g)*h := by
  rw [← mul_assoc,hf,mul_assoc,hg,← mul_assoc]

theorem hop_cancellation {A : Type*} [Monoid A] (v u w : A)
    (hw : w*(v*u)=1) : w*v*u=1 := by rw [mul_assoc,hw]

theorem load_difference (a b : ℝ) :
    (∀ x y : ℝ, a*x+b*y = a*y+b*x) ↔ a=b := by
  constructor
  · intro h
    simpa using h 1 0
  · rintro rfl x y
    ring

theorem comparison_error (d b e : ℝ)
    (he : 0 ≤ e) (h : e ≤ d+b) : e^2 ≤ (d+b)^2 :=
  pow_le_pow_left₀ he h 2

theorem completion_budget (u bad late : ℝ) (hu : u ≤ 1)
    (he : 0 ≤ bad) (hl : 1-u ≤ late) : 1-u*(1-bad) ≤ late+bad := by
  nlinarith

theorem device_margin (failure late : ℝ) (hf : failure ≤ 1.44/10^10)
    (hl : late ≤ 1/10^70) : failure + late < 1.5/10^10 := by
  linarith

theorem peak_cost (n l : ℝ) : (n+1)*(l-n) ≤ ((l+1)/2)^2 := by
  nlinarith [sq_nonneg (2*n-l+1)]

theorem logical_seams (m g : ℝ) :
    m+g*(1+(-1)) = m+g*((-1)+1) ∧ m+g*(1+(-1))=m := by
  constructor <;> ring

theorem equal_gap (a b : ℝ) :
    a*1+b*(-1) = a*(-1)+b*1 ↔ a=b := by
  constructor <;> intro h <;> linarith

theorem optimal_contrast (x y z : ℝ) (h : x^2+y^2+z^2 ≤ 1) :
    y ≤ 1 ∧ (y=1 → x=0 ∧ z=0) := by
  constructor
  · nlinarith [sq_nonneg x, sq_nonneg z]
  · intro hy
    rw [hy] at h
    have a : x^2=0 := by nlinarith [sq_nonneg z]
    have b : z^2=0 := by nlinarith [sq_nonneg x]
    exact ⟨sq_eq_zero_iff.mp a,sq_eq_zero_iff.mp b⟩

theorem phase_visibility (s c a b : ℝ) :
    (c*a+s*b)-(c*a-s*b)=2*s*b := by ring

theorem dual_margin (x p : ℝ) (hx : 0 ≤ x) (ha : x ≤ 1.124/10^6)
    (hp : p ≤ 1/10^70) : x^2/4+p < 3.16/10^13 := by
  nlinarith [pow_le_pow_left₀ hx ha 2]

#print axioms same_law
#print axioms average_min
#print axioms unique_average
#print axioms minimax
#print axioms minimax_tie
#print axioms barrier
#print axioms sector_floor
#print axioms fourth_order
#print axioms load_commutes
#print axioms hop_cancellation
#print axioms load_difference
#print axioms comparison_error
#print axioms completion_budget
#print axioms device_margin
#print axioms peak_cost
#print axioms logical_seams
#print axioms equal_gap
#print axioms optimal_contrast
#print axioms phase_visibility
#print axioms dual_margin
end Axis
