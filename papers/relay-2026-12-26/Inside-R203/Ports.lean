import Loop
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Analysis.Matrix.Normed
open scoped Matrix.Norms.Frobenius
open Filter Topology Matrix

namespace Ports
noncomputable section
variable {d n r : ℕ}
abbrev Table (a b : ℕ) := Matrix (Fin a) (Fin b) ℂ
variable {G H D E : Table d d}

-- G and H are the two inverses, with the same outgoing older channels.
theorem difference (g : G*D = 1) (h : E*H = 1) :
    G-H = G*(E-D)*H := by
  rw [Matrix.mul_sub, Matrix.sub_mul, Matrix.mul_assoc G E H,h,g,
    Matrix.mul_one,Matrix.one_mul]

-- Upper and lower new-channel couplings to the sources have the same rank.
theorem reaches (G H : Table d d) (L : Table d r) (R : Table r d)
    (Q : Table d n) (jump : G-H = G*(L*R)*H) :
    (R*G*Q).rank ≤ (R*H*Q).rank := by
  have eq : R*G*Q = (1+R*G*L)*(R*H*Q) := by
    calc
      _ = R*(G-H+H)*Q := by rw [sub_add_cancel]
      _ = _ := by
        rw [jump, Matrix.mul_add, Matrix.add_mul, Matrix.add_mul, Matrix.one_mul]
        simp only [Matrix.mul_assoc]
        rw [add_comm]
  rw [eq]
  exact Matrix.rank_mul_le_right _ _

theorem bound (P : Table n d) (Q : Table d n) (L : Table d r) (R : Table r d)
    (g : G*D = 1) (h : E*H = 1) (coupling : E-D = L*R) :
    (P*G*L).rank + (R*G*Q).rank ≤ (P*G*Q-P*H*Q).rank + r := by
  have e := difference g h
  rw [coupling] at e
  have x : P*G*Q-P*H*Q = (P*G*L)*(R*H*Q) := by
    rw [← Matrix.sub_mul, ← Matrix.mul_sub, e]
    simp only [Matrix.mul_assoc]
  rw [x]
  have low := Matrix.rank_mul_ge (P*G*L) (R*H*Q)
  rw [Fintype.card_fin] at low
  exact (Nat.add_le_add_left (reaches G H L R Q e) _).trans low

theorem majority (Q : Table d n) (L : Table d r)
    (g : G*D = 1) (h : E*H = 1) (coupling : E-D = L*Lᵀ) (symm : Gᵀ = G)
    (silent : Qᵀ*G*Q = Qᵀ*H*Q) :
    2*(Lᵀ*G*Q).rank ≤ r := by
  have low := bound Qᵀ Q L Lᵀ g h coupling
  have eq : (Qᵀ*G*L).rank = (Lᵀ*G*Q).rank := by
    rw [← Matrix.rank_transpose, Matrix.transpose_mul, Matrix.transpose_mul,
      Matrix.transpose_transpose,symm,Matrix.mul_assoc]
  rw [eq,silent,sub_self,Matrix.rank_zero,zero_add,← two_mul] at low
  exact low

-- J is the proposed measured difference and F the continuation from below.
theorem crossing {Ω : Set ℂ} {u : ℂ} {a : ℕ → ℂ} {F J : ℂ → Table n n}
    {K : Table n n} (conn : IsPreconnected Ω) (hu : u ∈ Ω)
    (fa : AnalyticOnNhd ℂ F Ω) (ja : AnalyticOnNhd ℂ J Ω)
    (below : ∃ᶠ z in 𝓝[≠] u, F z = J z) (path : ∀ i, a i ∈ Ω)
    (Q : Table d n) (L : Table d r)
    (old : Tendsto (fun i => F (a i)) atTop (𝓝 (Qᵀ*H*Q-K)))
    (data : Tendsto (fun i => J (a i)) atTop (𝓝 (Qᵀ*G*Q-K)))
    (g : G*D = 1) (h : E*H = 1) (coupling : E-D = L*Lᵀ) (symm : Gᵀ = G) :
    2*(Lᵀ*G*Q).rank ≤ r := by
  have eq := fa.eqOn_of_preconnected_of_frequently_eq ja conn hu below
  have e := tendsto_nhds_unique (old.congr (f₂ := fun i => J (a i))
    (fun i => eq (path i))) data
  exact majority Q L g h coupling symm (sub_left_inj.mp e.symm)

end
end Ports

#print axioms Ports.difference
#print axioms Ports.reaches
#print axioms Ports.bound
#print axioms Ports.majority
#print axioms Ports.crossing
