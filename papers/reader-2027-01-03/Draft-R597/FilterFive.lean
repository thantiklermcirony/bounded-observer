import Mathlib

namespace FilterFive
open Polynomial

noncomputable def p (z : ℂ) := 1-z^50+z^100-z^150+z^200

theorem signal : p 1=1 := by norm_num [p]

theorem factor (z : ℂ) : p z*(1+z^50)=1+z^250 := by unfold p; ring

theorem order (z : ℂ) (h : IsPrimitiveRoot z 500) : z^250 = -1 := by
  have a : z^250 ≠ 1 := fun u => (by norm_num : ¬500 ∣ (250:ℕ)) (h.dvd_of_pow_eq_one _ u)
  have b : z^250*z^250=1 := by rw [← pow_add];exact h.pow_eq_one
  have c : (z^250-1)*(z^250+1)=0 := by linear_combination b
  exact eq_neg_of_add_eq_zero_left ((mul_eq_zero.mp c).resolve_left (sub_ne_zero.mpr a))

theorem rejects (z : ℂ) (h : IsPrimitiveRoot z 500) : p z=0 := by
  have k : 1+z^50 ≠ 0 := by
    intro a
    have b : z^50 = -1 := eq_neg_of_add_eq_zero_left (by rw [add_comm]; exact a)
    have c : z^100 = 1 := by rw [show 100=50+50 from rfl,pow_add,b];norm_num
    exact (by norm_num : ¬500 ∣ (100:ℕ)) (h.dvd_of_pow_eq_one _ c)
  exact (mul_eq_zero.mp (show p z*(1+z^50)=0 by rw [factor,order z h];ring)).resolve_right k

theorem phi : Nat.totient 500 = 200 := by
  rw [show 500=2^(1+1)*5^(2+1) from rfl,
      Nat.totient_mul (by decide), Nat.totient_prime_pow_succ (by decide),
      Nat.totient_prime_pow_succ (by decide)]
  norm_num

theorem span (z : ℂ) (h : IsPrimitiveRoot z 500) (f : ℚ[X])
    (hf : f ≠ 0) (hz : aeval z f = 0) : 200 ≤ f.natDegree := by
  have m : minpoly ℚ z ∣ f := minpoly.dvd ℚ z hz
  rw [← cyclotomic_eq_minpoly_rat h (by norm_num)] at m
  have u := Polynomial.natDegree_le_of_dvd m hf
  rw [natDegree_cyclotomic,phi] at u
  exact u

theorem smallest (z : ℂ) (h : IsPrimitiveRoot z 500) (f : ℚ[X])
    (hs : f.eval 1=1) (hz : aeval z f = 0) : 200 ≤ f.natDegree := by
  apply span z h f _ hz
  intro b
  simp [b] at hs

theorem passband (z : ℂ) (hu : ‖1+z^250‖ ≤ 1571/1000000)
    (hd : 19/10 ≤ ‖1+z^50‖) : ‖p z‖ < 83/100000 := by
  rw [← factor, norm_mul] at hu
  nlinarith [mul_le_mul_of_nonneg_left hd (norm_nonneg (p z))]

theorem signCode (x : ℝ) : x-x+x-x+x=x ∧ x^2+(-x)^2+x^2+(-x)^2+x^2=5*x^2 := by
  constructor <;> ring

end FilterFive

#print axioms FilterFive.signal
#print axioms FilterFive.factor
#print axioms FilterFive.order
#print axioms FilterFive.rejects
#print axioms FilterFive.phi
#print axioms FilterFive.span
#print axioms FilterFive.smallest
#print axioms FilterFive.passband
#print axioms FilterFive.signCode
