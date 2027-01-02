import Mathlib
/- Selected algebra for the local record theorem and the pressure reader. -/
namespace Records
open Module

theorem ambiguity {E R S : Type*} [AddCommGroup E] [Module ℝ E] [FiniteDimensional ℝ E]
    [AddCommGroup R] [Module ℝ R] [AddCommGroup S] [Module ℝ S]
    (curv : E →ₗ[ℝ] R) (stress : E →ₗ[ℝ] S)
    (joint : Function.Injective (curv.prod stress)) :
    finrank ℝ curv.range + finrank ℝ (stress.comp curv.ker.subtype).range = finrank ℝ E := by
  have inj : Function.Injective (stress.comp curv.ker.subtype) := by
    intro x y h
    apply Subtype.ext
    apply joint
    exact Prod.ext ((LinearMap.mem_ker.mp x.property).trans
      (LinearMap.mem_ker.mp y.property).symm) h
  rw [LinearMap.finrank_range_of_inj inj]
  exact curv.finrank_range_add_finrank_ker

theorem records (r s d : ℕ) (upper : s ≤ 20) (balance : s + d = r)
    (small : d < 2) : r ≤ 21 ∧ 8 ≤ 30-(r+1) := by omega

theorem resolution {W E S Z : Type*}
    [AddCommGroup W] [Module ℝ W] [AddCommGroup E] [Module ℝ E]
    [AddCommGroup S] [Module ℝ S] [AddCommGroup Z] [Module ℝ Z]
    (geom : W →ₗ[ℝ] E) (pressure : W →ₗ[ℝ] S) (charge : S →ₗ[ℝ] Z)
    (inject : Function.Injective pressure)
    (horizontal : ∀ w, charge (pressure w) = 0)
    (resolve : ∀ w, geom w = 0 → charge (pressure w) = 0 → pressure w = 0) :
    Function.Injective geom := by
  intro x y h
  have e := resolve (x-y) (by rw [map_sub,h,sub_self]) (horizontal _)
  rw [map_sub,sub_eq_zero] at e
  exact inject e

theorem two_rows (x y a b : ℝ)
    (f : x + y/4 = a + b/4) (g : x + 4*y = a + 4*b) : x=a ∧ y=b := by
  constructor <;> linarith

theorem constraint (t rho s w q D k : ℝ)
    (rho' t' q' : ℝ) (en : rho' = -t*rho - w)
    (traceEq : t' = k*(3*rho-s)/2 - t^2)
    (sq : q' = 2*k*w+k*(rho-s)*t - 2*t*q)
    (defect : D = t^2-q-2*k*rho) :
    2*t*t'-q'-2*k*rho' = -2*t*D := by
  rw [en,traceEq,sq,defect]
  ring

theorem tidal (x y z : ℝ) :
    let a := x - (x+y+z)/2
    let b := y - (x+y+z)/2
    let c := z - (x+y+z)/2
    a - (a+b+c) = x ∧ b - (a+b+c) = y ∧ c - (a+b+c) = z := by
  dsimp
  constructor
  · ring
  constructor <;> ring

theorem restored (x y : ℝ) (full : x=1)
    (orth : x^2+y^2=1) : y=0 := by nlinarith

theorem perfect (a b : ℝ) (norm : a^2+b^2=1)
    (score : (a+Real.sqrt 6*b)^2=7) : a^2=1/7 := by
  have root := Real.sq_sqrt (show (0:ℝ) ≤ 6 by norm_num)
  have eq : (Real.sqrt 6*a-b)^2=0 := by
    linear_combination 7*norm - score + (a^2+b^2)*root
  have e := sq_eq_zero_iff.mp eq
  have e' : Real.sqrt 6*a=b := sub_eq_zero.mp e
  rw [← e', mul_pow,root] at norm
  linarith
end Records
#print axioms Records.ambiguity
#print axioms Records.records
#print axioms Records.resolution
#print axioms Records.two_rows
#print axioms Records.constraint
#print axioms Records.tidal
#print axioms Records.restored
#print axioms Records.perfect
