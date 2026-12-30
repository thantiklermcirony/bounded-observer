import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace Rays419
open Complex

/-- Seven signed slopes, with weights for evaluation at I. -/
noncomputable def pick (p : ℂ → ℂ) : ℂ :=
  (25/2) * p 0 + (25/18) * ((1-I)*p 1 + (1+I)*p (-1))
    + ((-1+2*I)*p 2 + (-1-2*I)*p (-2))/36
    + ((-64+32*I)*p (1/2) + (-64-32*I)*p (-1/2))/9

theorem interpolate (a b c d e f h : ℂ) (p : ℂ → ℂ)
    (hp : ∀ t, p t = a+b*t+c*t^2+d*t^3+e*t^4+f*t^5+h*t^6) :
    pick p = p I := by
  unfold pick
  simp only [hp, show I^6 = -1 by rw [show (6:ℕ)=2*3 by decide, pow_mul, I_sq]; ring,
    show I^5 = I by rw [show (5:ℕ)=2*2+1 by decide, pow_succ, pow_mul, I_sq]; ring,
    show I^4 = 1 by rw [show (4:ℕ)=2*2 by decide, pow_mul, I_sq]; ring,
    show I^3 = -I by rw [show (3:ℕ)=2+1 by decide, pow_succ, I_sq]; ring, I_sq]
  ring

def two (h n d : ℂ) := 2 * (h^2-d*n)
def four (g h n q r d : ℂ) :=
  d*(2*d*r-8*h*q+6*n^2)-4*g*(d^2*q-3*d*h*n+2*h^3)+2*g^2*(d^2*n-d*h^2)

theorem coefficient (g m n q r : ℂ) :
    2*(r-4*m*q+6*m^2*n-3*m^4-2*g*(q-3*m*n+2*m^3)+g^2*(n-m^2))
        + 6*(n-m^2)^2 = four g m n q r 1 := by
  unfold four
  ring

theorem clearing (g h n q r d : ℂ) (hd : d ≠ 0) :
    d^2 * two (h/d) (n/d) 1 = two h n d ∧
    d^3 * four g (h/d) (n/d) (q/d) (r/d) 1 = four g h n q r d := by
  unfold two four
  constructor <;> field_simp

theorem atRoot (g h n q r : ℂ) :
    two h n (1+I^2) = 2*h^2 ∧ four g h n q r (1+I^2) = -8*g*h^3 := by
  unfold two four
  rw [I_sq]
  constructor <;> ring

theorem ratio (g h n q r : ℂ) (hg : g ≠ 0) :
    - four g h n q r (1+I^2) / (4*g*two h n (1+I^2)) = h := by
  rw [(atRoot g h n q r).1, (atRoot g h n q r).2]
  by_cases hh : h = 0
  · simp [hh]
  field_simp
  ring

theorem uniquePair (u v : ℂ) (h₂ : u^2 = v^2) (h₃ : u^3 = v^3) : u=v := by
  by_cases h : u=0
  · rw [h] at h₂ ⊢
    by_contra hne
    exact (pow_ne_zero 2 (Ne.symm hne)) (h₂.symm.trans (by norm_num))
  apply mul_left_cancel₀ (pow_ne_zero 2 h)
  calc
    _ = u^3 := by ring
    _ = v^3 := h₃
    _ = v^2*v := by ring
    _ = _ := by rw [h₂]

theorem continuityIdentity (u v : ℂ) :
    (u-v)^4 = 4*(u-v)*(u^3-v^3)-3*(u^2-v^2)^2 := by ring

end Rays419

#print axioms Rays419.interpolate
#print axioms Rays419.coefficient
#print axioms Rays419.clearing
#print axioms Rays419.atRoot
#print axioms Rays419.ratio
#print axioms Rays419.uniquePair
#print axioms Rays419.continuityIdentity
