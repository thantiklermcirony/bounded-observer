import Mathlib
noncomputable section
namespace Filtered

def evenLeak (x b : ℝ) := 3*x*(b-x)/((x+1)*(x+4))
def residual (x b : ℝ) := x*(x-b)^2/((x+1)*(x+4)*(x+9))

theorem difference (x b : ℝ) (hx : 0 ≤ x) :
    x*((b+1)/(x+1)-(b+4)/(x+4)) = evenLeak x b := by
  unfold evenLeak
  field_simp
  ring

theorem suppressed (x b : ℝ) (hx : 0 ≤ x) :
    evenLeak x b ^ 2 ≤ 12*residual x b := by
  have h : 9*x*(x+9) ≤ 12*((x+1)*(x+4)) := by nlinarith [sq_nonneg (2*x-7)]
  have y : evenLeak x b ^ 2 = residual x b * (9*x*(x+9)/((x+1)*(x+4))) := by
    unfold residual evenLeak
    field_simp
    ring
  rw [y,mul_comm 12]
  exact mul_le_mul_of_nonneg_left ((div_le_iff₀ (by positivity)).mpr h)
    (by unfold residual; positivity)

variable {X : Type*} [AddCommGroup X] [Module ℝ X]

theorem cancel (B : X →ₗ[ℝ] X →ₗ[ℝ] ℝ) (V E : X)
    (sym : B E V = B V E) :
    B (V-E) (V+E) = B V V - B E E := by
  simp only [map_sub,map_add,LinearMap.sub_apply,sym]
  ring

def weight (s : ℕ) : ℝ := ((1/2 : ℝ)^s - 1/4)^2

theorem bounds (s : ℕ) :
    weight s ≤ 9/16 ∧ (s ≠ 2 → 1/64 ≤ weight s) := by
  unfold weight
  have a : 0 ≤ (1/2:ℝ)^s := by positivity
  have b : (1/2:ℝ)^s ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  constructor
  · nlinarith [mul_nonneg a (sub_nonneg.mpr b)]
  · intro h
    by_cases l : 3 ≤ s
    · have c : (1/2:ℝ)^s ≤ (1/2:ℝ)^3 :=
        pow_le_pow_of_le_one (by norm_num) (by norm_num) l
      nlinarith [sq_nonneg ((1/2:ℝ)^s-1/8)]
    · have z : s=0 ∨ s=1 := by omega
      rcases z with z|z <;> rw [z] <;> norm_num

theorem budget {ι : Type*} [Fintype ι] (s : ι → ℕ) (v e : ι → ℝ)
    (v0 : ∀ i, 0 ≤ v i) (e0 : ∀ i, 0 ≤ e i)
    (L : ℝ) (leak : ∑ i, e i ≤ 12*L) :
    (∑ i, if s i = 2 then 0 else v i) ≤
    64*((∑ i, weight (s i)*(v i-e i)) + 27/4*L) := by
  have step (i : ι) : (if s i = 2 then 0 else v i) ≤
      64*(weight (s i)*(v i-e i)) + 36*e i := by
    have first := mul_le_mul_of_nonneg_right (bounds (s i)).1 (e0 i)
    split
    · next h => simp [h,weight]; linarith [e0 i]
    · next h =>
      have second := mul_le_mul_of_nonneg_right ((bounds (s i)).2 h) (v0 i)
      linarith
  have h := Finset.sum_le_sum (s := Finset.univ) (fun i _ => step i)
  rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum] at h
  linarith

end Filtered

#print axioms Filtered.difference
#print axioms Filtered.suppressed
#print axioms Filtered.cancel
#print axioms Filtered.bounds
#print axioms Filtered.budget
