import InsideKernel.Law

open Matrix InsideKernel.Reconstruction
open scoped Matrix ComplexOrder

namespace Reset417

variable {M : Type*} [Monoid M] [StarMul M]

/-- Squared norm of the difference of two paths, evaluated with scalar returns. -/
noncomputable def defect (W : M → ℂ) (x e : M) (c : ℂ) : ℂ :=
  (W (star x * x) - c * W (star x * e)) -
    star c * (W (star e * x) - c * W (star e * e))

theorem represented {n : ℕ} (W : M → ℂ) (Q : QuantumWeb M n)
    (hw : ∀ g, (Q.act g).trace = W g) (x e : M) (c : ℂ) :
    defect W x e c = trace ((Q.act x - c • Q.act e)ᴴ * (Q.act x - c • Q.act e)) := by
  simp only [defect, ← hw, map_mul, Q.echo, conjTranspose_sub, conjTranspose_smul,
    sub_mul, mul_sub, Matrix.smul_mul, Matrix.mul_smul, trace_sub, trace_smul, smul_eq_mul]
  ring

theorem scalarTest {n : ℕ} (W : M → ℂ) (Q : QuantumWeb M n)
    (hw : ∀ g, (Q.act g).trace = W g) (x e : M) (c : ℂ) :
    defect W x e c = 0 ↔ Q.act x = c • Q.act e := by
  rw [represented W Q hw, Matrix.trace_conjTranspose_mul_self_eq_zero_iff, sub_eq_zero]

/-- For a nonzero code return the scalar, if present, is forced. -/
theorem forced {n : ℕ} (W : M → ℂ) (Q : QuantumWeb M n)
    (hw : ∀ g, (Q.act g).trace = W g) (x e : M) (c : ℂ) (he : W e ≠ 0)
    (hc : Q.act x = c • Q.act e) : W x / W e = c := by
  rw [div_eq_iff he, ← hw, hc, trace_smul, smul_eq_mul, hw]

/-- One return law supplies a representation in which the test works for
    all initial sectors and all pairs of alternative histories at once. -/
theorem oneLawResetTest (W : M → ℂ) (law : Law W) :
    ∃ (n : ℕ) (Q : QuantumWeb M n), (∀ g, trace (Q.act g) = W g) ∧
      ∀ (e a b : M), W e ≠ 0 →
        let x := star (a*e) * (b*e)
        (defect W x e (W x / W e) = 0 ↔
          ∃ c : ℂ, (Q.act a * Q.act e)ᴴ * (Q.act b * Q.act e) = c • Q.act e) := by
  obtain ⟨n,Q,hw⟩ := (one_law_iff_quantum W).mp law
  refine ⟨n,Q,hw,?_⟩
  intro e a b he x
  have h : Q.act x = (Q.act a * Q.act e)ᴴ * (Q.act b * Q.act e) := by
    simp only [x, map_mul, Q.echo]
  rw [scalarTest W Q hw, ← h]
  constructor
  · exact fun eq => ⟨_, eq⟩
  · rintro ⟨c, hc⟩
    rwa [forced W Q hw x e c he hc]

end Reset417

#print axioms Reset417.represented
#print axioms Reset417.scalarTest
#print axioms Reset417.forced
#print axioms Reset417.oneLawResetTest
