import Mathlib
import Spacing
namespace Selection
open Spacing

def triples (m : ℕ) : Finset (ℕ × ℕ × ℕ) :=
  ((Finset.range m) ×ˢ (Finset.range m) ×ˢ (Finset.range m)).filter
    fun t => t.1 < t.2.1 ∧ t.2.1 < t.2.2

noncomputable def missing (a : ℕ → ℤ) (m : ℕ) : ℕ := by
  classical
  exact ((triples m).filter fun t => ¬ Closes a t.1 t.2.1 t.2.2).card

def Primitive (a : ℕ → ℤ) (m : ℕ) : Prop :=
  ∀ d : ℤ, 0 < d → (∀ j < m, d ∣ a j - a 0) → d=1

theorem noLoss (a : ℕ → ℤ) (m : ℕ) : missing a m = 0 ↔ Complete a m := by
  classical
  simp only [missing, Finset.card_eq_zero, Finset.eq_empty_iff_forall_notMem,
    Finset.mem_filter, triples, Finset.mem_product, Finset.mem_range]
  constructor
  · intro h i k l u v w
    by_contra bad
    exact h (i,k,l) ⟨⟨⟨lt_trans u (lt_trans v w),lt_trans v w,w⟩,u,v⟩,bad⟩
  · intro h t ht
    exact ht.2 (h _ _ _ ht.1.2.1 ht.1.2.2 ht.1.1.2.2)

theorem fundamental (a : ℕ → ℤ) (m : ℕ) (inc : a 0 < a 1) (p : Primitive a m)
    (optimal : missing a m = 0) : ∀ j < m, a j = a 0 + (j:ℤ) := by
  have e := forced a m ((noLoss a m).mp optimal)
  have u : a 1 - a 0 = 1 := by
    apply p _ (by linarith)
    intro j hj
    rw [e j hj,add_sub_cancel_left]
    exact dvd_mul_left _ _
  intro j hj
  rw [e j hj,u,mul_one]

theorem centred (a : ℕ → ℤ) (m : ℕ) (big : 2 ≤ m) (inc : a 0 < a 1) (p : Primitive a m)
    (optimal : missing a m = 0) (symm : a (m-1) + a 0 = -1) :
    ∀ j < m, 2*a j + 1 = 2*(j:ℤ) + 1 - m := by
  have h := fundamental a m inc p optimal
  rw [h (m-1) (by omega)] at symm
  intro j hj
  rw [h j hj]; omega

theorem deficit (N P T : ℝ) (h : N > 0)
    (count : P*N^3 + 4*T = (2*N^3+N)/3) :
    (2+1/N^2)/3-P = 4*T/N^3 := by
  field_simp
  linarith

theorem sharp (a : ℕ → ℤ) (m : ℕ) (hm : 0 < m) (P : ℝ)
    (count : P*(m:ℝ)^3 + 4*missing a m = (2*(m:ℝ)^3+m)/3) :
    P=(2+1/(m:ℝ)^2)/3 ↔ Progression a m := by
  have e := deficit m P (missing a m) (by positivity) count
  rw [←equivalent, ←noLoss, eq_comm, ←sub_eq_zero,e]
  have d : (m:ℝ)^3 ≠ 0 := by positivity
  simp [div_eq_zero_iff,d]

end Selection

#print axioms Selection.noLoss
#print axioms Selection.fundamental
#print axioms Selection.centred
#print axioms Selection.deficit
#print axioms Selection.sharp
