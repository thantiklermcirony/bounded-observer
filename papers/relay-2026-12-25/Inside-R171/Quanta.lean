import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

noncomputable section
namespace Quanta

def power (n : ℕ) : ℝ := (-1/3:ℝ)^n + 2*(2/3:ℝ)^n

theorem charges : power 1 = 1 ∧ power 2 = 1 ∧ power 3 = 5/9 := by
  norm_num [power]

theorem gap (n : ℕ) (h : 3 ≤ n) : power n ≤ 5/9 := by
  by_cases h3 : n = 3
  · rw [h3];exact charges.2.2.le
  have hn : 4 ≤ n := by omega
  have a : (-1/3:ℝ)^n ≤ (1/3:ℝ)^4 := by
    refine (le_abs_self _).trans ?_
    rw [abs_pow,abs_of_neg (by norm_num : (-1/3:ℝ)<0)]
    rw [show -(-1/3:ℝ)=1/3 by norm_num]
    exact pow_le_pow_of_le_one (show (0:ℝ) ≤ 1/3 by norm_num) (by norm_num) hn
  have b : (2/3:ℝ)^n ≤ (2/3:ℝ)^4 :=
    pow_le_pow_of_le_one (by norm_num) (by norm_num) hn
  unfold power
  linarith

theorem residual (n : ℕ) (h : 3 ≤ n) (a d : ℝ)
    (test : |a - power n * a| ≤ d) : |a| ≤ 9/4*d := by
  rw [← one_sub_mul,abs_mul,abs_of_pos (by linarith [gap n h] : 0 < 1-power n)] at test
  nlinarith [mul_le_mul_of_nonneg_right (gap n h) (abs_nonneg a)]

theorem quadratic (n : ℕ) (h : 3 ≤ n) (a : ℝ)
    (test : a = power n * a) : a = 0 := by
  have b := residual n h a 0 (by rw [← test]; norm_num)
  exact abs_nonpos_iff.mp (by linarith)

theorem rotor_phase (m l : ℤ) :
    ∃ k : ℤ, (2*m+l)^2 = l + 2*k := by
  have h : 2 ∣ l*(l-1) := by
    rcases Int.even_or_odd l with ⟨a,ha⟩|⟨a,ha⟩
    · exact ⟨a*(l-1),by rw [ha];ring⟩
    · exact ⟨a*l,by rw [ha];ring⟩
  obtain ⟨u,hu⟩ := h
  exact ⟨2*m^2+2*m*l+u,by linarith⟩

theorem mirror (x y z : ℝ) :
    let a := (-x+2*y+2*z)/3
    let b := (2*x-y+2*z)/3
    let c := (2*x+2*y-z)/3
    a+b+c=x+y+z ∧ a^2+b^2+c^2=x^2+y^2+z^2 ∧
      (-a+2*b+2*c)/3=x ∧ (2*a-b+2*c)/3=y ∧ (2*a+2*b-c)/3=z := by
  dsimp only
  constructor
  · ring
  constructor
  · ring
  exact ⟨by ring,by ring,by ring⟩

end Quanta
#print axioms Quanta.charges
#print axioms Quanta.gap
#print axioms Quanta.residual
#print axioms Quanta.quadratic
#print axioms Quanta.rotor_phase
#print axioms Quanta.mirror
