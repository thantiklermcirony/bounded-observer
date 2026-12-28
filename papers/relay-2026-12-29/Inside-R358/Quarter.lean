import Mathlib.Basic.Complex.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R358. Exact two-step separation for a one-dimensional final outcome.
Each path contributes one complex amplitude in that outcome.
The detector dimension argument and the explicit fixed unitary realizing
equality are given separately in Quarter.md.
-/
noncomputable section
namespace Quarter358

def gap : ℝ := (Real.sqrt 5 - 1)/8

theorem gap_pos : 0 < gap := by
  unfold gap
  nlinarith [Real.sqrt_nonneg 5, Real.sq_sqrt (show (0:ℝ) ≤ 5 by norm_num)]

theorem gap_eq : 4*gap^2 + gap = 1/4 := by
  unfold gap
  nlinarith [Real.sq_sqrt (show (0:ℝ) ≤ 5 by norm_num)]

theorem gap_small : gap < 1/4 := by
  nlinarith [gap_eq,gap_pos]

theorem lower_product {a b t : ℝ} (hi : t ≤ 1/4)
    (ha : 1/4 - t ≤ a) (hb : 1/4 - t ≤ b) (hs : 1/2 - t ≤ a+b) :
    1/4 - t ≤ 4*a*b := by
  nlinarith only [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hb),
    mul_nonneg (sub_nonneg.mpr hi) (sub_nonneg.mpr hs)]

theorem upper_radius {s x y t : ℝ}
    (p : |s+x-1/2| ≤ t) (n : |s-x-1/2| ≤ t) (i : |s+y-1/2| ≤ t) :
    x^2 + y^2 ≤ 4*t^2 := by
  obtain ⟨p₁,p₂⟩ := abs_le.mp p
  obtain ⟨n₁,n₂⟩ := abs_le.mp n
  obtain ⟨i₁,i₂⟩ := abs_le.mp i
  have h₁ : 0 ≤ (2*t-(x-y))*(2*t+(x-y)) := mul_nonneg (by linarith) (by linarith)
  have h₂ : 0 ≤ (2*t-(x+y))*(2*t+(x+y)) := mul_nonneg (by linarith) (by linarith)
  nlinarith only [h₁,h₂]

theorem sharp {a b x y t : ℝ}
    (pure : x^2+y^2 = 4*a*b)
    (ha : 1/4 - t ≤ a) (hb : 1/4 - t ≤ b)
    (p : |a+b+x-1/2| ≤ t) (n : |a+b-x-1/2| ≤ t) (i : |a+b+y-1/2| ≤ t) :
    gap ≤ t := by
  have lo := (abs_nonneg _).trans p
  by_contra! h
  have avg : 1/2 - t ≤ a+b := by linarith [(abs_le.mp p).1,(abs_le.mp n).1]
  have prod := lower_product (h.trans gap_small).le ha hb avg
  have up := upper_radius p n i
  nlinarith [gap_eq,gap_pos]

def q (u : ℂ) : ℝ := u.re^2 + u.im^2

theorem amplitudes (u v : ℂ) {t : ℝ}
    (ha : 1/4-t ≤ q u) (hb : 1/4-t ≤ q v)
    (p : |q (u+v)-1/2| ≤ t)
    (n : |q (-u+v)-1/2| ≤ t)
    (i : |q (Complex.I*u+v)-1/2| ≤ t) : gap ≤ t := by
  let x := 2*(u.re*v.re+u.im*v.im)
  let y := 2*(u.re*v.im-u.im*v.re)
  have hp : q (u+v) = q u + q v + x := by simp [q,x]; ring
  have hn : q (-u+v) = q u + q v - x := by simp [q,x]; ring
  have hi : q (Complex.I*u+v) = q u + q v + y := by simp [q,y]; ring
  rw [hp] at p
  rw [hn] at n
  rw [hi] at i
  exact sharp (by unfold x y q; ring) ha hb p n i

theorem saturate : (0:ℝ)^2 + (2*gap)^2 = 4*(1/4)*(1/4-gap) ∧
    (1:ℝ)/4+(1/4-gap)+2*gap=1/2+gap ∧
    (1:ℝ)/4+(1/4-gap)=1/2-gap := by
  refine ⟨?_, by ring, by ring⟩
  nlinarith only [gap_eq]

theorem averaged_phase {c d x y s t : ℝ} (disk : c^2+d^2 ≤ 1)
    (p : |s+x-1/2| ≤ t) (n : |s-x-1/2| ≤ t) (i : |s+(c*x+d*y)-1/2| ≤ t) :
    d^2*(x^2+y^2) ≤ 4*t^2 := by
  let z := c*x+d*y
  change |s+z-1/2| ≤ t at i
  obtain ⟨p₁,p₂⟩ := abs_le.mp p
  obtain ⟨n₁,n₂⟩ := abs_le.mp n
  obtain ⟨i₁,i₂⟩ := abs_le.mp i
  have h₁ : 0 ≤ (2*t-(x-z))*(2*t+(x-z)) := mul_nonneg (by linarith) (by linarith)
  have h₂ : 0 ≤ (2*t-(x+z))*(2*t+(x+z)) := mul_nonneg (by linarith) (by linarith)
  have w₁ : 0 ≤ (1+c)/2 := by nlinarith [sq_nonneg (1+c),sq_nonneg d]
  have w₂ : 0 ≤ (1-c)/2 := by nlinarith [sq_nonneg (1-c),sq_nonneg d]
  have H := add_nonneg (add_nonneg (mul_nonneg w₁ h₁) (mul_nonneg w₂ h₂))
    (mul_nonneg (sub_nonneg.mpr disk) (sq_nonneg x))
  unfold z at H
  linarith only [show 0 ≤ 4*t^2-d^2*(x^2+y^2) by nlinarith only [H]]

theorem defect {a b x y t c d : ℝ} (disk : c^2+d^2 ≤ 1)
    (pure : x^2+y^2 = 4*a*b)
    (ha : 1/4-t ≤ a) (hb : 1/4-t ≤ b)
    (p : |a+b+x-1/2| ≤ t) (n : |a+b-x-1/2| ≤ t)
    (i : |a+b+(c*x+d*y)-1/2| ≤ t) : d^2*(1/4-t) ≤ 4*t^2 := by
  by_cases h : t ≤ 1/4
  · have avg : 1/2-t ≤ a+b := by linarith [(abs_le.mp p).1,(abs_le.mp n).1]
    have h₁ := lower_product h ha hb avg
    rw [←pure] at h₁
    exact (mul_le_mul_of_nonneg_left h₁ (sq_nonneg d)).trans (averaged_phase disk p n i)
  · exact le_trans (mul_nonpos_of_nonneg_of_nonpos (sq_nonneg d) (by linarith))
      (by nlinarith [sq_nonneg t])

theorem certified {t d : ℝ} (D : (19/20)^2 ≤ d^2)
    (H : d^2*(1/4-t) ≤ 4*t^2) (T : 0 ≤ t) : 3/20 < t := by
  by_contra! h
  have u := mul_le_mul_of_nonneg_right D (show 0 ≤ 1/4-t by linarith)
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ 3/20+t by linarith)]

end Quarter358

#print axioms Quarter358.gap_pos
#print axioms Quarter358.gap_eq
#print axioms Quarter358.gap_small
#print axioms Quarter358.lower_product
#print axioms Quarter358.upper_radius
#print axioms Quarter358.sharp
#print axioms Quarter358.amplitudes
#print axioms Quarter358.saturate
#print axioms Quarter358.averaged_phase
#print axioms Quarter358.defect
#print axioms Quarter358.certified
