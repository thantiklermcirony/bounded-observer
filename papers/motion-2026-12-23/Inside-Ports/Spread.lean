import Mathlib
namespace Spread
open Real Finset Set

theorem arc (u v : ℝ) (lo : 0 ≤ u) (mid : u ≤ v) (hi : v ≤ π) :
    u*sin v ≤ v*sin u := by
  rcases (lo.trans mid).eq_or_lt with h|h
  · have e : u=0 := by linarith
    simp [e]
  have r : u/v ≤ 1 := (div_le_one h).mpr mid
  have e : (u/v)*sin v ≤ sin (u/v*v) := by
    simpa using strictConcaveOn_sin_Icc.concaveOn.2 ⟨le_rfl,pi_pos.le⟩
      ⟨h.le,hi⟩ (sub_nonneg.mpr r) (div_nonneg lo h.le)
  rwa [div_mul_cancel₀ _ h.ne',div_mul_eq_mul_div,div_le_iff₀ h,mul_comm (sin u)] at e

theorem upper (a x : ℝ) (ha : 0 < a) (hp : a ≤ π/2) (hx : a ≤ x) :
    a*sin x ≤ x*sin a := by
  rcases le_or_gt x π with e|e
  · exact arc a x ha.le hx (by linarith)
  have l : 2*a ≤ π*sin a := by
    have h := Real.mul_le_sin ha.le hp
    rwa [div_mul_eq_mul_div,div_le_iff₀ pi_pos,mul_comm (sin a)] at h
  have s := sin_nonneg_of_nonneg_of_le_pi ha.le (by linarith)
  nlinarith [mul_le_mul_of_nonneg_left (sin_le_one x) ha.le]

theorem tangent (a y : ℝ) (ha : 0 < a) (hp : a ≤ π/2) :
    2*a*cos a + sin a*a^2 ≤ 2*a*cos y + sin a*y^2 := by
  let f := fun x : ℝ => 2*a*cos x + sin a*x^2
  let g := fun x : ℝ => 2*a*(-sin x)+sin a*(2*x)
  have hd (x : ℝ) : HasDerivAt f (g x) x := by
    dsimp [f,g]
    simpa [Pi.add_def] using! ((Real.hasDerivAt_cos x).const_mul (2*a)).add
       ((hasDerivAt_pow 2 x).const_mul (sin a))
  have co : Continuous f := continuous_iff_continuousAt.mpr fun x => (hd x).continuousAt
  suffices e : f a ≤ f |y| by simpa [f] using e
  rcases le_total |y| a with h|h
  · have anti : AntitoneOn f (Set.Icc 0 a) := by
      apply antitoneOn_of_hasDerivWithinAt_nonpos (f':=g) (convex_Icc _ _) co.continuousOn
        (fun x _ => (hd x).hasDerivWithinAt)
      intro x m
      have z := interior_subset m
      dsimp [g]
      linarith [arc x a z.1 z.2 (by linarith)]
    exact anti ⟨abs_nonneg _,h⟩ ⟨ha.le,le_rfl⟩ h
  · have mono : MonotoneOn f (Set.Ici a) := by
      apply monotoneOn_of_hasDerivWithinAt_nonneg (f':=g) (convex_Ici _) co.continuousOn
        (fun x _ => (hd x).hasDerivWithinAt)
      intro x m
      dsimp [g]
      linarith [upper a x ha hp (interior_subset m)]
    exact mono (mem_Ici.mpr le_rfl) (mem_Ici.mpr h) h

theorem bound {ι : Type} [Fintype ι] (p y : ι → ℝ) (pos : ∀ i, 0 ≤ p i)
    (unit : ∑ i, p i = 1) (a : ℝ) (ha : 0 < a) (hp : a ≤ π/2)
    (spread : ∑ i, p i * (y i)^2 ≤ a^2) :
    cos a ≤ ∑ i, p i*cos (y i) := by
  have h (i : ι) : p i*(2*a*cos a + sin a*a^2) ≤
      2*a*(p i*cos (y i))+sin a*(p i*(y i)^2) := by
    apply le_trans (mul_le_mul_of_nonneg_left (tangent a (y i) ha hp) (pos i))
    exact le_of_eq (by ring)
  have s := Finset.sum_le_sum (s:=Finset.univ) (fun i _ => h i)
  rw [← sum_mul,unit,one_mul,sum_add_distrib,← mul_sum,← mul_sum] at s
  apply le_of_mul_le_mul_left _ (show 0 < 2*a by linarith)
  linarith only [s,mul_le_mul_of_nonneg_left spread
    (sin_nonneg_of_nonneg_of_le_pi ha.le (by linarith))]

theorem best (M t u : ℝ) (pick : (1+16*M)*u=1) (m : 0 ≤ M) :
    (1-u)^2+16*M*u^2 ≤ (1-t)^2+16*M*t^2 := by
  have h := mul_nonneg (show 0 ≤ 1+16*M by linarith) (sq_nonneg (t-u))
  linear_combination h - 2*(t-u)*pick

end Spread
#print axioms Spread.arc
#print axioms Spread.upper
#print axioms Spread.tangent
#print axioms Spread.bound
#print axioms Spread.best
