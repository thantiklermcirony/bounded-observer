import Mathlib

namespace BO101.Choice
noncomputable section

def minor (k Y q a b c : ℝ) :=
    (Y * (k*(k+1)+a))*(Y*q^2*((k-1)*(k+2)+c))
     - (Y*q*(k*(k+2)+b))*(Y*q*((k-1)*(k+1)+b))

def shift (A B r : ℝ) := (7/32)*r^2+B*r+A

theorem two_cuts (k Y q A B : ℝ) :
    minor (k+1) Y q (shift A B 1) (shift A B 2) (shift A B 3) -
    minor k Y q (shift A B 1) (shift A B 2) (shift A B 3) =
    (7/8)*(k+1)*Y^2*q^2 := by
  unfold minor shift
  ring

theorem stops (k Y q A B : ℝ) (pos : 0 ≤ k) (edge : Y ≠ 0)
    (h : minor k Y q (shift A B 1) (shift A B 2) (shift A B 3) = 0)
    (j : minor (k+1) Y q (shift A B 1) (shift A B 2) (shift A B 3) = 0) :
    q=0 := by
  have t := two_cuts k Y q A B
  rw [h,j,sub_self] at t
  by_contra a
  have p : 0 < (7/8:ℝ)*(k+1)*Y^2*q^2 := by positivity
  linarith

theorem precision (k Y q A B ε : ℝ)
    (h : |minor k Y q (shift A B 1) (shift A B 2) (shift A B 3)| ≤ ε)
    (j : |minor (k+1) Y q (shift A B 1) (shift A B 2) (shift A B 3)| ≤ ε) :
    7*(k+1)*Y^2*q^2 ≤ 16*ε := by
  linarith [(abs_le.mp h).1,(abs_le.mp j).2,two_cuts k Y q A B]

theorem rival (k Y q : ℝ) : minor k Y q 0 0 0=0 := by
  unfold minor
  ring

theorem clock (s p V δ B ρ : ℝ) (h : 2*s*V = -(δ*p))
    (a : B=ρ*δ^2/4) :
    ρ*s^2*V^2=B*p^2 := by
  rw [a]
  have e := congrArg (fun t : ℝ => t^2) h
  linear_combination (ρ/4)*e

#print axioms two_cuts
#print axioms stops
#print axioms precision
#print axioms rival
#print axioms clock
end
end BO101.Choice
