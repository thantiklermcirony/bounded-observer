import Mathlib

/- Harmonic reach of a degree jet and scalar arithmetic for its launch.
   The supplied paper explains why the evolution has this support. -/
namespace TiltedPower

inductive Path : ℤ → ℤ → Prop where
  | launch (a m : ℤ) (h : -a-2 ≤ m) (g : m ≤ a+2) (p : (a-m)%2 = 0) : Path a m
  | step {a m : ℤ} (b j : ℤ) (prev : Path a m)
      (h : -b ≤ j) (g : j ≤ b) (p : (b-j)%2 = 0) : Path (a+b) (m+j)

theorem classRule {a m : ℤ} (p : Path a m) :
    -a-2 ≤ m ∧ m ≤ a+2 ∧ (a-m)%2 = 0 := by
  induction p with
  | launch => omega
  | step => omega

theorem scalarRule {a j : ℤ} (p : Path a (2*j)) :
    2*|j|-2 ≤ a ∧ a%2 = 0 := by
  have h := classRule p
  rw [abs_eq_max_neg]
  cases le_total j (-j) with
  | inl t => rw [max_eq_right t]; omega
  | inr t => rw [max_eq_left t]; omega

theorem excisedPath {a b m l K : ℤ} (p : Path a l)
    (outside : K < |l|) (ret : |m-l| ≤ b) : 2*K-|m| ≤ a+b := by
  have h := classRule p
  have g := abs_le.mp ret
  have v := abs_le.mp (le_refl |m|)
  rw [lt_abs] at outside
  omega

theorem firstRow (x : ℝ) :
    x - (x/3)/6 = 17/18*x := by ring

theorem schurFirst :
    (17:ℝ)/18 + 1/12/2 = 71/72 := by norm_num

theorem conformal (z t : ℝ) :
    (1-z)^2+4*z*t = 1-2*z*(1-2*t)+z^2 := by ring

theorem tailStep (x : ℝ) (p : ℕ) :
    x^(p+1)*((p:ℝ)+1-p*x) =
    ((p:ℝ)+1)*x^(p+1)*(1-x)^2 + x^(p+2)*((p:ℝ)+2-(p+1)*x) := by
  rw [show p+2 = p+1+1 by omega, pow_succ x (p+1)]
  ring

end TiltedPower

#print axioms TiltedPower.classRule
#print axioms TiltedPower.scalarRule
#print axioms TiltedPower.excisedPath
#print axioms TiltedPower.firstRow
#print axioms TiltedPower.schurFirst
#print axioms TiltedPower.conformal
#print axioms TiltedPower.tailStep
