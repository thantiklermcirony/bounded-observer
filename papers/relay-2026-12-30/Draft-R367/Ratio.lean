import Mathlib

/-!
R367. Identifiability of the ratio of two waits from three matched
phases measured in turns. Every equality is exact. No calibration of
the proposed second-to-first wait ratio is required.
-/

namespace Ratio367

/-- Integer independence of the three true (unwrapped) first-wait phases. -/
def Independent (x y z : ℝ) : Prop :=
  ∀ i j k : ℤ, (i : ℝ)*x + (j : ℝ)*y + (k : ℝ)*z = 0 →
    i = 0 ∧ j = 0 ∧ k = 0

/-- A nonzero multiple of an independent triple cannot be generated
by two integer directions. Here the first direction is forced to vanish.
Swapping the directions then eliminates the second. -/
theorem eliminate {x y z δ u v : ℝ} {a b c d e f : ℤ}
    (ind : Independent x y z) (hd : δ ≠ 0)
    (h₁ : δ*x = u*a + v*d) (h₂ : δ*y = u*b + v*e) (h₃ : δ*z = u*c + v*f) :
    a = 0 ∧ b = 0 ∧ c = 0 := by
  have cancel : ∀ w : ℝ, δ*w = 0 → w = 0 := fun _ hw => (mul_eq_zero.mp hw).resolve_left hd
  have hdet : ((b*f-c*e : ℤ) : ℝ)*x + ((c*d-a*f : ℤ) : ℝ)*y +
      ((a*e-b*d : ℤ) : ℝ)*z = 0 := by
    apply cancel
    push_cast
    linear_combination ((b : ℝ)*f-c*e)*h₁ + ((c : ℝ)*d-a*f)*h₂ + ((a : ℝ)*e-b*d)*h₃
  obtain ⟨hbc,_,hab⟩ := ind _ _ _ hdet
  have hbc' : (b : ℝ)*f - c*e = 0 := by exact_mod_cast hbc
  have hab' : (a : ℝ)*e - b*d = 0 := by exact_mod_cast hab
  have pair₁ : (b : ℝ)*x + ((-a : ℤ) : ℝ)*y + ((0 : ℤ) : ℝ)*z = 0 := by
    apply cancel
    push_cast
    linear_combination (b : ℝ)*h₁ - (a : ℝ)*h₂ - v*hab'
  have pair₂ : ((0 : ℤ) : ℝ)*x + (c : ℝ)*y + ((-b : ℤ) : ℝ)*z = 0 := by
    apply cancel
    push_cast
    linear_combination (c : ℝ)*h₂ - (b : ℝ)*h₃ - v*hbc'
  obtain ⟨hb,ha,_⟩ := ind _ _ _ pair₁
  exact ⟨neg_eq_zero.mp ha,hb,(ind _ _ _ pair₂).2.1⟩

/-- Three matched phases force the same ratio, even with alternative
integer lifts at both waits. -/
theorem ratio_unique {x y z r s : ℝ} {a b c d e f : ℤ}
    (ind : Independent x y z)
    (h₁ : r*x = s*(x+a) + d) (h₂ : r*y = s*(y+b) + e) (h₃ : r*z = s*(z+c) + f) :
    r = s := by
  by_contra h
  have hd := sub_ne_zero.mpr h
  have hx : (r-s)*x = s*a + 1*d := by linarith
  have hy : (r-s)*y = s*b + 1*e := by linarith
  have hz : (r-s)*z = s*c + 1*f := by linarith
  obtain ⟨ha,_,_⟩ := eliminate ind hd hx hy hz
  obtain ⟨hd',_,_⟩ := eliminate ind hd
    (hx.trans (add_comm _ _)) (hy.trans (add_comm _ _)) (hz.trans (add_comm _ _))
  have hx0 : x = 0 := (mul_eq_zero.mp (show (r-s)*x = 0 by
    simpa [ha,hd'] using hx)).resolve_left hd
  have hone := (ind 1 0 0 (by simp [hx0])).1
  exact one_ne_zero hone

theorem irrational_lift {x r : ℝ} {a d : ℤ} (hr : Irrational r)
    (h : r*x = r*(x+a) + d) : a = 0 ∧ d = 0 := by
  have ha : a = 0 := by
    by_contra hn
    apply hr.ne_rational (-d) a
    rw [eq_div_iff (by exact_mod_cast hn : (a : ℝ) ≠ 0)]
    push_cast
    linarith
  refine ⟨ha,?_⟩
  have hd : (d : ℝ) = 0 := by rw [ha] at h; push_cast at h; linarith
  exact_mod_cast hd

theorem lifts_unique {x y z r s : ℝ} {a b c d e f : ℤ}
    (ind : Independent x y z) (hr : Irrational r)
    (h₁ : r*x = s*(x+a) + d) (h₂ : r*y = s*(y+b) + e) (h₃ : r*z = s*(z+c) + f) :
    r = s ∧ a = 0 ∧ b = 0 ∧ c = 0 ∧ d = 0 ∧ e = 0 ∧ f = 0 := by
  have he := ratio_unique ind h₁ h₂ h₃
  subst s
  obtain ⟨ha,hd⟩ := irrational_lift hr h₁
  obtain ⟨hb,he⟩ := irrational_lift hr h₂
  obtain ⟨hc,hf⟩ := irrational_lift hr h₃
  exact ⟨rfl,ha,hb,hc,hd,he,hf⟩

/-- Two positive phases alone allow two different positive ratios,
with integer shifts (1,0) on the first wait and (0,1) on the second. -/
theorem two_alias {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    ∃ r s : ℝ, 0 < s ∧ s < r ∧ r*x = s*(x+1) ∧ r*y = s*y + 1 := by
  refine ⟨(x+1)/y,x/y,div_pos hx hy,?_,?_,?_⟩
  · exact (div_lt_div_iff_of_pos_right hy).mpr (by linarith)
  · ring
  · field_simp

#print axioms eliminate
#print axioms ratio_unique
#print axioms irrational_lift
#print axioms lifts_unique
#print axioms two_alias

end Ratio367
