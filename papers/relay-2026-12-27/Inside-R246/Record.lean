import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record246
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


theorem spread (s A B m₂ : ℝ) (mom : (s-1)*B = s*m₂-1) :
    s*(m₂-A^2) = 1 + (s-1)*B - s*A^2 := by rw [mom]; ring

theorem spread_bounds (s A B a b v : ℝ) (dim : 1 ≤ s) (one : |A| ≤ a) (two : |B| ≤ b)
    (eq : v = 1+(s-1)*B-s*A^2) :
    1-(s-1)*b-s*a^2 ≤ v ∧ v ≤ 1+(s-1)*b := by
  have hs : 0 ≤ s := by linarith
  have ht : 0 ≤ s-1 := by linarith
  have sq : A^2 ≤ a^2 := by
    rw [← sq_abs]
    exact pow_le_pow_left₀ (abs_nonneg A) one 2
  obtain ⟨l,r⟩ := abs_le.mp two
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left sq hs, mul_le_mul_of_nonneg_left l ht]
  · nlinarith [mul_le_mul_of_nonneg_left r ht, mul_nonneg hs (sq_nonneg A)]

theorem direction (A a f lo hi : ℝ) (one : |A| ≤ a) (ok : a < 1)
    (low : 0 < lo) (lf : lo ≤ f) (fh : f ≤ hi) :
    (1-a)/hi ≤ (1-A)/f ∧ (1-A)/f ≤ (1+a)/lo := by
  have p := lt_of_lt_of_le low lf
  have q := lt_of_lt_of_le p fh
  obtain ⟨x,y⟩ := abs_le.mp one
  constructor
  · apply (div_le_div_iff₀ q p).mpr
    exact (mul_le_mul_of_nonneg_left fh (by linarith : 0 ≤ 1-a)).trans
      (mul_le_mul_of_nonneg_right (by linarith) q.le)
  · apply (div_le_div_iff₀ p low).mpr
    exact (mul_le_mul_of_nonneg_right (by linarith : 1-A ≤ 1+a) low.le).trans
      (mul_le_mul_of_nonneg_left lf (by linarith))

theorem pointwise_error (M I w b c : ℝ) (obs : |I| ≤ w) (reg : |M-I| ≤ b)
    (total : w+b ≤ c) : |M| ≤ c := by
  have := abs_add_le I (M-I)
  rw [show I+(M-I)=M by ring] at this
  linarith

theorem net_radius (R U δ h : ℝ) (step : δ^2 < 2)
    (cover : R*(1-δ^2/2) ≤ h) (upper : h ≤ U) : R ≤ U/(1-δ^2/2) :=
  (le_div_iff₀ (by linarith : 0 < 1-δ^2/2)).mpr (cover.trans upper)

theorem net_inner (l h y R δ : ℝ) (near : l ≤ y) (lip : y-h ≤ R*δ) :
    l-R*δ ≤ h := by linarith

theorem shell (p R r : ℝ) (bound : 1 ≤ p*r^2+(1-p)*R^2) (gap : r^2 < R^2) :
    p ≤ (R^2-1)/(R^2-r^2) := by
  apply (le_div_iff₀ (sub_pos.mpr gap)).mpr
  linarith

theorem edge_sum (p q t mass : ℝ) (bal : p+q = mass + t) (h : mass ≤ 1) :
    p+q ≤ 1+|t| := by linarith [le_abs_self t]

theorem endpoint_weight (m p q c e : ℝ) (hp : m ≤ e*p) (hq : 0 ≤ q)
    (he : 0 ≤ e) (bd : p+q ≤ 1+c) : m ≤ e*(1+c) :=
  hp.trans (mul_le_mul_of_nonneg_left (by linarith) he)

end

#print axioms spread
#print axioms spread_bounds
#print axioms direction
#print axioms pointwise_error
#print axioms net_radius
#print axioms net_inner
#print axioms shell
#print axioms edge_sum
#print axioms endpoint_weight
end Record246
