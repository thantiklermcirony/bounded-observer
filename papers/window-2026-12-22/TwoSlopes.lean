import WitnessLaw
noncomputable section
open Real ClockFrame WeightTest PhaseBudget
namespace TwoSlopes

variable {ι : Type*} [Fintype ι] {P z : ι → ℝ} {b c : ℝ}

def drift (P z : ι → ℝ) := ∑ i, P i * z i
def echo (P z : ι → ℝ) (c t : ℝ) := ∑ i, P i * sin (c*z i*t)
def error (P z : ι → ℝ) (b s : ℝ) :=
  ∑ i, P i * ‖phase 1 s (-z i) - phase 1 s (-b)‖^2

structure Balance (P z : ι → ℝ) (b : ℝ) : Prop where
  positive : ∀ i, 0 ≤ P i
  total : ∑ i, P i = 1
  tilt : ∑ i, P i * exp (b - z i) = 1

theorem slope (P z : ι → ℝ) (c : ℝ) :
    HasDerivAt (echo P z c) (c * drift P z) 0 := by
  have d (i : ι) : HasDerivAt (fun t => P i * sin (c*z i*t)) (c*(P i*z i)) 0 := by
    convert (((hasDerivAt_id' (0:ℝ)).const_mul (c*z i)).sin.const_mul (P i)) using 1
    simp only [mul_zero,cos_zero,mul_one,one_mul]
    ring
  unfold echo drift
  rw [Finset.mul_sum]
  exact HasDerivAt.fun_sum (fun i _ => d i)

theorem gap (h : Balance P z b) :
    ∑ i, P i * defect (z i - b) = drift P z - b := by
  simp only [defect,neg_sub,mul_sub,mul_add,mul_one,Finset.sum_sub_distrib,
    Finset.sum_add_distrib,← Finset.sum_mul,h.total,h.tilt,one_mul,drift]
  ring

theorem order (h : Balance P z b) : b ≤ drift P z := by
  rw [← sub_nonneg,← gap h]
  exact Finset.sum_nonneg fun i _ => mul_nonneg (h.positive i) (good _)

theorem exactGap (h : Balance P z b) :
    drift P z = b ↔ ∀ i, 0 < P i → z i = b := by
  rw [← sub_eq_zero,← gap h,Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => mul_nonneg (h.positive i) (good _))]
  constructor
  · intro eq i hi
    exact sub_eq_zero.mp ((sharp _).mp ((mul_eq_zero.mp
      (eq i (Finset.mem_univ i))).resolve_left hi.ne'))
  · intro eq i _
    rcases (h.positive i).eq_or_lt with a|a
    · rw [← a,zero_mul]
    · rw [eq i a,sub_self,(sharp 0).mpr rfl,mul_zero]

theorem stability (h : Balance P z b) (s : ℝ) :
    error P z b s ≤ factor s * (drift P z - b) := by
  rw [error,← gap h,Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  rw [mul_left_comm (factor _)]
  have a := phaseBound s (-z i) (-b)
  rw [neg_sub_neg] at a
  exact mul_le_mul_of_nonneg_left a (h.positive i)

variable {R : ι → ℝ}

theorem paired (cpos : 0 < c) (h : Balance P z b) (k : Balance R (-z) (-b))
    (supp : ∀ i, 0 < R i → 0 < P i) :
    0 ≤ c*drift P z + c*drift R (-z) ∧
    (c*drift P z + c*drift R (-z) = 0 ↔ ∀ i, 0 < P i → z i = b) ∧
    ∀ t, error P z b (c*t) + error R (-z) (-b) (c*t) ≤
      factor (c*t) * ((c*drift P z + c*drift R (-z))/c) := by
  have a := order h
  have v := order k
  refine ⟨by rw [← mul_add]; exact mul_nonneg cpos.le (by linarith), ⟨?_,?_⟩,?_⟩
  · intro e
    rw [← mul_add] at e
    have r := (mul_eq_zero.mp e).resolve_left cpos.ne'
    exact (exactGap h).mp (by linarith)
  · intro e
    have j := (exactGap h).mpr e
    have l := (exactGap k).mpr (fun i hi => by rw [Pi.neg_apply,e i (supp i hi)])
    rw [j,l]
    ring
  · intro t
    rw [← mul_add,mul_div_cancel_left₀ _ cpos.ne']
    linarith [stability h (c*t),stability k (c*t)]

end TwoSlopes

#print axioms TwoSlopes.slope
#print axioms TwoSlopes.gap
#print axioms TwoSlopes.order
#print axioms TwoSlopes.exactGap
#print axioms TwoSlopes.stability
#print axioms TwoSlopes.paired
