import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside526.Finite

def force (v x y s t : ℝ) := s*y-v*x*t
def key (v x y s t : ℝ) := s*t+v*x*y

theorem circle (v x y s t : ℝ) (unit : y^2+t^2=1) :
    (force v x y s t)^2 + (key v x y s t)^2 = s^2 + v^2*x^2 := by
  unfold force key
  linear_combination (s^2 + v^2*x^2)*unit

theorem forward (v x y z s t u : ℝ)
    (still : force v x y s t = -force v x z s u) :
    s*(key v x y s t + key v x z s u) = (s^2 + v^2*x^2)*(t+u) := by
  unfold force at still
  unfold key
  linear_combination v*x*still

theorem conserved (v x y z s t u : ℝ) (a : 0 < s) (b : 0 < t+u)
    (hy : y^2+t^2=1) (hz : z^2+u^2=1)
    (still : force v x y s t = -force v x z s u) :
    key v x y s t = key v x z s u ∧ 0 < key v x y s t := by
  have ht := circle v x y s t hy
  have hu := circle v x z s u hz
  rw [still, neg_sq] at ht
  have h := forward v x y z s t u still
  have hp : 0 < s*(key v x y s t + key v x z s u) := by
    rw [h]
    positivity
  have hsum := pos_of_mul_pos_right hp a.le
  have heq : (key v x y s t - key v x z s u)*(key v x y s t + key v x z s u) = 0 := by
    linear_combination ht - hu
  have := sub_eq_zero.mp ((mul_eq_zero.mp heq).resolve_right hsum.ne')
  exact ⟨this, by linarith⟩

theorem diagonal (v x s : ℝ) (unit : x^2+s^2=1) (le : v ≤ 1) :
    v ≤ key v x x s s := by
  unfold key
  have heq : s*s+v*x*x-v = (1-v)*s^2 := by linear_combination v*unit
  exact sub_nonneg.mp (heq.symm ▸ mul_nonneg (sub_nonneg.mpr le) (sq_nonneg s) :
    0 ≤ s*s+v*x*x-v)

theorem speed (v x y s t k w : ℝ) (unit : x^2+s^2=1)
    (unit2 : y^2+t^2=1) (start : v^2-k^2=v^2*w^2) (same : key v x y s t=k) :
    (force v x y s t)^2 = v^2*w^2+(1-v^2)*s^2 := by
  have h := circle v x y s t unit2
  rw [same] at h
  linear_combination h + start + v^2*unit

end Inside526.Finite

#print axioms Inside526.Finite.circle
#print axioms Inside526.Finite.forward
#print axioms Inside526.Finite.conserved
#print axioms Inside526.Finite.diagonal
#print axioms Inside526.Finite.speed
