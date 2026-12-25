import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Twin
variable {ι : Type*} [Fintype ι]

omit [Fintype ι] in
/-- Zero exchange disagreement forces the two tables to differ only by scale. -/
theorem prop (u v : ι → ℂ) (k : ι) (live : v k ≠ 0)
    (agree : ∀ i j, u i * v j = v i * u j) :
    ∃ z : ℂ, ∀ i, u i = z * v i := by
  refine ⟨u k / v k, fun i => ?_⟩
  rw [div_mul_eq_mul_div,eq_div_iff live,agree i k,mul_comm]

theorem sameSize (u v : ι → ℂ) (z : ℂ)
    (left : ∑ i, Complex.normSq (u i) = 1)
    (right : ∑ i, Complex.normSq (v i) = 1)
    (scale : ∀ i, u i = z * v i) : Complex.normSq z = 1 := by
  simp_rw [scale, Complex.normSq_mul, ← Finset.mul_sum, right, mul_one] at left
  exact left

noncomputable def misfit (w : ι → ℝ) (u v : ι → ℂ) :=
  ∑ i, ∑ j, w i*w j*Complex.normSq (u i*v j-v i*u j)

theorem rigid (w : ι → ℝ) (u v : ι → ℂ)
    (left : ∑ i, Complex.normSq (u i) = 1)
    (right : ∑ i, Complex.normSq (v i) = 1)
    (pos : ∀ i, 0 < w i) :
    misfit w u v = 0 ↔ ∃ z : ℂ, Complex.normSq z = 1 ∧ ∀ i, u i = z*v i := by
  constructor
  · intro zero
    have h (i j : ι) : 0 ≤ w i*w j*Complex.normSq (u i*v j-v i*u j) :=
      mul_nonneg (mul_pos (pos i) (pos j)).le (Complex.normSq_nonneg _)
    have e (i j : ι) : u i*v j=v i*u j := by
      have hi := (Finset.sum_eq_zero_iff_of_nonneg
        (fun a _ => Finset.sum_nonneg (fun b _ => h a b))).mp zero i (Finset.mem_univ i)
      have hj := (Finset.sum_eq_zero_iff_of_nonneg (fun b _ => h i b)).mp hi j (Finset.mem_univ j)
      have hz := (mul_eq_zero.mp hj).resolve_left (mul_pos (pos i) (pos j)).ne'
      exact sub_eq_zero.mp (Complex.normSq_eq_zero.mp hz)
    have ex : ∃ k, v k ≠ 0 := by
      by_contra! hv
      simp [hv] at right
    obtain ⟨k,hk⟩ := ex
    obtain ⟨z,hz⟩ := prop u v k hk e
    exact ⟨z,sameSize u v z left right hz,hz⟩
  · rintro ⟨z,_,hz⟩
    have h (i j : ι) : u i*v j-v i*u j=0 := by rw [hz i,hz j]; ring
    simp [misfit,h]

theorem amplitude (c s : ℝ) :
    c*(c^2-s^2)+s*(2*s*c)/2=c^3 := by
  ring

theorem detection (x : ℝ) (lo : 0≤x) (hi : x≤1) :
    x ≤ 1-(1-x)^3 ∧ 1-(1-x)^3 ≤ 3*x := by
  have a := mul_nonneg lo (mul_nonneg (sub_nonneg.mpr hi) (show 0 ≤ 2-x by linarith))
  have b := mul_nonneg (sq_nonneg x) (show 0 ≤ 3-x by linarith)
  constructor <;> linarith

/-- Opposite references eliminate the unknown common timing scale. -/
theorem calibrate (m p z h r d f : ℝ) (nz : f ≠ 0) (positive : r ≠ 0)
    (minus : m=f*(h+r+2*d)) (plus : p=f*(h+r-2*d)) (base : z=f*h) :
    r*(m-p)/(2*(m+p-2*z)) = d := by
  rw [minus,plus,base]
  have k : 2*(f*(h+r+2*d)+f*(h+r-2*d)-2*(f*h))=4*f*r := by ring
  rw [k,div_eq_iff (by exact mul_ne_zero (mul_ne_zero (by norm_num) nz) positive)]
  ring

end Twin
#print axioms Twin.prop
#print axioms Twin.sameSize
#print axioms Twin.rigid
#print axioms Twin.amplitude
#print axioms Twin.detection
#print axioms Twin.calibrate
