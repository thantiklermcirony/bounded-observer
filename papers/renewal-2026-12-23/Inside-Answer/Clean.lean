import Gates
noncomputable section
open Routing Gates
namespace Clean

theorem first (e : Addr) (neg rev b t : Bool) :
    move e neg rev (ket (A b t)) = (sign neg * sign rev) • ket (D e b t) := by
  rw [act neg rev (levels e b t).1]
  simp [A,q]

theorem last (e : Addr) (neg rev b t : Bool) :
    move e neg rev (ket (D e b t)) = (sign neg * sign rev) • ket (A b t) := by
  rw [act neg rev (levels e b t).2.1, (levels e b t).2.2.2, ite_eq_left rfl]

theorem middle (r : Row) (neg rev : Bool) :
    move r.1 neg rev (ket (branch r false false)) =
      (sign neg * sign rev) • ket (branch r true false) ∧
    move r.1 neg rev (ket (branch r false true)) =
      sign neg • ket (branch r true true) := by
  constructor
  · rw [act neg rev (paths r false false).1, ite_eq_left ((paths r false false).2.2.mpr rfl)]
    rfl
  · rw [act neg rev (paths r true false).1, ite_eq_right (fun h => Bool.noConfusion ((paths r true false).2.2.mp h)),mul_one]
    rfl

theorem compare (r : Row) (neg rev : Bool) :
    Gates.join (move r.1 neg rev (Gates.split (ket (front r)))) =
      (sign neg * sign rev) • ket (D r.1 r.2 rev) := by
  simp only [encode r,map_smul,map_add,(middle r neg rev).1,(middle r neg rev).2,
      (decode r).1,(decode r).2]
  ext k
  simp only [Pi.smul_apply,Pi.add_apply,Pi.sub_apply,smul_eq_mul]
  have h := signSq (minus r.1)
  cases rev
  · rw [show sign false = 1 by rfl]
    linear_combination (sign neg * ket (D r.1 r.2 false) k)*half +
      (c^2 * sign neg * (ket (D r.1 r.2 false) k - ket (D r.1 r.2 true) k))*h
  · rw [show sign true = -1 by rfl]
    linear_combination (-sign neg * ket (D r.1 r.2 true) k)*half +
      (c^2 * sign neg * (ket (D r.1 r.2 false) k - ket (D r.1 r.2 true) k))*h

def reader (e : Addr) (neg rev : Bool) : Op :=
  let H := move e neg rev
  H.comp (Gates.join.comp (H.comp (Gates.split.comp H)))

theorem record (e : Addr) (neg rev b : Bool) :
    reader e neg rev (ket (A b false)) = (sign neg * sign rev) • ket (A b rev) := by
  have turn := compare (e,b) neg rev
  change Gates.join (move e neg rev (Gates.split (ket (D e b false)))) =
      _ • ket (D e b rev) at turn
  simp only [reader,LinearMap.comp_apply]
  rw [first,map_smul,map_smul,map_smul,turn,smul_smul,
      ← sq,mul_pow,signSq,signSq,one_mul,one_smul,last]

theorem one (e : Addr) (neg rev : Bool) (f : Bool → ℝ) :
    reader e neg rev (∑ b, f b • ket (A b false)) =
      (sign neg * sign rev) • (∑ b, f b • ket (A b rev)) := by
  rw [map_sum,Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro b _
  rw [map_smul,record,smul_comm]

end Clean

#print axioms Clean.first
#print axioms Clean.last
#print axioms Clean.middle
#print axioms Clean.compare
#print axioms Clean.record
#print axioms Clean.one
