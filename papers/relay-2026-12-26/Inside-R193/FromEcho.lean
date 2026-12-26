import InsideKernel.Law
import OneRecord

namespace FromEcho
noncomputable section

open scoped ComplexOrder
open Matrix InsideKernel.Reconstruction Delay OneRecord Energy

variable {M S I : Type*} [Monoid M] [StarMul M] {W : M → ℂ} {n : ℕ}

def Dark (W : M → ℂ) (a b : M) : Prop :=
  W (star a * a) - W (star a * b) - (W (star b * a) - W (star b * b)) = 0

theorem agrees (Q : QuantumWeb M n) (h : ∀ a, (Q.act a).trace = W a)
    (a b : M) (zero : Dark W a b) : Q.act a = Q.act b := by
  apply sub_eq_zero.mp
  rw [← trace_conjTranspose_mul_self_eq_zero_iff,conjTranspose_sub,sub_mul,mul_sub,mul_sub,
      trace_sub,trace_sub,trace_sub,← Q.echo,← Q.echo,← map_mul,← map_mul,← map_mul,
      ← map_mul,h,h,h,h]
  exact zero

variable [Fintype S]

def Reads (W : M → ℂ) (Q : QuantumWeb M n) (r : M) (K : Fin n → S → ℝ) : Prop :=
  ∃ (a : M) (z : Fin n → ℂ), Q.act a = diagonal z ∧
    (∀ i j, z i = z j → ∑ s, K i s = ∑ s, K j s) ∧ Dark W (a*r) (r*a)

theorem toQuiet (Q : QuantumWeb M n) (h : ∀ a, (Q.act a).trace = W a)
    (r : M) (K : Fin n → S → ℝ) (rd : Reads W Q r K) : Quiet (Q.act r) K := by
  obtain ⟨a,z,diag,separates,zero⟩ := rd
  have eq := agrees Q h _ _ zero
  rw [map_mul,map_mul,diag] at eq
  let D := diagonal (fun i => ((∑ s, K i s : ℝ) : ℂ))
  have comm : D * Q.act r = Q.act r * D := by
    ext i j
    have e := congrArg (fun Z : Matrix (Fin n) (Fin n) ℂ => Z i j) eq
    simp only [D,diagonal_mul,mul_diagonal] at e ⊢
    by_cases u : Q.act r i j = 0
    · rw [u,mul_zero,zero_mul]
    · rw [mul_comm (Q.act r i j)] at e
      rw [separates i j (mul_right_cancel₀ u e),mul_comm]
  change cost (D * Q.act r - Q.act r * D) = 0
  rw [comm,sub_self]
  simp [cost]

def Comparison [LinearOrder I] (W : M → ℂ) (Q : QuantumWeb M n)
    (r : M) (K : Fin n → S → ℝ) (P : I → Fin n → S → ℝ)
    (c : I → S → ℝ) (g : I → I → S → ℝ) : Prop :=
  (∀ i a, g i i a = (c i a)^2 - 1) →
  (∀ i j a, g i j a = g j i a) →
  (∀ a b, Delay.Path (change (weights (Q.act r)) K) a b) →
  Reads W Q r K →
  (∀ i u, u = 1 ∨ u = -1 → Reads W Q r (First K (P i) (c i) u)) →
  (∀ i j, i < j → ∀ u, u = 1 ∨ u = -1 →
     Reads W Q r (Next K (P i) (P j) (c i) (c j) (g i j) u)) →
  (∀ i a b, c i a = c i b) ∧
  (∀ i, Balanced (change (weights (Q.act r)) (P i))) ∧
  (∀ i j a b, g i j a = g i j b)

theorem lawToSharedGeometry [LinearOrder I] (law : Law W) :
    ∃ (k : ℕ) (Q : QuantumWeb M k), (∀ a, (Q.act a).trace = W a) ∧
      ∀ (r : M), Dark W (r * star r) 1 → Dark W (star r * r) 1 →
      ∀ (K : Fin k → S → ℝ) (P : I → Fin k → S → ℝ) (c : I → S → ℝ) (g : I → I → S → ℝ),
        Comparison W Q r K P c g := by
  obtain ⟨k,Q,h⟩ := (one_law_iff_quantum W).mp law
  refine ⟨k,Q,h,?_⟩
  intro r x y K P c g diag symm connected zero single pair
  have left := agrees Q h _ _ x
  have right := agrees Q h _ _ y
  rw [map_mul,Q.echo,map_one] at left right
  exact delayToGeometry (Q.act r) left right K P c g diag symm connected
    (toQuiet Q h _ _ zero)
    (fun i u sign => toQuiet Q h _ _ (single i u sign))
    (fun i j lt u sign => toQuiet Q h _ _ (pair i j lt u sign))

end
end FromEcho

#print axioms FromEcho.agrees
#print axioms FromEcho.toQuiet
#print axioms FromEcho.lawToSharedGeometry
