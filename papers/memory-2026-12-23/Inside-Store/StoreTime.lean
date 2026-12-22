import CommonPace
noncomputable section
open Real
namespace StoreTime

variable {ι : Type*} [Fintype ι]

def conserving (H K : ι → ℝ) (w : ι → ι → ℝ) :=
  ∀ i j, w i j ≠ 0 → H i + K i = H j + K j

def read (p H K : ι → ℝ) (w : ι → ι → ℝ) (r t : ℝ) :=
  ∑ i, ∑ j, p i*w i j * sin (t*((H j+r*K j)-(H i+r*K i))/2)^2

variable {p H K : ι → ℝ} {w : ι → ι → ℝ}

/-- Conservation turns a joint waiting phase into a relative phase. -/
theorem relative (h : conserving H K w) (r t : ℝ) :
    read p H K w r t = ∑ i, ∑ j, p i*w i j * sin (((1-r)*t)*(K j-K i)/2)^2 := by
  unfold read
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  by_cases z : w i j = 0
  · simp [z]
  have u : t*((H j+r*K j)-(H i+r*K i))/2 = -(((1-r)*t)*(K j-K i)/2) := by
    rw [show H j = H i+K i-K j by linarith [h i j z]]
    ring
  rw [u,sin_neg,neg_sq]

theorem same (h : conserving H K w) (p : ι → ℝ) (t : ℝ) :
    read p H K w 1 t = 0 := by
  simp [relative h]

theorem averages (hp : ∀ i, 0 ≤ p i) (sum : ∑ i, p i = 1)
    (hw : ∀ i j, 0 ≤ w i j) (row : ∀ i, ∑ j, w i j = 1)
    {f : ι → ι → ℝ} {b : ℝ} (bound : ∀ i j, f i j ≤ b) :
    ∑ i, ∑ j, p i*w i j * f i j ≤ b := by
  calc
    _ ≤ ∑ i, ∑ j, p i*w i j * b := by
      refine Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => ?_
      exact mul_le_mul_of_nonneg_left (bound i j) (mul_nonneg (hp i) (hw i j))
    _ = b := by simp only [← Finset.sum_mul,← Finset.mul_sum,row,mul_one,sum,one_mul]

theorem ceiling (hp : ∀ i, 0 ≤ p i) (sum : ∑ i, p i = 1)
    (hw : ∀ i j, 0 ≤ w i j) (row : ∀ i, ∑ j, w i j = 1)
    (h : conserving H K w) {B r t : ℝ} (width : ∀ i j, |K j-K i| ≤ B)
    (short : |(1-r)*t| * B ≤ π) :
    read p H K w r t ≤ sin (|(1-r)*t| * B / 2)^2 := by
  rw [relative h]
  apply averages hp sum hw row
  intro i j
  have z : |((1-r)*t)*(K j-K i)/2| ≤ |(1-r)*t| * B / 2 := by
    rw [abs_div,abs_mul,abs_of_pos (by norm_num : (0:ℝ)<2)]
    exact div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left (width i j) (abs_nonneg _)) (by norm_num)
  have l := abs_nonneg (((1-r)*t)*(K j-K i)/2)
  have b := Real.sin_le_sin_of_le_of_le_pi_div_two (by linarith [pi_pos] :
      -(π/2) ≤ |((1-r)*t)*(K j-K i)/2|) (by linarith : |(1-r)*t| * B / 2 ≤ π/2) z
  have g := pow_le_pow_left₀ (Real.sin_nonneg_of_nonneg_of_le_pi l (by linarith [pi_pos])) b 2
  rcases le_total 0 (((1-r)*t)*(K j-K i)/2) with v | v
  · rwa [abs_of_nonneg v] at g
  · rwa [abs_of_nonpos v,sin_neg,neg_sq] at g

end StoreTime

#print axioms StoreTime.relative
#print axioms StoreTime.same
#print axioms StoreTime.averages
#print axioms StoreTime.ceiling
