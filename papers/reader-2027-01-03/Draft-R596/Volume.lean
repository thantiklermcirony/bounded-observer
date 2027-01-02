import Mathlib

namespace Volume

theorem constraint (κ V H p W : ℝ) (k : 0 < κ) (v : 0 < V) :
    κ/(2*V) * (p - 3/2*H^2) + W = 0 ↔
    H^2 = 2/3*p + 4*V/(3*κ)*W := by
  have vk : V ≠ 0 := v.ne'
  have kk : κ ≠ 0 := k.ne'
  field_simp
  constructor <;> intro hx <;> linarith

theorem logClock (κ V H θ f : ℝ) (k : 0 < κ) (ht : 0 < θ) (v : 0 < V)
    (h : H = 2*V*θ/(3*κ)) : 2*V*f/(3*κ*H)=f/θ := by
  rw [h]
  field_simp

theorem slope (κ V H f h : ℝ) (k : 0 < κ) (hp : 0 < H)
    (eq : 2*H*h=4*V*f/(3*κ)) : h=2*V*f/(3*κ*H) := by
  field_simp at eq ⊢
  linarith

theorem rootConcave (H f Haa : ℝ) (h : 0 < H) (hf : f ≠ 0)
    (der : H*Haa + f^2=0) : Haa < 0 := by
  by_contra! hx
  linarith [sq_pos_of_ne_zero hf,mul_nonneg h.le hx]

theorem adjusted (κ a b s H : ℝ)
    (h : 3*H^2=s^2+κ*(9+b+(a-1/16)*(25/64))) :
    3*H^2-s^2=κ*(8+b+999/1024+a*(1-3/8)^2) := by
  linarith

theorem compareScale (n m V₀ ℏ : ℝ) (hn : n*m=1)
    :
    1/((n*V₀)*(m/ℏ))=ℏ/V₀ := by
  have e : (n*V₀)*(m/ℏ)=V₀/ℏ := by
    rw [← mul_div_assoc,show n*V₀*m=n*m*V₀ by ring, hn,one_mul]
  rw [e,one_div,inv_div]

theorem shiftPhase (x y z : ℝ) :
    (x+z)^2-(y+z)^2=(x^2-y^2)+2*z*(x-y) := by ring

theorem recordGap (p q n : ℝ) (hn : 0 < n)
    (h : 2500 < n*p) (k : n*q < 100) : 25*q < p := by
  apply lt_of_mul_lt_mul_left _ hn.le
  linarith

theorem finiteBudget (r x y a b : ℝ)
    (hr : 0 < r) (hr' : r ≤ 10^10)
    (h : 59 ≤ x) (h' : y ≤ 96/10)
    (ha : x-8-3/10^12*r ≤ r*a) (hb : r*b ≤ y+3/10^12*r)
    (hb' : 0 ≤ b) :
    2500 < r^2*a^2 ∧ r^2*b^2 < 100 := by
  have l : 50 < r*a := by linarith
  have u : r*b < 10 := by linarith
  rw [← mul_pow,← mul_pow]
  constructor
  · nlinarith
  · nlinarith [mul_nonneg hr.le hb']

end Volume

#print axioms Volume.constraint
#print axioms Volume.logClock
#print axioms Volume.slope
#print axioms Volume.rootConcave
#print axioms Volume.adjusted
#print axioms Volume.compareScale
#print axioms Volume.shiftPhase
#print axioms Volume.recordGap
#print axioms Volume.finiteBudget
