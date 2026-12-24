import Pair
namespace BO95.Bridge

theorem speed {z p t b : ℝ} (hz : 0 < z) (hp : 0 < p) (hb : 0 < b)
    (h : b=(z+t)/p) (ht : t^2=z^2-p^2) :
    2/(b+1/b)=p/z := by
  have h1 : p*b = z+t := by rw [h];field_simp
  have h2 : (p*b)^2 = 2*z*(p*b) - p^2 := by rw [h1]; linarith
  have h3 : p*b^2 = 2*z*b-p := by
    apply mul_left_cancel₀ hp.ne'
    linarith only [h2]
  field_simp
  linarith only [h3]

theorem reconstruct {m x y z p q c : ℝ} (hc : 0 < c) (hp : 0 < p) (hz : 0 < z)
    (hm : 0 < m) (ht : x+y+z=1) (hs : z^2-q=m^2) :
    let d := c*p/(p/z)
    let M := c*x+c*y+d
    M=c ∧ Real.sqrt (d^2-c^2*q)/M=m := by
  have hd : c*p/(p/z)=c*z := by field_simp
  have hM : c*x+c*y+c*z=c := by linear_combination c*ht
  dsimp only
  rw [hd,hM,show (c*z)^2-c^2*q = (c*m)^2 by linear_combination c^2 * hs,
    Real.sqrt_sq (show 0 ≤ c*m by positivity)]
  exact ⟨rfl,by field_simp⟩

theorem ratio {m a b : ℝ} (hm : 0 < m) (ha : 0 < a) (hb : 0 < b) :
    (1/(m/(m+a))-1)/(1/(m/(m+b))-1) = a/b := by
  have r (d : ℝ) (hd : 0 < d) : 1/(m/(m+d))-1=d/m := by
    field_simp
    ring
  rw [r a ha,r b hb]
  field_simp

open BO93.Pair in
theorem fromPair {m L J : ℝ} (hm : 0 ≤ m) (hL : 0 < L) (hJ : 0 < J) :
    (1/(mass L J m 1 0 / mass L J m 2 0)-1) /
      (1/(mass L J m 1 0 / mass L J m 1 2)-1) = 3*L/2 := by
  obtain ⟨a,b,c⟩ := pairGaps L J m
  have hg : 0 < mass L J m 1 0 := by nlinarith [mul_pos hL hJ]
  rw [show mass L J m 2 0 = mass L J m 1 0 + 12*L*J by linarith,
      show mass L J m 1 2 = mass L J m 1 0 + 8*J by linarith,
      ratio hg (by positivity) (by positivity)]
  field_simp
  ring

#print axioms speed
#print axioms reconstruct
#print axioms ratio
#print axioms fromPair
end BO95.Bridge
