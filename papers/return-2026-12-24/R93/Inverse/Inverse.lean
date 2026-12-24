import Mathlib
namespace BO93.Inverse
/-! Straight-line reconstruction. The two pairs must be actual
mirror pairs in the observed frame. -/
theorem line {M m x y : ℝ} (h : (M-2*x)*(M-2*y) = m^2) :
    2*M*(x+y) = M^2-m^2+4*(x*y) := by linarith

theorem recover {M m x y z w : ℝ} (hM : 0 < M)
    (h : (M-2*x)*(M-2*y) = m^2) (j : (M-2*z)*(M-2*w) = m^2)
    (ne : x*y ≠ z*w) :
    2*(x*y-z*w)/(x+y-(z+w)) = M ∧
    1 - 2/M * (x+y-2/M*(x*y)) = (m/M)^2 := by
  have ha := line h
  have hb := line j
  have hn : x+y-(z+w) ≠ 0 := by
    intro he
    apply ne
    linarith [congrArg (M * ·) he]
  constructor
  · apply (div_eq_iff hn).mpr
    linarith
  · field_simp
    linarith

theorem rescale {M m x y g : ℝ} (hM : 0 < M) (hg : 0 < g)
    (h : (M-2*x)*(M-2*y) = m^2) :
    (g*M-2*(g*x))*(g*M-2*(g*y)) = (g*m)^2 ∧ (g*m)/(g*M) = m/M := by
  constructor
  · linarith only [congrArg (g^2 * ·) h]
  · field_simp

#print axioms line
#print axioms recover
#print axioms rescale
end BO93.Inverse
