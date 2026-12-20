import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

/- Real scalar identities for the six limiting velocities. The variables
   in the polynomial lemmas denote expectations on a fixed unit vector. -/
namespace Prices

theorem pair (x y vx vy : ℝ) (h : vx-vy ≤ x-y) :
    y-vy ≤ x-vx := by linarith

theorem bracket (x s t : ℝ)
    (h : (s ≤ x ∧ t ≤ x) ∨ (x ≤ s ∧ x ≤ t)) :
    0 ≤ (x-s)*(x-t) := by
  rcases h with ⟨a,b⟩|⟨a,b⟩
  · exact mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr b)
  · exact mul_nonneg_of_nonpos_of_nonpos (sub_nonpos.mpr a) (sub_nonpos.mpr b)

theorem cap (x a b eps l r : ℝ)
    (ha : a ≤ x) (hb : x ≤ b) (hc : l ≤ r) (hl : a ≤ l) (hr : r ≤ b)
    (hd : l-a ≤ eps) (he : b-r ≤ eps) (hf : 0 ≤ eps) :
    (x-l)*(x-r) ≤ eps*(b-a) := by
  by_cases h : x ≤ l
  · nlinarith [mul_le_mul (show l-x ≤ eps by linarith) (show r-x ≤ b-a by linarith)
      (show 0 ≤ r-x by linarith) hf]
  by_cases k : r ≤ x
  · nlinarith [mul_le_mul (show x-r ≤ eps by linarith) (show x-l ≤ b-a by linarith)
      (show 0 ≤ x-l by linarith) hf]
  · nlinarith [mul_nonneg hf (sub_nonneg.mpr (ha.trans hb))]

theorem ends (c b a r e : ℝ)
    (hp : 0 ≤ c+r*b+r^2*a) (hm : 0 ≤ c-r*b+r^2*a)
    (cap : a ≤ e) :
    -c ≤ r^2*a ∧ |r*b| ≤ c+r^2*e := by
  have q := mul_le_mul_of_nonneg_left cap (sq_nonneg r)
  exact ⟨by linarith, abs_le.mpr ⟨by linarith,by linarith⟩⟩

theorem rigidity (c b a : ℝ) (cap : a ≤ 0)
    (h : ∀ r : ℝ, 0 ≤ c+r*b+r^2*a) : a=0 ∧ b=0 := by
  have hc := h 0
  have hc' : 0 ≤ c := by simpa using hc
  have test (r : ℝ) : -c ≤ r^2*a ∧ |r*b| ≤ c+r^2*0 := by
    apply ends _ _ _ _ _ (h r) _ cap
    convert h (-r) using 1; ring
  have ha : a=0 := by
    by_contra nz
    have neg : 0 < -a := neg_pos.mpr (lt_of_le_of_ne cap nz)
    let r := 1+c/(-a)
    have r1 : 1 ≤ r := by unfold r; linarith [div_nonneg hc' neg.le]
    have mult : r*(-a) = -a+c := by unfold r; field_simp; ring
    nlinarith [(test r).1,mul_nonneg (show 0 ≤ r^2-r by nlinarith) neg.le]
  refine ⟨ha,?_⟩
  by_contra hn
  have hpos := abs_pos.mpr hn
  let r := (c+1)/|b|
  have val := (test r).2
  rw [abs_mul,abs_of_pos (show 0<r by unfold r; positivity)] at val
  have mult : r*|b|=c+1 := div_mul_cancel₀ _ hpos.ne'
  linarith

theorem offsets (x y s t : ℝ) :
    (x+s)+(y-s)=x+y ∧ (x+t)+(y-t)=x+y := by constructor <;> ring

theorem uncalibrated :
    ((5/4+1/2)*(3/5)+(5/4-1/2)*(-3/5):ℝ)=3/5 ∧
    ((5/4+1/2)*(-3/5)+(5/4-1/2)*(3/5):ℝ) = -3/5 := by
  constructor <;> norm_num

#print axioms pair
#print axioms bracket
#print axioms cap
#print axioms ends
#print axioms rigidity
#print axioms offsets
#print axioms uncalibrated
end Prices
