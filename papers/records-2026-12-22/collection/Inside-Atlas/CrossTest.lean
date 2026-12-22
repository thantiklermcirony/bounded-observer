import ReadTags
noncomputable section
open Matrix InsideKernel.Reconstruction QuietLift LocalMeter PathTime ConeOrbit LoopMap WordBasis Tags ReadTags
namespace CrossTest

variable {M L I R : Type*} [Monoid M] [StarMul M] [Fintype L] [DecidableEq L] [Nonempty L]
    {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n} {K : Kit M L I R}

def change (K : Kit M L I R) (s t : L) (v : R) (x : M) :=
  push (star (K.p t)) (push (K.mix v) (push (K.p s) x))

omit [DecidableEq L] [Nonempty L] in
theorem distribute (U : Sq (Fin n)) (x : L → Sq (Fin n)) (c : L → ℂ) :
    act U (∑ j, c j • x j) = ∑ j, c j • act U (x j) := by
  simp only [act,Matrix.mul_sum,Matrix.sum_mul,Matrix.smul_mul,Matrix.mul_smul]

omit [DecidableEq L] [Nonempty L] in
theorem double {U : Sq (Fin n)} {x y : L → Sq (Fin n)} {a b : L → ℂ}
    (t : ∀ j k, a j ≠ 0 → b k ≠ 0 → act U (x j) * y k = y k * act U (x j)) :
    act U (∑ j, a j • x j) * (∑ k, b k • y k) =
    (∑ k, b k • y k) * act U (∑ j, a j • x j) := by
  rw [distribute]
  exact ReadTags.sum fun j q => (ReadTags.sum fun k r => (t j k q r).symm).symm

variable (h : Shows f Q) (b : Cal f K)
include h b

omit [Nonempty L] in
theorem compare (s t : L) (v : R) (x y : M) :
    clash f (change K s t v x) y ↔
    act (Q.act (K.mix v)) (act (Q.act (K.p s)) (Q.act x)) * act (Q.act (K.p t)) (Q.act y) ≠
    act (Q.act (K.p t)) (Q.act y) * act (Q.act (K.mix v)) (act (Q.act (K.p s)) (Q.act x)) := by
  have u := back (tick h (b.reversible t))
  rw [change,conflict h,image,image,image,Q.echo,ne_eq,moveAcross u,conjTranspose_conjTranspose]

theorem crossing (x y : M) :
    (∃ s t v, clash f (change K s t v x) y) ↔
    ∃ i, hit f K x i ∧ hit f K y i := by
  constructor
  · rintro ⟨s,t,v,c⟩
    rw [CrossTest.compare h b,rotated h b s,rotated h b t] at c
    by_contra no
    apply c
    apply double
    intro j k a d
    by_contra bad
    obtain ⟨i,r,u⟩ := (b.meet j k).mp ⟨v,by rw [conflict h,image];exact bad⟩
    exact no ⟨i,(support h b x i).mpr ⟨j,left_ne_zero_of_mul a,r⟩,
      (support h b y i).mpr ⟨k,left_ne_zero_of_mul d,u⟩⟩
  · rintro ⟨i,tx,ty⟩
    obtain ⟨j,a,r⟩ := (support h b x i).mp tx
    obtain ⟨k,d,u⟩ := (support h b y i).mp ty
    obtain ⟨v,c⟩ := (b.meet j k).mpr ⟨i,r,u⟩
    rw [conflict h,image] at c
    by_contra! no
    apply c
    apply unscale a
    symm
    apply unscale d
    symm
    have sc (U A : Sq (Fin n)) (z : ℂ) : act U (z • A) = z • act U A := by
      rw [act,Matrix.mul_smul,Matrix.smul_mul];rfl
    rw [← sc,isolate h b x j,isolate h b y k]
    apply double
    intro s t _ _
    exact not_ne_iff.mp fun z => no s t v ((CrossTest.compare h b s t v x y).mpr z)

end CrossTest

#print axioms CrossTest.distribute
#print axioms CrossTest.double
#print axioms CrossTest.compare
#print axioms CrossTest.crossing
