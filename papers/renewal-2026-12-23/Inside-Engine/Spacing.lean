import Mathlib

/-! A clock spectrum is listed in increasing order, in units of the common frequency grid.
The entries after index m-1 do not enter any observed condition. -/
namespace Spacing

def Closes (a : ℕ → ℤ) (i k l : ℕ) : Prop :=
  ∃ j, i < j ∧ j < l ∧ a j = a i + a l - a k

def Complete (a : ℕ → ℤ) (m : ℕ) : Prop :=
  ∀ i k l, i < k → k < l → l < m → Closes a i k l

def Progression (a : ℕ → ℤ) (m : ℕ) : Prop :=
  ∀ j < m, a j = a 0 + (j:ℤ)*(a 1 - a 0)

theorem middle (a : ℕ → ℤ) (k : ℕ) (c : Closes a k (k+1) (k+2)) :
    a (k+2) - a (k+1) = a (k+1) - a k := by
  obtain ⟨j,h,g,e⟩ := c
  rw [show j=k+1 by omega] at e
  omega

theorem step (a : ℕ → ℤ) (m : ℕ) (c : Complete a m) (j : ℕ) (h : j+1 < m) :
    a (j+1)-a j = a 1-a 0 := by
  induction j with
  | zero => rfl
  | succ n ih =>
    exact (middle a n (c n (n+1) (n+2) (by omega) (by omega) h)).trans (ih (by omega))

theorem forced (a : ℕ → ℤ) (m : ℕ) (c : Complete a m) : Progression a m := by
  intro j h
  induction j with
  | zero => simp
  | succ k ih =>
    have s := step a m c k h
    rw [Nat.cast_succ,add_mul,one_mul]
    have b := ih (by omega)
    omega

theorem sufficient (a : ℕ → ℤ) (m : ℕ) (p : Progression a m) : Complete a m := by
  intro i k l h b c
  refine ⟨i+(l-k), by omega, by omega, ?_⟩
  rw [p (i+(l-k)) (by omega), p i (by omega), p l c, p k (by omega),
    Nat.cast_add,Nat.cast_sub b.le]
  ring

theorem equivalent (a : ℕ → ℤ) (m : ℕ) : Complete a m ↔ Progression a m :=
  ⟨forced a m, sufficient a m⟩

theorem unique (a : ℕ → ℤ) (h : StrictMono a) {j j' i l k : ℕ}
    (u : a j=a i+a l-a k) (v : a j'=a i+a l-a k) : j=j' :=
  h.injective (u.trans v.symm)

theorem parallel (a : ℕ → ℤ) (h : StrictMono a) (i j k l : ℕ)
    (hi : i < j) (hk : i < k) (p : a j-a i=a l-a k) :
    k < l ∧ j < l ∧ Closes a i k l := by
  have u : k < l := h.lt_iff_lt.mp (by linarith [h hi])
  have v : j < l := h.lt_iff_lt.mp (by linarith [h hk])
  exact ⟨u,v,⟨j,hi,v,by linarith⟩⟩

end Spacing

#print axioms Spacing.middle
#print axioms Spacing.step
#print axioms Spacing.forced
#print axioms Spacing.sufficient
#print axioms Spacing.equivalent
#print axioms Spacing.unique
#print axioms Spacing.parallel
