import Mathlib

/-!
R374. Polynomial Gram entries when higher-order columns are unavailable
near the ends of a finite range of counts.
-/

namespace Slice374
open Polynomial Finset
noncomputable section

def Active (n l k : ℕ) : Prop := l ≤ k ∧ k+l ≤ n

def Allowed (p l b : ℕ) : Prop := 1 ≤ l ∧ l ≤ p ∧ b ≤ p-l

variable {p n l r b d : ℕ}

/-- Interpolation on an inclusive interval of natural counts. -/
theorem interval_eq {R : Type*} [CommRing R] [IsDomain R] [CharZero R]
    {f g : R[X]} {a z : ℕ} (hc : max f.natDegree g.natDegree < z+1-a)
    (he : ∀ k : ℕ, a ≤ k → k ≤ z → f.eval (k : R) = g.eval (k : R)) : f = g := by
  let S := Finset.Icc a z
  let h : S → R := fun k => (k.val : R)
  have hi : Function.Injective h := by
    intro i j hq
    exact Subtype.ext (Nat.cast_injective (R := R) hq)
  apply Polynomial.eq_of_natDegree_lt_card_of_eval_eq f g hi
  · intro i
    exact he i.val (Finset.mem_Icc.mp i.prop).1 (Finset.mem_Icc.mp i.prop).2
  · rwa [Fintype.card_coe,show S = Finset.Icc a z from rfl,Nat.card_Icc]

/-- The active part of the first 2p-1 counts suffices entry by entry. -/
theorem gram_entry (hp : 1 ≤ p) (hn : 3*p-1 ≤ n)
    (hl : Allowed p l b) (hr : Allowed p r d)
    {f g : ℝ[X]} (hf : f.natDegree ≤ b+d) (hg : g.natDegree ≤ b+d)
    (he : ∀ k : ℕ, 1 ≤ k → k ≤ 2*p-1 → Active n l k → Active n r k →
      f.eval (k : ℝ) = g.eval (k : ℝ)) : f = g := by
  unfold Allowed at hl hr
  apply interval_eq (a := max l r) (z := 2*p-1)
  · omega
  · intro k ha hz
    apply he k (by omega) hz <;> unfold Active <;> omega

/-- The matrix can use arbitrary labels without a common ambient dimension. -/
theorem gram_matrix {I : Type*} (hp : 1 ≤ p) (hn : 3*p-1 ≤ n)
    (level degreeBound : I → ℕ) (ok : ∀ i, Allowed p (level i) (degreeBound i))
    {F G : I → I → ℝ[X]}
    (hf : ∀ i j, (F i j).natDegree ≤ degreeBound i + degreeBound j)
    (hg : ∀ i j, (G i j).natDegree ≤ degreeBound i + degreeBound j)
    (he : ∀ k : ℕ, 1 ≤ k → k ≤ 2*p-1 → ∀ i j,
      Active n (level i) k → Active n (level j) k →
      (F i j).eval (k : ℝ) = (G i j).eval (k : ℝ)) : F = G := by
  funext i j
  exact gram_entry hp hn (ok i) (ok j) (hf i j) (hg i j)
    (fun k hk hz => he k hk hz i j)

/-- A single column coordinate needs only its own active counts through p. -/
theorem column {R : Type*} [CommRing R] [IsDomain R] [CharZero R]
    (hn : 2*p ≤ n) (hl : Allowed p l b)
    {f g : R[X]} (hf : f.natDegree ≤ b) (hg : g.natDegree ≤ b)
    (he : ∀ k : ℕ, 1 ≤ k → k ≤ p → Active n l k →
      f.eval (k : R) = g.eval (k : R)) : f = g := by
  unfold Allowed at hl
  apply interval_eq (a := l) (z := p)
  · omega
  · intro k ha hz
    apply he k (by omega) hz
    unfold Active
    omega

/-- Mixed entries use the first p counts in each variable. The outer
degree and the degrees of the sampled inner sections are bounded. -/
theorem mixed_grid (hn : 2*p ≤ n) (hl : Allowed p l b) (hr : Allowed p r d)
    {F G : Polynomial (Polynomial ℝ)}
    (hf : F.natDegree ≤ b) (hg : G.natDegree ≤ b)
    (hf' : ∀ k : ℕ, 1 ≤ k → k ≤ p → Active n l k → (F.eval (k : ℝ[X])).natDegree ≤ d)
    (hg' : ∀ k : ℕ, 1 ≤ k → k ≤ p → Active n l k → (G.eval (k : ℝ[X])).natDegree ≤ d)
    (he : ∀ k m : ℕ, 1 ≤ k → k ≤ p → Active n l k →
      1 ≤ m → m ≤ p → Active n r m →
      (F.eval (k : ℝ[X])).eval (m : ℝ) = (G.eval (k : ℝ[X])).eval (m : ℝ)) : F = G := by
  apply column hn hl hf hg
  intro k hk hz ha
  exact column hn hr (hf' k hk hz ha) (hg' k hk hz ha)
    (fun m => he k m hk hz ha)

def vanish (S : Finset ℕ) : ℝ[X] := ∏ a ∈ S, (X - C (a : ℝ))

theorem vanish_degree (S : Finset ℕ) : (vanish S).natDegree = S.card := by
  exact Polynomial.natDegree_finsetProd_X_sub_C_eq_card S (fun a => (a : ℝ))

theorem vanish_iff (S : Finset ℕ) (k : ℕ) :
    (vanish S).eval (k : ℝ) = 0 ↔ k ∈ S := by
  simp [vanish,Polynomial.eval_prod,Finset.prod_eq_zero_iff,sub_eq_zero]

theorem square_split (a b : ℝ) : (a+b)^2 = (a-b)^2 ↔ a = 0 ∨ b = 0 := by
  rw [← mul_eq_zero]
  constructor
  · intro h
    linarith only [h]
  · intro h
    linarith only [h]

/-- Even a scalar column at level 1 can hide a different squared norm
at every untested count when at most 2p-2 counts are selected. -/
theorem arbitrary_samples (hp : 1 ≤ p) (S : Finset ℕ) (hs : S.card ≤ 2*p-2) :
    ∃ f g : ℝ[X], f.natDegree ≤ p-1 ∧ g.natDegree ≤ p-1 ∧
      ∀ k : ℕ, (f.eval (k : ℝ))^2 = (g.eval (k : ℝ))^2 ↔ k ∈ S := by
  obtain ⟨T,ht,hc⟩ := Finset.exists_subset_card_eq (min_le_right (p-1) S.card)
  have htdeg : (vanish T).natDegree ≤ p-1 := by
    rw [vanish_degree,hc]
    omega
  have hudeg : (vanish (S \ T)).natDegree ≤ p-1 := by
    rw [vanish_degree,Finset.card_sdiff_of_subset ht,hc]
    omega
  refine ⟨vanish T + vanish (S \ T),vanish T - vanish (S \ T),
    natDegree_add_le _ _ |>.trans (max_le htdeg hudeg),
    natDegree_sub_le _ _ |>.trans (max_le htdeg hudeg),?_⟩
  intro k
  rw [eval_add,eval_sub,square_split,vanish_iff,vanish_iff,Finset.mem_sdiff]
  constructor
  · exact fun h => h.elim (fun ha => ht ha) And.left
  · intro hk
    by_cases ha : k ∈ T
    · exact Or.inl ha
    · exact Or.inr ⟨hk,ha⟩

/-- A level-1 column can agree with the constant 1 throughout any
set of fewer than p counts. Even a complete mixed grid on that set agrees. -/
theorem mixed_samples (S : Finset ℕ) (hs : S.card < p) :
    ∃ f : ℝ[X], f.natDegree ≤ p-1 ∧
      (∀ k : ℕ, f.eval (k : ℝ) = 1 ↔ k ∈ S) ∧
      (∀ k ∈ S, ∀ m ∈ S, f.eval (k : ℝ) * f.eval (m : ℝ) = 1) ∧
      (∀ k : ℕ, (∀ i ∈ S, i < k) → 1 < f.eval (k : ℝ)) := by
  refine ⟨vanish S + 1,?_,?_,?_,?_⟩
  · apply (natDegree_add_le _ _).trans
    rw [vanish_degree,natDegree_one]
    omega
  · intro k
    simp [vanish_iff]
  · intro k hk m hm
    rw [eval_add,eval_add,(vanish_iff S k).mpr hk,(vanish_iff S m).mpr hm,eval_one,eval_one]
    norm_num
  · intro k hk
    rw [eval_add,eval_one]
    have hpos : 0 < (vanish S).eval (k : ℝ) := by
      rw [vanish,Polynomial.eval_prod]
      apply Finset.prod_pos
      intro i hi
      rw [eval_sub,eval_X,eval_C]
      exact sub_pos.mpr (Nat.cast_lt.mpr (hk i hi))
    linarith only [hpos]

/-- At n=3p-2 take the level-p column to be 1 and the level-1 column
to be f or g. Their diagonals agree identically. The cross entries agree
at every common active count but differ at the next count. -/
theorem short_range (hp : 1 ≤ p) :
    ∃ f g : ℝ[X], f.natDegree ≤ p-1 ∧ g.natDegree ≤ p-1 ∧ f^2 = g^2 ∧
      (∀ k : ℕ, Active (3*p-2) p k → Active (3*p-2) 1 k →
        f.eval (k : ℝ) = g.eval (k : ℝ)) ∧
      f.eval ((2*p-1 : ℕ) : ℝ) ≠ g.eval ((2*p-1 : ℕ) : ℝ) := by
  let S := Finset.Icc p (2*p-2)
  let f := vanish S
  have hf : f.natDegree ≤ p-1 := by
    unfold f S
    rw [vanish_degree,Nat.card_Icc]
    omega
  refine ⟨f,-f,hf,by simpa using hf,by ring,?_,?_⟩
  · intro k hk _
    have hz : f.eval (k : ℝ) = 0 := by
      apply (vanish_iff S k).mpr
      unfold Active at hk
      exact Finset.mem_Icc.mpr (by omega)
    rw [eval_neg,hz,neg_zero]
  · intro he
    rw [eval_neg] at he
    have hz : f.eval ((2*p-1 : ℕ) : ℝ) = 0 := by linarith only [he]
    have hmem := Finset.mem_Icc.mp ((vanish_iff S _).mp hz)
    omega

#print axioms interval_eq
#print axioms gram_entry
#print axioms gram_matrix
#print axioms column
#print axioms mixed_grid
#print axioms vanish_degree
#print axioms vanish_iff
#print axioms square_split
#print axioms arbitrary_samples
#print axioms mixed_samples
#print axioms short_range

end
end Slice374
