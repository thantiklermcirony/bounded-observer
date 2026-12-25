import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Meter
open Real Finset
open scoped InnerProductSpace
noncomputable section

theorem separation (t a : ℝ) (h : 1/4 ≤ |sin a|) :
    1/8 ≤ |sin t| ∨ 1/8 ≤ |sin (t-a)| := by
  have bound : |sin a| ≤ |sin t| + |sin (t-a)| := by
    calc
      |sin a| = |sin t*cos (t-a) - cos t*sin (t-a)| := by
        rw [← sin_sub,sub_sub_cancel]
      _ ≤ |sin t*cos (t-a)| + |cos t*sin (t-a)| := abs_sub _ _
      _ ≤ _ := by
        rw [abs_mul,abs_mul]
        exact add_le_add
          (mul_le_of_le_one_right (abs_nonneg _) (abs_cos_le_one _))
          (mul_le_of_le_one_left (abs_nonneg _) (abs_cos_le_one _))
  rcases le_or_gt (1/8 : ℝ) |sin t| with a|a
  · exact Or.inl a
  · exact Or.inr (by linarith)

theorem select (t a p d : ℝ) (h : 1/4 ≤ |sin a|) (lo : 0 ≤ p) (hi : p ≤ 1)
    (wall : p*sin (t-a)^2+(1-p)*sin t^2 ≤ d^2) :
    (1/8 ≤ |sin t| ∧ 1-p ≤ (8*d)^2) ∨ (|sin t| < 1/8 ∧ p ≤ (8*d)^2) := by
  have sq (v : ℝ) (hv : 1/8 ≤ |v|) : 1/64 ≤ v^2 := by
    nlinarith [sq_abs v]
  rcases le_or_gt (1/8 : ℝ) |sin t| with big|small
  · left
    exact ⟨big,by linarith [mul_nonneg lo (sq_nonneg (sin (t-a))),
      mul_le_mul_of_nonneg_left (sq _ big) (sub_nonneg.mpr hi)]⟩
  · right
    have b := (separation t a h).resolve_left (not_le.mpr small)
    exact ⟨small,by linarith [mul_nonneg (sub_nonneg.mpr hi) (sq_nonneg (sin t)),
      mul_le_mul_of_nonneg_left (sq _ b) lo]⟩

theorem distance (d b : ℝ) (lo : 0 ≤ b) (hi : b ≤ 1) (h : 1-b^2 ≤ (8*d)^2) :
    2-2*b ≤ 128*d^2 := by
  nlinarith [mul_nonneg lo (sub_nonneg.mpr hi),sq_nonneg d]


-- x = 1/W. Scale both integrated masses by 1/W.
theorem centered (n m N p x d : ℝ)
    (lo : 0 ≤ p) (hi : p ≤ 1)
    (he : |n-p*N| ≤ 288*d+40*x) (hm : |m-N| ≤ 288*d+40*x) :
    |n-p*m| ≤ 576*d+80*x := by
  rw [show n-p*m = (n-p*N) - p*(m-N) by ring]
  apply (abs_sub _ _).trans
  rw [abs_mul, abs_of_nonneg lo]
  linarith [mul_le_of_le_one_left (abs_nonneg (m-N)) hi]

theorem mode (m n d x : ℝ) (hx : 0 ≤ x) (hd : 0 ≤ d)
    (mass : 4 ≤ m) (num : |n| ≤ 576*d+80*x) :
    |n/m| ≤ 144*d+20*x := by
  rw [abs_div,abs_of_pos (by linarith : 0 < m), div_le_iff₀ (by linarith : 0 < m)]
  linarith [mul_le_mul_of_nonneg_left mass (by linarith : 0 ≤ 144*d+20*x)]

theorem budget (x d bad good other : ℝ)
    (hx : 0 ≤ x) (hd : 0 ≤ d) (hd' : d ≤ 1/1000000)
    (hb : 0 ≤ bad) (cap : bad*(99/100) ≤ 16*(8*d)^2)
    (hg : |good| ≤ 144*d+20*x) (ho : |other| ≤ 1) :
    |(1-bad)*good + bad*other| ≤ 150*d+21*x := by
  have hh : bad ≤ d := by nlinarith [mul_le_mul_of_nonneg_left hd' hd]
  apply (abs_add_le _ _).trans
  rw [abs_mul,abs_mul,abs_of_nonneg hb,abs_of_nonneg (by linarith : 0 ≤ 1-bad)]
  linarith only [hx,hd,hh,hg,mul_le_of_le_one_right hb ho,
    mul_le_of_le_one_left (abs_nonneg good) (by linarith : 1-bad ≤ 1)]

theorem mean {ι : Type*} (s : Finset ι) (w g : ι → ℝ) (a : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hn : ∑ i ∈ s, w i = 1)
    (h : ∀ i ∈ s, |g i| ≤ a) : |∑ i ∈ s, w i*g i| ≤ a := by
  calc
    _ ≤ ∑ i ∈ s, |w i*g i| := abs_sum_le_sum_abs _ _
    _ ≤ ∑ i ∈ s, w i*a := by
      apply sum_le_sum
      intro i hi
      rw [abs_mul, abs_of_nonneg (hw i hi)]
      exact mul_le_mul_of_nonneg_left (h i hi) (hw i hi)
    _ = _ := by rw [← sum_mul,hn,one_mul]

variable {E ι : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

theorem column_sum {v : ι → E} (hv : Orthonormal ℂ v)
    (s : Finset ι) {d : ℕ} (x : Fin d → E) (hx : ∀ j, ‖x j‖ = 1) :
    (∑ i ∈ s, ∑ j, ‖⟪v i,x j⟫_ℂ‖^2) ≤ (d:ℝ) := by
  rw [sum_comm]
  calc
    _ ≤ ∑ _ : Fin d, (1 : ℝ) := by
      apply sum_le_sum
      intro j _
      have q : ∑ i ∈ s, ‖⟪v i,x j⟫_ℂ‖ ^ 2 ≤ ‖x j‖ ^ 2 := hv.sum_inner_products_le (x j)
      simpa only [hx,one_pow] using q
    _ = _ := by simp

theorem bad_mass {v : ι → E} (hv : Orthonormal ℂ v)
    (s : Finset ι) {d : ℕ} (x : Fin d → E) (hx : ∀ j, ‖x j‖ = 1)
    (b : Fin d) (a : ℝ) (small : ∀ i ∈ s,
     ‖⟪v i,x b⟫_ℂ‖^2 ≤ a^2 * ∑ j, ‖⟪v i,x j⟫_ℂ‖^2) :
    (∑ i ∈ s, ‖⟪v i,x b⟫_ℂ‖^2) ≤ a^2 * d := by
  apply (sum_le_sum small).trans
  rw [← mul_sum]
  exact mul_le_mul_of_nonneg_left (column_sum hv s x hx) (sq_nonneg a)

theorem stationary {v : ι → E} (hv : Orthonormal ℂ v) (bad good : Finset ι)
    (input : Fin 16 → E) (unit : ∀ j, ‖input j‖ = 1) (b : Fin 16)
    (x d kept other : ℝ) (hx : 0 ≤ x) (hd : 0 ≤ d) (hd' : d ≤ 1/1000000)
    (hm : 99/100 ≤ kept) (ho : |other| ≤ 1)
    (small : ∀ i ∈ bad, ‖⟪v i,input b⟫_ℂ‖^2 ≤ (8*d)^2 * ∑ j, ‖⟪v i,input j⟫_ℂ‖^2)
    (w m n : ι → ℝ) (hw : ∀ i ∈ good, 0 ≤ w i) (one : ∑ i ∈ good, w i = 1)
    (mass : ∀ i ∈ good, 4 ≤ m i)
    (num : ∀ i ∈ good, |n i| ≤ 576*d+80*x) :
    let p := (∑ i ∈ bad, ‖⟪v i,input b⟫_ℂ‖^2)/kept
    |(1-p)*(∑ i ∈ good, w i*(n i/m i))+p*other| ≤ 150*d+21*x := by
  let p := (∑ i ∈ bad, ‖⟪v i,input b⟫_ℂ‖^2)/kept
  have hp : 0 < kept := by linarith
  have pp : 0 ≤ p := div_nonneg (sum_nonneg (fun i _ => sq_nonneg _)) hp.le
  have cap : p*(99/100) ≤ 16*(8*d)^2 := by
    apply (mul_le_mul_of_nonneg_left hm pp).trans
    dsimp [p]
    rw [div_mul_cancel₀ _ hp.ne',mul_comm]
    simpa using bad_mass hv bad input unit b (8*d) small
  apply budget x d p _ _ hx hd hd' pp cap _ ho
  exact mean good w (fun i => n i/m i) _ hw one
    (fun i hi => mode _ _ _ _ hx hd (mass i hi) (num i hi))

end
end Meter

#print axioms Meter.separation
#print axioms Meter.select
#print axioms Meter.distance
#print axioms Meter.centered
#print axioms Meter.mode
#print axioms Meter.budget
#print axioms Meter.mean
#print axioms Meter.column_sum
#print axioms Meter.bad_mass
#print axioms Meter.stationary
