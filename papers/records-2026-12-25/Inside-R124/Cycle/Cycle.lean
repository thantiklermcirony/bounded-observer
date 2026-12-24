import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/- R124. Compact clock. The domain reduction and local transport are
   written arguments. This file checks holonomy algebra, finite clock
   concentration, phase costs and the three-line arithmetic example. -/
namespace Cycle
open Real
noncomputable section

section Gates
variable {G : Type*} [Group G]

theorem twist (W B D : G) : W * D = B ↔ D = W⁻¹ * B := by
  constructor
  · intro h
    rw [← h, inv_mul_cancel_left]
  · intro h
    rw [h, mul_inv_cancel_left]

theorem periodic (W B : G) : W⁻¹ * B = 1 ↔ B = W := by
  rw [inv_mul_eq_one]
  exact eq_comm

theorem unwind (F G₁ S : G) : S * F⁻¹ * G₁⁻¹ * (G₁ * F) = S := by
  simp [mul_assoc]

theorem lap_counter (S : G) (L k : ℕ) (h : S^L = 1) : S^(k+L) = S^k := by
  rw [pow_add,h,mul_one]
end Gates

/- The chain has n interior weights, with zeros at 0 and n+1.
   An arbitrary real amplitude is represented as x = w*z. -/
def energy (n : ℕ) (w z : ℕ → ℝ) : ℝ :=
  ∑ i ∈ Finset.range n, (w (i+1)*z (i+1))^2

def neighbor (n : ℕ) (w z : ℕ → ℝ) : ℝ :=
  ∑ i ∈ Finset.range (n+1), (w i*z i)*(w (i+1)*z (i+1))

theorem ground_state (n : ℕ) (w z : ℕ → ℝ) (c₀ : ℝ) (left : w 0=0)
    (right : w (n+1)=0) (rec : ∀ i < n, w i + w (i+2) = 2*c₀*w (i+1)) :
    (∑ i ∈ Finset.range (n+1), w i * w (i+1) * (z i-z (i+1))^2) =
      2*c₀*energy n w z - 2*neighbor n w z := by
  let f := fun i => w i*w (i+1)*(z i)^2
  let g := fun i => w i*w (i+1)*(z (i+1))^2
  have u : (∑ i ∈ Finset.range (n+1), f i) = ∑ i ∈ Finset.range n, f (i+1) := by
    rw [Finset.sum_range_succ']
    simp [f,left]
  have v : (∑ i ∈ Finset.range (n+1), g i) = ∑ i ∈ Finset.range n, g i := by
    rw [Finset.sum_range_succ]
    simp [g,right]
  have t : (∑ i ∈ Finset.range (n+1), f i) + (∑ i ∈ Finset.range (n+1), g i)
      = 2*c₀*energy n w z := by
    rw [u,v,← Finset.sum_add_distrib,energy,Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i hi
    unfold f g
    linear_combination w (i+1)*z (i+1)^2*(rec i (Finset.mem_range.mp hi))
  rw [← t,neighbor,Finset.mul_sum,← Finset.sum_add_distrib,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  unfold f g
  ring

theorem optimal (n : ℕ) (w z : ℕ → ℝ) (c₀ : ℝ) (left : w 0=0)
    (right : w (n+1)=0) (rec : ∀ i < n, w i + w (i+2) = 2*c₀*w (i+1))
    (pos : ∀ i ≤ n+1, 0 ≤ w i) : neighbor n w z ≤ c₀*energy n w z := by
  have h : 0 ≤ 2*c₀*energy n w z - 2*neighbor n w z := by
    rw [← ground_state n w z c₀ left right rec]
    apply Finset.sum_nonneg
    intro i hi
    have h := Finset.mem_range.mp hi
    exact mul_nonneg (mul_nonneg (pos i h.le) (pos _ (Nat.succ_le_of_lt h))) (sq_nonneg _)
  linarith

theorem saturated (n : ℕ) (w : ℕ → ℝ) (c c₀ : ℝ) (left : w 0=0)
    (right : w (n+1)=0) (rec : ∀ i < n, w i + w (i+2) = 2*c₀*w (i+1)) :
    neighbor n w (fun _ => c) = c₀*energy n w (fun _ => c) := by
  have h := ground_state n w (fun _ => c) c₀ left right rec
  simp only [sub_self,zero_pow (by decide : (2:ℕ) ≠ 0),mul_zero,Finset.sum_const_zero] at h
  linarith

theorem sine_step (i : ℕ) (θ : ℝ) :
    sin (i*θ) + sin ((i+2:ℕ)*θ) = 2*cos θ * sin ((i+1:ℕ)*θ) := by
  have h : (i:ℝ)*θ = ((i+1:ℕ):ℝ)*θ-θ := by push_cast; ring
  have k : ((i+2:ℕ):ℝ)*θ = ((i+1:ℕ):ℝ)*θ+θ := by push_cast; ring
  rw [h,k,sin_sub,sin_add]
  ring

theorem sharp_sine (n : ℕ) (z : ℕ → ℝ) :
    let θ := π/((n:ℝ)+1)
    let w := fun i : ℕ => sin (i*θ)
    neighbor n w z ≤ cos θ*energy n w z := by
  intro θ w
  refine optimal n w z (cos θ) (by simp [w]) ?_ (fun i _ => sine_step i θ) ?_
  · unfold w θ
    push_cast
    rw [mul_div_cancel₀ _ (by positivity), sin_pi]
  · intro i hi
    apply sin_nonneg_of_nonneg_of_le_pi
    · unfold θ; positivity
    · unfold θ
      rw [← mul_div_assoc, div_le_iff₀ (by positivity), mul_comm π]
      have u : (i:ℝ) ≤ (n:ℝ)+1 := by exact_mod_cast hi
      exact mul_le_mul_of_nonneg_right u pi_pos.le

theorem deformed (n : ℕ) (x β : ℕ → ℝ) (ε θ : ℝ)
    (pos : ∀ i ≤ n+1, 0 ≤ x i) (err : ∀ i ≤ n, |β i| ≤ ε)
    (overlap : (∑ i ∈ Finset.range (n+1), x i*x (i+1)) = cos θ) :
    2 - 2*(∑ i ∈ Finset.range (n+1), x i*x (i+1)*cos (β i)) ≤ θ^2+ε^2 := by
  have h : (∑ i ∈ Finset.range (n+1), x i*x (i+1))*(1-ε^2/2) ≤
      ∑ i ∈ Finset.range (n+1), x i*x (i+1)*cos (β i) := by
    rw [Finset.sum_mul]
    apply Finset.sum_le_sum
    intro i hi
    have v := Finset.mem_range.mp hi
    apply mul_le_mul_of_nonneg_left _ (mul_nonneg (pos _ v.le) (pos _ (Nat.succ_le_of_lt v)))
    have z := pow_le_pow_left₀ (abs_nonneg _) (err i (Nat.le_of_lt_succ v)) 2
    rw [sq_abs] at z
    linarith [Real.one_sub_sq_div_two_le_cos (x:=β i)]
  rw [overlap] at h
  linarith only [h, Real.one_sub_sq_div_two_le_cos (x:=θ),
    mul_le_mul_of_nonneg_right (cos_le_one θ) (sq_nonneg ε)]

theorem circular_chord (d L : ℝ) (hL : 0 < L) (hd : 0 ≤ d) (hu : d ≤ L/2) :
    4*d/L ≤ 2*sin (π*d/L) := by
  have z : 0 ≤ π*d/L := by positivity
  have b : π*d/L ≤ π/2 := by
    rw [div_le_iff₀ hL]
    linarith [mul_le_mul_of_nonneg_left hu pi_pos.le]
  have h := Real.mul_le_sin z b
  have eq : 2/π*(π*d/L) = 2*d/L := by field_simp
  rw [eq] at h
  rw [show 4*d/L = 2*(2*d/L) by ring]
  exact mul_le_mul_of_nonneg_left h (by norm_num)

theorem positive_modes (M : ℕ) (hM : 2 ≤ M) (k : ℤ) (hk : -(M:ℤ) < k) :
    0 < (M:ℤ)^2+k := by
  have h : (2:ℤ) ≤ M := by exact_mod_cast hM
  nlinarith

theorem reflected_readout (p q t η : ℝ) (hp : t^2*(1-η) ≤ p) (hq : q ≤ t^2*η) :
    t^2*(1-2*η) ≤ p-q := by linarith

theorem midpoint_example (η : ℝ)
    (h : η ≤ ((11/7:ℝ)/2^20)^2*(1+(1/4:ℝ)^2)/(5/10000)^2) :
    98008/100000 < (99/100:ℝ)^2*(1-2*η) := by linarith

theorem commensurate :
    720*1+241=(31:ℕ)^2 ∧ 720*2+241=(41:ℕ)^2 ∧ 720*3+241=(49:ℕ)^2 := by
  norm_num

theorem fluid (v r s : ℝ) (hv : 1 ≤ v) (hr : |r| ≤ 1/2) (hs : |s| ≤ 1/2) :
    0 < v-r ∧ v-r < 3*v ∧ 0 < 4*v-4*r+s ∧ 4*v-4*r+s < 3*(4*v-r) := by
  rcases abs_le.mp hr with ⟨_,_⟩
  rcases abs_le.mp hs with ⟨_,_⟩
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩

#print axioms twist
#print axioms periodic
#print axioms unwind
#print axioms lap_counter
#print axioms ground_state
#print axioms optimal
#print axioms saturated
#print axioms sine_step
#print axioms sharp_sine
#print axioms deformed
#print axioms circular_chord
#print axioms positive_modes
#print axioms reflected_readout
#print axioms midpoint_example
#print axioms commensurate
#print axioms fluid
end
end Cycle
