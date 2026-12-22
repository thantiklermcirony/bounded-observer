import Mathlib

/-! Ring part of the three-reading test. The factors of 2 avoid divisibility assumptions.
    F represents a state on the real span used below. Positivity is local to the two tests. -/
namespace Echo
variable {R : Type*} [Ring R]

def pair (A C : R) := A*C + C*A
def insert (A B C : R) := pair A (C+B*C*B)

theorem antiReturn (A C : R) (hA : A*A=1) (hC : C*C=1) :
    (A+C)*(A+C) = 2 + pair A C := by
  unfold pair
  calc
    _ = A*A + C*C + (A*C+C*A) := by noncomm_ring
    _ = _ := by rw [hA,hC,one_add_one_eq_two]

theorem echoSquare (A B : R) (hA : A*A=1) (hB : B*B=1) :
    insert A B (-A) = -(pair A B * pair A B) := by
  unfold insert pair
  calc
    _ = -(A*B*A*B + A*A + A*A + B*A*B*A) := by noncomm_ring
    _ = -(A*B*A*B + A*(B*B)*A + B*(A*A)*B + B*A*B*A) := by
      rw [hB, hA, mul_one, mul_one, hA, hB]
    _ = _ := by noncomm_ring

theorem twoTests (A B C : R) (hA : A*A=1) (hB : B*B=1) (hC : C*C=1)
    (F : R →+ ℝ) (unitF : F 1 = 1)
    (f1 : F ((A+C)*(A+C)) = 0 → A+C=0)
    (f2 : F (pair A B * pair A B) = 0 → pair A B=0) :
    F (pair A C) = -2 ∧ F (insert A B C) = 0 ↔ C = -A ∧ A*B = -(B*A) := by
  have ft : F (2:R) = 2 := by
    rw [show (2:R) = 1+1 by norm_num, map_add, unitF]; norm_num
  constructor
  · rintro ⟨u,v⟩
    have eq : C = -A := by
      apply eq_neg_of_add_eq_zero_left
      rw [add_comm]
      apply f1
      rw [antiReturn A C hA hC, map_add, ft, u]
      norm_num
    rw [eq, echoSquare A B hA hB, map_neg, neg_eq_zero] at v
    exact ⟨eq, eq_neg_of_add_eq_zero_left (f2 v)⟩
  · rintro ⟨rfl',p⟩
    have t : pair A B = 0 := by unfold pair; rw [p, neg_add_cancel]
    have q : pair A (-A) = -(2:R) := by
      unfold pair
      rw [mul_neg,neg_mul,hA,← neg_add,one_add_one_eq_two]
    rw [rfl',q, map_neg,ft,echoSquare A B hA hB,t,zero_mul,neg_zero,map_zero]
    exact ⟨rfl,rfl⟩

theorem errorTransfer (a ε δ signal noise : ℝ) (h : signal = -a^2 + noise)
    (hs : |signal| ≤ δ) (hn : |noise| ≤ a * Real.sqrt (2*ε)) :
    a^2 ≤ δ + a * Real.sqrt (2*ε) := by
  linarith [(abs_le.mp hs).1, (abs_le.mp hn).2]

theorem oppositeGap (A B : R) (h : A*B = -(B*A)) : B*(-A) = -((-A)*B) := by
  rw [mul_neg,neg_mul,h]; simp

theorem translate (S : R →+* R) (A B : R) (h : A*B = -(B*A)) :
    S A * S B = -(S B * S A) := by
  simpa only [map_mul,map_neg] using congrArg S h

end Echo

#print axioms Echo.antiReturn
#print axioms Echo.echoSquare
#print axioms Echo.twoTests
#print axioms Echo.errorTransfer
#print axioms Echo.oppositeGap
#print axioms Echo.translate
