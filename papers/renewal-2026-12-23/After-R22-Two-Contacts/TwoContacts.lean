import Mathlib

noncomputable section
namespace TwoContacts

/-- Input label i uniform. Transition probabilities are squared moduli
of the matrix between two controlled unitaries on the same cell. -/
theorem two {I : Type*} [Fintype I] (p : ℝ) (w : I → I → ℝ)
    (flat : ∀ i j, w i j = p) (f : I → I → ℝ) :
    ∑ i, ∑ j, p * w i j * f i j = p^2 * (∑ i, ∑ j, f i j) := by
  simp_rw [flat,pow_two,Finset.mul_sum]

theorem unique {I : Type*} [Fintype I] (p : ℝ) (pos : 0 < p)
    (w : I → I → ℝ)
    (agree : ∀ f : I → I → ℝ, ∑ i, ∑ j, p * w i j * f i j = p^2 * (∑ i, ∑ j, f i j)) :
    ∀ i j, w i j = p := by
  intro i j
  classical
  have h := agree (fun a b => if i = a ∧ j = b then 1 else 0)
  simp [ite_and, pow_two] at h
  exact h.resolve_right pos.ne'

/-- A pure sector per cell or at most d sectors for a d-dimensional
mixed cell. The rank of the accessible output cannot exceed d times
the number of initial sectors. -/
theorem even {d r M t : ℕ} (mixed : r ≤ d) (rank : M^(2*t) ≤ d*r) :
    M^t ≤ d := by
  rw [Nat.mul_comm 2 t,pow_mul] at rank
  nlinarith [Nat.mul_le_mul_left d mixed]

/-- In the encoded hit/miss basis the diagonal of the middle bit
is uniform, but its off-diagonal sign records the outer parity. -/
def parity (x z : Bool) : ℝ := if x = z then 1 else -1
def amp (x y z : Bool) : ℝ := if y then parity x z / 2 else 1/2

theorem counts (x y z : Bool) : (1/2:ℝ) * amp x y z ^ 2 = 1/8 := by
  cases x <;> cases y <;> cases z <;> norm_num [amp,parity]

theorem recover (x z : Bool) :
    amp x false z - parity x z * amp x true z = 0 ∧
    (amp x false z + parity x z * amp x true z)^2 / 4 = 1/4 := by
  cases x <;> cases z <;> norm_num [amp,parity]

end TwoContacts
#print axioms TwoContacts.two
#print axioms TwoContacts.unique
#print axioms TwoContacts.even
#print axioms TwoContacts.counts
#print axioms TwoContacts.recover
