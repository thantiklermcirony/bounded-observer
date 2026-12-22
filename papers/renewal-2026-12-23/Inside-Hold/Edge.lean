import Mathlib
noncomputable section
open Finset
namespace Edge

variable {ι : Type} [Fintype ι]

def len (x : ι → ℝ) := ∑ i, x i ^ 2
def dot (x y : ι → ℝ) := ∑ i, x i * y i

omit [Fintype ι] in
/-- The antisymmetric generator sends the first row to minus the second.
    J acts within each pair of Majoranas, D between adjacent pairs. -/
theorem rows (U J D : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)) (a b : ι → ℝ) (r : ℝ)
    (comm : ∀ x, U (J x + r • D x) = J (U x) + r • D (U x))
    (start : J a = -b) (endpt : D a = 0) :
    U b + J (U a) = (-r) • D (U a) := by
  have t := comm a
  rw [start,endpt,smul_zero,add_zero,map_neg] at t
  ext i
  have h := congrFun t i
  simp only [Pi.neg_apply, Pi.add_apply,Pi.smul_apply,smul_eq_mul] at h ⊢
  linarith

theorem drift (p q j d : ι → ℝ) (r u w : ℝ)
    (normp : len p = 1) (normq : len q = 1) (orth : len j = len q)
    (link : len d = len q - u^2 - w^2) (motion : p+j = (-r) • d) :
    -dot j p = 1-r^2/2*(1-u^2-w^2) := by
  have h : len p + len j + 2*dot j p = r^2 * len d := by
    unfold len dot
    rw [Finset.mul_sum, Finset.mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    have k := congrFun motion i
    simp only [Pi.add_apply,Pi.smul_apply,smul_eq_mul] at k
    calc
      _ = (p i+j i)^2 := by ring
      _ = _ := by rw [k];ring
  rw [normp,orth,link,normq] at h
  linarith

def signal (r u w det : ℝ) := 1-r^2/2*(1-u^2-w^2)-det

theorem one (U J D : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)) (a b : ι → ℝ) (r u w det : ℝ)
    (comm : ∀ x, U (J x + r • D x) = J (U x) + r • D (U x))
    (start : J a = -b) (endpt : D a = 0)
    (unit : ∀ x, len (U x) = len x)
    (ha : len a = 1) (hb : len b = 1)
    (orth : ∀ x, len (J x) = len x)
    (link : len (D (U a)) = len (U a) - u^2 - w^2) :
    -dot (J (U a)) (U b) - det = signal r u w det := by
  exact congrArg (fun z : ℝ => z-det)
    (drift _ _ _ _ r u w ((unit b).trans hb) ((unit a).trans ha)
      (orth (U a)) link (rows U J D a b r comm start endpt))

theorem sign (s c r u w det : ℝ) (hs : s^2=1) :
    (1+s*(s*c*signal r u w det))/2 =
    (1+c)/2-c*(r^2/4*(1-u^2-w^2)+det/2) := by
  unfold signal
  linear_combination (c*(1-r^2/2*(1-u^2-w^2)-det)/2)*hs

theorem oldValue (s c r u w det x : ℝ) :
    (s*c*signal r u w det+x*det) - (s*c*signal r u w det+(-x)*det) =
      2*x*det := by ring

end Edge

#print axioms Edge.rows
#print axioms Edge.drift
#print axioms Edge.one
#print axioms Edge.sign
#print axioms Edge.oldValue
