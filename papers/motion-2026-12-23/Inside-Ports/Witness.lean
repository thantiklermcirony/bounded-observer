import Mathlib
namespace Witness
open Real

theorem chord (x : ℝ) (h : |x| ≤ 1/2) : 4*x^2 ≤ sin (π*x)^2 := by
  have g := mul_abs_le_abs_sin (x:=π*x) (by
    rw [abs_mul,abs_of_pos pi_pos]
    linarith [mul_le_mul_of_nonneg_left h pi_pos.le])
  rw [abs_mul,abs_of_pos pi_pos,← mul_assoc,div_mul_cancel₀ _ pi_pos.ne'] at g
  have m := pow_le_pow_left₀ (by positivity) g 2
  rw [mul_pow,sq_abs,sq_abs] at m
  norm_num at m
  exact m

theorem nearest (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ 3/2) :
    4*x^2 ≤ sin (π*x)^2 ∨ 4*(x-1)^2 ≤ sin (π*x)^2 := by
  rcases le_or_gt x (1/2) with h|h
  · exact Or.inl (chord x (by rwa [abs_of_nonneg lo]))
  · right
    have t := chord (x-1) (by rw [abs_le];constructor <;> linarith)
    rwa [mul_sub,mul_one,sin_sub_pi,neg_sq] at t

theorem certificate (q a b : ℝ) (h : 0 ≤ q) (u : q ≤ 3/2)
    (a0 : 35*q/100 ≤ a) (a1 : a ≤ 36*q/100)
    (b0 : 43*q/100 ≤ b) (b1 : b ≤ 44*q/100) :
    q^2 ≤ sin (π*q)^2 + sin (π*a)^2 + sin (π*b)^2 := by
  rcases nearest q h u with hq|hq
  · nlinarith [sq_nonneg (sin (π*a)),sq_nonneg (sin (π*b))]
  rcases nearest a (by linarith) (by linarith) with ha|ha <;>
      rcases nearest b (by linarith) (by linarith) with hb|hb
  · nlinarith [sq_nonneg (q-1)]
  · nlinarith [sq_nonneg (q+b-2),sq_nonneg (q-b),sq_nonneg (q-1)]
  · nlinarith [sq_nonneg (q+a-2),sq_nonneg (q-a),sq_nonneg (q-1)]
  · linarith only [ha,hb,hq,sq_nonneg (q-1-q/3),sq_nonneg (a-1+23*q/75),
      sq_nonneg (b-1+17*q/75),sq_nonneg q,mul_le_mul_of_nonneg_left u h,
      mul_le_mul_of_nonneg_left a1 h,mul_le_mul_of_nonneg_left b1 h]

theorem parity (u v : ℝ) (cancel : u-v = -(1/2)) :
    3/64 ≤ (3*u^2 + v^2)/4 := by
  rw [show v=u+1/2 by linarith]
  nlinarith [sq_nonneg (u+1/8)]

theorem trial (a b c v : ℝ) (large : 3/64 ≤ v) (loss : 4*v ≤ a+b+c) :
    1/16 ≤ (a+b+c)/3 := by linarith
end Witness
#print axioms Witness.chord
#print axioms Witness.nearest
#print axioms Witness.certificate
#print axioms Witness.parity
#print axioms Witness.trial
