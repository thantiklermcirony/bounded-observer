import Mathlib
namespace Adaptive
-- The two binary events have the same low-order contribution.
theorem bound (base f a b : ℝ) (hf : 0 ≤ f)
    (ha : 0 ≤ a ∧ a ≤ 1) (hb : 0 ≤ b ∧ b ≤ 1) :
    |(base + f*a) - (base + f*b)| ≤ f := by
  rw [abs_le]
  constructor <;> nlinarith [ha.1,ha.2,hb.1,hb.2]
theorem decision (p q f : ℝ) (limit : |p-q| ≤ f) :
    (p+(1-q))/2 ≤ (1+f)/2 := by
  linarith [le_trans (le_abs_self _) limit]
theorem times (x y : ℝ) (h : 0 ≤ Real.sin x * Real.sin y) :
    (Real.sin x * Real.sin y)^2 ≤ Real.sin ((x+y)/2)^4 := by
  have q : 2*(Real.sin x*Real.sin y)=Real.cos (x-y)-Real.cos (x+y) := by
    rw [Real.cos_sub,Real.cos_add]
    ring
  have w : Real.cos (x+y)=1-2*Real.sin ((x+y)/2)^2 := by
    conv_lhs => rw [show x+y=2*((x+y)/2) by ring,Real.cos_two_mul']
    linarith [Real.sin_sq_add_cos_sq ((x+y)/2)]
  have r : Real.sin x*Real.sin y ≤ Real.sin ((x+y)/2)^2 := by
    linarith [Real.cos_le_one (x-y)]
  simpa only [← pow_mul] using pow_le_pow_left₀ h r 2
theorem equal (x : ℝ) : (Real.sin x*Real.sin x)^2 = Real.sin ((x+x)/2)^4 := by
  rw [show (x+x)/2=x by ring]
  ring

-- The quarter time corner case is impossible. A and B are Hermitian.
theorem difference {R : Type} [Ring R] [StarRing R] [Module.IsTorsionFree ℕ R]
    (a b : R) (h : star a=a) (k : star b= -b) (same : a=b) : a=0 := by
  have g : a= -a := by calc
    a=star a := h.symm
    _= -a := by rw [same,k]
  have d : (2:ℕ) • a=(2:ℕ) • (0:R) := by
    rw [smul_zero,two_nsmul]
    exact eq_neg_iff_add_eq_zero.mp g
  exact smul_right_injective R (by decide : (2:ℕ) ≠ 0) d
end Adaptive
#print axioms Adaptive.bound
#print axioms Adaptive.decision
#print axioms Adaptive.times
#print axioms Adaptive.equal
#print axioms Adaptive.difference
