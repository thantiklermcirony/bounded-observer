import Mathlib.Analysis.LocallyConvex.Separation
import Mathlib.Analysis.LocallyConvex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
open Filter Topology

namespace Gap
noncomputable section

theorem project {d a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (sum : a+b=d) :
    d-d^2/6 ≤ d-a^2/6-b^2/9 := by
  rw [← sum]
  nlinarith [mul_nonneg ha hb]

theorem centralizer {z c : ℝ} (pos : 0 < z) (lower : 2*z ≤ c)
    (upper : c ≤ 12*(1/10)^2*z) : False := by linarith

theorem contraction {s e : ℝ} (he : 0 ≤ e)
    (small : s ≤ 1/4) (near : e ≤ 1/4) :
    2*s*e/((1-s)*(1-e)) ≤ 8/9*e := by
  apply (div_le_iff₀ (mul_pos (by linarith : 0 < 1-s) (by linarith : 0 < 1-e))).2
  have lower : 3/4*(3/4) ≤ (1-s)*(1-e) :=
    mul_le_mul (by linarith) (by linarith) (by norm_num) (by linarith)
  linarith [mul_le_mul_of_nonneg_left lower he,mul_le_mul_of_nonneg_right small he]

theorem dimension {d : ℕ} (pos : 0 < d) (cap : d ≤ 6)
    {a b c : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (sum : a+b=d)
    (lower : 2*((d : ℝ)-a^2/6-b^2/9) ≤ c)
    (upper : c ≤ 24*(1/10)^2*d) : d = 6 := by
  by_contra h
  have l : (d : ℝ) ≤ 5 := by exact_mod_cast (show d ≤ 5 by omega)
  have r : 0 < (d : ℝ) := Nat.cast_pos.mpr pos
  linarith [project ha hb sum,mul_le_mul_of_nonneg_left l r.le]

theorem metric {e q c δ : ℝ} (qpos : 0 ≤ q) 
    (small : δ^2 ≤ (1/10)^2) (gap : 2*e ≤ 12*δ^2*q)
    (split : q=4*c^2+e) : e ≤ 3/50*q ∧ 47/50*q ≤ 4*c^2 := by
  constructor <;> linarith [mul_le_mul_of_nonneg_right small qpos]

end
end Gap

#print axioms Gap.project
#print axioms Gap.centralizer
#print axioms Gap.contraction
#print axioms Gap.dimension
#print axioms Gap.metric
