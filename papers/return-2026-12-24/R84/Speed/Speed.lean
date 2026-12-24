import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.SpecialFunctions.Trigonometric.InverseDeriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Sharp time bound for the reduced survival coordinate.
    The four-spin reduction is derived in README.md and verified by check.py. -/

open Real Set
namespace RecordSpeed
noncomputable section

def variance (u v : ℝ) : ℝ := (u-v)^2 / 4 + (u+v)^2 / 2

theorem deficit (J u v : ℝ) :
    2*J^2 - variance u v = (J^2-u^2) + (J^2-v^2) + (u-v)^2/4 := by
  unfold variance
  ring

theorem variance_bound {J u v : ℝ} (hu : u^2 ≤ J^2) (hv : v^2 ≤ J^2) :
    variance u v ≤ 2*J^2 := by
  linarith [deficit J u v, sq_nonneg (u-v)]

theorem extremal {J c d e f : ℝ}
    (hc : c ∈ Icc 0 J) (hd : d ∈ Icc 0 J) (he : e ∈ Icc 0 J) (hf : f ∈ Icc 0 J)
    (h : variance (c-d) (e-f) = 2*J^2) :
    (c=J ∧ d=0 ∧ e=J ∧ f=0) ∨ (c=0 ∧ d=J ∧ e=0 ∧ f=J) := by
  obtain ⟨hc0,hc1⟩ := hc
  obtain ⟨hd0,hd1⟩ := hd
  obtain ⟨he0,he1⟩ := he
  obtain ⟨hf0,hf1⟩ := hf
  have hu : (c-d)^2 ≤ J^2 := by
    nlinarith [mul_nonneg (show 0 ≤ J-c+d by linarith) (show 0 ≤ J+c-d by linarith)]
  have hv : (e-f)^2 ≤ J^2 := by
    nlinarith [mul_nonneg (show 0 ≤ J-e+f by linarith) (show 0 ≤ J+e-f by linarith)]
  have ht := deficit J (c-d) (e-f)
  have huv : c-d = e-f := by nlinarith [sq_nonneg (c-d-(e-f))]
  have hus : (c-d)^2 = J^2 := by linarith [sq_nonneg (c-d-(e-f))]
  rcases sq_eq_sq_iff_eq_or_eq_neg.mp hus with hp|hn
  · left
    exact ⟨by linarith, by linarith, by linarith, by linarith⟩
  · right
    exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem resonance {a b g : ℝ} (h : a-b+g/2 = a+b) : b = g/4 := by
  linarith

/-- Real/imaginary parts x,y of B, l,m of A, r,s of Z in a normalized
    one-down state. The diagonal energy cancels from the derivative. -/
theorem survival_rate (x y l m r s h w : ℝ)
    (hn : x^2+y^2+l^2+m^2+r^2+s^2=1) :
    (4*(x*(h*m+w*s)-y*(h*l+w*r)))^2 ≤
    4*(h^2+w^2)*(1-(2*(x^2+y^2)-1)^2) := by
  have hid : 1-(2*(x^2+y^2)-1)^2 = 4*(x^2+y^2)*(l^2+m^2+r^2+s^2) := by
    rw [show l^2+m^2+r^2+s^2=1-(x^2+y^2) by linarith]
    ring
  rw [hid]
  apply sub_nonneg.mp
  convert_to 0 ≤ 16*((x*(h*l+w*r)+y*(h*m+w*s))^2 +
    (x^2+y^2)*((h*r-w*l)^2+(h*s-w*m)^2)) using 1
  · ring
  · positivity

/-- Integrate without an assumption that q stays strictly inside the interval. -/
theorem angular_bound {T C : ℝ} {q dq : ℝ → ℝ}
    (ht : 0 ≤ T) (hc : 0 ≤ C) (h0 : q 0 = 1)
    (hq : ∀ x ∈ Icc 0 T, q x ∈ Icc (-1) 1)
    (hd : ∀ x ∈ Icc 0 T, HasDerivAt q (dq x) x)
    (hb : ∀ x ∈ Icc 0 T, (dq x)^2 ≤ C^2 * (1 - (q x)^2)) :
    arccos (q T) ≤ C*T := by
  let S := {r : ℝ | arccos (r*q T) - arccos (r*q 0) ≤ C*T}
  have hs : IsClosed S := isClosed_le
    ((continuous_arccos.comp (continuous_id.mul continuous_const)).sub
      (continuous_arccos.comp (continuous_id.mul continuous_const))) continuous_const
  have hh : Ioo (0:ℝ) 1 ⊆ S := by
    intro r hr
    obtain ⟨hr0,hr1⟩ := hr
    have hi (x : ℝ) (hx : x ∈ Icc 0 T) : -1 < r*q x ∧ r*q x < 1 := by
      obtain ⟨hxl,hxr⟩ := hq x hx
      constructor <;> nlinarith
    let f := fun x => arccos (r*q x)
    let df := fun x => -(1 / √(1-(r*q x)^2)) * (r*dq x)
    have hf : ∀ x ∈ Icc 0 T, HasDerivWithinAt f (df x) (Icc 0 T) x := by
      intro x hx
      obtain ⟨hl,hu⟩ := hi x hx
      exact ((hasDerivAt_arccos hl.ne' hu.ne).comp x ((hd x hx).const_mul r)).hasDerivWithinAt
    have hdf : ∀ x ∈ Icc 0 T, ‖df x‖ ≤ C := by
      intro x hx
      obtain ⟨hl,hu⟩ := hi x hx
      have hz : 0 < 1-(r*q x)^2 := by nlinarith
      have hp := Real.sqrt_pos_of_pos hz
      unfold df
      rw [Real.norm_eq_abs, neg_mul, abs_neg, one_div_mul_eq_div, abs_div,
        abs_of_pos hp, div_le_iff₀ hp, ← sq_le_sq₀ (abs_nonneg _) (mul_nonneg hc hp.le),
        sq_abs, mul_pow C, Real.sq_sqrt hz.le]
      have h1 := mul_le_mul_of_nonneg_left (hb x hx) (sq_nonneg r)
      have h2 := mul_nonneg (sq_nonneg C) (show 0 ≤ 1-r^2 by nlinarith)
      linarith
    have hm := (convex_Icc (0:ℝ) T).norm_image_sub_le_of_norm_hasDerivWithin_le hf hdf
      (left_mem_Icc.mpr ht) (right_mem_Icc.mpr ht)
    rw [Real.norm_eq_abs, Real.norm_eq_abs, sub_zero, abs_of_nonneg ht] at hm
    exact le_trans (le_abs_self _) hm
  have he : (1:ℝ) ∈ closure (Ioo (0:ℝ) 1) := by rw [closure_Ioo zero_ne_one]; simp
  have hn : (1:ℝ) ∈ S := closure_minimal hh hs he
  simpa [S, h0] using hn

/-- At a successful transfer the survival coordinate q = 2 p_B - 1 reaches -1. -/
theorem fastest {T J D : ℝ} {q dq : ℝ → ℝ}
    (ht : 0 ≤ T) (hj : 0 < J) (hd0 : 0 ≤ D) (hcap : D^2 ≤ 2*J^2)
    (h0 : q 0 = 1) (hT : q T = -1)
    (hq : ∀ x ∈ Icc 0 T, q x ∈ Icc (-1) 1)
    (hd : ∀ x ∈ Icc 0 T, HasDerivAt q (dq x) x)
    (hb : ∀ x ∈ Icc 0 T, (dq x)^2 ≤ (2*D)^2 * (1 - (q x)^2)) :
    π / (2*√2*J) ≤ T ∧ (π / (2*√2*J) = T → D^2 = 2*J^2) := by
  have hm := angular_bound ht (by positivity : 0 ≤ 2*D) h0 hq hd hb
  rw [hT, arccos_neg_one] at hm
  have hp : 0 < 2*√2*J := by positivity
  have hs : (√2 * J)^2 = 2 * J^2 := by
    rw [mul_pow, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  have hc : D ≤ √2 * J :=
    (sq_le_sq₀ hd0 (by positivity)).mp (by linarith)
  constructor
  · rw [div_le_iff₀ hp]
    nlinarith
  · intro he
    have hu : 0 < T := by rw [← he]; positivity
    rw [div_eq_iff hp.ne'] at he
    have heq : D = √2 * J := by nlinarith
    rw [heq, hs]

#print axioms deficit
#print axioms variance_bound
#print axioms extremal
#print axioms resonance
#print axioms survival_rate
#print axioms angular_bound
#print axioms fastest
end
end RecordSpeed
