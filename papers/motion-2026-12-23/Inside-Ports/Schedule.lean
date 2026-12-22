import Motion
namespace Schedule
open Real

theorem irrational_factor {x : ℝ} (hx : Irrational x) (a b : ℤ)
    (e : (b:ℝ)*x = a) : b=0 := by
  by_contra h
  apply hx.ne_rational a b
  rw [eq_div_iff (by exact_mod_cast h),mul_comm,e]

theorem schedule : Motion.Independent 1 (√2/4) (√3/4) := by
  intro i j k e
  have h3 : Irrational (√3) := by simpa using Nat.prime_three.irrational_sqrt
  have h6 : Irrational (√6) := by
    rw [irrational_sqrt_ofNat_iff]
    rintro ⟨t,ht⟩
    rcases le_or_gt t 2 with h|h
    · nlinarith
    · have h3' : 3 ≤ t := by omega
      nlinarith
  have a : (j:ℝ)*√2 + k*√3 = -4*i := by linarith
  have b : ((2*j*k:ℤ):ℝ)*√6 = ((16*i^2-2*j^2-3*k^2:ℤ):ℝ) := by
    rw [show (6:ℝ) = 2*3 by norm_num,Real.sqrt_mul (by norm_num)]
    have c := congrArg (fun t : ℝ => t^2) a
    change ((j:ℝ)*√2+k*√3)^2 = (-4*i:ℝ)^2 at c
    rw [add_sq,mul_pow,mul_pow (k:ℝ),Real.sq_sqrt (by norm_num),Real.sq_sqrt (by norm_num)] at c
    push_cast
    linear_combination c
  have d := irrational_factor h6 _ _ b
  rcases mul_eq_zero.mp d with s|s
  · have j0 : j=0 := (mul_eq_zero.mp s).resolve_left (by decide)
    have k0 := irrational_factor h3 (-4*i) k (by push_cast;simpa [j0] using a)
    rw [j0,k0] at e
    simp only [Int.cast_zero,zero_mul,add_zero,mul_one,Int.cast_eq_zero] at e
    exact ⟨e,j0,k0⟩
  · have j0 := irrational_factor irrational_sqrt_two (-4*i) j (by push_cast;simpa [s] using a)
    rw [j0,s] at e
    simp only [Int.cast_zero,zero_mul,add_zero,mul_one,Int.cast_eq_zero] at e
    exact ⟨e,j0,s⟩

theorem law {I : Type} [Fintype I] (p f : I → ℝ) (o : I) :
    (Motion.Pass p f o 1 ∧ Motion.Pass p f o (√2/4) ∧ Motion.Pass p f o (√3/4)) ↔
    ∃ s : ℝ, ∀ i, f i-f o = s*(log (p i)-log (p o)) :=
  Motion.exact p f o _ _ _ schedule

end Schedule
#print axioms Schedule.irrational_factor
#print axioms Schedule.schedule
#print axioms Schedule.law
