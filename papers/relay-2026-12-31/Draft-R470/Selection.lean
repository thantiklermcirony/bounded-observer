import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Algebra of the return-selection theorem with analytic premises explicit. -/
noncomputable section
namespace Selection470

theorem opposite_rails (l r u v : ℝ) (h : l*u = r*v) (g : r*u = v*l)
    (hu : 0 < u+v) (hl : 0 < l+r) : l=r ∧ u=v := by
  constructor
  · apply mul_right_cancel₀ (ne_of_gt hu)
    linarith
  · apply mul_right_cancel₀ (ne_of_gt hl)
    linarith

theorem edge_bound (a s d : ℝ) (h : d ≤ s+a) (g : s-a ≤ -d) : d ≤ a := by linarith

theorem plus_price (a b c m d : ℝ) (total : m+a+b+c=1)
    (hb : d ≤ b) (hc : d ≤ c) (flip : -a+b+c-m ≤ -d) :
    5*d ≤ 1 := by linarith

theorem plus_equality (a b c m d : ℝ) (total : m+a+b+c=1)
    (ha : d ≤ a) (ab : a ≤ b) (bc : b ≤ c) (flip : -a+b+c-m ≤ -d)
    (tight : 5*d=1) : a=d ∧ b=d ∧ c=d ∧ m=2*d := by
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem minus_price (a b c m d : ℝ) (total : m+a+b+c=1)
    (ha : d ≤ a) (hb : d ≤ b) (flip : a+b-c-m ≤ -d) :
    5*d ≤ 1 := by linarith

theorem minus_equality (a b c m d : ℝ) (total : m+a+b+c=1)
    (ha : d ≤ a) (hb : d ≤ b) (flip : a+b-c-m ≤ -d)
    (second : d ≤ a-b+c-m) (both : -a-b+c-m ≤ -d)
    (tight : 5*d=1) : a=d ∧ b=d ∧ c=2*d ∧ m=d := by
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem double_price (a b c m d : ℝ) (total : m+a+b+c=1)
    (hm : 0 ≤ m) (ha : d ≤ a) (hb : d ≤ b) (hc : d ≤ c) : 3*d ≤ 1 := by
  linarith

theorem double_equality (a b c m d : ℝ) (total : m+a+b+c=1)
    (hm : 0 ≤ m) (ha : d ≤ a) (hb : d ≤ b) (hc : d ≤ c)
    (tight : 3*d=1) : a=d ∧ b=d ∧ c=d ∧ m=0 := by
  exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem tight_diagonal (u d : ℝ) (hd : 0 < d) (h : u ≤ 1)
    (g : 0 ≤ d^2*(u-1)) : u = 1 := by
  by_contra hn
  have hu : u < 1 := lt_of_le_of_ne h hn
  exact (not_lt_of_ge g) (mul_neg_of_pos_of_neg (sq_pos_of_pos hd) (sub_neg.mpr hu))

theorem tight_row (a b : ℝ) (p : ∀ t : ℝ, 0 ≤ 2*a*t + b*t^2) : a=0 := by
  have hb : 0 ≤ b := by linarith [p 1,p (-1)]
  have hp : 0 < b+1 := by linarith
  have h := p (-a/(b+1))
  field_simp at h
  nlinarith [mul_nonneg hb (sq_nonneg a)]

theorem long_axis_necessity (u : ℝ) (h : 0 ≤ 4*u-2) : 1/2 ≤ u := by linarith

theorem long_axis_sufficiency (v u : ℝ) (hv : 0 ≤ v) (hw : v ≤ 1)
    (hu : 1/2 ≤ u) : 1 ≤ (1-2*v)^2+4*u*(1-v^2) := by
  have h1 : 0 ≤ u-(1-u)*v := by nlinarith
  linarith [mul_nonneg (sub_nonneg.mpr hw) h1]

theorem long_axis_other (v u : ℝ) (hv : -1 ≤ v) (hw : v ≤ 1)
    (hu : 0 ≤ u) : 1 ≤ (-3+2*v)^2+4*u*(1-v^2) := by
  have h1 : 0 ≤ 1-v^2 := by nlinarith
  nlinarith [mul_nonneg hu h1]

theorem weight_budget (a b c m d e : ℝ) (ht : m+a+b+c=1)
    (ha : d ≤ a) (ab : a ≤ b) (bc : b ≤ c) (flip : -a+b+c-m ≤ -d)
    (slack : e=1-5*d) :
    b+c-2*d ≤ e/2 ∧ c ≤ d+e/2 ∧ a+b+c-m ≤ d+e/2 := by
  exact ⟨by linarith, by linarith, by linarith⟩

theorem contrast (a b u v w z : ℝ) :
    (z^2+(a^2*u+b^2*v+2*a*b*w)) - (z^2+(a^2*u+b^2*v-2*a*b*w)) =
      4*a*b*w := by ring

theorem tilt_minimum (u d : ℝ) (hd : 0 ≤ d) :
    1-2*d^2/(1+d) ≤ 1+2*u^2-2*d*(2*u-u^2) := by
  have h : 0 < 1+d := by linarith
  field_simp
  nlinarith [sq_nonneg ((1+d)*u-d)]

theorem tilt_attained (d : ℝ) (hd : 0 ≤ d) :
    1+2*(d/(1+d))^2-2*d*(2*(d/(1+d))-(d/(1+d))^2)=1-2*d^2/(1+d) := by
  have h : 0 < 1+d := by linarith
  field_simp
  ring

theorem stability (d e : ℝ) (hd : 0 ≤ d)
    (h : (1-e)^2 ≤ 1-2*d^2/(1+d)) : d^2/(1+d) ≤ e-e^2/2 := by
  have hp : 0 < 1+d := by linarith
  field_simp at h ⊢
  linarith

end Selection470

#print axioms Selection470.opposite_rails
#print axioms Selection470.edge_bound
#print axioms Selection470.plus_price
#print axioms Selection470.plus_equality
#print axioms Selection470.minus_price
#print axioms Selection470.minus_equality
#print axioms Selection470.double_price
#print axioms Selection470.double_equality
#print axioms Selection470.tight_diagonal
#print axioms Selection470.tight_row
#print axioms Selection470.long_axis_necessity
#print axioms Selection470.long_axis_sufficiency
#print axioms Selection470.long_axis_other
#print axioms Selection470.weight_budget
#print axioms Selection470.contrast
#print axioms Selection470.tilt_minimum
#print axioms Selection470.tilt_attained
#print axioms Selection470.stability
