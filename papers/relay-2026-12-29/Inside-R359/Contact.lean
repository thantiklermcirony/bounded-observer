import Mathlib

/-! Exact support and scalar bounds for the supply replacement test. -/
namespace Contact359

def score (x : ℤ) : Prop := x=1 ∨ x= -1 ∨ x=0 ∨ x= -2
def flag (x : ℤ) : ℤ := if x=1 ∨ x= -1 then 1 else 0
def slack (x y : ℤ) : ℤ := 9*flag x*flag y+4-4*(x+y)-5*x*y

theorem support (x y : ℤ) (a : score x) (b : score y) :
    0 ≤ slack x y ∧
    (slack x y=0 ↔ (x=1 ∧ y=1) ∨ (x=1 ∧ y=0) ∨
      (x=0 ∧ y=1) ∨ (x= -2 ∧ y= -2)) := by
  rcases a with rfl|rfl|rfl|rfl <;> rcases b with rfl|rfl|rfl|rfl <;> decide

theorem force {h x y e : ℝ} (cap : h ≤ 77/144)
    (a : 3/4 ≤ x) (b : 3/4 ≤ y) (c : e=x*y)
    (nonneg : 0 ≤ 9*h+4-4*(x+y)-5*e) :
    x=3/4 ∧ y=3/4 ∧ h=77/144 ∧ 9*h+4-4*(x+y)-5*e=0 := by
  have k : (3/4:ℝ)^2 ≤ e := by nlinarith
  refine ⟨?_,?_,?_,?_⟩ <;> linarith

theorem uniform_moments :
    let x : ℚ := 1/16+3/16-2*(9/16)
    let e : ℚ := 1/16+4*(9/16)
    x= -7/8 ∧ e=37/16 ∧ (e-x*x)/27=11/192 := by norm_num

theorem uniform_product {a b : ℝ} (lo : -7/4 ≤ a) (hi : a ≤ 1/4)
    (lo' : -7/4 ≤ b) (hi' : b ≤ 1/4) :
    9/16 + 4 - 4*(a+b) - 5*a*b ≥ 9/4 := by
  by_cases h : 0 ≤ 4+5*a
  · nlinarith [mul_nonneg h (sub_nonneg.mpr hi')]
  · nlinarith [mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge h) (sub_nonneg.mpr lo')]

theorem obstruct {h x y e : ℝ} (cap : h ≤ 77/144)
    (a : 3/4 ≤ x) (b : 3/4 ≤ y)
    (lower : 36*h/693 ≤ 9*h+4-4*(x+y)-5*e) :
    1/180+(3/4+4/5)*(x-3/4+(y-3/4)) ≤ x*y-e := by
  nlinarith [mul_nonneg (sub_nonneg.mpr a) (sub_nonneg.mpr b)]

theorem compress {a b c : ℝ} (pc : 0 ≤ c)
    (pa : 0 ≤ a) (pb : 0 ≤ b) (sa : c^2 ≤ 1-a) (sb : c^2 ≤ 1-b)
    (ab : c^2 ≤ a*b) : c^2+c ≤ 1 := by
  have h : c^2 ≤ (1-c^2)^2 := by
    rw [sq (1-c^2)]
    exact ab.trans (mul_le_mul (by linarith) (by linarith) pb (by linarith))
  by_contra! neg
  have u : (1-c^2)^2 < c^2 := by
    apply sq_lt_sq₀ (by linarith) pc |>.mpr
    linarith
  linarith

theorem change {p a b : ℝ} (pp : p^2=1/192)
    (pos : a=(1/2-p)^2+11/192) (neg : b=(1/2+p)^2+11/192) :
    (1/2-p)-a=3/16 ∧ 2*a*b=71/384 ∧ 2*(3/16:ℝ)^2=9/128 := by
  rw [pos,neg]
  have u : (1/2-p)^2+11/192=5/16-p := by nlinarith
  have v : (1/2+p)^2+11/192=5/16+p := by nlinarith
  rw [u,v]
  refine ⟨?_,?_,?_⟩ <;> nlinarith

end Contact359

#print axioms Contact359.support
#print axioms Contact359.force
#print axioms Contact359.uniform_moments
#print axioms Contact359.uniform_product
#print axioms Contact359.obstruct
#print axioms Contact359.compress
#print axioms Contact359.change
