import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Basic.Real.Basic

/-! R480. Symmetric factorization and the ambiguity of a joint record. -/
namespace Invariant480

section Step

variable {G : Type*} [Monoid G] (M A B Z Mt : G)

theorem symmetric (am : A*M = M*A) (az : A*Z=Z*A) (mz : M*Z=Z*Mt) :
    Z*A*Mt = M*A*Z := by
  rw [← az, mul_assoc, ← mz, ← mul_assoc, am]

theorem reverse (am : A*M = M*A) (az : A*Z=Z*A)
    (bz : B*Z=Z*B) (mz : M*Z=Z*Mt) :
    (M*A*B)*(M*A*Z) = (M*A*Z)*(B*A*Mt) := by
  calc
    _ = (M*A*B)*(Z*A*Mt) := by rw [symmetric M A Z Mt am az mz]
    _ = (M*A)*(B*Z)*A*Mt := by simp only [mul_assoc]
    _ = (M*A*Z)*(B*A*Mt) := by rw [bz]; simp only [mul_assoc]

end Step

theorem coordinates (x z : ℝ) :
    (4*x+3*z)^2+(3*x-4*z)^2=25*(x^2+z^2) := by ring

theorem separate (x z u v : ℝ)
    (a : 4*x+3*z=4*u+3*v) (b : 3*x-4*z=3*u-4*v) : x=u ∧ z=v := by
  constructor <;> linarith

theorem calibrated (s x z u v : ℝ) (h : s≠0)
    (a : 4*x+3*z=4*u+3*v) (b : s*(3*x-4*z)=s*(3*u-4*v)) : x=u ∧ z=v :=
  separate x z u v a (mul_left_cancel₀ h b)

theorem blind (x z h : ℝ) :
    4*(x+3*h)+3*(z-4*h)=4*x+3*z ∧ (0:ℝ)*(3*(x+3*h)-4*(z-4*h))=0 := by
  constructor <;> ring

theorem shared_sign (a b : ℝ) : (-a)*(-b)=a*b := by ring

theorem scaled (a b c : ℝ) (h : c≠0) : (a*c)*(b/c)=a*b := by
  rw [mul_assoc, mul_div_cancel₀ _ h]

theorem signs (a b : ℝ) (h : a^2=b^2) : a=b ∨ a= -b := by
  have z : (a-b)*(a+b)=0 := by linarith
  rcases mul_eq_zero.mp z with h1 | h1
  · left; linarith
  · right; linarith

theorem pure_pair (a b c d : ℝ) (s : a^2=c^2) (t : b^2=d^2) (r : a*b=c*d) :
    (a=c ∧ b=d) ∨ (a= -c ∧ b= -d) := by
  rcases signs a c s with h|h
  · by_cases z : c=0
    · rcases signs b d t with k|k
      · exact Or.inl ⟨h,k⟩
      · exact Or.inr ⟨by linarith,k⟩
    · rw [h] at r
      exact Or.inl ⟨h, mul_left_cancel₀ z r⟩
  · by_cases z : c=0
    · rcases signs b d t with k|k
      · exact Or.inl ⟨by linarith,k⟩
      · exact Or.inr ⟨h,k⟩
    · rw [h, neg_mul] at r
      refine Or.inr ⟨h, mul_left_cancel₀ z ?_⟩
      rw [mul_neg]
      linarith

theorem cancellation (r s c d : ℝ) :
    (r*d-s*c) + (-d)*r + c*s = 0 ∧ (-d)*c + c*d = 0 := by
  constructor <;> ring

theorem nonnegative (c d e : ℝ) (hc : 0 ≤ c) (hd : d ≤ 0) (he : 0 < e) :
    0 ≤ e ∧ 0 ≤ -d ∧ 0 ≤ c ∧ 0 < e - d + c := by
  exact ⟨he.le, by linarith, hc, by linarith⟩

theorem length : (20*19/2 : ℕ)*166=31540 := by decide

theorem circle_length :
    (20:ℕ)*(166+83+56+42+34+28+24+21+19)+10*17=9630 := by decide

end Invariant480

#print axioms Invariant480.symmetric
#print axioms Invariant480.reverse
#print axioms Invariant480.coordinates
#print axioms Invariant480.separate
#print axioms Invariant480.calibrated
#print axioms Invariant480.blind
#print axioms Invariant480.shared_sign
#print axioms Invariant480.scaled
#print axioms Invariant480.signs
#print axioms Invariant480.pure_pair
#print axioms Invariant480.cancellation
#print axioms Invariant480.nonnegative
#print axioms Invariant480.length
#print axioms Invariant480.circle_length
