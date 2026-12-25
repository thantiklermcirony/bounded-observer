import Mathlib.Analysis.InnerProductSpace.Orthonormal
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Stationary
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
    2-2*b ≤ (12*d)^2 := by
  nlinarith [mul_nonneg lo (sub_nonneg.mpr hi),sq_nonneg d]

theorem echo (n x y : ℝ) :
    (n*x+y)^2-(n*x-y)^2=4*n*x*y := by ring

theorem swap_inverse {M : Type*} [Monoid M] (v w b u V W : M)
    (left : V * v = 1) (right : W * w = 1) (inv : u*b = 1) :
    (W*u*V)*(v*b*w) = 1 := by
  simp only [mul_assoc]
  rw [← mul_assoc V v,left,one_mul,← mul_assoc u b,inv,one_mul,right]

theorem two_channels (x a b : ℝ) :
    (a*cos x+b*sin x)^2 = (a^2+b^2)/2+(a^2-b^2)/2*cos (2*x)+a*b*sin (2*x) := by
  rw [cos_two_mul,sin_two_mul]
  linear_combination b^2 * sin_sq_add_cos_sq x

-- Center a good-mode integral at the target. All masses are divided
-- by the plateau weight times its length. x = 1/L.
theorem mode (m n d x : ℝ) (hx : 0 ≤ x) (hd : 0 ≤ d)
    (mass : 99/100 ≤ m) (num : |n| ≤ 27*d+1501*x) :
    |n/m| ≤ 28*d+1520*x := by
  rw [abs_div,abs_of_pos (by linarith : 0 < m), div_le_iff₀ (by linarith : 0 < m)]
  linarith [mul_le_mul_of_nonneg_left mass (by linarith : 0 ≤ 28*d+1520*x)]

theorem budget (x d ξ bad good other : ℝ)
    (hx : 0 ≤ x) (hd : 0 ≤ d) (hd' : d ≤ 1/1000000)
    (link : d ≤ ξ+x/10) (hξ : 0 ≤ ξ)
    (hb : 0 ≤ bad) (cap : bad*(99/100) ≤ 4*(8*d)^2)
    (hg : |good| ≤ 28*d+1520*x) (ho : |other| ≤ 1) :
    |(1-bad)*good + bad*other| ≤ 32*ξ+1700*x := by
  have hh : bad ≤ d := by nlinarith [mul_le_mul_of_nonneg_left hd' hd]
  apply (abs_add_le _ _).trans
  rw [abs_mul,abs_mul,abs_of_nonneg hb,abs_of_nonneg (by linarith : 0 ≤ 1-bad)]
  linarith only [hξ, hx, hh, link, hg, mul_le_of_le_one_right hb ho,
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
    (input : Fin 4 → E) (unit : ∀ j, ‖input j‖ = 1) (b : Fin 4)
    (x d ξ kept other : ℝ) (hx : 0 ≤ x) (hd : 0 ≤ d) (hd' : d ≤ 1/1000000)
    (link : d ≤ ξ+x/10) (hξ : 0 ≤ ξ) (hm : 99/100 ≤ kept) (ho : |other| ≤ 1)
    (small : ∀ i ∈ bad, ‖⟪v i,input b⟫_ℂ‖^2 ≤ (8*d)^2 * ∑ j, ‖⟪v i,input j⟫_ℂ‖^2)
    (w m n : ι → ℝ) (hw : ∀ i ∈ good, 0 ≤ w i) (one : ∑ i ∈ good, w i = 1)
    (mass : ∀ i ∈ good, 99/100 ≤ m i)
    (num : ∀ i ∈ good, |n i| ≤ 27*d+1501*x) :
    let p := (∑ i ∈ bad, ‖⟪v i,input b⟫_ℂ‖^2)/kept
    |(1-p)*(∑ i ∈ good, w i*(n i/m i))+p*other| ≤ 32*ξ+1700*x := by
  let p := (∑ i ∈ bad, ‖⟪v i,input b⟫_ℂ‖^2)/kept
  have hp : 0 < kept := by linarith
  have pp : 0 ≤ p := div_nonneg (sum_nonneg (fun i _ => sq_nonneg _)) hp.le
  have cap : p*(99/100) ≤ 4*(8*d)^2 := by
    apply (mul_le_mul_of_nonneg_left hm pp).trans
    dsimp [p]
    rw [div_mul_cancel₀ _ hp.ne',mul_comm]
    simpa using bad_mass hv bad input unit b (8*d) small
  apply budget x d ξ p _ _ hx hd hd' link hξ pp cap _ ho
  exact mean good w (fun i => n i/m i) _ hw one
    (fun i hi => mode _ _ _ _ hx hd (mass i hi) (num i hi))

end
end Stationary

#print axioms Stationary.separation
#print axioms Stationary.select
#print axioms Stationary.distance
#print axioms Stationary.echo
#print axioms Stationary.swap_inverse
#print axioms Stationary.two_channels
#print axioms Stationary.mode
#print axioms Stationary.budget
#print axioms Stationary.mean
#print axioms Stationary.column_sum
#print axioms Stationary.bad_mass
#print axioms Stationary.stationary
