import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
A sharp calibration for a proper-distance interval. h is the transverse
expansion, U,V the two nonnegative quadratic densities, and B a primitive
of (U+V)/(4h). The hypotheses include the momentum inequality and the
interpolation of the normalized parameter r between -z and z. No field
equations, endpoint matching construction, or measurement are axioms.
-/
noncomputable section
open Set
namespace RecoilEdge

/-- Dominant extra stress suffices for the momentum inequality. -/
theorem momentum {a b e p j : ℝ} (he : 0 ≤ e) (hp : |p| ≤ e)
    (hj : 2*j = -(a*b+p)) :
    4*j^2 ≤ (a^2+e)*(b^2+e) := by
  have hm : |2*j| ≤ |a| * |b|+e := by
    rw [hj, abs_neg, ← abs_mul]
    exact (abs_add_le _ _).trans (by gcongr)
  have hs := pow_le_pow_left₀ (abs_nonneg _) hm 2
  rw [sq_abs] at hs
  have hx := mul_nonneg he (sq_nonneg (|a|-|b|))
  nlinarith only [hs, hx, congrArg (fun u => u*e) (sq_abs a),
    congrArg (fun u => u*e) (sq_abs b),
    congrArg (fun u => u*|b|^2) (sq_abs a), congrArg (fun u => a^2*u) (sq_abs b)]

/-- Pointwise calibration. Equality holds for h=H, 2j=-rU and V=r²U. -/
theorem calibration {h H U V j r : ℝ} (hh : 0 < h) (hH : 0 < H)
    (hu : 0 ≤ U) (hv : 0 ≤ V) (hp : 4*j^2 ≤ U*V) :
    U/(2*H) - r*j/H - (1+r^2)*U*h/(4*H^2) ≤ (U+V)/(4*h) := by
  rcases hu.eq_or_lt with hu | hu
  · have hj : j = 0 := by nlinarith
    rw [← hu, hj]
    simp only [zero_div, mul_zero, zero_mul, sub_zero, zero_add]
    positivity
  · have hpos : 0 < 4*U*h*H^2 := by positivity
    apply (mul_le_mul_iff_right₀ hpos).mp
    have hn : 0 ≤ (U*(h-H))^2 + (r*U*h + 2*H*j)^2 + H^2*(U*V-4*j^2) :=
      add_nonneg (add_nonneg (sq_nonneg _) (sq_nonneg _))
        (mul_nonneg (sq_nonneg _) (sub_nonneg.mpr hp))
    field_simp
    apply le_of_not_gt
    intro hbad
    linarith only [hn, mul_lt_mul_of_pos_left hbad hu]

def witness (M x h : ℝ) :=
  Real.log (1+x) - Real.log (1-x) - x*h/(M*(1-x^2))

theorem witness_deriv {M s u j : ℝ} {r h : ℝ → ℝ} (hm : 0 < M) (hr : |r s| < 1)
    (dr : HasDerivAt r (u/(4*M)) s) (dh : HasDerivAt h j s) :
    let H := M*(1-r s^2)
    HasDerivAt (fun x => witness M (r x) (h x))
      (u/(2*H) - r s*j/H - (1+r s^2)*u*h s/(4*H^2)) s := by
  have h1 : 0 < 1+r s := by linarith [(abs_lt.mp hr).1]
  have h2 : 0 < 1-r s := by linarith [(abs_lt.mp hr).2]
  have h3 : 0 < 1-r s^2 := by nlinarith [mul_pos h1 h2]
  have hc := hasDerivAt_const s (1:ℝ)
  have hd := (hc.fun_sub (dr.fun_mul dr)).const_mul M
  have hden : M*(1-r s*r s) ≠ 0 := by rw [← sq]; exact (mul_pos hm h3).ne'
  dsimp only [witness]
  simp only [sq]
  convert (((hc.fun_add dr).log h1.ne').fun_sub ((hc.fun_sub dr).log h2.ne')).fun_sub
    ((dr.fun_mul dh).fun_div hd hden) using 1
  field_simp
  ring

/-- Integrated bound. The derivative assumptions refer to the proper
distance coordinate. The endpoints may have different transverse rates. -/
theorem edge_bound {M L z : ℝ} {r h B U V j : ℝ → ℝ}
    (hm : 0 < M) (hl : 0 ≤ L) (hz : 0 ≤ z) (hz1 : z < 1)
    (ra : r 0 = -z) (rb : r L = z)
    (ha : h 0 ≤ M*(1-z^2)) (hb : h L ≤ M*(1-z^2))
    (bounds : ∀ s ∈ Icc 0 L, |r s| < 1 ∧ 0 < h s ∧ 0 ≤ U s ∧
      0 ≤ V s ∧ 4*(j s)^2 ≤ U s*V s)
    (dr : ∀ s ∈ Icc 0 L, HasDerivAt r (U s/(4*M)) s)
    (dh : ∀ s ∈ Icc 0 L, HasDerivAt h (j s) s)
    (db : ∀ s ∈ Icc 0 L, HasDerivAt B ((U s+V s)/(4*h s)) s) :
    2*(Real.log (1+z) - Real.log (1-z) - z) ≤ B L - B 0 := by
  let f := fun x => B x - witness M (r x) (h x)
  have H : ∀ x ∈ Icc 0 L, DifferentiableAt ℝ f x ∧ 0 ≤ deriv f x := by
    intro x hx
    obtain ⟨hr, hh, hu, hv, hp⟩ := bounds x hx
    have hH : 0 < M*(1-r x^2) :=
      mul_pos hm (by nlinarith [sq_abs (r x), abs_nonneg (r x)])
    have hf := (db x hx).fun_sub (witness_deriv hm hr (dr x hx) (dh x hx))
    exact ⟨hf.differentiableAt, hf.deriv.symm ▸ sub_nonneg.mpr (calibration hh hH hu hv hp)⟩
  have hf : MonotoneOn f (Icc 0 L) :=
    monotoneOn_of_deriv_nonneg (convex_Icc 0 L)
      (fun x hx => (H x hx).1.continuousAt.continuousWithinAt)
      (fun x hx => (H x (interior_subset hx)).1.differentiableWithinAt)
      (fun x hx => (H x (interior_subset hx)).2)
  have hi := hf (left_mem_Icc.mpr hl) (right_mem_Icc.mpr hl) hl
  dsimp only [f, witness] at hi
  rw [ra, rb, neg_sq, neg_mul, neg_div, sub_neg_eq_add, ← sub_eq_add_neg] at hi
  rw [sub_neg_eq_add] at hi
  have hpos : 0 < M*(1-z^2) := mul_pos hm (by nlinarith)
  have q₁ := (div_le_iff₀ hpos).mpr (mul_le_mul_of_nonneg_left ha hz)
  have q₂ := (div_le_iff₀ hpos).mpr (mul_le_mul_of_nonneg_left hb hz)
  linarith only [hi,q₁,q₂]

#print axioms momentum
#print axioms calibration
#print axioms witness_deriv
#print axioms edge_bound
end RecoilEdge
