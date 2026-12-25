import Holds
open Holds Set Filter
noncomputable section
namespace Spectrum
variable {S V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

structure Leg (B : Bank V) (S : Type*) (E : Mom V → ℝ) (p q : Mom V) where
  U : Set ℝ
  op : IsOpen U
  con : IsPreconnected U
  start : 0 ∈ U
  finish : 1 ∈ U
  v : ℝ → V
  rate : ∀ t ∈ U, HasDerivAt (fun u => E (p + u • q)) (q (v t)) t
  data : ∀ t ∈ U, Trial B S (p + t • q) (E (p + t • q) • v t)

variable {E : Mom V → ℝ} {p q : Mom V} {B : Bank V}

theorem step (T : Leg B S E p q) (t : ℝ) (ht : t ∈ T.U) :
    HasDerivAt (fun u => E (p + u • q) ^ 2 - (2*u*q (B.K p) + u*u*q (B.K q))) 0 t := by
  have r := T.rate t ht
  have h := (r.mul r).sub
    ((((hasDerivAt_id' t).const_mul 2).mul_const (q (B.K p))).add
     (((hasDerivAt_id' t).mul (hasDerivAt_id' t)).mul_const (q (B.K q))))
  have k := congrArg q (transfer B (T.data t ht))
  rw [map_smul,smul_eq_mul,map_add,map_smul,map_add,map_smul,smul_eq_mul] at k
  have z : q (T.v t) * E (p + t • q) + E (p + t • q) * q (T.v t) -
      (2 * 1 * q (B.K p) + (1*t+t*1) * q (B.K q)) = 0 := by linarith
  rw [z] at h
  simp only [sq]
  exact h

theorem edge (T : Leg B S E p q) :
    E (p + q) ^ 2 - E p ^ 2 = 2 * q (B.K p) + q (B.K q) := by
  have h := T.op.is_const_of_deriv_eq_zero T.con
    (fun t ht => (step T t ht).differentiableAt.differentiableWithinAt)
    (fun t ht => (step T t ht).deriv) T.finish T.start
  simp only [one_smul,zero_smul,add_zero,one_mul,mul_one,mul_zero,zero_mul,sub_zero] at h
  linarith

structure Square (B : Bank V) (S : Type*) (E : Mom V → ℝ) (a p q : Mom V) where
  bottom : Leg B S E a p
  left : Leg B S E a q
  right : Leg B S E (a+p) q
  top : Leg B S E (a+q) p

theorem symmetry {a : Mom V} (T : Square B S E a p q) : p (B.K q) = q (B.K p) := by
  have b := edge T.bottom
  have l := edge T.left
  have r := edge T.right
  have t := edge T.top
  rw [map_add,map_add] at r
  rw [add_right_comm a q p,map_add,map_add] at t
  linarith

theorem shell {a : Mom V} {R : Mom V → ℝ}
    (T : Square B S R a p q) (L : Leg B S E p q) :
    E (p+q) ^ 2 - (p+q) (B.K (p+q)) = E p ^ 2 - p (B.K p) := by
  rw [map_add,map_add]
  change E (p+q)^2 - (p (B.K p) + q (B.K p) + (p (B.K q) + q (B.K q))) = _
  linarith [edge L,symmetry T]

end Spectrum
#print axioms Spectrum.step
#print axioms Spectrum.edge
#print axioms Spectrum.symmetry
#print axioms Spectrum.shell
