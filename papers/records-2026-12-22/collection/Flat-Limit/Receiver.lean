import Mathlib

namespace Receiver
noncomputable section
open Finset Real
variable {ι : Type*} [Fintype ι]

def DS (T : ι → ι → ℝ) : Prop :=
  (∀ i, ∑ j, T i j = 1) ∧ (∀ j, ∑ i, T i j = 1)

def loss (T P : ι → ι → ℝ) : ℝ :=
  ∑ i, ∑ j, T i j * (log (T i j) - log (P i j))

theorem sumBias {T : ι → ι → ℝ} (h : DS T) (u v : ι → ℝ) :
    ∑ i, ∑ j, T i j * (u i + v j) = (∑ i, u i) + ∑ j, v j := by
  simp only [mul_add,sum_add_distrib]
  congr 1
  · apply sum_congr rfl
    intro i _
    rw [←sum_mul,h.1 i,one_mul]
  · rw [sum_comm]
    apply sum_congr rfl
    intro j _
    rw [←sum_mul,h.2 j,one_mul]

theorem forecast {T P Q : ι → ι → ℝ} (h : DS T)
    (u v : ι → ℝ) (factor : ∀ i j, log (Q i j) - log (P i j) = u i + v j) :
    loss T P - loss T Q = (∑ i, u i) + ∑ j, v j := by
  rw [←sumBias h u v]
  unfold loss
  rw [←sum_sub_distrib]
  refine sum_congr rfl fun i _ => ?_
  rw [←sum_sub_distrib]
  refine sum_congr rfl fun j _ => ?_
  rw [← factor i j]
  ring

theorem blind {T P Q : ι → ι → ℝ} (h : DS T) (hq : DS Q)
    (u v : ι → ℝ) (factor : ∀ i j, log (Q i j) - log (P i j) = u i + v j) :
    loss T P = loss T Q + loss Q P := by
  have k := forecast h u v factor
  have g := forecast hq u v factor
  have zero : loss Q Q = 0 := by simp [loss]
  linarith

theorem nonnegative {P Q : ι → ι → ℝ}
    (hp : ∀ i j, 0 < P i j) (hq : ∀ i j, 0 < Q i j)
    (rp : ∀ i, ∑ j, P i j = 1) (rq : ∀ i, ∑ j, Q i j = 1) :
    0 ≤ loss Q P := by
  unfold loss
  refine sum_nonneg fun i _ => ?_
  have zero : ∑ j, (Q i j - P i j) = 0 := by
    rw [sum_sub_distrib,rp,rq,sub_self]
  rw [←zero]
  refine sum_le_sum fun j _ => ?_
  have a := hp i j
  have b := hq i j
  have r := Real.log_le_sub_one_of_pos (div_pos a b)
  rw [Real.log_div a.ne' b.ne'] at r
  have y := mul_le_mul_of_nonneg_left r b.le
  rw [mul_sub,mul_sub,mul_div_cancel₀ _ b.ne'] at y
  linarith

theorem symmetricNeedsFlatDiagonal {a b k x : ℝ}
    (hk : k ≠ 0) (ha : x = k * a) (hb : x = k * b) : a=b :=
  mul_left_cancel₀ hk (ha.symm.trans hb)

theorem weighted {a b k : ℝ} (ha : a ≠ 0) (hb : b ≠ 0) :
    k/(a*b)*b/(1/a) = k := by field_simp

#print axioms sumBias
#print axioms forecast
#print axioms blind
#print axioms nonnegative
#print axioms symmetricNeedsFlatDiagonal
#print axioms weighted
end
end Receiver
