import Mathlib.Analysis.SpecialFunctions.Arsinh
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Cost
open Finset Real
noncomputable section
variable {ι : Type*} {s : Finset ι} {m b ε : ι → ℝ} {B : ℝ}

def F (x : ℝ) := Real.sin (min x π / 2)
def angle (p : ℝ) := 2 * Real.arcsin (1 - 2*p)

-- The physical, sectorwise trace-distance input is the premise h.
theorem invert {p x : ℝ} (hx : 0 ≤ x) (h : 1 - 2*p ≤ F x) :
    angle p ≤ x := by
  have a : 0 ≤ min x π := le_min hx pi_pos.le
  have b := min_le_right x π
  have c := arcsin_le_arcsin h
  unfold F at c
  rw [arcsin_sin (by linarith [pi_pos]) (by linarith)] at c
  unfold angle
  linarith [min_le_left x π]

theorem acauchy (s : Finset ι) (hm : ∀ i ∈ s, 0 ≤ m i) (hb : ∀ i ∈ s, 0 ≤ b i) :
    (∑ i ∈ s, √(m i * b i))^2 ≤ (∑ i ∈ s, m i) * ∑ i ∈ s, b i := by
  have t := sum_mul_sq_le_sq_mul_sq s (fun i => √(m i)) (fun i => √(b i))
  have a : (∑ i ∈ s, √(m i * b i)) = ∑ i ∈ s, √(m i) * √(b i) :=
    sum_congr rfl (fun i hi => Real.sqrt_mul (hm i hi) _)
  have cm : (∑ i ∈ s, (√(m i))^2) = ∑ i ∈ s, m i :=
    sum_congr rfl (fun i hi => Real.sq_sqrt (hm i hi))
  have cb : (∑ i ∈ s, (√(b i))^2) = ∑ i ∈ s, b i :=
    sum_congr rfl (fun i hi => Real.sq_sqrt (hb i hi))
  rw [cm, cb] at t
  rwa [a]

theorem budget (hm : ∀ i ∈ s, 0 < m i) (hb : ∀ i ∈ s, 0 ≤ b i)
    (h : ∀ i ∈ s, 1 - 2*ε i ≤ F (m i * b i)) (sum : ∑ i ∈ s, b i ≤ B) :
    ∑ i ∈ s, angle (ε i) / m i ≤ B := by
  refine (sum_le_sum ?_).trans sum
  intro i hi
  apply (div_le_iff₀ (hm i hi)).mpr
  rw [mul_comm]
  exact invert (mul_nonneg (hm i hi).le (hb i hi)) (h i hi)

theorem quadratic (hm : ∀ i ∈ s, 0 ≤ m i) (hb : ∀ i ∈ s, 0 ≤ b i)
    (h : ∀ i ∈ s, 1 - 2*ε i ≤ F (m i * b i)) (sum : ∑ i ∈ s, b i ≤ B) :
    (∑ i ∈ s, √(angle (ε i)))^2 ≤ (∑ i ∈ s, m i) * B := by
  have a : (∑ i ∈ s, √(angle (ε i))) ≤ ∑ i ∈ s, √(m i * b i) :=
    sum_le_sum fun i hi => Real.sqrt_le_sqrt
      (invert (mul_nonneg (hm i hi) (hb i hi)) (h i hi))
  exact (pow_le_pow_left₀ (sum_nonneg (fun _ _ => Real.sqrt_nonneg _)) a 2).trans
    ((acauchy s hm hb).trans (mul_le_mul_of_nonneg_left sum (sum_nonneg hm)))

theorem shared {p : ℝ} (hp : p ≤ 1/2)
    (hm : ∀ i ∈ s, 0 ≤ m i) (hb : ∀ i ∈ s, 0 ≤ b i)
    (h : ∀ i ∈ s, 1 - 2*p ≤ F (m i * b i)) (sum : ∑ i ∈ s, b i ≤ B) :
    (s.card : ℝ)^2 * angle p ≤ (∑ i ∈ s, m i) * B := by
  have pos : 0 ≤ angle p := by
    have t := arcsin_le_arcsin (show (0:ℝ) ≤ 1-2*p by linarith)
    rw [Real.arcsin_zero] at t
    unfold angle
    linarith
  have a := quadratic (ε := fun _ => p) hm hb h sum
  rw [sum_const, nsmul_eq_mul, mul_pow, Real.sq_sqrt pos] at a
  exact a

theorem relax {x : ℝ} (hx : 0 ≤ x) : F x ≤ √(x/2) := by
  have lo : 0 ≤ min x π := le_min hx pi_pos.le
  by_cases t : x/2 ≤ 1
  · have a : F x ≤ x/2 := by
      unfold F
      exact (Real.sin_le (by linarith)).trans (by linarith [min_le_left x π])
    exact a.trans (Real.le_sqrt_of_sq_le (by nlinarith))
  · exact (Real.sin_le_one _).trans (Real.le_sqrt_of_sq_le (by linarith))

theorem coherence {c : ι → ℝ} (hm : ∀ i ∈ s, 0 ≤ m i) (hb : ∀ i ∈ s, 0 ≤ b i)
    (h : ∀ i ∈ s, 1-2*ε i ≤ 2*c i + F (m i*b i)) (sum : ∑ i ∈ s, b i ≤ B) :
    (s.card : ℝ)-2*(∑ i ∈ s, ε i) - √((∑ i ∈ s, m i)*B/2) ≤ 2*(∑ i ∈ s, c i) := by
  have half : (∑ i ∈ s, b i/2) ≤ B/2 := by
    simp only [div_eq_mul_inv, ← sum_mul]
    linarith
  have sq := (acauchy s (b := fun i => b i/2) hm
    (fun i hi => div_nonneg (hb i hi) (by norm_num))).trans
    (mul_le_mul_of_nonneg_left half (sum_nonneg hm))
  rw [← mul_div_assoc] at sq
  have upper := Real.le_sqrt_of_sq_le sq
  have w : ∀ i ∈ s, 1-2*ε i ≤ 2*c i + √(m i*(b i/2)) := by
    intro i hi
    rw [← mul_div_assoc]
    exact (h i hi).trans (add_le_add le_rfl (relax (mul_nonneg (hm i hi) (hb i hi))))
  have a := sum_le_sum w
  rw [sum_sub_distrib, sum_add_distrib, ← mul_sum, ← mul_sum, sum_const,
      nsmul_eq_mul,mul_one] at a
  linarith

-- Vacuum weight and the achievable coherent limit, assuming the indicated
-- distinguishability bound. Parity gives x = mean count. Without parity,
-- use x = 2 * mean count.
theorem parity {p x : ℝ} (hx : 0 ≤ x) (hp : p ≤ 1/2)
    (h : 1-2*p ≤ √(1-(max 0 (1-x))^2)) :
    1-2*√(p*(1-p)) ≤ x := by
  have t : 1-x ≤ 2*√(p*(1-p)) := by
    by_cases a : 1-x ≤ 0
    · linarith [Real.sqrt_nonneg (p*(1-p))]
    · have q := pow_le_pow_left₀ (by linarith : 0 ≤ 1-2*p) h 2
      have b : 0 ≤ 1-(max 0 (1-x))^2 := by
        rw [max_eq_right (by linarith : 0 ≤ 1-x)]
        nlinarith [mul_nonneg hx (show 0 ≤ 1-x by linarith)]
      rw [Real.sq_sqrt b, max_eq_right (by linarith : 0 ≤ 1-x)] at q
      have r : (1-x)/2 ≤ √(p*(1-p)) := Real.le_sqrt_of_sq_le (by nlinarith)
      linarith
  linarith

theorem optimal {p : ℝ} (lo : 0 ≤ p) (hi : p ≤ 1/2) :
    let q := 1/2-√(p*(1-p))
    0 ≤ q ∧ q ≤ 1/2 ∧ 1/2-√(q*(1-q)) = p ∧ 2*q = 1-2*√(p*(1-p)) := by
  have t := Real.sq_sqrt (mul_nonneg lo (by linarith : 0 ≤ 1-p))
  dsimp only
  refine ⟨by nlinarith [sq_nonneg (p-1/2)],by linarith [Real.sqrt_nonneg (p*(1-p))],?_,by ring⟩
  rw [show (1/2-√(p*(1-p)))*(1-(1/2-√(p*(1-p)))) = (1/2-p)^2 by nlinarith,
      Real.sqrt_sq (by linarith)]
  ring

-- Margolus-Levitin phase inequality in the form needed for one-sided readers.
theorem phase {t : ℝ} (ht : 0 ≤ t) : π/2 * (1-cos t) ≤ t+sin t := by
  by_cases h : π ≤ t
  · have a := Real.sin_le (sub_nonneg.mpr h)
    rw [Real.sin_sub_pi] at a
    nlinarith [show 0 ≤ π * (1 + cos t) from
      mul_nonneg pi_pos.le (by linarith [Real.neg_one_le_cos t])]
  by_cases k : t ≤ π/2
  · have a := mul_le_mul_of_nonneg_left (Real.one_sub_mul_le_cos ht k) pi_pos.le
    have eq : π*(1-2/π*t) = π - 2*t := by
      rw [mul_sub, mul_one, ← mul_assoc, mul_div_cancel₀ _ pi_pos.ne']
    rw [eq] at a
    linarith [Real.sin_nonneg_of_nonneg_of_le_pi ht (by linarith)]
  · let u := π-t
    have a : 0 ≤ u := by unfold u; linarith
    have b : u < π/2 := by unfold u; linarith
    have pos := Real.cos_pos_of_mem_Ioo (show u ∈ Set.Ioo (-(π/2)) (π/2) from
      ⟨by linarith [pi_pos],b⟩)
    have k := Real.le_tan a b
    rw [Real.tan_eq_sin_div_cos] at k
    have x := (le_div_iff₀ pos).mp k
    have l := mul_le_mul_of_nonneg_right b.le (sub_nonneg.mpr (Real.cos_le_one u))
    have y : π/2 * (1+cos u) ≤ π-u+sin u := by linarith
    unfold u at y
    rw [Real.cos_pi_sub, Real.sin_pi_sub] at y
    linarith

-- Averaging the preceding inequality over the unwrapped phase t
-- yields B >= π/2*(1-x)-y, where x,y are the mean cosine and sine.
-- z is the tested distinguishability and x²+y²+z² ≤ 1 follows from
-- the purification bound and convexity of the Euclidean unit ball.
theorem gap {x y z p : ℝ} (h : π/2*(1-x)-y ≤ B)
    (ball : x^2+y^2+z^2 ≤ 1) (hp : p ≤ 1/2) (dz : 1-2*p ≤ z) :
    π/2-2*√(π^2/4+1)*√(p*(1-p)) ≤ B := by
  have a : x^2+y^2 ≤ 4*(p*(1-p)) := by
    nlinarith [pow_le_pow_left₀ (by linarith : 0 ≤ 1-2*p) dz 2]
  have b : 0 ≤ p*(1-p) := by nlinarith [sq_nonneg x, sq_nonneg y]
  have c : (π/2*x+y)^2 ≤ (π^2/4+1)*(x^2+y^2) := by
    nlinarith [sq_nonneg (x-π/2*y)]
  have d : π/2*x+y ≤ √((π^2/4+1)*(4*(p*(1-p)))) :=
    Real.le_sqrt_of_sq_le (c.trans (mul_le_mul_of_nonneg_left a (by positivity)))
  rw [Real.sqrt_mul (by positivity : 0 ≤ π^2/4+1),
      Real.sqrt_mul (by norm_num : (0:ℝ) ≤ 4),
      show √(4:ℝ) = 2 by rw [show (4:ℝ) = 2^2 by norm_num, Real.sqrt_sq (by norm_num)]] at d
  linarith

theorem zeroError {x y z : ℝ} (h : π/2*(1-x)-y ≤ B)
    (ball : x^2+y^2+z^2 ≤ 1) (dz : 1 ≤ z) : π/2 ≤ B := by
  simpa using gap (p := 0) h ball (by norm_num) (by simpa using dz)

theorem threshold {a : ℝ} (ha : 0 < a) (d : ℝ) :
    π/2 ≤ 2 * arctan (sinh d / a) ↔ arsinh a ≤ d := by
  have h : π/2 ≤ 2 * arctan (sinh d / a) ↔ arctan 1 ≤ arctan (sinh d / a) := by
    rw [Real.arctan_one]
    constructor <;> intro hp <;> linarith
  rw [h, arctan_le_arctan_iff, le_div_iff₀ ha, one_mul,
      ← Real.arsinh_le_arsinh, Real.arsinh_sinh]

theorem oneParticle {x y z a d : ℝ} (ha : 0 < a)
    (h : π/2*(1-x)-y ≤ B) (ball : x^2+y^2+z^2 ≤ 1)
    (dz : 1 ≤ z) (one : B ≤ 2 * arctan (sinh d / a)) : arsinh a ≤ d :=
  (threshold ha d).mp ((zeroError h ball dz).trans one)

theorem meanSquare {w : ι → ℝ} (hw : ∀ i ∈ s, 0 ≤ w i) (hw1 : ∑ i ∈ s, w i = 1)
    (x : ι → ℝ) : (∑ i ∈ s, w i * x i)^2 ≤ ∑ i ∈ s, w i * (x i)^2 := by
  let c := ∑ i ∈ s, w i * x i
  have h : ∀ i ∈ s, 2*c*(w i*x i)-c^2*w i ≤ w i * (x i)^2 := by
    intro i hi
    linarith [mul_nonneg (hw i hi) (sq_nonneg (x i - c))]
  have a := sum_le_sum h
  rw [sum_sub_distrib, ← mul_sum, ← mul_sum, hw1] at a
  change 2*c*c-c^2*1 ≤ _ at a
  change c^2 ≤ _
  linarith

theorem phaseMean {w t : ι → ℝ} (hw : ∀ i ∈ s, 0 ≤ w i) (hw1 : ∑ i ∈ s, w i = 1)
    (ht : ∀ i ∈ s, 0 ≤ t i) :
    π/2*(1-∑ i ∈ s, w i * cos (t i)) - (∑ i ∈ s, w i * sin (t i)) ≤
      ∑ i ∈ s, w i * t i := by
  have h : ∀ i ∈ s, π/2*(w i-w i*cos (t i))-w i*sin (t i) ≤ w i*t i := by
    intro i hi
    linarith [mul_le_mul_of_nonneg_left (phase (ht i hi)) (hw i hi)]
  have a := sum_le_sum h
  rwa [sum_sub_distrib, ← mul_sum, sum_sub_distrib, hw1] at a

theorem mixedGap {w x y d r : ι → ℝ} {p : ℝ} (hw : ∀ i ∈ s, 0 ≤ w i)
    (hw1 : ∑ i ∈ s, w i = 1) (cost : ∀ i ∈ s, π/2*(1-x i)-y i ≤ r i)
    (ball : ∀ i ∈ s, (x i)^2+(y i)^2+(d i)^2 ≤ 1)
    (hp : p ≤ 1/2) (readout : 1-2*p ≤ ∑ i ∈ s, w i*d i) :
    π/2-2*√(π^2/4+1)*√(p*(1-p)) ≤ ∑ i ∈ s, w i*r i := by
  apply gap (x := ∑ i ∈ s, w i*x i) (y := ∑ i ∈ s, w i*y i) _ _ hp readout
  · have h : ∀ i ∈ s, π/2*(w i-w i*x i)-w i*y i ≤ w i*r i := by
      intro i hi
      linarith [mul_le_mul_of_nonneg_left (cost i hi) (hw i hi)]
    have a := sum_le_sum h
    rwa [sum_sub_distrib, ← mul_sum, sum_sub_distrib, hw1] at a
  · have h : ∀ i ∈ s, w i*(x i)^2+w i*(y i)^2+w i*(d i)^2 ≤ w i := by
      intro i hi
      linarith [mul_le_mul_of_nonneg_left (ball i hi) (hw i hi)]
    have a := sum_le_sum h
    rw [sum_add_distrib, sum_add_distrib, hw1] at a
    linarith [meanSquare hw hw1 x, meanSquare hw hw1 y, meanSquare hw hw1 d]

end
end Cost

#print axioms Cost.invert
#print axioms Cost.acauchy
#print axioms Cost.budget
#print axioms Cost.quadratic
#print axioms Cost.shared
#print axioms Cost.relax
#print axioms Cost.coherence
#print axioms Cost.parity
#print axioms Cost.optimal
#print axioms Cost.phase
#print axioms Cost.gap
#print axioms Cost.zeroError
#print axioms Cost.threshold
#print axioms Cost.oneParticle
#print axioms Cost.meanSquare
#print axioms Cost.phaseMean
#print axioms Cost.mixedGap
