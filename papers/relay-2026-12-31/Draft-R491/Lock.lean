import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.Module.Basic
import Mathlib.Algebra.Ring.Basic
import Mathlib.Tactic.NoncommRing

namespace Lock491

theorem fixedCorner {A : Type} [Ring A] (P X : A)
    (idem : P*P=P) (comm : P*X=X*P) (corner : P*X=X) (off : X*P=0) :
    X = 0 := by
  have h : P*(P*X) = P*X := by rw [← mul_assoc,idem]
  exact corner.symm.trans (h.symm.trans (by rw [corner,comm,off]))

theorem vanish {A : Type} [Ring A] (T : A → A) (P : A)
    (B : ℕ → A) (L U : ℕ → ℕ → A → A)
    (idem : P*P=P) (central : ∀ X, T X = X → P*X = X*P)
    (off : ∀ n, P*B n = B n ∧ B n * P = 0)
    (l0 : ∀ n i, L n i 0 = 0) (u0 : ∀ n i, U n i 0 = 0)
    (law : ∀ n, B n + (∑ i ∈ Finset.range n, L n i (B i)) =
       T (B n) + (∑ i ∈ Finset.range n, U n i (B i))) :
    ∀ n, B n = 0 := by
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    have l : (∑ i ∈ Finset.range n, L n i (B i)) = 0 := by
      apply Finset.sum_eq_zero
      intro i hi
      rw [ih i (Finset.mem_range.mp hi), l0]
    have u : (∑ i ∈ Finset.range n, U n i (B i)) = 0 := by
      apply Finset.sum_eq_zero
      intro i hi
      rw [ih i (Finset.mem_range.mp hi), u0]
    have e := law n
    rw [l,u,add_zero,add_zero] at e
    exact fixedCorner P (B n) idem (central _ e.symm) (off n).1 (off n).2

theorem noInterference {A : Type} [Ring A] (P X : A)
    (left : P*X*(1-P)=0) (right : (1-P)*X*P=0) : P*X=X*P := by
  calc
    _ = P*X*(1-P) + P*X*P := by noncomm_ring
    _ = (1-P)*X*P + P*X*P := by rw [left,right]
    _ = _ := by noncomm_ring

end Lock491

#print axioms Lock491.fixedCorner
#print axioms Lock491.vanish
#print axioms Lock491.noInterference
