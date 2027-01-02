import Mathlib

namespace Freedom
/- Finite jet dimensions. -/
def lower (n : ℕ) : ℤ :=
  10 * ((n+4).choose 4 : ℤ) - 4 * ((n+3).choose 4 : ℤ) - 1

def metric (n : ℕ) : ℤ :=
  10 * ((n+6).choose 4 : ℤ) - 4 * ((n+7).choose 4 : ℤ) + 10

def waves (n m : ℕ) : ℤ :=
  (m : ℤ) * (((n+4).choose 3 : ℤ) + ((n+3).choose 3 : ℤ))

def cap (n m : ℕ) : ℤ := metric n - ((n+2).choose 4 : ℤ) + waves n m

theorem four (n : ℕ) (h : 3 ≤ n) :
    24 * (n.choose 4 : ℤ) = n * ((n:ℤ)-1) * ((n:ℤ)-2) * ((n:ℤ)-3) := by
  have e := congrArg (fun t : ℕ => (t:ℤ)) (Nat.descFactorial_eq_factorial_mul_choose n 4).symm
  simp only [Nat.descFactorial_succ, Nat.descFactorial_zero, Nat.sub_zero,
    Nat.cast_mul, Nat.cast_sub (show 1 ≤ n by omega), Nat.cast_sub (show 2 ≤ n by omega),
    Nat.cast_sub h] at e
  norm_num [Nat.factorial] at e
  linear_combination e

theorem three (n : ℕ) (h : 2 ≤ n) :
    6 * (n.choose 3 : ℤ) = n * ((n:ℤ)-1) * ((n:ℤ)-2) := by
  have e := congrArg (fun t : ℕ => (t:ℤ)) (Nat.descFactorial_eq_factorial_mul_choose n 3).symm
  simp only [Nat.descFactorial_succ, Nat.descFactorial_zero, Nat.sub_zero,
    Nat.cast_mul, Nat.cast_sub (show 1 ≤ n by omega), Nat.cast_sub h] at e
  norm_num [Nat.factorial] at e
  linear_combination e

theorem margin (m : ℕ) :
    lower (8*m+23) - cap (8*m+23) m =
    449 + 569*(m:ℤ) + 236*(m:ℤ)^2 + 32*(m:ℤ)^3 := by
  let n := 8*m+23
  have p := four (n+4) (by omega)
  have q := four (n+3) (by omega)
  have r := four (n+6) (by omega)
  have s := four (n+7) (by omega)
  have t := four (n+2) (by omega)
  have u := three (n+4) (by omega)
  have v := three (n+3) (by omega)
  apply mul_left_cancel₀ (show (24:ℤ) ≠ 0 by norm_num)
  unfold lower cap waves metric
  dsimp [n] at p q r s t u v
  linear_combination 10*p - 4*q - 10*r + 4*s + t - 4*(m:ℤ)*u - 4*(m:ℤ)*v

theorem exceeds (m : ℕ) : cap (8*m+23) m < lower (8*m+23) := by
  apply sub_pos.mp
  rw [margin]
  positivity

theorem no_extra_constraint (m : ℕ) (size : ℤ)
    (full : lower (8*m+23) ≤ size) (obstruction : Prop)
    (limit : obstruction → size ≤ cap (8*m+23) m) : ¬ obstruction := by
  exact fun h => (not_le.mpr (exceeds m)) (le_trans full (limit h))

theorem endpoint :
    lower 23 = 115699 ∧ metric 23 = 127900 ∧ cap 23 0 = 115250 := by decide

def waves2 (n m : ℕ) : ℤ :=
  (m : ℤ) * (((n+5).choose 3 : ℤ) + ((n+4).choose 3 : ℤ))

def cap2 (n m : ℕ) : ℤ := metric n - ((n+2).choose 4 : ℤ) + waves2 n m

theorem margin2 (m : ℕ) :
    lower (8*m+26) - cap2 (8*m+26) m =
    3590 + 2355*(m:ℤ) + 492*(m:ℤ)^2 + 32*(m:ℤ)^3 := by
  let n := 8*m+26
  have p := four (n+4) (by omega)
  have q := four (n+3) (by omega)
  have r := four (n+6) (by omega)
  have s := four (n+7) (by omega)
  have t := four (n+2) (by omega)
  have u := three (n+5) (by omega)
  have v := three (n+4) (by omega)
  apply mul_left_cancel₀ (show (24:ℤ) ≠ 0 by norm_num)
  unfold lower cap2 waves2 metric
  dsimp [n] at p q r s t u v
  linear_combination 10*p - 4*q - 10*r + 4*s + t - 4*(m:ℤ)*u - 4*(m:ℤ)*v

theorem exceeds2 (m : ℕ) : cap2 (8*m+26) m < lower (8*m+26) := by
  apply sub_pos.mp
  rw [margin2]
  positivity


open Module
theorem excludes_rank {M A O S : Type*} [AddCommGroup M] [Module ℝ M]
    [AddCommGroup A] [Module ℝ A] [AddCommGroup O] [Module ℝ O]
    [AddCommGroup S] [Module ℝ S] [FiniteDimensional ℝ M] [FiniteDimensional ℝ A]
    [FiniteDimensional ℝ S] (ob : M →ₗ[ℝ] O) (showing : (ob.ker × A) →ₗ[ℝ] S)
    (target : Submodule ℝ S) (realized : target ≤ showing.range)
    (gap : finrank ℝ M + finrank ℝ A < finrank ℝ target + finrank ℝ ob.range) : False := by
  have t := Submodule.finrank_mono realized
  have b := LinearMap.finrank_range_le showing
  rw [Module.finrank_prod] at b
  have k := ob.finrank_range_add_finrank_ker
  omega

end Freedom
#print axioms Freedom.four
#print axioms Freedom.three
#print axioms Freedom.margin
#print axioms Freedom.exceeds
#print axioms Freedom.no_extra_constraint
#print axioms Freedom.endpoint
#print axioms Freedom.margin2
#print axioms Freedom.exceeds2
#print axioms Freedom.excludes_rank
