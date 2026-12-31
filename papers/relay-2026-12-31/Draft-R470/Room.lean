import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! R470. Algebra and inequalities used in the mathematical study.
The matrix circuit, topology, Fourier support and observation model are stated in the text. -/
noncomputable section
namespace Room470

theorem full_linear_form (x y z s : ℝ) (hs : s^2 = 1) :
    (s*z)^2 + y^2 + (-s*x)^2 = x^2+y^2+z^2 := by
  rw [neg_mul, neg_sq, mul_pow, mul_pow, hs]
  ring

theorem handedness (s : ℝ) (hs : s^2 = 1) :
    -(s * (-s)) = 1 := by nlinarith

def cub (x : ℝ) := x*(4*x^2-3)
def tune (z : ℝ) := 4*z^2/(4*z^2-3)

theorem real_tripling (x z : ℝ) (hz : 1 ≤ z) :
    x * (1 - tune z * (1-x^2)) * cub z = cub (z*x) := by
  have h : 0 < 4*z^2-3 := by nlinarith
  unfold tune cub
  field_simp
  ring

theorem nest_at_least_one (z : ℝ) (hz : 1 ≤ z) : 1 ≤ cub z := by
  unfold cub
  have h : 1 ≤ 4*z^2-3 := by nlinarith
  exact one_le_mul_of_one_le_of_one_le hz h

theorem phase_feasible (z : ℝ) (hz : 1 ≤ z) : 1 < tune z ∧ tune z ≤ 4 := by
  have h : 0 < 4*z^2-3 := by nlinarith
  unfold tune
  constructor
  · apply (lt_div_iff₀ h).2
    linarith
  · apply (div_le_iff₀ h).2
    nlinarith

theorem phase_normalization (a : ℝ) :
    (1-a/2)^2 + a*(4-a)/4 = 1 := by ring

theorem probability_update (x p a : ℝ) (hp : x^2 = 1-p) :
    (x*(1-a*(1-x^2)))^2 = (1-p)*(1-a*p)^2 := by
  rw [mul_pow, hp]
  ring

theorem failure_double_zero (p p₀ a : ℝ) (h : a*p₀ = 1) :
    (1-p)*(1-a*p)^2 = (1-p)*a^2*(p-p₀)^2 := by
  have h1 : 1-a*p = -a*(p-p₀) := by nlinarith
  rw [h1]
  ring

theorem spectral_gap (x y : ℝ) (hn : x^2+y^2 = 1) (hx : 0 ≤ x) :
    2 ≤ (x+1)^2 + y^2 := by nlinarith

theorem linear_error (a b h : ℝ) (ha : a ≤ 81*h^2/2) (hb : b ≤ h^2/2) :
    a+b ≤ 41*h^2 := by linarith

theorem telescoping (e d : ℕ → ℝ) (δ : ℝ) (h0 : e 0 = 0)
    (h : ∀ n, e (n+1) ≤ e n + d n) (hd : ∀ n, d n ≤ δ) (m : ℕ) :
    e m ≤ (m:ℝ)*δ := by
  induction m with
  | zero => simp [h0]
  | succ n ih =>
    rw [Nat.cast_succ]
    linarith [h n, hd n]

theorem small_ball (s h : ℝ) (hh : h=6/1000)
    (hs : h - h^3/6 ≤ s) : 81*h^2 + 3/1000 < s := by
  subst h
  linarith

theorem two_errors (a b : ℝ) (v : a^2+b^2 ≤ (14/1000 : ℝ)^2) :
    a+b < 20/1000 := by nlinarith [sq_nonneg (a-b)]

theorem large_ball (s h : ℝ) (hh : h=115/1000)
    (hs : h - h^3/6 ≤ s) : h^2 + 20/1000 + 8/100 < s := by
  subst h
  linarith

theorem complement_margin (g h : ℝ) (hh : h=115/1000)
    (hg : 1414/1000 < g) : 3*h < g-9*h-(14/1000)^2 := by linarith

theorem triangle_column (x y : ℝ) (hx : 0 ≤ x)
    (h : y^2 ≤ x^2*(1-x^2+2*y)) : y ≤ x^2+x := by
  by_contra! h1
  nlinarith [mul_pos (sub_pos.mpr h1) (show 0 < y - x^2 + x by linarith)]

theorem minimum_column (x p : ℝ) (h1 : x^2 ≤ p)
    (h2 : 1/2-x^2/2-x ≤ p) : 1/9 ≤ p := by
  by_cases h : x ≤ 1/3
  · nlinarith
  · nlinarith

theorem equal_balance (a b : ℝ) (h : a^2+b^2=1) : 1/2 ≤ a^4+b^4 := by
  nlinarith [sq_nonneg (a^2-b^2), congrArg (fun x : ℝ => x^2) h]

def diff (q S p : ℝ) := S^2/2 + (q-2)*p + (3*q/4)*S*p - (5/8)*p^2

theorem split_identity (q c d : ℝ) (h : q^2=2) :
    (q/2+c*d)^2 - ((q-c)/2)^2*((q-d)/2)^2 -
      (1-c^2-((q-c)/2)^2)*(1-d^2-((q-d)/2)^2) =
    diff q (c+d) (c*d) := by
  have hh : ∀ x : ℝ, ((q-x)/2)^2 = (2-2*q*x+x^2)/4 := by
    intro x
    nlinarith
  rw [hh c, hh d]
  unfold diff
  have he : q^2*(c*d)=2*(c*d) := by rw [h]
  linarith

theorem opposite_factor (q S v : ℝ) (h : q^2=2) :
    diff q S (-v) = (S-3*q*v/4)^2/2 + (2-q-19*v/16)*v := by
  unfold diff
  have he : q^2*v^2=2*v^2 := by rw [h]
  linarith

theorem opposite_positive (q S v : ℝ) (h : q^2=2) (hq : q ≤ 142/100)
    (h0 : 0 ≤ v) (h1 : v ≤ 9/20) : 0 ≤ diff q S (-v) := by
  rw [opposite_factor _ _ _ h]
  exact add_nonneg (div_nonneg (sq_nonneg _) (by norm_num))
    (mul_nonneg (by linarith) h0)

theorem matching_signs (q S p : ℝ) (hs : 4*p ≤ S^2) (hp : 0 ≤ p)
    (hb : 0 ≤ q+3*q*S/4-5*p/8) : 0 ≤ diff q S p := by
  unfold diff
  linarith [mul_nonneg hb hp]

theorem positive_pair (q S p : ℝ) (hq : 14/10 ≤ q)
    (hs : 0 ≤ S) (hp : p ≤ 1) : 0 ≤ q+3*q*S/4-5*p/8 := by
  nlinarith [mul_nonneg (show 0 ≤ q by linarith) hs]

theorem negative_pair (q S p : ℝ) (hq : 14/10 ≤ q)
    (hs : -(9/10) ≤ S) (hp : p ≤ 81/400) : 0 ≤ q+3*q*S/4-5*p/8 := by
  nlinarith [mul_le_mul_of_nonneg_left hs (show 0 ≤ q by linarith)]

theorem comparison (p s a d : ℝ) (ha : 0 < a) (hs : s^2=p) (hn : 0 ≤ s)
    (hc : 2*(1-d) ≤ 2*a*(1-s)) :
    p ≤ (1-(1-d)/a)^2 := by
  have e : s ≤ 1-(1-d)/a := by
    rw [le_sub_comm, div_le_iff₀ ha]
    linarith
  rw [← hs]
  nlinarith

theorem amplify (s n a : ℝ) (h : 1 ≤ n*s) (ha : a ≤ 1) :
    1/4 ≤ 1/2-a/(4*n*s) := by
  have h1 : 0 < 4*n*s := by linarith
  rw [le_sub_comm, div_le_iff₀ h1]
  linarith

end Room470

#print axioms Room470.full_linear_form
#print axioms Room470.handedness
#print axioms Room470.real_tripling
#print axioms Room470.nest_at_least_one
#print axioms Room470.phase_feasible
#print axioms Room470.phase_normalization
#print axioms Room470.probability_update
#print axioms Room470.failure_double_zero
#print axioms Room470.spectral_gap
#print axioms Room470.linear_error
#print axioms Room470.telescoping
#print axioms Room470.small_ball
#print axioms Room470.two_errors
#print axioms Room470.large_ball
#print axioms Room470.complement_margin
#print axioms Room470.triangle_column
#print axioms Room470.minimum_column
#print axioms Room470.equal_balance
#print axioms Room470.split_identity
#print axioms Room470.opposite_factor
#print axioms Room470.opposite_positive
#print axioms Room470.matching_signs
#print axioms Room470.positive_pair
#print axioms Room470.negative_pair
#print axioms Room470.comparison
#print axioms Room470.amplify
