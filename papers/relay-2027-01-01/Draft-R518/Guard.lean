import Trine

namespace Inside518.Guard

section Algebra

variable {V : Type*} [AddCommGroup V] [Module ℝ V]
    (J : V →ₗ[ℝ] V →ₗ[ℝ] V) (f : V →ₗ[ℝ] ℝ)
    (symm : ∀ x y, J x y = J y x)

include symm

/-- A single tested square suffices for the one-sided Cauchy estimate. -/
theorem oneSquare (v D : V) (cap : f (J D D) ≤ 1)
    (test : 0 ≤ f (J (v - f (J v D) • D) (v - f (J v D) • D))) :
    |f (J v D)| ^ 2 ≤ f (J v v) := by
  rw [sq_abs]
  simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply,
    smul_eq_mul, symm D v] at test
  have bound := mul_le_mul_of_nonneg_left cap (sq_nonneg (f (J v D)))
  linarith only [test, bound]

variable (positive : ∀ v, 0 ≤ f (J v v))

include positive

/-- Only the two tested products with the reference need to act as a unit
under the readout. No identity on the rest of the space is required. -/
theorem residual (e K D : V) (ee : f (J e e) = 1)
    (ek : f (J e K) = f K) (ed : f (J e D) = f D)
    (kk : f (J K K) ≤ 1) (dd : f (J D D) ≤ 1) :
    |f D - f (J D K)| ^ 2 ≤ 2 * (1 - f K) := by
  have h := oneSquare J f symm (e-K) D dd (positive _)
  have linear : f (J (e-K) D) = f D - f (J D K) := by
    rw [map_sub J, LinearMap.sub_apply, map_sub, ed, symm K D]
  rw [linear] at h
  refine h.trans ?_
  simp only [map_sub, LinearMap.sub_apply, symm K e, ek, ee]
  linarith only [kk]

/-- The three guarded readings. XU, XV and XW denote the tested joint
observables. F supplies the protected reference direction. -/
theorem guard (e K X XU XV XW F : V) (c d : ℝ)
    (unital : ∀ a, f (J e a) = f a) (normalized : f e = 1)
    (kk : f (J K K) ≤ 1) (xx : f (J X X) ≤ 1) (vv : f (J XV XV) ≤ 1)
    (ww : f (J (c • XW - d • F) (c • XW - d • F)) ≤ 1)
    (first : J X K = c • XU) (second : J XV K = 0)
    (third : J (c • XW - d • F) K = 0) :
    |f X - c * f XU| ^ 2 ≤ 2 * (1 - f K) ∧
    |f XV| ^ 2 ≤ 2 * (1 - f K) ∧
    |c * f XW - d * f F| ^ 2 ≤ 2 * (1 - f K) := by
  have estimate (a : V) (ha : f (J a a) ≤ 1) :=
    residual J f symm positive e K a ((unital e).trans normalized) (unital K)
      (unital a) kk ha
  refine ⟨?_, ?_, ?_⟩
  · simpa only [first, map_smul, smul_eq_mul] using estimate X xx
  · simpa only [second, map_zero, sub_zero] using estimate XV vv
  · have h := estimate (c • XW - d • F) ww
    rw [third, map_zero, sub_zero, map_sub, map_smul, map_smul, smul_eq_mul,
      smul_eq_mul] at h
    exact h

end Algebra

section Operational

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [FiniteDimensional ℝ V]
    (D : Inside514.Device V)

/-- In R514, fixing the joint record by multiplication with e suffices.
Positivity of all tested squares follows from physicality of that record. -/
theorem deviceGuard (joint e K X XU XV XW F : V) (c d : ℝ)
    (physical : joint ∈ D.C) (normalized : D.t joint = 1)
    (support : D.j joint e = joint)
    (kk : D.t (D.j joint (D.j K K)) ≤ 1)
    (xx : D.t (D.j joint (D.j X X)) ≤ 1)
    (vv : D.t (D.j joint (D.j XV XV)) ≤ 1)
    (ww : D.t (D.j joint (D.j (c • XW - d • F) (c • XW - d • F))) ≤ 1)
    (first : D.j X K = c • XU) (second : D.j XV K = 0)
    (third : D.j (c • XW - d • F) K = 0) :
    |D.t (D.j joint X) - c * D.t (D.j joint XU)| ^ 2 ≤
      2 * (1 - D.t (D.j joint K)) ∧
    |D.t (D.j joint XV)| ^ 2 ≤ 2 * (1 - D.t (D.j joint K)) ∧
    |c * D.t (D.j joint XW) - d * D.t (D.j joint F)| ^ 2 ≤
      2 * (1 - D.t (D.j joint K)) := by
  let f := D.t.comp (D.j joint)
  have unital (a : V) : f (D.j e a) = f a := by
    change D.t (D.j joint (D.j e a)) = D.t (D.j joint a)
    rw [← D.across, support]
  have fe : f e = 1 := by
    change D.t (D.j joint e) = 1
    rw [support, normalized]
  exact guard D.j f D.symm (Inside517.Trine.quadratic D joint physical)
    e K X XU XV XW F c d unital fe kk xx vv ww first second third

end Operational
end Inside518.Guard

#print axioms Inside518.Guard.oneSquare
#print axioms Inside518.Guard.residual
#print axioms Inside518.Guard.guard
#print axioms Inside518.Guard.deviceGuard
