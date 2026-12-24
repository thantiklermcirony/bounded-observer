import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Blind
noncomputable section

-- Scalars after the energy-shift reduction. X is the shared allocation.
theorem load (x y z w : ℝ) (mass : x^2+y^2+z^2+w^2=1) :
    (x*z+y*w)^2 ≤ (x^2+w^2)*(1-(x^2+w^2)) := by
  have h : (x*z+y*w)^2+(x*y-w*z)^2 = (x^2+w^2)*(y^2+z^2) := by ring
  rw [show 1-(x^2+w^2)=y^2+z^2 by linarith only [mass]]
  linarith only [h,sq_nonneg (x*y-w*z)]

theorem twoEnds (x w a b : ℝ) :
    (a*x+b*w)^2 ≤ (a^2+b^2)*(x^2+w^2) := by
  nlinarith only [sq_nonneg (a*w-b*x)]

theorem gap (X L q d : ℝ) (h0 : 0 ≤ X) (first : 2*q^2 ≤ X*(1-X))
    (second : 8*q^2 ≤ L*X) (r : 1/2 < (4-d)/5)
    (limitR : (4-d)/5 < 1) (h : ((4-d)/5)*(1-(4-d)/5)<2*q^2) : d < L-X := by
  have less : X < (4-d)/5 := by
    by_contra! bad
    nlinarith only [h, first, mul_nonneg (sub_nonneg.mpr bad)
      (show 0 ≤ X+(4-d)/5-1 by linarith only [r,bad])]
  have cap : 4*(1-(4-d)/5) < L := by
    by_contra! bad
    have t : 0 < L := by
      by_contra! non
      have zero : 0 < 2*q^2 := by
        have hL : 0 < (4-d)/5 := by linarith only [r]
        linarith only [h, mul_pos hL (sub_pos.mpr limitR)]
      linarith only [zero, second, mul_nonpos_of_nonpos_of_nonneg non h0]
    nlinarith only [second,h,mul_lt_mul_of_pos_left less t,
      mul_le_mul_of_nonneg_right bad (show 0 ≤ (4-d)/5 by linarith only [r])]
  linarith only [cap,less]

theorem squareSupport (a x r r' : ℝ) (h : 0 < r) (hr : 16*r*r'=1) :
    a*x/2 ≤ r*a^2+r'*x^2 := by
  apply le_of_mul_le_mul_left _ h
  linarith only [sq_nonneg (4*r*a-x),congrArg (fun t => t*x^2) hr]

theorem block (A B k x z : ℝ) (ha : 0≤A) (hb : 0≤B) (h : k^2≤4*A*B) :
    k*x*z ≤ A*x^2+B*z^2 := by
  have cap := mul_le_mul_of_nonneg_right h (sq_nonneg (x*z))
  have pos : 0 ≤ A*x^2+B*z^2 :=
    add_nonneg (mul_nonneg ha (sq_nonneg _)) (mul_nonneg hb (sq_nonneg _))
  by_contra! bad
  linarith only [cap,sq_nonneg (A*x^2-B*z^2),
    mul_pos (sub_pos.mpr bad) (show 0 < k*x*z+(A*x^2+B*z^2) by linarith only [pos,bad])]

theorem returnGap (A B x y w b : ℝ) (hb : x^2+y^2=b^2) :
    (A^2+y^2)-(w^2+b^2-B^2)=(A^2+B^2)-(x^2+w^2) := by
  linarith only [hb]

theorem diagonal (L V J K P : ℝ) :
    (P*(L-K)+(1-P)*(J-V))/2 =
      (J-K)/2+(L-V-J+K)/4+(P-1/2)*((L+V)/2-(J+K)/2) := by ring

theorem traceFactor (L V J K P Q : ℝ) :
    ((P*(L+K)+(1-P)*(J+V))-(Q*(L+K)+(1-Q)*(J+V)))/4 =
    (P-Q)*((L-V-J+K)/4) := by ring

theorem impossible (C U M p q : ℝ)
    (c : 0 ≤ C) (h : C ≤ U) (ok : 0 ≤ (1-p)^2-M^2)
    (required : 2*q^2*(1-2*p) ≤ C^2*((1-p)^2-M^2))
    (bad : U^2*((1-p)^2-M^2) < 2*q^2*(1-2*p)) : False := by
  have hi := (sq_le_sq₀ c (c.trans h)).mpr h
  exact (not_lt.mpr (required.trans (mul_le_mul_of_nonneg_right hi ok))) bad

theorem readout (delta h d t : ℝ)
    (gd : d < delta) (gh : t < h) (pos : 0 < d) (lo : 0 ≤ t) :
    d*t < delta*h := by
  calc d*t < d*h := mul_lt_mul_of_pos_left gh pos
       _ < delta*h := mul_lt_mul_of_pos_right gd (lt_of_le_of_lt lo gh)

theorem rival (j t u : ℝ) (p : 0 < u) (eq : t^2=(1-u^2)*(1-j^2/u^2)) :
    (1+j)^2-t^2=(u+j/u)^2 ∧ (1-j)^2-t^2=(u-j/u)^2 := by
  rw [eq]
  constructor <;> field_simp <;> ring

end
end Blind

#print axioms Blind.load
#print axioms Blind.twoEnds
#print axioms Blind.gap
#print axioms Blind.squareSupport
#print axioms Blind.block
#print axioms Blind.returnGap
#print axioms Blind.diagonal
#print axioms Blind.traceFactor
#print axioms Blind.impossible
#print axioms Blind.readout
#print axioms Blind.rival
