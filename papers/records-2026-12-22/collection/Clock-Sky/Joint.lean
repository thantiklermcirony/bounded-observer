import Mathlib
namespace Joint
variable {E : Type*} [AddCommGroup E] [Module ℝ E]
-- No scalar potential is needed here. Independent calibrations give proportional turns.
theorem rectangle (q00 q10 q01 q11 A B : E) (a₀ a₁ b₀ b₁ : ℝ)
    (x : q10 - q00 = a₀ • A) (y : q11 - q01 = a₁ • A)
    (z : q01 - q00 = b₀ • B) (w : q11 - q10 = b₁ • B) :
    (a₁-a₀) • A = (b₁-b₀) • B := by
  rw [sub_smul, sub_smul, ← x, ← y, ← z, ← w]
  abel

theorem shared (A B : E) (d : ℝ) (hn : d ≠ 0) (h : d • A = d • B) :
    A = B := by
  have he := congrArg (fun t : E => d⁻¹ • t) h
  simpa [smul_smul,hn] using he

theorem finitePhase (x A B : E) (c s : ℝ)
    (h : c • x + s • A = c • x + s • B) (hn : s ≠ 0) : A = B :=
  shared A B s hn (add_left_cancel h)

theorem absoluteLaw (a b : ℝ) (h : |a| = |b|) : a = b ∨ a = -b :=
  by
    have hsq : a^2 = b^2 := by
      calc
        a^2 = |a|^2 := (sq_abs a).symm
        _ = |b|^2 := by rw [h]
        _ = b^2 := sq_abs b
    have hm : (a-b)*(a+b) = 0 := by nlinarith
    rcases mul_eq_zero.mp hm with e | e
    · left; linarith
    · right; linarith

theorem mismatch (s p δ : ℝ) (hs : s ≠ 0)
    (h : 4*s^2*p ≤ (4*δ)^2) : p ≤ 4*δ^2/s^2 := by
  apply (le_div_iff₀ (sq_pos_of_ne_zero hs)).mpr
  nlinarith

theorem blind (c : ℝ) (A B x : E) :
    c • x + (0:ℝ) • A = c • x + (0:ℝ) • B := by simp

theorem offset (a b r k : ℝ) :
    k*(r+a+b-r)^2-k*(r+a-r)^2-k*(r+b-r)^2+k*(r-r)^2 = 2*k*a*b := by ring

theorem fourRead (a b c d : ℝ) :
    (d-c)-(b-a) = (d-b)-(c-a) := by ring

theorem grouped (u v w p q : ℝ) :
    (w - v)*q - (v-u)*p = p*u - (p+q)*v + q*w := by ring

theorem squareForce (a b c d : ℝ) (ha : a > 0) (hb : b > 0) (hc : c > 0)
    (hac : a < c) (h : b^2 - a^2 = c^2 - b^2)
    (hd : d = a + c - 2*b) : d < 0 := by
  have hh : (a+c)^2 < (2*b)^2 := by nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr (ne_of_lt hac))]
  nlinarith

theorem inverseRate (r H : ℝ) (h : (3*H)*r = 1) :
    (3*H)^2*r^2 = 1 := by rw [← mul_pow,h,one_pow]

#print axioms rectangle
#print axioms shared
#print axioms finitePhase
#print axioms absoluteLaw
#print axioms mismatch
#print axioms blind
#print axioms offset
#print axioms fourRead
#print axioms grouped
#print axioms squareForce
#print axioms inverseRate
end Joint
