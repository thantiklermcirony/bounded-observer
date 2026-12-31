import InsideKernel.Law

namespace After552
noncomputable section

theorem slope (x y : ℝ) (h : ∀ n : ℕ, 0 ≤ x + (n + 1 : ℝ) * y) : 0 ≤ y := by
  by_contra! hy
  obtain ⟨n, hn⟩ := exists_nat_gt (x / (-y))
  have hn' := (div_lt_iff₀ (neg_pos.mpr hy)).mp hn
  linarith [h n]

/-- Scale the nearly silent list by n+1 with (n+1)^2 placements per orientation. -/
theorem calibrate (A B K D : ℝ)
    (mix : ∀ n : ℕ, 0 ≤ A + B + (n + 1 : ℝ) * (2 * D) ∧
      A + B + (n + 1 : ℝ) * (2 * D) ≤ K * (A + B)) : D = 0 := by
  have hl := slope (A+B) (2*D) fun n => (mix n).1
  have hu := slope (K*(A+B)-(A+B)) (-(2*D)) fun n => by
    linarith [(mix n).2]
  linarith

theorem norm_formula (a t u e f m : ℝ) (hm : 0 < m)
    (dup : t+u = 2*a^2) :
    a^2 - 2*a*a + (2*m^2*t + 2*m^2*u + m*(e+f-2*u))/(4*m^2)
      = (e+f-2*u)/(4*m) := by
  field_simp
  linear_combination 2*m * dup

theorem twice (a r b c w x y z : ℝ)
    (h : b+c = -2*a*r) (hb : w+x = -2*a*b) (hc : y+z = -2*a*c) :
    (w+x+y+z)/4 = a^2*r := by
  linear_combination hb/4 + hc/4 - a*h/2

theorem recover (a q F : ℝ) (ha : 0 < a)
    (h : ∀ n : ℕ, 0 ≤ F + (n + 1 : ℝ) * (a^2*q)) : 0 ≤ q := by
  exact nonneg_of_mul_nonneg_right (slope F (a^2*q) h) (by positivity : 0 < a^2)

theorem negative_three (t : ℝ) (ht : 0 ≤ t) :
    (3:ℝ)^2+1+(-3:ℝ)^2+2*(3*(-1/3)+3*(-3)*1+1*(-3)*t) < 0 := by
  linarith

end
end After552

#print axioms After552.slope
#print axioms After552.calibrate
#print axioms After552.norm_formula
#print axioms After552.twice
#print axioms After552.recover
#print axioms After552.negative_three
