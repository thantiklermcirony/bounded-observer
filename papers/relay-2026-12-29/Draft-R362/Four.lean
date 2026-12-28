import Mathlib

/-! Two coordinates from four hidden flip settings. Hilbert vectors may be
realifications. Operator realization and mixing are treated in Four.md. -/
namespace Four362
noncomputable section
open scoped RealInnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem hadamard (q₀ q₁ q₂ q₃ : ℝ) :
    ((q₀+q₁+q₂+q₃)/4)^2 + ((q₀-q₁-q₂+q₃)/4)^2 =
    ((q₀+q₃)^2+(q₁+q₂)^2)/8 := by ring

theorem circle (x y u v : E) (h : ‖x‖^2 + ‖y‖^2 = 2)
    (k : ‖u‖^2 + ‖v‖^2 = 2) {c d : ℝ}
    (hc : c = ⟪x,u⟫ - ⟪y,v⟫) (hd : d = ⟪x,v⟫ + ⟪y,u⟫) :
    ((c+d)/4)^2 + ((c-d)/4)^2 ≤ 1/2 := by
  have a := sq_nonneg ‖(2:ℝ) • x - (c • u + d • v)‖
  have b := sq_nonneg ‖(2:ℝ) • y - (d • u - c • v)‖
  rw [norm_sub_sq_real,norm_add_sq_real,inner_add_right] at a
  rw [norm_sub_sq_real,norm_sub_sq_real,inner_sub_right] at b
  simp only [real_inner_smul_left,real_inner_smul_right,norm_smul,
    Real.norm_eq_abs,mul_pow,sq_abs] at a b
  linarith only [a,b,h,congrArg (fun z : ℝ => c^2*z) k,
    congrArg (fun z : ℝ => d^2*z) k,congrArg (fun z : ℝ => c*z) hc,
    congrArg (fun z : ℝ => d*z) hd]

theorem strip (x a b : E) (unit : ‖x‖^2 = 1)
    (sa : ‖a‖^2 ≤ 1) (sb : ‖b‖^2 ≤ 1/2) (orth : ⟪a,b⟫ = 0)
    {d r : ℝ} (hd : ⟪x,a⟫ = 1-d) (hr : ⟪x,b⟫ = r) :
    2*r^2+(1-d)^2 ≤ 1 := by
  have p := sq_nonneg ‖x - ((1-d) • a + (2*r) • b)‖
  rw [norm_sub_sq_real,norm_add_sq_real,inner_add_right] at p
  simp only [real_inner_smul_left,real_inner_smul_right,norm_smul,Real.norm_eq_abs,
    mul_pow,sq_abs,orth,unit,hd,hr] at p
  linarith only [p,mul_le_mul_of_nonneg_left sa (sq_nonneg (1-d)),
    mul_le_mul_of_nonneg_left sb (sq_nonneg r)]

theorem local_box (a b c d u v : ℝ) (hu : 0 ≤ u) (_hv : 0 ≤ v)
    (ha : |a| ≤ u) (hb : |b| ≤ u) (hc : |c| ≤ v) (hd : |d| ≤ v) :
    |(a*(c-d)-b*(c+d))/4| ≤ u*v/2 := by
  have tri : |a*(c-d)-b*(c+d)| ≤ u*|c-d|+u*|c+d| := by
    apply (abs_sub _ _).trans
    rw [abs_mul,abs_mul]
    exact add_le_add (mul_le_mul_of_nonneg_right ha (abs_nonneg _))
      (mul_le_mul_of_nonneg_right hb (abs_nonneg _))
  have pair : |c-d|+|c+d| ≤ 2*v := by
    rw [abs_le] at hc hd
    rw [abs_eq_max_neg,abs_eq_max_neg]
    simp only [max_def]
    split_ifs <;> linarith
  rw [abs_div,abs_of_pos (show (0:ℝ)<4 by norm_num)]
  linarith only [tri,mul_le_mul_of_nonneg_left pair hu]

theorem local_shape {u v a b r : ℝ}
    (left : u^2 + a^2 ≤ 1) (right : v^2+b^2 ≤ 1)
    (h : |r| ≤ u*v/2) : 2*|r|+((a+b)/2)^2 ≤ 1 := by
  linarith only [h,left,right,sq_nonneg (u-v),sq_nonneg (a-b)]

theorem target (g : ℝ) (sq : g^2=1/2) :
    (12*g/13)^2+(5*g/13)^2=1/2 ∧
    2*(5*g/13)^2+(1-1/13)^2=1 := by
  constructor <;> linarith only [sq]

end
end Four362

#print axioms Four362.hadamard
#print axioms Four362.circle
#print axioms Four362.strip
#print axioms Four362.local_box
#print axioms Four362.local_shape
#print axioms Four362.target
