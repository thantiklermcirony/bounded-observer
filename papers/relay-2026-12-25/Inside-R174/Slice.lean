import Reassembly
noncomputable section
namespace Slice
variable {I : Type*}

theorem rates {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    (J : V) (w : I → V →L[ℝ] ℝ) (z : ℝ)
    (test : ∀ i, 2 * w i J + z = 0)
    (span : ∀ v, (∀ i j, w i v = w j v) → v = 0) :
    J = 0 := by
  apply span
  intro i j
  linarith [test i, test j]

theorem hessian (C : I → I → I → ℝ)
    (sym : ∀ i j k, C i j k = C j i k)
    (skew : ∀ i j k, C i j k + C k j i = 0) (i j k : I) :
    C i j k = 0 := by
  linarith [sym i j k, sym k j i, sym i k j,skew i j k,skew j i k, skew j k i]

theorem factor {W V : Type*} [AddCommGroup W] [AddCommGroup V]
    (D T : W →+ V) (right : V →+ W) (sectionD : ∀ v, D (right v) = v)
    (test : ∀ x, D x = 0 → T x = 0) (x : W) :
    T x = T (right (D x)) := by
  have e := test (x-right (D x)) (by rw [map_sub,sectionD, sub_self])
  rw [map_sub,sub_eq_zero] at e
  exact e

theorem scalar [Nontrivial I] (B : (I → ℝ) →ₗ[ℝ] (I → ℝ))
    (sym : ∀ U : I → I → ℝ, (∀ i j, U i j = U j i) → ∀ i j, B (U i) j = B (U j) i) :
    ∃ a : ℝ, ∀ x i, B x i = a * x i := by
  classical
  obtain ⟨k⟩ := (inferInstance : Nonempty I)
  let e : I → ℝ := fun _ => 1
  have r (x : I → ℝ) (j : I) : B x j = B e j * x j := by
    obtain ⟨i,ne⟩ := exists_ne j
    let b : I → ℝ := fun t => if t = i then 1 else 0
    let U : I → I → ℝ := fun s t => if s = i then x t else b t * x s
    have u : ∀ s t, U s t = U t s := by
      intro s t
      by_cases hs : s = i <;> by_cases ht : t = i <;> simp [U,b,hs,ht]
    have l : U i = x := by ext; simp [U]
    have m : U j = x j • b := by ext; simp [U,Ne.symm ne,mul_comm]
    have h := sym U u i j
    rw [l,m,map_smul,Pi.smul_apply,smul_eq_mul,mul_comm] at h
    have v : B e j = B b i := by
      let R : I → I → ℝ := fun s t => if s = i then 1 else b t
      have f : ∀ s t, R s t = R t s := by
        intro s t
        by_cases hs : s = i <;> by_cases ht : t = i <;> simp [R,b,hs,ht]
      have l' : R i = e := by ext; simp [R,e]
      have m' : R j = b := by ext; simp [R,Ne.symm ne]
      simpa only [l',m'] using sym R f i j
    rwa [v]
  refine ⟨B e k, fun x i => ?_⟩
  have t : B e i = B e k := sym (fun _ => e) (by intros; rfl) k i
  rw [r x i,t]

theorem exchange (a b q k r : ℝ) (hn : a ≠ 0)
    (eq : a * (q*k/2) + b*k + r = 0) :
    r = (-a/2) * (q+2*b/a) * k := by
  field_simp
  nlinarith [congrArg (fun z : ℝ => a*z) eq]

end Slice
#print axioms Slice.rates
#print axioms Slice.hessian
#print axioms Slice.factor
#print axioms Slice.scalar
#print axioms Slice.exchange
