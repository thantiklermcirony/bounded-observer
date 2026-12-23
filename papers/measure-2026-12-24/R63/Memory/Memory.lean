import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace MaterialRecord
noncomputable section

/-- E is energy per initial volume. A, B and C are its V, u and r partials. -/
theorem work (a b c V A B C : ℝ) :
    a * (-V*A-B+C/2) + b * (-V*A+B+C/2) + c * (-V*A-C) =
    -(A*V*(a+b+c)+B*(a-b)+C*(c-(a+b)/2)) := by ring

/-- Derivative in τ, with dτ = dt/V, of the constraint residual.
L and J are the strain derivatives of E. -/
theorem constraint_rate (W U H X Y Z P f g k V E A L J : ℝ) :
    let w := k^2*(X*f^2+Y+Z)+3*V*(E+V*A)/2
    let d := k^2*(X*f^2-Y)-2*V*L
    let b := k^2*(Z-(X*f^2+Y)/2)-3*V*J/2
    let x := X*(4*W/3-U+2*H/3)
    let y := Y*(4*W/3+U+2*H/3)
    let z := Z*(4*W/3-4*H/3)
    2*W*w-3*U*d/2-2*H*b-3*(V*W*E+V*(A*V*W+L*U+J*H))
       -3/2*(2*P*(-k^2*X*f*g)+k^2*(x*f^2+2*X*f*g*P+y+z)) = 0 := by
  dsimp
  ring

theorem gradient_rate (f g K P : ℝ) :
    2*g*(-K*f*P) + K*(2*f*g*P)=0 := by ring

theorem shape_rate (W U H X Y Z : ℝ) :
    X*(4*W/3-U+2*H/3)*Y*Z + X*Y*(4*W/3+U+2*H/3)*Z +
    X*Y*Z*(4*W/3-4*H/3)=4*W*(X*Y*Z) := by ring

theorem restoring (k X Y f u q V L F : ℝ) (hq : Y-X = q*u) :
    k^2*(X*f^2-Y)-3*V*L*F*u+(k^2*q+3*V*L*F)*u =
      k^2*X*(f^2-1) := by rw [show Y = X+q*u by linarith]; ring

theorem green (t : ℝ) (h : 0 < t) (b : t ≤ 2/5) :
    0 < t - 14*t^3/6 := by
  have h1 : 0 < 1-14*t^2/6 := by nlinarith
  nlinarith [mul_pos h h1]

def chance (d : ℝ) : ℝ := ((1+2*Real.cos d)/3)^2

theorem score (d a : ℝ) (h : |d| ≤ a) (ha : a ≤ 1) :
    (1-a^2/3)^2 ≤ chance d := by
  have h1 : d^2 ≤ a^2 := by
    rw [← sq_abs d]
    nlinarith [abs_nonneg d]
  have h2 : 0 ≤ a := le_trans (abs_nonneg d) h
  have h3 : 1-a^2/3 ≤ (1+2*Real.cos d)/3 := by
    linarith [Real.one_sub_sq_div_two_le_cos (x := d)]
  unfold chance
  have h4 : 0 ≤ 1-a^2/3 := by nlinarith
  nlinarith

theorem symmetric_score (d : ℝ) (h : |d| ≤ 1/400) : 99999/100000 < chance d := by
  linarith [score d (1/400) h (by norm_num)]

theorem residual (d : ℝ) (h : |d| ≤ 3/125) : 9996/10000 < chance d := by
  linarith [score d (3/125) h (by norm_num)]

theorem mimic (F : ℝ → ℝ) (c : Continuous F) (p n : ℝ)
    (a : F (3/20) < n) (b : n < F 0) (e : F 0 < p) (h : p < F (-3/20)) :
    (∃ t ∈ Set.Icc (0:ℝ) (3/20), F t=n) ∧
    (∃ t ∈ Set.Icc (-3/20:ℝ) 0, F t=p) := by
  exact ⟨intermediate_value_Icc' (by norm_num) c.continuousOn ⟨a.le,b.le⟩,
    intermediate_value_Icc' (by norm_num) c.continuousOn ⟨e.le,h.le⟩⟩

theorem fixed_sector {ι : Type*} [Fintype ι] (p : ι → ℝ) (j : ι → ℝ)
    (t b : ℝ) (normalized : ∑ i, p i=1)
    (fixed : ∀ i, p i ≠ 0 → j i=b) :
    (∑ i, p i*Real.cos (t*j i))^2 + (∑ i, p i*Real.sin (t*j i))^2=1 := by
  have hm (f : ℝ → ℝ) : ∑ i, p i*f (t*j i)=f (t*b) := by
    calc
      _ = ∑ i, p i*f (t*b) := by
        apply Finset.sum_congr rfl
        intro i _
        by_cases a : p i=0
        · simp [a]
        · rw [fixed i a]
      _ = _ := by rw [← Finset.sum_mul, normalized, one_mul]
  rw [hm Real.cos,hm Real.sin,add_comm,Real.sin_sq_add_cos_sq]

end
end MaterialRecord
#print axioms MaterialRecord.work
#print axioms MaterialRecord.constraint_rate
#print axioms MaterialRecord.gradient_rate
#print axioms MaterialRecord.shape_rate
#print axioms MaterialRecord.restoring
#print axioms MaterialRecord.green
#print axioms MaterialRecord.score
#print axioms MaterialRecord.symmetric_score
#print axioms MaterialRecord.residual
#print axioms MaterialRecord.mimic
#print axioms MaterialRecord.fixed_sector
