import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Echo
noncomputable section

def poly (x : ℝ) : ℕ → ℝ
 | 0 => 0
 | n+1 => 1+(1-x)*poly x n

theorem remainder (x : ℝ) (n : ℕ) :
    1-x*poly x n = (1-x)^n := by
  induction n with
  | zero => simp [poly]
  | succ n ih =>
    rw [poly,pow_succ,← ih]
    ring

theorem relative (x v m s : ℝ) (n : ℕ) (hx : s*v*x=1)
    (hm : m ≠ 0) :
    1 - (poly (x/m) n/(s*m))/v = (1-x/m)^n := by
  rw [← remainder]
  have hs : s ≠ 0 := fun k => by simp [k] at hx
  have hv : v ≠ 0 := fun k => by simp [k] at hx
  have he : x=1/(s*v) := by rw [eq_div_iff (mul_ne_zero hs hv),mul_comm,hx]
  rw [he]
  field_simp

theorem uniformBound (x l : ℝ) (n : ℕ) (hx : l ≤ x) (hu : x ≤ 1) :
    |1-x*poly x n| ≤ (1-l)^n := by
  rw [remainder,abs_pow,abs_of_nonneg (sub_nonneg.mpr hu)]
  exact pow_le_pow_left₀ (sub_nonneg.mpr hu) (by linarith) _

theorem shiftError (f : ℝ → ℝ) (S : Set ℝ) (hs : Convex ℝ S)
    (x y B : ℝ) (hx : x ∈ S) (hy : y ∈ S)
    (hf : ∀ z ∈ S, ∃ r, HasDerivAt f r z ∧ |1-r| ≤ B) :
    |(f y-f x)-(y-x)| ≤ B*|y-x| := by
  let g := fun z => z - f z
  have h (z : ℝ) (hz : z ∈ S) : DifferentiableAt ℝ g z ∧ ‖deriv g z‖ ≤ B := by
    obtain ⟨r,k,a⟩ := hf z hz
    have t : HasDerivAt g (1-r) z := (hasDerivAt_id' z).sub k
    exact ⟨t.differentiableAt,by rw [t.deriv,Real.norm_eq_abs]; exact a⟩
  have e : ‖g y-g x‖ ≤ B*‖y-x‖ := Convex.norm_image_sub_le_of_norm_deriv_le
    (fun z hz => (h z hz).1) (fun z hz => (h z hz).2) hs hx hy
  rw [Real.norm_eq_abs,Real.norm_eq_abs] at e
  rwa [show (f y-f x)-(y-x)= -(g y-g x) by unfold g; ring,abs_neg]

theorem quadraticDifference133 (y x : ℝ) : ((y+x)^2-(y-x)^2)/4=y*x := by ring

theorem cubic (y x : ℝ) : ((y+x)^3-2*y^3+(y-x)^3)/6=y*x^2 := by ring

theorem threeKicks (y x : ℝ) :
    3*y - 3*((y+x)^2-(y-x)^2)/4 + ((y+x)^3-2*y^3+(y-x)^3)/6 =
    y * poly x 3 := by
  simp only [poly]
  ring

end
end Echo

#print axioms Echo.remainder
#print axioms Echo.relative
#print axioms Echo.uniformBound
#print axioms Echo.shiftError
#print axioms Echo.quadraticDifference133
#print axioms Echo.cubic
#print axioms Echo.threeKicks
