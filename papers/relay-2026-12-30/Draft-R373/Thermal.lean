import Mathlib

/-!
R373. A binary tag, a common stochastic transition, and a finite
bound on squared energy change. Different source and destination
alphabets are allowed. On zero-mass inputs the tag is unrestricted.
-/

namespace Thermal373
open Finset Real

noncomputable section

variable {I J : Type*}

structure Mixture (w₀ w₁ m r : J → ℝ) : Prop where
  left : ∀ j, 0 ≤ w₀ j
  right : ∀ j, 0 ≤ w₁ j
  mix : ∀ j, m j = (w₀ j + w₁ j)/2
  tag : ∀ j, m j * r j = w₁ j/2

def risk (a b t : ℝ) := (a*t^2 + b*(1-t)^2)/2

variable {w₀ w₁ m r : J → ℝ} {s : I → ℝ} {α ε : ℝ}

theorem make_mixture (h₀ : ∀ j, 0 ≤ w₀ j) (h₁ : ∀ j, 0 ≤ w₁ j) :
    Mixture w₀ w₁ (fun j => (w₀ j+w₁ j)/2) (fun j => w₁ j/(w₀ j+w₁ j)) := by
  refine ⟨h₀,h₁,fun _ => rfl,?_⟩
  intro j
  by_cases h : w₀ j+w₁ j = 0
  · have hz : w₁ j = 0 := by linarith [h₀ j,h₁ j]
    simp [hz]
  · field_simp

theorem mass_nonneg (h : Mixture w₀ w₁ m r) (j : J) : 0 ≤ m j := by
  rw [h.mix]
  exact div_nonneg (add_nonneg (h.left j) (h.right j)) (by norm_num)

theorem active_probability (h : Mixture w₀ w₁ m r) {j : J} (hj : m j ≠ 0) :
    r j ∈ Set.Icc (0 : ℝ) 1 := by
  have hp := (mass_nonneg h j).lt_of_ne hj.symm
  constructor
  · apply le_of_mul_le_mul_left _ hp
    rw [mul_zero,h.tag]
    exact div_nonneg (h.right j) (by norm_num)
  · apply le_of_mul_le_mul_left _ hp
    rw [mul_one,h.tag,h.mix]
    linarith [h.left j]

theorem risk_split (h : Mixture w₀ w₁ m r) (j : J) (t : ℝ) :
    risk (w₀ j) (w₁ j) t = m j*r j*(1-r j) + m j*(t-r j)^2 := by
  unfold risk
  linear_combination -(t^2)*(h.mix j) + (2*t-1)*(h.tag j)

variable [Fintype I] [Fintype J]

structure Kernel (P : I → J → ℝ) : Prop where
  nonneg : ∀ i j, 0 ≤ P i j
  columns : ∀ j, ∑ i, P i j = 1

def baseline (m r : J → ℝ) := ∑ j, m j*r j*(1-r j)

def before (w₀ w₁ z : J → ℝ) := ∑ j, risk (w₀ j) (w₁ j) (z j)

def loss (P : I → J → ℝ) (w₀ w₁ : J → ℝ) (s : I → ℝ) :=
  ∑ j, ∑ i, P i j * risk (w₀ j) (w₁ j) (s i)

/-- The same quadratic expression applies to probabilities or energies. -/
def movement (P : I → J → ℝ) (m : J → ℝ) (x : I → ℝ) (y : J → ℝ) :=
  ∑ j, ∑ i, P i j * m j * (x i-y j)^2

variable {P : I → J → ℝ}

theorem before_minimum (h : Mixture w₀ w₁ m r) :
    before w₀ w₁ r = baseline m r ∧ ∀ z, baseline m r ≤ before w₀ w₁ z := by
  constructor
  · simp [before,baseline,risk_split h]
  · intro z
    apply sum_le_sum
    intro j _
    rw [risk_split h]
    exact le_add_of_nonneg_right (mul_nonneg (mass_nonneg h j) (sq_nonneg _))

theorem loss_identity (h : Mixture w₀ w₁ m r) (k : Kernel P) (s : I → ℝ) :
    loss P w₀ w₁ s = baseline m r + movement P m s r := by
  unfold loss baseline movement
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro j _
  simp only [risk_split h,mul_add,sum_add_distrib,← sum_mul,k.columns,one_mul,mul_assoc]

theorem movement_nonneg (k : Kernel P) (hm : ∀ j, 0 ≤ m j) (x : I → ℝ) (y : J → ℝ) :
    0 ≤ movement P m x y := by
  exact sum_nonneg (fun j _ => sum_nonneg (fun i _ =>
    mul_nonneg (mul_nonneg (k.nonneg i j) (hm j)) (sq_nonneg _)))

theorem loss_lower (h : Mixture w₀ w₁ m r) (k : Kernel P) (s : I → ℝ) :
    baseline m r ≤ loss P w₀ w₁ s := by
  rw [loss_identity h k]
  exact le_add_of_nonneg_right (movement_nonneg k (mass_nonneg h) _ _)

theorem movement_zero (k : Kernel P) (hm : ∀ j, 0 ≤ m j) (x : I → ℝ) (y : J → ℝ) :
    movement P m x y = 0 ↔ ∀ i j, P i j * m j ≠ 0 → x i = y j := by
  have hn (i : I) (j : J) : 0 ≤ P i j*m j*(x i-y j)^2 :=
    mul_nonneg (mul_nonneg (k.nonneg i j) (hm j)) (sq_nonneg _)
  constructor
  · intro hz i j hw
    unfold movement at hz
    have hj := (sum_eq_zero_iff_of_nonneg
      (fun b _ => sum_nonneg (fun a _ => hn a b))).mp hz j (mem_univ _)
    have he := (sum_eq_zero_iff_of_nonneg
      (fun a _ => hn a j)).mp hj i (mem_univ _)
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp he).resolve_left hw))
  · intro he
    apply sum_eq_zero
    intro j _
    apply sum_eq_zero
    intro i _
    by_cases hz : P i j * m j = 0
    · rw [hz,zero_mul]
    · rw [he i j hz,sub_self]; ring

theorem loss_zero_iff (h : Mixture w₀ w₁ m r) (k : Kernel P) :
    loss P w₀ w₁ s = baseline m r ↔ ∀ i j, P i j*m j ≠ 0 → s i = r j := by
  rw [loss_identity h k,add_eq_left,movement_zero k (mass_nonneg h)]

variable {E : I → ℝ} {H : J → ℝ} {F : ℝ → ℝ}

def LowerSlope (F : ℝ → ℝ) (α : ℝ) (E : I → ℝ) (H : J → ℝ) : Prop :=
  ∀ i j, α * |E i-H j| ≤ |F (E i)-F (H j)|

theorem slope_bound (h : Mixture w₀ w₁ m r) (k : Kernel P) (ha : 0 < α)
    (tag : ∀ j, m j ≠ 0 → r j = F (H j)) (slope : LowerSlope F α E H) :
    α^2 * movement P m E H ≤ loss P w₀ w₁ (F ∘ E) - baseline m r := by
  rw [loss_identity h k,add_sub_cancel_left]
  unfold movement
  rw [mul_sum]
  apply sum_le_sum
  intro j _
  rw [mul_sum]
  apply sum_le_sum
  intro i _
  by_cases hj : m j = 0
  · simp [hj]
  have ht := pow_le_pow_left₀ (mul_nonneg ha.le (abs_nonneg _)) (slope i j) 2
  rw [mul_pow,sq_abs,sq_abs] at ht
  rw [Function.comp_apply,tag j hj,mul_left_comm]
  exact mul_le_mul_of_nonneg_left ht (mul_nonneg (k.nonneg i j) (mass_nonneg h j))

theorem energy_bound (h : Mixture w₀ w₁ m r) (k : Kernel P) (ha : 0 < α)
    (tag : ∀ j, m j ≠ 0 → r j = F (H j)) (slope : LowerSlope F α E H)
    (cap : loss P w₀ w₁ (F ∘ E) - baseline m r ≤ ε) :
    movement P m E H ≤ ε / α^2 := by
  rw [le_div_iff₀ (by positivity : 0 < α^2),mul_comm]
  exact (slope_bound h k ha tag slope).trans cap

theorem no_jumps_iff (h : Mixture w₀ w₁ m r) (k : Kernel P) (ha : 0 < α)
    (tag : ∀ j, m j ≠ 0 → r j = F (H j)) (slope : LowerSlope F α E H) :
    loss P w₀ w₁ (F ∘ E) = baseline m r ↔
      ∀ i j, P i j*m j ≠ 0 → E i = H j := by
  constructor
  · intro he
    have hb := energy_bound h k ha tag slope (ε := 0) (by rw [he,sub_self])
    rw [zero_div] at hb
    exact (movement_zero k (mass_nonneg h) E H).mp
      (le_antisymm hb (movement_nonneg k (mass_nonneg h) _ _))
  · intro he
    apply (loss_zero_iff h k).mpr
    intro i j hw
    rw [Function.comp_apply,he i j hw,tag j (right_ne_zero_of_mul hw)]

theorem affine_identity (h : Mixture w₀ w₁ m r) (k : Kernel P) {a b : ℝ}
    (tag : ∀ j, m j ≠ 0 → r j = a*H j+b) :
    loss P w₀ w₁ (fun i => a*E i+b) - baseline m r = a^2 * movement P m E H := by
  rw [loss_identity h k,add_sub_cancel_left]
  unfold movement
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  rw [mul_sum]
  apply sum_congr rfl
  intro i _
  by_cases hj : m j = 0
  · simp [hj]
  rw [tag j hj]
  ring

def logistic (a β x : ℝ) := 1 / (1 + exp (a + β*x))

def floorGain (a β L U : ℝ) :=
  β * (exp (a+β*L) / (1+exp (a+β*L))) * (1 / (1+exp (a+β*U)))

variable {a β L U : ℝ}

theorem gain_positive (a L U : ℝ) (hβ : 0 < β) : 0 < floorGain a β L U := by
  unfold floorGain
  positivity

/-- A uniform lower bound on a descending logistic secant follows
from exp(z) ≥ 1+z and the two endpoint odds. -/
theorem logistic_secant (a : ℝ) (hβ : 0 < β) {x y : ℝ}
    (hl : L ≤ x) (hxy : x ≤ y) (hu : y ≤ U) :
    floorGain a β L U * (y-x) ≤ logistic a β x - logistic a β y := by
  let e := fun z => exp (a+β*z)
  have pos (z : ℝ) : 0 < e z := exp_pos _
  have den (z : ℝ) : 0 < 1 + e z := add_pos one_pos (pos z)
  have mon : Monotone e := fun _ _ h =>
    exp_le_exp.mpr (add_le_add_right (mul_le_mul_of_nonneg_left h hβ.le) _)
  have ho : e L/(1+e L) ≤ e x/(1+e x) := by
    rw [div_le_div_iff₀ (den L) (den x)]
    linarith only [mon hl]
  have hd : 1/(1+e U) ≤ 1/(1+e y) :=
    one_div_le_one_div_of_le (den y) (add_le_add_right (mon hu) _)
  have hh : β*e x*(y-x) ≤ e y-e x := by
    have ht : e x * exp (β*(y-x)) = e y := by
      unfold e
      rw [← exp_add]
      ring_nf
    have h₁ := mul_le_mul_of_nonneg_left (add_one_le_exp (β*(y-x))) (pos x).le
    rw [ht] at h₁
    linarith only [h₁]
  have H := mul_le_mul (mul_le_mul_of_nonneg_left ho hβ.le) hd
    (one_div_pos.mpr (den U)).le (mul_nonneg hβ.le (div_nonneg (pos x).le (den x).le))
  calc
    _ ≤ β * (e x/(1+e x)) * (1/(1+e y)) * (y-x) :=
      mul_le_mul_of_nonneg_right H (sub_nonneg.mpr hxy)
    _ = β*e x*(y-x) / ((1+e x)*(1+e y)) := by
      simp only [div_eq_mul_inv,mul_inv_rev]
      ring
    _ ≤ (e y-e x) / ((1+e x)*(1+e y)) :=
      div_le_div_of_nonneg_right hh (mul_pos (den x) (den y)).le
    _ = _ := by
      change (e y-e x) / ((1+e x)*(1+e y)) = 1/(1+e x) - 1/(1+e y)
      have hx := den x
      have hy := den y
      field_simp
      ring

omit [Fintype I] [Fintype J] in
theorem logistic_slope (a : ℝ) (hβ : 0 < β)
    (hi : ∀ i, E i ∈ Set.Icc L U) (hj : ∀ j, H j ∈ Set.Icc L U) :
    LowerSlope (logistic a β) (floorGain a β L U) E H := by
  intro i j
  rcases le_total (E i) (H j) with he | he
  · rw [abs_sub_comm (E i),abs_of_nonneg (sub_nonneg.mpr he)]
    exact (logistic_secant a hβ (hi i).1 he (hj j).2).trans (le_abs_self _)
  · rw [abs_of_nonneg (sub_nonneg.mpr he),abs_sub_comm]
    exact (logistic_secant a hβ (hj j).1 he (hi i).2).trans (le_abs_self _)

omit [Fintype J] in
theorem gibbs_score (h : Mixture w₀ w₁ m r) {a₀ a₁ β₀ β₁ : ℝ}
    (left : ∀ j, w₀ j = exp (a₀-β₀*H j)) (right : ∀ j, w₁ j = exp (a₁-β₁*H j))
    (j : J) (hm : m j ≠ 0) :
    r j = logistic (a₀-a₁) (β₁-β₀) (H j) := by
  have ht : w₀ j = exp ((a₀-a₁)+(β₁-β₀)*H j) * w₁ j := by
    rw [left,right,← exp_add]
    ring_nf
  apply mul_left_cancel₀ hm
  rw [h.tag,h.mix,ht]
  unfold logistic
  field_simp
  ring

theorem gibbs_bound (h : Mixture w₀ w₁ m r) (k : Kernel P) {a₀ a₁ β₀ β₁ : ℝ}
    (left : ∀ j, w₀ j = exp (a₀-β₀*H j)) (right : ∀ j, w₁ j = exp (a₁-β₁*H j))
    (temp : β₀ < β₁) (hi : ∀ i, E i ∈ Set.Icc L U) (hj : ∀ j, H j ∈ Set.Icc L U)
    (cap : loss P w₀ w₁ (logistic (a₀-a₁) (β₁-β₀) ∘ E) - baseline m r ≤ ε) :
    movement P m E H ≤ ε / (floorGain (a₀-a₁) (β₁-β₀) L U)^2 :=
  energy_bound h k (gain_positive _ _ _ (sub_pos.mpr temp))
    (gibbs_score h left right) (logistic_slope _ (sub_pos.mpr temp) hi hj) cap

#print axioms gain_positive
#print axioms logistic_secant
#print axioms logistic_slope
#print axioms gibbs_score
#print axioms gibbs_bound
#print axioms make_mixture
#print axioms mass_nonneg
#print axioms active_probability
#print axioms risk_split
#print axioms before_minimum
#print axioms loss_identity
#print axioms movement_nonneg
#print axioms loss_lower
#print axioms movement_zero
#print axioms loss_zero_iff
#print axioms slope_bound
#print axioms energy_bound
#print axioms no_jumps_iff
#print axioms affine_identity

end
end Thermal373
