import Tags
noncomputable section
open Matrix InsideKernel.Reconstruction QuietLift LocalMeter PathTime ConeOrbit LoopMap WordBasis Tags
namespace ReadTags
variable {M L I R : Type*} [Monoid M] [StarMul M] [Fintype L] [DecidableEq L] [Nonempty L]
    {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n} {K : Kit M L I R}

theorem unscale {a : ℂ} {A B : Sq (Fin n)} (h : a ≠ 0)
    (p : (a • A)*B=B*(a • A)) : A*B=B*A := by
  rw [Matrix.smul_mul,Matrix.mul_smul,← sub_eq_zero,← smul_sub] at p
  exact sub_eq_zero.mp ((smul_eq_zero.mp p).resolve_left h)

omit [DecidableEq L] [Nonempty L] in
theorem sum {c : L → ℂ} {F : L → Sq (Fin n)} {B : Sq (Fin n)}
    (h : ∀ j, c j ≠ 0 → F j * B = B * F j) :
    (∑ j, c j • F j)*B=B*(∑ j, c j • F j) := by
  rw [Matrix.sum_mul,Matrix.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  by_cases q : c i = 0
  · simp [q]
  rw [Matrix.smul_mul,h i q,Matrix.mul_smul]

theorem carry {A B U : Sq (Fin n)} (u : legal U) (p : A*B=B*A) :
    act U A * act U B = act U B * act U A := by
  have e (X Y : Sq (Fin n)) : act U X * act U Y = act U (X*Y) := by
    rw [act,act,act,Matrix.mul_assoc (U*X),← Matrix.mul_assoc Uᴴ,
      ← Matrix.mul_assoc Uᴴ,u.1,Matrix.one_mul,Matrix.mul_assoc,Matrix.mul_assoc,Matrix.mul_assoc X]
  rw [e,e,p]

variable (h : Shows f Q) (b : Cal f K)
include h b

theorem alive (s j : L) : K.phase s j ≠ 0 := by
  intro z
  have e := sign h b s j
  rw [z,zero_smul] at e
  have a := tick h (b.reversible s)
  have t := congrArg (fun X => (Q.act (K.p s))ᴴ * X * Q.act (K.p s)) e
  change (Q.act (K.p s))ᴴ * (_ * _ * _) * _ = _ * (0 : Sq (Fin n)) * _ at t
  rw [← Matrix.mul_assoc,← Matrix.mul_assoc,a.1,Matrix.one_mul,Matrix.mul_assoc,a.1,
    Matrix.mul_one,Matrix.mul_zero,Matrix.zero_mul] at t
  have v := b.full.gram j j
  rw [ite_eq_left rfl,← h,map_mul,t,Matrix.mul_zero,Matrix.trace_zero] at v
  exact b.full.nonzero v.symm

theorem support (x : M) (i : I) :
    hit f K x i ↔ ∃ j, co f K.p x j ≠ 0 ∧ tag f K j i := by
  constructor
  · rintro ⟨k,p,t⟩
    rw [conflict h,expand h b.full x] at t
    by_contra! no
    apply t
    apply ReadTags.sum
    intro j q
    by_contra z
    exact no j q ⟨k,p,(conflict h _ _).mpr z⟩
  · rintro ⟨j,q,k,p,t⟩
    refine ⟨k,p,?_⟩
    rw [conflict h] at t ⊢
    intro z
    apply t
    apply unscale q
    rw [isolate h b x j]
    apply ReadTags.sum
    intro s _
    have u := carry (tick h (b.reversible s)) z
    rw [sign h b] at u
    exact (unscale (alive h b s k) u.symm).symm

end ReadTags

#print axioms ReadTags.unscale
#print axioms ReadTags.sum
#print axioms ReadTags.carry
#print axioms ReadTags.alive
#print axioms ReadTags.support
