import Arc

open Arc Complex Set
open scoped ComplexConjugate
noncomputable section
namespace Rails

def score (c A R : ℂ) : ℝ := -(c*A*conj R).re
def plus (Z L : ℝ) := (1+Z/L)/2

theorem swapMean (x y : ℂ) :
    (conj x*y + conj y*x).re/2 = (x*conj y).re := by
  simp only [add_re,mul_re,conj_re,conj_im]
  ring

theorem threeSettings (p q r : ℝ) (c Z : ℂ) :
    (p:ℂ)*c*Z + (q:ℂ)*(-c)*Z + (r:ℂ)*(I*c)*Z =
    -c*((↑q:ℂ)-p-r*I)*Z := by ring

theorem protect (F : ℝ → ℂ → ℂ)
    (hol : ∀ y ∈ Icc (-(1/8:ℝ)) (1/8), DifferentiableOn ℂ (F y) (square 32768))
    (bounded : ∀ y ∈ Icc (-(1/8:ℝ)) (1/8), ∀ z ∈ square 32768, ‖F y z‖ ≤ 1)
    (c R : ℂ) (hc : ‖c‖=1) (hr : ‖R‖ ≤ 1) : score c (mix F) R ≤ 67/100 := by
  -- Use the stronger unsquared bound before the rounding in the archive comparison.
  have h := Arc.mixedBound F hol bounded
  unfold score
  apply (neg_le_abs _).trans
  apply (Complex.abs_re_le_norm _).trans
  rw [norm_mul,norm_mul,norm_conj,hc,one_mul]
  exact (mul_le_of_le_one_right (norm_nonneg _) hr).trans h

theorem lock (c A A₀ R : ℂ) (hc : ‖c‖=1) (ha : ‖A‖ ≤ 1)
    (cert : 813/1000 ≤ -(c*A₀).re) (jitter : ‖A-A₀‖ ≤ 1/192)
    (ref : ‖R-1‖ ≤ 1/150) : 4/5 < score c A R := by
  have h : ‖c*A*conj R-c*A₀‖ ≤ 1/150+1/192 := by
    rw [show c*A*conj R-c*A₀ = c*A*conj (R-1)+c*(A-A₀) by
      rw [map_sub,map_one]; ring]
    apply (norm_add_le _ _).trans
    rw [norm_mul,norm_mul,norm_mul,norm_conj,hc,one_mul,one_mul]
    exact add_le_add ((mul_le_of_le_one_left (norm_nonneg _) ha).trans ref) jitter
  have e := (Complex.abs_re_le_norm _).trans h
  rw [sub_re] at e
  unfold score
  linarith [(abs_le.mp e).2]

theorem classify (r s L : ℝ) (hr : r ≤ 67/100) (hs : 4/5 < s)
    (hl : 0 < L) : plus r L < plus (735/1000) L ∧ plus (735/1000) L < plus s L := by
  have ra := (div_lt_div_iff_of_pos_right hl).mpr (show r < 735/1000 by linarith)
  have sa := (div_lt_div_iff_of_pos_right hl).mpr (show 735/1000 < s by linarith)
  unfold plus
  constructor <;> linarith

theorem separation (F : ℝ → ℂ → ℂ)
    (hol : ∀ y ∈ Icc (-(1/8:ℝ)) (1/8), DifferentiableOn ℂ (F y) (square 32768))
    (bounded : ∀ y ∈ Icc (-(1/8:ℝ)) (1/8), ∀ z ∈ square 32768, ‖F y z‖ ≤ 1)
    (c A A₀ R B : ℂ) (hc : ‖c‖=1) (ha : ‖A‖ ≤ 1) (hb : ‖B‖ ≤ 1)
    (cert : 813/1000 ≤ -(c*A₀).re) (jitter : ‖A-A₀‖ ≤ 1/192)
    (ref : ‖R-1‖ ≤ 1/150) (L : ℝ) (hl : 0 < L) :
    plus (score c (mix F) B) L < plus (735/1000) L ∧
    plus (735/1000) L < plus (score c A R) L :=
  classify _ _ _ (protect F hol bounded c B hc hb) (lock c A A₀ R hc ha cert jitter ref) hl

end Rails
end
#print axioms Rails.swapMean
#print axioms Rails.threeSettings
#print axioms Rails.protect
#print axioms Rails.lock
#print axioms Rails.classify
#print axioms Rails.separation
