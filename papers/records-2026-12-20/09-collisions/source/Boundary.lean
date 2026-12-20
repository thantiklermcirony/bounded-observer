import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- The endpoint inequalities are expectations on one unit vector.
   b is the expectation of B squared, possibly enlarged for an error.
   d is the nonnegative directional deficit, l is the signed term. -/
namespace WaveBoundary

theorem endpoints {b d l : ℝ}
    (hd : 0 ≤ d) (h : 0 ≤ b+l-d) (k : 0 ≤ b-l-d) :
    d+|l| ≤ b ∧ d ≤ b ∧ |l| ≤ b := by
  have s : |l| ≤ b-d := abs_le.mpr ⟨by linarith, by linarith⟩
  exact ⟨by linarith,by linarith,by linarith⟩

theorem interior {b d l a : ℝ}
    (hd : 0 ≤ d) (h : 0 ≤ b+l-d) (k : 0 ≤ b-l-d)
    (ha : 0 ≤ a) (ha' : a ≤ 1) :
    |a*l-a^2*d| ≤ a*b := by
  apply abs_le.mpr
  constructor
  · nlinarith [mul_nonneg ha h, mul_nonneg (mul_nonneg ha (sub_nonneg.mpr ha')) hd]
  · nlinarith [mul_nonneg ha k, mul_nonneg (sq_nonneg a) hd, mul_nonneg ha hd]

theorem all_radii {b d l : ℝ} (hb : 0 ≤ b) (hd : 0 ≤ d)
    (h : ∀ r : ℝ, 0 < r → 0 ≤ b+r*l-r^2*d)
    (k : ∀ r : ℝ, 0 < r → 0 ≤ b-r*l-r^2*d) :
    d=0 ∧ l=0 := by
  have test (r : ℝ) (hr : 0 < r) : r^2*d+|r*l| ≤ b :=
    (endpoints (mul_nonneg (sq_nonneg r) hd) (h r hr) (k r hr)).1
  have he : d=0 := by
    by_contra hx
    have hy : 0 < d := lt_of_le_of_ne hd (Ne.symm hx)
    let r := 1+b/d
    have r1 : 1 ≤ r := by unfold r; exact le_add_of_nonneg_right (div_nonneg hb hy.le)
    have rd : r*d=d+b := by unfold r; field_simp
    have hs : r^2*d ≤ b := by linarith [test r (by linarith), abs_nonneg (r*l)]
    nlinarith [mul_nonneg (show 0 ≤ r^2-r by nlinarith) hd]
  refine ⟨he, ?_⟩
  by_contra hx
  have hy := abs_pos.mpr hx
  let r := (b+1)/|l|
  have hr : 0 < r := by unfold r; positivity
  have v := test r hr
  rw [he,mul_zero,zero_add,abs_mul,abs_of_pos hr] at v
  have rd : r*|l|=b+1 := div_mul_cancel₀ _ hy.ne'
  linarith

theorem shape {a b c d A B C D e : ℝ}
    (x : A+B=C+D) (ha : a-e ≤ A) (hb : b-e ≤ B) (hc : C ≤ c) (hd : D ≤ d) :
    (a+b-c-d)/2 ≤ e := by linarith

theorem shifted {r m z : ℝ} (h : z^2=m^2+r^2) :
    (z-r)*(z+r)=m^2 := by nlinarith

theorem front {x y e : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : x-e ≤ y) : x^2-2*x*e ≤ y^2 := by
  by_cases k : e ≤ x
  · nlinarith [mul_nonneg (show 0 ≤ y-(x-e) by linarith)
                         (show 0 ≤ y+(x-e) by linarith),sq_nonneg e]
  · nlinarith [mul_nonneg hx (show 0 ≤ e-x by linarith),sq_nonneg y]

theorem velocity {E v j p : ℝ} (hv : E*v=p) (hj : j=E*v) : j=p := by linarith

/-- On the selected line a rest eigenstate stays an eigenstate.
    M is the magnitude at rest, z the absolute linear shift, and
    x the tested radius times the boundary speed. -/
theorem two_components {M z x : ℝ} (hz : 0 ≤ z) (hx : z ≤ x) :
    min M (x-M) ≤ x - |M-z| := by
  have h := min_le_left M (x-M)
  have k := min_le_right M (x-M)
  rcases le_total z M with h1|h1
  · rw [abs_of_nonneg (sub_nonneg.mpr h1)]
    linarith
  · rw [abs_of_nonpos (sub_nonpos.mpr h1)]
    linarith

#print axioms two_components
#print axioms endpoints
#print axioms interior
#print axioms all_radii
#print axioms shape
#print axioms shifted
#print axioms front
#print axioms velocity
end WaveBoundary
