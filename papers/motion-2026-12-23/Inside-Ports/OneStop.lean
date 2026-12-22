import Mathlib
namespace OneStop
open Real Finset

theorem chord (r θ : ℝ) (lo : 0 ≤ r) (hi : r ≤ 1) (a : 0 ≤ θ) (b : θ ≤ π/4) :
    2*r*sin (2*θ)*cos θ - sin θ ≤ sin ((4*r-1)*θ) := by
  have z : 2*θ ≤ π := by linarith [pi_pos]
  have v : r*sin (2*θ) ≤ sin (r*(2*θ)) := by
    simpa using strictConcaveOn_sin_Icc.concaveOn.2 ⟨le_rfl,pi_pos.le⟩
      ⟨show 0 ≤ 2*θ by linarith,z⟩ (sub_nonneg.2 hi) lo
  have w : cos θ ≤ cos (((4*r-1)*θ-θ)/2) := by
    rw [← Real.cos_abs (((4*r-1)*θ-θ)/2)]
    apply Real.cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) (by linarith [pi_pos])
    rw [abs_le]
    constructor <;> nlinarith
  rw [sub_le_iff_le_add,sin_add_sin,show ((4*r-1)*θ+θ)/2=r*(2*θ) by ring, mul_assoc 2 r]
  apply mul_le_mul (mul_le_mul_of_nonneg_left v (by norm_num)) w
  · exact cos_nonneg_of_mem_Icc ⟨by linarith [pi_pos],by linarith [pi_pos]⟩
  · have h := mul_nonneg lo (sin_nonneg_of_nonneg_of_le_pi (by linarith : 0 ≤ 2*θ) z)
    linarith

theorem average {ι : Type} [Fintype ι] (p r : ι → ℝ)
    (pos : ∀ i, 0 ≤ p i) (unit : ∑ i, p i = 1) (mean : ∑ i, p i*r i = 1/2)
    (lo : ∀ i, 0 ≤ r i) (hi : ∀ i, r i ≤ 1) (θ : ℝ)
    (a : 0 ≤ θ) (b : θ ≤ π/4) :
    sin θ*cos (2*θ) ≤ ∑ i, p i*sin ((4*r i-1)*θ) := by
  apply le_trans _ (sum_le_sum (fun i _ =>
     mul_le_mul_of_nonneg_left (chord (r i) θ (lo i) (hi i) a b) (pos i)))
  have h (i : ι) : p i*(2*r i*sin (2*θ)*cos θ - sin θ) =
      (p i*r i)*(2*sin (2*θ)*cos θ) - p i*sin θ := by ring
  simp_rw [h]
  rw [sum_sub_distrib,← sum_mul,← sum_mul,mean,unit,sin_two_mul,cos_two_mul]
  exact le_of_eq (by ring)

theorem minimum (θ v prob : ℝ) (a : 0 ≤ θ) (b : θ ≤ π/4)
    (angle : sin θ ^ 2 = 1/6)
    (lower : sin θ*cos (2*θ) ≤ v) (observed : 3/4*v^2 ≤ prob) :
    1/18 ≤ prob := by
  have h := sin_nonneg_of_nonneg_of_le_pi a (by linarith [pi_pos])
  have c : cos (2*θ) = 2/3 := by rw [cos_two_mul_eq_one_sub,angle];norm_num
  rw [c] at lower
  nlinarith [sq_le_sq₀ (show 0 ≤ sin θ*(2/3) by positivity)
    (show 0 ≤ v by linarith) |>.mpr lower]

theorem optimal (y : ℝ) (b : y ≤ 1/2) :
    3/4*y*(1-2*y)^2 ≤ 1/18 := by
  nlinarith [mul_nonneg (sq_nonneg (6*y-1)) (show 0 ≤ 2-3*y by linarith)]

end OneStop
#print axioms OneStop.chord
#print axioms OneStop.average
#print axioms OneStop.minimum
#print axioms OneStop.optimal
