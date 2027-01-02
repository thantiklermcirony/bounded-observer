import Mathlib
namespace Kernel

/- The coefficient recurrence after differentiating the transported source. -/
def sumJet (x : ℝ) : ℕ → ℝ
  | 0 => 0
  | 1 => -2*x
  | a+2 => sumJet x a + ((a:ℝ)+1)*x^a - ((a:ℝ)+3)*x^(a+2)

noncomputable def metric (a : ℕ) : ℝ := (1+(-1:ℝ)^a)/2

theorem same (a : ℕ) : metric (a+2)=metric a := by
  unfold metric
  rw [pow_add]
  norm_num

theorem telescope (x : ℝ) (a : ℕ) :
    sumJet x a = metric a - ((a:ℝ)+1)*x^a := by
  induction a using Nat.twoStepInduction with
  | zero => norm_num [metric, sumJet]
  | one => norm_num [metric, sumJet]
  | more a ih _ =>
    rw [sumJet,ih,same]
    push_cast
    ring

theorem cancel (a : ℕ) : (-1:ℝ)^a * metric a = metric a := by
  have h : (-1:ℝ)^a * (-1:ℝ)^a = 1 := by rw [← mul_pow];norm_num
  unfold metric
  linear_combination h/2

theorem response (x w q : ℝ) (a : ℕ) :
    w*q*metric a - (-1:ℝ)^a*w*q*sumJet x a =
    (-1:ℝ)^a*((a:ℝ)+1)*q*w*x^a := by
  rw [telescope]
  linear_combination -w*q*cancel a

theorem mixed (q x y : ℝ) :
    (q*y-2*q*x*y*x)+2*q*y*x^2=q*y := by ring

theorem span4 (x y : ℝ) :
    (x^2-y^2)*x^2+(x*y)*(x*y)=x^4 ∧
    (x*y)*x^2=x^3*y ∧ (x*y)*(x*y)=x^2*y^2 ∧
    (x*y)*y^2=x*y^3 ∧ (y^2-x^2)*y^2+(x*y)*(x*y)=y^4 := by
  refine ⟨?_,?_,?_,?_,?_⟩ <;> ring

theorem span3 (x y : ℝ) :
    (x^2-y^2)*x+(x*y)*y=x^3 ∧ (x*y)*x=x^2*y ∧
    (x*y)*y=x*y^2 ∧ (y^2-x^2)*y+(x*y)*x=y^3 := by
  refine ⟨?_,?_,?_,?_⟩ <;> ring

theorem isolation {a N d m : ℕ} (small : m ≤ a+1)
    (gap : (a+1)*d < N-a) : m*d < N-a :=
  lt_of_le_of_lt (Nat.mul_le_mul_right _ small) gap

theorem onlyOne {N a b q : ℕ} (ok : a < N)
    (weight : 1+b+q ≤ a+1) (degree : N-b ≤ N-a) :
    b=a ∧ q=0 := by omega

theorem count (d : ℕ) (h : 5 ≤ d) : 2*d-4-(d-4) = d := by omega

end Kernel
#print axioms Kernel.same
#print axioms Kernel.telescope
#print axioms Kernel.cancel
#print axioms Kernel.response
#print axioms Kernel.mixed
#print axioms Kernel.span4
#print axioms Kernel.span3
#print axioms Kernel.isolation
#print axioms Kernel.onlyOne
#print axioms Kernel.count
