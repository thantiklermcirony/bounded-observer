import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith

/-! Daniel John Murray · Bounded Observer R398 · 30 December 2026
Algebra for the phase comparison and the score bound. -/
namespace Challenge398

variable {R : Type*} [Ring R] {A V X D E : R}

theorem phaseAnti (hav : A*V = V*A) (hv : V*V = 1)
    (hc : V*(A*X+X*A) = (A*X+X*A)*V) :
    A*(V*X*V-X)+(V*X*V-X)*A = 0 := by
  calc
    _ = (A*V)*X*V + V*X*(V*A) - (A*X+X*A) := by noncomm_ring
    _ = (V*A)*X*V + V*X*(V*A) - (A*X+X*A) := by rw [hav]
    _ = (V*A)*X*V + V*X*(A*V) - (A*X+X*A) := by rw [hav]
    _ = V*(A*X+X*A)*V - (A*X+X*A) := by noncomm_ring
    _ = (A*X+X*A)*(V*V) - (A*X+X*A) := by rw [hc, mul_assoc]
    _ = 0 := by rw [hv, mul_one, sub_self]

theorem phaseSquare (hx : X*X = 1) (hv : V*V = 1) :
    V*X*V*(V*X*V) = 1 := by
  calc
    _ = V*(X*(V*V)*X)*V := by noncomm_ring
    _ = 1 := by rw [hv, mul_one, hx, mul_one, hv]

theorem sumOfSquares (h₁ : (E+D)*(E+D) = 1) (h₂ : (E-D)*(E-D) = 1) :
    E*E + D*D + (E*E + D*D) = 1+1 := by
  calc
    _ = (E+D)*(E+D)+(E-D)*(E-D) := by noncomm_ring
    _ = _ := by rw [h₁,h₂]

variable [Algebra ℝ R]

theorem halfAnti (h : A*X+X*A = 0) (a : ℝ) :
    A*(a • X) + (a • X)*A = 0 := by
  rw [mul_smul_comm, smul_mul_assoc, ← smul_add, h, smul_zero]

theorem comboSquare (ha : A*A = 1) (hd : A*D+D*A = 0) (u v : ℝ) :
    (u • A + v • D)*(u • A + v • D) =
      (u*u) • (1 : R) + (v*v) • (D*D) := by
  have hm : (u • A)*(v • D) + (v • D)*(u • A) = 0 := by
    rw [smul_mul_assoc, mul_smul_comm, smul_mul_assoc v, mul_smul_comm u,
      smul_comm v u, ← smul_add, ← smul_add, hd, smul_zero, smul_zero]
  calc
    _ = (u • A)*(u • A) + (v • D)*(v • D) +
      ((u • A)*(v • D) + (v • D)*(u • A)) := by rw [add_mul, mul_add, mul_add]; abel
    _ = _ := by
      rw [hm, add_zero, smul_mul_assoc, mul_smul_comm, smul_smul, ha,
        smul_mul_assoc, mul_smul_comm, smul_smul]

theorem contrastBound (f : R →ₗ[ℝ] ℝ) (unit : f 1 = 1)
    (h₁ : (E+D)*(E+D) = 1) (h₂ : (E-D)*(E-D) = 1)
    (pos : 0 ≤ f (E*E)) : f (D*D) ≤ 1 := by
  have h := congrArg f (sumOfSquares h₁ h₂)
  simp only [map_add, unit] at h
  linarith

theorem disk (f : R →ₗ[ℝ] ℝ) (unit : f 1 = 1)
    (ha : A*A = 1) (hd : A*D+D*A = 0) (bound : f (D*D) ≤ 1)
    (variance : ∀ u v : ℝ, (f (u • A + v • D))^2 ≤
      f ((u • A + v • D)*(u • A + v • D))) :
    (f A)^2 + (f D)^2 ≤ 1 := by
  have h := variance (f A) (f D)
  rw [comboSquare ha hd] at h
  simp only [map_add, map_smul, smul_eq_mul, unit, mul_one] at h
  have hle : ((f A)^2+(f D)^2)^2 ≤ (f A)^2+(f D)^2 := by
    simp only [sq] at h ⊢
    exact h.trans (add_le_add le_rfl (mul_le_of_le_one_right (mul_self_nonneg _) bound))
  nlinarith [sq_nonneg ((f A)^2+(f D)^2-1)]

theorem score (p q : ℝ) (h : (2*p-1)^2+(2*q-1)^2 ≤ 1) :
    (p+q)/2 ≤ (2+Real.sqrt 2)/4 := by
  have hsq : ((2*p-1)+(2*q-1))^2 ≤ 2 := by
    nlinarith [sq_nonneg ((2*p-1)-(2*q-1))]
  have ht : (2*p-1)+(2*q-1) ≤ Real.sqrt 2 := by
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2), Real.sqrt_nonneg 2]
  linarith

theorem perfectBlank (q : ℝ) (h : (2*(1:ℝ)-1)^2+(2*q-1)^2 ≤ 1) :
    q = 1/2 := by
  nlinarith

theorem scoreWithError (q : ℝ) (h : q ≤ (2+Real.sqrt 2)/4+1/50) :
    q ≤ 7/8 := by
  have ht : Real.sqrt 2 ≤ 71/50 := by
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  linarith

theorem allSuccess (s : ℕ → ℝ) (q : ℝ) (hq : 0 ≤ q)
    (start : s 0 = 1) (step : ∀ n, s (n+1) ≤ s n*q) (n : ℕ) :
    s n ≤ q^n := by
  induction n with
  | zero => rw [start, pow_zero]
  | succ n ih =>
    rw [pow_succ]
    exact (step n).trans (mul_le_mul_of_nonneg_right ih hq)

theorem sample52 (s : ℕ → ℝ) (start : s 0 = 1)
    (step : ∀ n, s (n+1) ≤ s n*(7/8)) :
    s 52 < 1/1000 := by
  exact lt_of_le_of_lt (allSuccess s (7/8) (by norm_num) start step 52) (by norm_num)

end Challenge398

#print axioms Challenge398.phaseAnti
#print axioms Challenge398.phaseSquare
#print axioms Challenge398.sumOfSquares
#print axioms Challenge398.halfAnti
#print axioms Challenge398.comboSquare
#print axioms Challenge398.contrastBound
#print axioms Challenge398.disk
#print axioms Challenge398.score
#print axioms Challenge398.perfectBlank
#print axioms Challenge398.scoreWithError
#print axioms Challenge398.allSuccess
#print axioms Challenge398.sample52
