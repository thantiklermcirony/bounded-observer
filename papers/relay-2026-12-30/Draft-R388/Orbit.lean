import Mathlib

/-! Exchange observations for two generators in an associative algebra.
The physical interpretation of the exchange operators is supplied separately. -/
namespace Orbit388

variable {A : Type*} [Ring A]

def br (a b : A) := a*b-b*a

def jet (h x : A) : ℕ → A
  | 0 => x
  | n+1 => br h (jet h x n)

theorem exchange (a b c : A) :
    br (br a b) c = br a (br b c) - br b (br a c) := by
  unfold br
  noncomm_ring

theorem move (h d x : A) (k : ℕ)
    (zero : ∀ j < k, br d (jet h x j) = 0) :
    br (jet h d k) x = (-1 : A)^k * br d (jet h x k) := by
  induction k generalizing x with
  | zero => simp [jet]
  | succ n ih =>
    have shift (j : ℕ) : jet h (br h x) j = jet h x (j+1) := by
      induction j with
      | zero => rfl
      | succ j hj => rw [jet,hj]; rfl
    have z : br (jet h d n) x = 0 := by
      rw [ih x (fun j hj => zero j (by omega)),zero n (by omega),mul_zero]
    rw [jet,exchange,z,ih (br h x) (by
      intro j hj
      rw [shift]
      exact zero _ (by omega)),shift,pow_succ]
    unfold br
    noncomm_ring

theorem transfer (h d x : A) (k : ℕ) :
    (∀ j ≤ k, br d (jet h x j) = 0) ↔ (∀ j ≤ k, br (jet h d j) x = 0) := by
  constructor
  · intro z j hj
    rw [move h d x j (fun i hi => z i (by omega)),z j hj,mul_zero]
  intro z j hj
  have e := move h x d j (by
    intro i hi
    have eq := z i (by omega)
    unfold br at *
    exact sub_eq_zero.mpr (sub_eq_zero.mp eq).symm)
  have q : br x (jet h d j) = 0 := by
    have eq := z j hj
    unfold br at *
    exact sub_eq_zero.mpr (sub_eq_zero.mp eq).symm
  rw [q,mul_zero] at e
  exact sub_eq_zero.mpr (sub_eq_zero.mp e).symm

theorem jets (h g x : A) (k : ℕ) :
    (∀ j ≤ k+1, jet g x j = jet h x j) ↔
    (∀ j ≤ k, br (jet h (g-h) j) x = 0) := by
  rw [← transfer]
  constructor
  · intro eq j hj
    have e := eq (j+1) (by omega)
    rw [jet,jet,eq j (by omega)] at e
    unfold br at *
    rw [sub_mul,mul_sub]
    linear_combination (norm := noncomm_ring) e
  intro z j hj
  induction j with
  | zero => rfl
  | succ n ih =>
    have e := z n (by omega)
    rw [jet,jet,ih (by omega)]
    unfold br at *
    rw [sub_mul,mul_sub] at e
    linear_combination (norm := noncomm_ring) e

theorem localized (h g : A) (F : Set A) (k : ℕ) :
    (∀ x ∈ F, ∀ j ≤ k+1, jet g x j = jet h x j) ↔
    (∀ j ≤ k, ∀ x ∈ F, br (jet h (g-h) j) x = 0) := by
  simp_rw [jets]
  exact ⟨fun t j hj x hx => t x hx j hj, fun t x hx j hj => t j hj x hx⟩

end Orbit388
#print axioms Orbit388.exchange
#print axioms Orbit388.move
#print axioms Orbit388.transfer
#print axioms Orbit388.jets
#print axioms Orbit388.localized
