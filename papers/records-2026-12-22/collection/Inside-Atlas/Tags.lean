import WordBasis
noncomputable section
open Matrix InsideKernel.Reconstruction QuietLift LocalMeter PathTime ConeOrbit LoopMap WordBasis
namespace Tags

variable {M L I R : Type*} [Monoid M] [StarMul M] [Fintype L] [DecidableEq L]
    {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n}

structure Kit (M L I R : Type*) where
  p : L → M
  port : L → I → Prop
  mix : R → M
  phase : L → L → ℂ
  dual : L → L → ℂ

variable {K : Kit M L I R}

def hit (f : M → ℂ) (K : Kit M L I R) (x : M) (i : I) :=
  ∃ k, K.port k i ∧ clash f x (K.p k)

def tag (f : M → ℂ) (K : Kit M L I R) (j : L) (i : I) := hit f K (K.p j) i

structure Cal (f : M → ℂ) (K : Kit M L I R) : Prop where
  full : Full f K.p
  reversible : ∀ j, turns f (K.p j)
  rotation : ∀ v, turns f (K.mix v)
  signs : ∀ s j k, f (star (K.p k)*push (K.p s) (K.p j)) =
    K.phase s j * f (star (K.p k)*K.p j)
  inv : ∀ j k, (∑ s, K.dual j s * K.phase s k) = if j=k then 1 else 0
  meet : ∀ j k, (∃ v, clash f (push (K.mix v) (K.p j)) (K.p k)) ↔
    ∃ i, tag f K j i ∧ tag f K k i

variable [Nonempty L] (h : Shows f Q) (b : Cal f K)
include h b

theorem sign (s j : L) :
    act (Q.act (K.p s)) (Q.act (K.p j)) = K.phase s j • Q.act (K.p j) := by
  apply WordBasis.separate h b.full
  intro k
  rw [← image,Matrix.mul_smul,Matrix.trace_smul,smul_eq_mul,← Q.echo,
    ← map_mul,← map_mul,h,h,b.signs]

theorem rotated (s : L) (x : M) :
    act (Q.act (K.p s)) (Q.act x) =
      ∑ j, (co f K.p x j * K.phase s j) • Q.act (K.p j) := by
  rw [expand h b.full x,act,Matrix.mul_sum,Matrix.sum_mul]
  simp only [Matrix.mul_smul,Matrix.smul_mul,← smul_smul]
  exact Finset.sum_congr rfl fun j _ => congrArg (fun z => co f K.p x j • z) (sign h b s j)

theorem isolate (x : M) (j : L) :
    co f K.p x j • Q.act (K.p j) =
    ∑ s, K.dual j s • act (Q.act (K.p s)) (Q.act x) := by
  simp only [rotated h b,Finset.smul_sum,smul_smul]
  rw [Finset.sum_comm]
  have t (k : L) :
      ∑ s, (K.dual j s * (co f K.p x k * K.phase s k)) • Q.act (K.p k) =
      (if j=k then co f K.p x k • Q.act (K.p k) else 0) := by
    simp_rw [mul_left_comm (K.dual j _) (co f K.p x k)]
    rw [← Finset.sum_smul,← Finset.mul_sum,b.inv]
    split <;> simp
  simp only [t]
  simp

end Tags

#print axioms Tags.sign
#print axioms Tags.rotated
#print axioms Tags.isolate
