import LoopMap
noncomputable section
open Matrix InsideKernel.Reconstruction QuietLift LocalMeter PathTime ConeOrbit LoopMap
namespace WordBasis
variable {M L : Type*} [Monoid M] [StarMul M] [Fintype L] [DecidableEq L]
    {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n} {p : L → M}

def co (f : M → ℂ) (p : L → M) (x : M) (j : L) := f (star (p j)*x) / f 1

structure Full (f : M → ℂ) (p : L → M) : Prop where
  size : (Fintype.card L : ℂ) = f 1 * f 1
  nonzero : f 1 ≠ 0
  gram : ∀ j k, f (star (p j)*p k) = if j=k then f 1 else 0

variable (h : Shows f Q) (b : Full f p)
include h b

theorem reduce (c : L → ℂ) (j : L) :
    trace ((Q.act (p j))ᴴ * (∑ i, c i • Q.act (p i))) = c j * f 1 := by
  simp only [Matrix.mul_sum,Matrix.mul_smul,Matrix.trace_sum,Matrix.trace_smul,
    ← Q.echo,← map_mul,h,b.gram,smul_eq_mul,mul_ite,mul_zero]
  simp

theorem independent : LinearIndependent ℂ (fun i => Q.act (p i)) := by
  apply Fintype.linearIndependent_iff.mpr
  intro c t j
  have u := reduce h b c j
  rw [t,Matrix.mul_zero,Matrix.trace_zero] at u
  exact (mul_eq_zero.mp u.symm).resolve_right b.nonzero

theorem all [Nonempty L] (X : Sq (Fin n)) :
    ∃ c : L → ℂ, X = ∑ i, c i • Q.act (p i) := by
  have e : f 1 = (n:ℂ) := by rw [← h,map_one,Matrix.trace_one,Fintype.card_fin]
  have t : Fintype.card L = Module.finrank ℂ (Sq (Fin n)) := by
    have s := b.size
    rw [e] at s
    rw [Module.finrank_matrix,Module.finrank_self,Fintype.card_fin,mul_one]
    exact_mod_cast s
  have a := independent h b
  let B := Module.Basis.mk a (a.span_eq_top_of_card_eq_finrank t).ge
  refine ⟨B.repr X,?_⟩
  simpa only [B,Module.Basis.coe_mk] using (B.sum_repr X).symm

theorem expand [Nonempty L] (x : M) :
    Q.act x = ∑ i, co f p x i • Q.act (p i) := by
  obtain ⟨c,e⟩ := all h b (Q.act x)
  have t : co f p x = c := by
    funext i
    rw [co,← h,map_mul,Q.echo,e,reduce h b,mul_div_cancel_right₀ _ b.nonzero]
  rwa [t]

theorem separate [Nonempty L] {X Y : Sq (Fin n)}
    (t : ∀ i, trace ((Q.act (p i))ᴴ*X) = trace ((Q.act (p i))ᴴ*Y)) : X=Y := by
  obtain ⟨c,rfl⟩ := all h b X
  obtain ⟨d,rfl⟩ := all h b Y
  have e : c=d := by
    funext i
    have j := t i
    rw [reduce h b,reduce h b] at j
    exact mul_right_cancel₀ b.nonzero j
  rw [e]

end WordBasis

#print axioms WordBasis.reduce
#print axioms WordBasis.independent
#print axioms WordBasis.all
#print axioms WordBasis.expand
#print axioms WordBasis.separate
