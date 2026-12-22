import Bias
namespace Composition

noncomputable def bound (a b : ℝ) : ℝ := (b-a)/(b+a)
noncomputable def joinB (u v : ℝ) : ℝ := (u+v)/(1+u*v)

theorem coordinate {a b : ℝ} (ha : 0 < a) (hb : 0 < b) :
    bound a b = Real.tanh (Real.log (b^2/a^2) / 4) := by
  let t := Real.log (b^2/a^2) / 4
  have et : Real.exp (t+t) = b/a := by
    have : t+t = Real.log (b/a) := by
      dsimp [t]
      rw [← div_pow, Real.log_pow]
      norm_num
      ring
    rw [this, Real.exp_log (by positivity)]
  change bound a b = Real.tanh t
  rw [Real.tanh_eq, ← mul_div_mul_right _ _ (Real.exp_pos t).ne']
  rw [sub_mul, add_mul, ← Real.exp_add, ← Real.exp_add, neg_add_cancel, Real.exp_zero, et]
  unfold bound
  field_simp

theorem compose {a b c d : ℝ} (ha : 0<a) (hb : 0<b) (hc : 0<c) (hd : 0<d) :
    bound (a*c) (b*d) = joinB (bound a b) (bound c d) := by
  have pos : 0 < 1+(b-a)/(b+a)*((d-c)/(d+c)) := by
    field_simp
    nlinarith [mul_pos ha hc, mul_pos hb hd]
  unfold joinB bound
  rw [eq_div_iff pos.ne']
  field_simp
  ring

theorem within {a b c d u v : ℝ}
    (ha : 0<a) (hb : 0<b) (hc : 0<c) (hd : 0<d)
    (hu : a*c ≤ u) (hv : v ≤ b*d) (ord : u ≤ v) :
    bound u v ≤ joinB (bound a b) (bound c d) ∧
    (bound u v = joinB (bound a b) (bound c d) ↔ u=a*c ∧ v=b*d) := by
  rw [← compose ha hb hc hd]
  have pu : 0 < u := lt_of_lt_of_le (mul_pos ha hc) hu
  have pv : 0 < v := lt_of_lt_of_le pu ord
  have h₁ := mul_nonneg (sub_nonneg.mpr hu) (mul_pos hb hd).le
  have h₂ := mul_nonneg (sub_nonneg.mpr hv) (mul_pos ha hc).le
  unfold bound
  rw [div_le_div_iff₀ (by positivity) (by positivity),
    div_eq_div_iff (by positivity) (by positivity)]
  refine ⟨by nlinarith, ?_⟩
  constructor
  · intro h
    have z₁ : (u-a*c)*(b*d)=0 := by nlinarith
    have z₂ : (b*d-v)*(a*c)=0 := by nlinarith
    exact ⟨sub_eq_zero.mp ((mul_eq_zero.mp z₁).resolve_right (mul_pos hb hd).ne'),
      (sub_eq_zero.mp ((mul_eq_zero.mp z₂).resolve_right (mul_pos ha hc).ne')).symm⟩
  · rintro ⟨rfl,rfl⟩
    ring

theorem calibrated {a b c d u v x y z : ℝ}
    (ha : 0<a) (hb : 0<b) (hc : 0<c) (hd : 0<d)
    (hu : a*c ≤ u) (hv : v ≤ b*d) (ord : u ≤ v)
    (hx : 0 ≤ x ∧ x ≤ 1) (hy : 0 ≤ y ∧ y ≤ 1)
    (yes : u^2*x ≤ z*y ∧ z*y ≤ v^2*x)
    (no : u^2*(1-x) ≤ z*(1-y) ∧ z*(1-y) ≤ v^2*(1-x)) :
    |y-x| ≤ joinB (bound a b) (bound c d) :=
  (Bias.variation (lt_of_lt_of_le (mul_pos ha hc) hu) ord hx hy yes no).trans
    (within ha hb hc hd hu hv ord).1

theorem attained {a b c d : ℝ} (ha : 0<a) (hab : a≤b) (hc : 0<c) (hcd : c≤d) :
    let x := a*c/(b*d+a*c)
    let y := b*d/(b*d+a*c)
    a*c*(b*d)*y=(b*d)^2*x ∧ a*c*(b*d)*(1-y)=(a*c)^2*(1-x) ∧
      y-x = joinB (bound a b) (bound c d) := by
  rw [← compose ha (ha.trans_le hab) hc (hc.trans_le hcd)]
  exact Bias.sharp (mul_pos ha hc) (mul_le_mul hab hcd hc.le (ha.trans_le hab).le)

end Composition

#print axioms Composition.coordinate
#print axioms Composition.compose
#print axioms Composition.within
#print axioms Composition.calibrated
#print axioms Composition.attained
