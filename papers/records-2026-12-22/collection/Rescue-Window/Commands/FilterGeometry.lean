import Questions

namespace InsideMetric
open Real Matrix TwoQuestions
noncomputable section
variable {d : ℕ}
-- The output of a square-root filter, up to a common scale.
def F (b : Op d) (j : ℂ) := (1 : Op d) + j • b

theorem transmission (A B : Op d) (a : A*A=1) (b : B*B=1)
    (ta : trace A=0) (tb : trace B=0) (ab : trace (A*B)=0)
    (u j : ℂ) :
    let V := F B j * (1 + u • A) * F B j
    trace V = (1+j^2)*trace (1 : Op d) ∧
    trace (B*V) = 2*j*trace (1 : Op d) ∧
    trace (A*V) = u*((1-j^2)*trace (1 : Op d) +
      j^2*trace (A*(A+B*A*B))) := by
  have ba : trace (B*A) = 0 := by rw [trace_mul_comm,ab]
  have aba : trace (A*(B*A)) = 0 := by
    rw [trace_mul_cycle',← mul_assoc,a,one_mul,tb]
  have bab : trace (B*(A*B)) = 0 := by
    rw [trace_mul_cycle',← mul_assoc,b,one_mul,ta]
  have aa (X : Op d) : A*(A*X)=X := by rw [← mul_assoc,a,one_mul]
  have bb (X : Op d) : B*(B*X)=X := by rw [← mul_assoc,b,one_mul]
  dsimp only [F]
  simp only [mul_add, add_mul, mul_smul_comm, smul_mul_assoc, mul_one, one_mul,
    mul_assoc,aa,bb,a,b,trace_add,trace_smul,smul_eq_mul,ta,tb,ab,ba,aba,bab]
  refine ⟨?_,?_,?_⟩ <;> ring

/-- The no-memory limit gives precisely the transverse contraction
    required by right triangle composition. -/
theorem transverse {u j : ℝ} :
    let v := 2*j/(1+j^2)
    let k := (1-j^2)/(1+j^2)
    k^2 + v^2 = 1 ∧ 1-((u*k)^2 + v^2) = (1-u^2)*(1-v^2) := by
  have h : 0 < 1+j^2 := by positivity
  dsimp
  constructor <;> field_simp <;> ring

def den (v x : ℝ) := 1+v*x

theorem preserved {v k : ℝ} (h : k^2+v^2=1) (x y p q : ℝ)
    (n : den v x ≠ 0) (m : den v p ≠ 0) :
    1-(v+x)/den v x*((v+p)/den v p)-(k*y/den v x)*(k*q/den v p) =
    (1-v^2)*(1-x*p-y*q)/(den v x * den v p) := by
  field_simp
  unfold den
  linear_combination -y*q*h

theorem deficit {u v w : ℝ} (h : 1-w^2 = (1-u^2)*(1-v^2))
    (hu : |u| < 1) :
    1/√(1-w^2) = (1/√(1-u^2))*(1/√(1-v^2)) := by
  rw [h,Real.sqrt_mul (by nlinarith [sq_abs u, abs_nonneg u] : 0 ≤ 1-u^2)]
  ring

theorem square_three {A B C : Op d} (a : A*A=1) (b : B*B=1) (c : C*C=1)
    (ab : A*B+B*A=0) (ac : A*C+C*A=0) (bc : B*C+C*B=0) (x y z : ℂ) :
    let V := x • A + y • B + z • C
    V*V = (x^2+y^2+z^2) • (1 : Op d) := by
  dsimp only
  have i := eq_neg_of_add_eq_zero_right ab
  have j := eq_neg_of_add_eq_zero_right ac
  have k := eq_neg_of_add_eq_zero_right bc
  simp only [mul_add,add_mul,smul_mul_assoc,mul_smul_comm,smul_smul,i,j,k,a,b,c,
    smul_neg,smul_add,add_smul,pow_two]
  rw [mul_comm y x, mul_comm z x, mul_comm z y]
  abel

theorem interval {A B C : Op 2} (a : A*A=1) (b : B*B=1) (c : C*C=1)
    (ab : A*B+B*A=0) (ac : A*C+C*A=0) (bc : B*C+C*B=0) (t x y z : ℂ) :
    let H := t • (1 : Op 2) + (x • A + y • B + z • C)
    InsideKernel.FromTheLaw.both H H = -t^2+x^2+y^2+z^2 := by
  let V := x • A + y • B + z • C
  have vt : trace V = 0 := by
    have ta := perpendicular B A b ((add_comm _ _).trans ab)
    have tb := perpendicular A B a ab
    have tc := perpendicular A C a ac
    simp [V,ta,tb,tc]
  have vv : V*V=(x^2+y^2+z^2) • (1 : Op 2) := square_three a b c ab ac bc x y z
  change InsideKernel.FromTheLaw.both (t • (1 : Op 2) + V) (t • (1 : Op 2) + V) = _
  unfold InsideKernel.FromTheLaw.both
  simp only [mul_add,add_mul,smul_mul_assoc,mul_smul_comm,one_mul,mul_one,
    vv,trace_add,trace_smul,smul_eq_mul,vt,trace_one,Fintype.card_fin]
  norm_num
  ring

#print axioms interval
#print axioms transmission
#print axioms transverse
#print axioms preserved
#print axioms deficit
end
end InsideMetric
