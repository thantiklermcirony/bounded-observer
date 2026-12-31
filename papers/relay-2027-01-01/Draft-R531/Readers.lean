import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace Inside531.Readers

variable {V : Type}

theorem exchange (w : V) (a b c d : V → V)
    (left : a w = c w) (right : b w = d w)
    (ad : Function.Commute a d) (dc : Function.Commute d c)
    (cb : Function.Commute c b) :
    a (b w) = b (a w) := by
  calc
    a (b w) = a (d w) := congrArg a right
    _ = d (a w) := ad w
    _ = d (c w) := congrArg d left
    _ = c (d w) := dc w
    _ = c (b w) := congrArg c right.symm
    _ = b (c w) := cb w
    _ = b (a w) := congrArg b left.symm

theorem noTwo (w : V) (a b : V → V) (bad : a (b w) ≠ b (a w)) :
    ¬ ∃ c d : V → V, a w = c w ∧ b w = d w ∧ Function.Commute a d ∧
      Function.Commute d c ∧ Function.Commute c b := by
  rintro ⟨c,d,h,k,p,q,r⟩
  exact bad (exchange w a b c d h k p q r)

theorem signs {U : Type} [AddCommGroup U] [Module ℝ U]
    (P : U →ₗ[ℝ] U) (v w : U)
    (plus : P (v+w) = v+w) (minus : P (v-w) = -(v-w)) :
    P v = w ∧ P w = v := by
  rw [map_add] at plus
  rw [map_sub] at minus
  constructor
  · have h : (2:ℝ) • (P v - w) = 0 := by
      rw [two_smul]
      calc
        _ = (P v + P w) + (P v - P w) - (w+w) := by abel
        _ = 0 := by rw [plus, minus]; abel
    exact sub_eq_zero.mp ((smul_eq_zero.mp h).resolve_left (by norm_num))
  · have h : (2:ℝ) • (P w - v) = 0 := by
      rw [two_smul]
      calc
        _ = (P v + P w) - (P v - P w) - (v+v) := by abel
        _ = 0 := by rw [plus, minus]; abel
    exact sub_eq_zero.mp ((smul_eq_zero.mp h).resolve_left (by norm_num))

theorem closeCopies {X : Type} [PseudoMetricSpace X] (w : X) (a b c d : X → X)
    (ha : Isometry a) (hb : Isometry b) (hc : Isometry c) (hd : Isometry d)
    (ad : Function.Commute a d) (dc : Function.Commute d c)
    (cb : Function.Commute c b) :
    dist (a (b w)) (b (a w)) ≤ 2*(dist (a w) (c w) + dist (b w) (d w)) := by
  have i := dist_triangle (a (b w)) (a (d w)) (b (a w))
  have j := dist_triangle (d (a w)) (d (c w)) (b (a w))
  have k := dist_triangle (c (d w)) (c (b w)) (b (a w))
  rw [ha.dist_eq,ad w] at i
  rw [hd.dist_eq,dc w] at j
  rw [hc.dist_eq,cb w,hb.dist_eq,dist_comm (d w),dist_comm (c w) (a w)] at k
  linarith

theorem advance (n t : ℝ) (hp : 0 < t) (ht : t^2 = n) :
    1/2 + t/(2*n) = (1+1/t)/2 := by
  rw [← ht]
  field_simp

end Inside531.Readers

#print axioms Inside531.Readers.exchange
#print axioms Inside531.Readers.noTwo
#print axioms Inside531.Readers.signs
#print axioms Inside531.Readers.closeCopies
#print axioms Inside531.Readers.advance
