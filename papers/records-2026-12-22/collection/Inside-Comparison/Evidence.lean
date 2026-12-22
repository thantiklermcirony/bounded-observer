import Arms
noncomputable section
open Matrix Motion NormedSpace Real
namespace Evidence

def fraction (n m : ℕ) : ℝ := (m:ℝ)^2 / ((n:ℝ)^2 + (m:ℝ)^2)
def bias (n m : ℕ) : ℝ := 2*fraction n m - 1
def overlap (n m : ℕ) : ℝ := 2*n*m / ((n:ℝ)^2 + (m:ℝ)^2)

theorem mass_scale {K X : Type*} [Fintype K] [Fintype X]
    (n : ℕ) (L : Matrix K X ℂ) :
    mass ((n:ℂ) • L) = (n:ℝ)^2 * mass L := by
  simp only [mass,conjTranspose_smul,Matrix.smul_mul,Matrix.mul_smul,
    star_natCast,smul_smul,trace_smul,smul_eq_mul]
  rw [← sq, ← Complex.ofReal_natCast,← Complex.ofReal_pow,Complex.re_ofReal_mul]

theorem read {K X : Type*} [Fintype K] [Fintype X]
    {n m : ℕ} (hn : 0 < n) (L R : Matrix K X ℂ)
    (h : (n:ℂ) • L = (m:ℂ) • R) :
    mass L = fraction n m * (mass L + mass R) := by
  have e : (n:ℝ)^2 * mass L = (m:ℝ)^2 * mass R := by
    rw [← mass_scale,← mass_scale,h]
  rw [fraction,div_mul_eq_mul_div,eq_div_iff (by positivity)]
  linarith

variable {n m : ℕ} (hn : 0 < n) (hm : 0 < m)

include hn hm in
theorem chart :
    bias n m = Real.tanh (Real.log ((m:ℝ)/n)) ∧
    overlap n m = (Real.cosh (Real.log ((m:ℝ)/n)))⁻¹ := by
  have z : 0 < (m:ℝ)/n := by positivity
  rw [Real.tanh_eq_sinh_div_cosh,Real.sinh_log z,Real.cosh_log z]
  unfold bias fraction overlap
  constructor <;> field_simp <;> ring

include hn hm in
theorem unity : (bias n m)^2 + (overlap n m)^2 = 1 := by
  unfold bias fraction overlap
  field_simp
  ring

include hn hm in
theorem product {j k : ℕ} (hj : 0 < j) (hk : 0 < k) :
    bias (n*j) (m*k) * (1 + bias n m * bias j k) = bias n m + bias j k := by
  unfold bias fraction
  push_cast
  field_simp
  ring

include hn hm in
theorem cancel :
    bias n n = 0 ∧ bias m n = -bias n m := by
  unfold bias fraction
  rw [add_comm ((m:ℝ)^2) ((n:ℝ)^2)]
  constructor <;> field_simp <;> ring

end Evidence

#print axioms Evidence.mass_scale
#print axioms Evidence.read
#print axioms Evidence.chart
#print axioms Evidence.unity
#print axioms Evidence.product
#print axioms Evidence.cancel
