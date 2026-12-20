import Mathlib
import InsideKernel.Skeleton

/-!
This file uses the actual Law from Daniel John Murray's InsideKernel.
The Fourier variable z has star z = 1/z on the unit circle.
The trip room carries the ordinary (unnormalised) trace.
-/
noncomputable section
namespace ThirdTick
open Matrix InsideKernel.Reconstruction
open scoped ComplexConjugate

abbrev Room := Matrix (Fin 3) (Fin 3) ℂ

theorem room : Law (fun x : Room => Matrix.trace x) :=
  room_is_lawful (Fin 3)

theorem ring_room (n : ℕ) : Law (fun x : Matrix (Fin n × Fin 3) (Fin n × Fin 3) ℂ =>
    Matrix.trace x) := room_is_lawful (Fin n × Fin 3)

def W (a b u : ℂ) : Room := !![a, 0, b; b, 0, a; 0, u, 0]
def av (z : ℂ) := (z+star z)/2
def dif (z : ℂ) := (z-star z)/2

theorem two_identities {z : ℂ} (h : star z * z = 1) :
    star (av z) * av z + star (dif z) * dif z = 1 ∧
    star (av z) * dif z + star (dif z) * av z = 0 := by
  unfold av dif
  simp only [star_div₀, star_add, star_sub, star_star, star_ofNat]
  constructor
  · linear_combination h
  · ring

theorem unit {z u : ℂ} (h : star z * z = 1) (hu : star u * u = 1) :
    (W (av z) (dif z) u)ᴴ * W (av z) (dif z) u = 1 := by
  obtain ⟨a,b⟩ := two_identities h
  simp only [Complex.star_def] at a b hu
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [W, Matrix.mul_apply, Fin.sum_univ_succ] <;>
    first | exact a | exact b | exact hu | linear_combination a | linear_combination b

theorem first (a b u : ℂ) : W a b u 0 0 = a := by simp [W]
theorem second (a b u : ℂ) : (W a b u ^ 2) 0 0 = a^2 := by
  simp [W, pow_two, Matrix.mul_apply, Fin.sum_univ_succ]
theorem third (a b u : ℂ) : (W a b u ^ 3) 0 0 = a^3+b^2*u := by
  simp [W, pow_succ, Matrix.mul_apply, Fin.sum_univ_succ]
  ring

theorem splits (z : ℂ) :
    (W (av z) (dif z) z ^ 3) 0 0 - (W (av z) (dif z) 1 ^ 3) 0 0 =
    dif z ^ 2 * (z-1) := by rw [third, third]; ring

theorem witness :
    (W (av Complex.I) (dif Complex.I) Complex.I ^ 3) 0 0 ≠
    (W (av Complex.I) (dif Complex.I) 1 ^ 3) 0 0 := by
  rw [← sub_ne_zero, splits]
  have hi : Complex.I ≠ 1 := by
    intro e
    have v := congrArg Complex.im e
    simp at v
  have hn : dif Complex.I ≠ 0 := by
    simp [dif]
  exact mul_ne_zero (pow_ne_zero _ hn) (sub_ne_zero.mpr hi)

theorem both_allowed {z : ℂ} (h : star z * z = 1) :
    Law (fun x : Room => Matrix.trace x) ∧
    (W (av z) (dif z) 1)ᴴ * W (av z) (dif z) 1 = 1 ∧
    (W (av z) (dif z) z)ᴴ * W (av z) (dif z) z = 1 ∧
    (∀ t : ℕ, t ≤ 2 → (W (av z) (dif z) 1 ^ t) 0 0 =
      (W (av z) (dif z) z ^ t) 0 0) := by
  refine ⟨room,unit h (by simp),unit h h,?_⟩
  intro t ht
  interval_cases t
  · simp
  · simp [first]
  · simp [second]

#print axioms room
#print axioms ring_room
#print axioms two_identities
#print axioms unit
#print axioms first
#print axioms second
#print axioms third
#print axioms splits
#print axioms witness
#print axioms both_allowed
end ThirdTick
