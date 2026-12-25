import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Flight
noncomputable section
open Finset

variable {ι : Type} [Fintype ι] (p : ι → ι → ℝ) (j : ι → ℝ)

def err (a : ι) := j a - ∑ b, p a b * j b

theorem moment (row : ∀ a, ∑ b, p a b=1) (col : ∀ b, ∑ a, p a b=1) :
    ∑ a, ∑ b, p a b*(j a-j b)^2 = 2*∑ a, j a * err p j a := by
  have localSum (a : ι) : ∑ b, p a b*(j a-j b)^2 =
      (j a)^2 - 2*j a*(∑ b, p a b*j b) + ∑ b, p a b*(j b)^2 := by
    have eq (b : ι) : p a b*(j a-j b)^2 =
        p a b*(j a)^2 - 2*j a*(p a b*j b)+p a b*(j b)^2 := by ring
    simp_rw [eq]
    rw [sum_add_distrib,sum_sub_distrib,←sum_mul,←mul_sum,row,one_mul]
  simp_rw [localSum]
  rw [sum_add_distrib,sum_sub_distrib,sum_comm (f:=fun a b => p a b*(j b)^2)]
  simp_rw [←sum_mul,col,one_mul]
  rw [←sum_sub_distrib,←sum_add_distrib,mul_sum]
  apply sum_congr rfl
  intro i _
  unfold err
  ring

theorem microscopic (row : ∀ a, ∑ b, p a b=1) (col : ∀ b, ∑ a, p a b=1)
    (pos : ∀ a b, 0 ≤ p a b) (mean : ∀ a, err p j a=0)
    (a b : ι) (hit : 0 < p a b) : j a=j b := by
  have z := moment p j row col
  simp only [mean,mul_zero,sum_const_zero] at z
  have h (i k : ι) : 0 ≤ p i k*(j i-j k)^2 :=
    mul_nonneg (pos _ _) (sq_nonneg _)
  have outer := (sum_eq_zero_iff_of_nonneg (fun i _ => sum_nonneg (fun k _ => h i k))).mp z
  have inner := (sum_eq_zero_iff_of_nonneg (fun k _ => h a k)).mp (outer a (mem_univ a))
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp (inner b (mem_univ b))).resolve_left hit.ne'))

variable {r l a c b u v w x y z : ℝ}

-- r and l are the energies of the two slower-scale single packets.
-- Currents are tested separately from energies. Speeds are in units of a right packet.
theorem motion (h1 : a=r+2*l) (h2 : c=2*r+l) (h3 : b=2*r+2*l)
    (ja : u*a=r+y) (jc : v*c=x-l)
    (jb : w*b=u*a+r) (jb' : w*b=v*c-l) (jb'' : w*b=x+y) :
    x=2*r ∧ y= -2*l ∧ u*a=r-2*l ∧ v*c=2*r-l ∧ w*b=2*r-2*l ∧
    (c-a)=w*(v*c-u*a) := by
  have hx : x=2*r := by linarith
  have hy : y= -2*l := by linarith
  refine ⟨hx,hy,by linarith,by linarith,by linarith,?_⟩
  have s : 2*(v*c-u*a)=b := by linarith
  linear_combination h2 - h1 - w/2*s - jb''/2 - hx/2 - hy/2

-- With E,p phase calibration the rate along this motion has the clock factor.
theorem clock {e m t : ℝ} (he : 0<e) (hm : 0<m)
    (shell : e^2-t^2=m^2) (drift : w*e=t) :
    (e-w*t)*e=m^2 ∧ 0<e-w*t ∧ (e-w*t)/m=m/e := by
  have r : (e-w*t)*e=m^2 := by linear_combination shell - t*drift
  refine ⟨r,?_,?_⟩
  · apply pos_of_mul_pos_left _ he.le
    rw [r]
    positivity
  · apply (div_eq_div_iff hm.ne' he.ne').mpr
    linarith

end
end Flight

#print axioms Flight.moment
#print axioms Flight.microscopic
#print axioms Flight.motion
#print axioms Flight.clock
