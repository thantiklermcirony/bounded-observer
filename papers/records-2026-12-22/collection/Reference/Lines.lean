import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Finite line cancellation. The points need only contain the nonzero
support. Each direction has a label for its lines. A binary test for one
direction must be constant along lines in every other direction.
-/

namespace LineBound

open Finset

variable {X I Y : Type*} [DecidableEq Y] {s : Finset X} {f : X → ℤ}

/-- A weight constant along lines preserves cancellation. -/
theorem weighted_zero (line : X → Y)
    (hz : ∀ y, (∑ x ∈ s with line x = y, f x) = 0)
    (g : X → ℤ) (hg : ∀ x y, line x = line y → g x = g y) :
    (∑ x ∈ s, g x * f x) = 0 := by
  classical
  rw [← sum_fiberwise_of_maps_to (g := line) (t := s.image line)
    (fun x hx => mem_image_of_mem line hx)]
  refine sum_eq_zero (fun y hy => ?_)
  obtain ⟨a, _, rfl⟩ := mem_image.mp hy
  rw [← mul_zero (g a), ← hz (line a), mul_sum]
  exact sum_congr rfl fun x hx => by rw [hg x a (mem_filter.mp hx).2]

/-- For any tests constant across the other directions, fixing all of them
costs a factor of two in the absolute sum per independent direction. -/
theorem test_bound (line : I → X → Y) (test : I → X → Bool)
    (compat : ∀ i j, i ≠ j → ∀ x y, line i x = line i y → test j x = test j y)
    (D : Finset I)
    (hz : ∀ i ∈ D, ∀ y, (∑ x ∈ s with line i x = y, f x) = 0)
    (g : X → ℤ) (hg : ∀ i ∈ D, ∀ x y, line i x = line i y → g x = g y) :
    2^D.card * |∑ x ∈ s, (if ∀ i ∈ D, test i x = true then g x else 0) * f x| ≤
      ∑ x ∈ s, |g x * f x| := by
  classical
  induction D using Finset.induction_on generalizing g with
  | empty =>
    simpa using abs_sum_le_sum_abs (fun x => g x * f x) s
  | @insert i D hi ih =>
    let w : X → ℤ := fun x => if test i x then g x else -g x
    have hw : ∀ j ∈ D, ∀ x y, line j x = line j y → w x = w y := by
      intro j hj x y hxy
      have hji : j ≠ i := fun e => hi (e ▸ hj)
      simp only [w, compat j i hji x y hxy, hg j (mem_insert_of_mem hj) x y hxy]
    have h := ih (fun j hj => hz j (mem_insert_of_mem hj)) w hw
    have hnorm : (∑ x ∈ s, |w x * f x|) = ∑ x ∈ s, |g x * f x| := by
      refine sum_congr rfl (fun x _ => ?_)
      unfold w
      split <;> simp
    rw [hnorm] at h
    have hz' := weighted_zero (s := s) (f := f) (line i) (hz i (mem_insert_self i D))
      (fun x => if ∀ j ∈ D, test j x = true then g x else 0) (by
        intro x y hxy
        have hiff : (∀ j ∈ D, test j x = true) ↔ (∀ j ∈ D, test j y = true) := by
          apply forall_congr'
          intro j
          apply forall_congr'
          intro hj
          rw [compat i j (fun e => hi (e.symm ▸ hj)) x y hxy]
        simp only [hiff, hg i (mem_insert_self i D) x y hxy])
    have heq :
        (∑ x ∈ s, (if ∀ j ∈ D, test j x = true then w x else 0) * f x) =
        2 * (∑ x ∈ s, (if ∀ j ∈ insert i D, test j x = true then g x else 0) * f x) := by
      have hsub := congrArg (fun z => 2 * (∑ x ∈ s, (if ∀ j ∈ insert i D, test j x = true then g x else 0) * f x) - z) hz'
      rw [sub_zero] at hsub
      rw [← hsub, mul_sum, ← sum_sub_distrib]
      refine sum_congr rfl (fun x _ => ?_)
      simp only [forall_mem_insert, w]
      split_ifs <;> first | ring1 | tauto
    rw [heq, abs_mul, abs_of_pos (by decide : (0 : ℤ) < 2), ← mul_assoc] at h
    rw [card_insert_of_notMem hi, pow_succ]
    exact h

variable {A : Type*} [DecidableEq I]

/-- A line is specified by all coordinates except i. -/
def eraseAt (i : I) (x : I → A) (j : I) : Option A :=
  if i = j then none else some (x j)

/-- For a finite support in a product of m coordinates, cancellation on
every coordinate line forces the absolute sum to be at least 2^m times
the magnitude of each coefficient. The alphabet may be infinite. -/
theorem coefficient_bound [Fintype I] [DecidableEq A]
    (u : Finset (I → A)) (a : (I → A) → ℤ) (v : I → A) (hv : v ∈ u)
    (hz : ∀ i (b : I → Option A), (∑ x ∈ u with eraseAt i x = b, a x) = 0) :
    2^(Fintype.card I) * |a v| ≤ ∑ x ∈ u, |a x| := by
  let test : I → (I → A) → Bool := fun i x => decide (x i = v i)
  have hc : ∀ i j, i ≠ j → ∀ x y, eraseAt i x = eraseAt i y → test j x = test j y := by
    intro i j hij x y hxy
    have h : x j = y j := by simpa [eraseAt, hij] using congrFun hxy j
    simp [test, h]
  have h := test_bound eraseAt test hc univ (fun i _ => hz i) (fun _ => 1)
    (fun _ _ _ _ _ => rfl)
  have he (x : I → A) : (∀ i ∈ univ, test i x = true) ↔ x = v := by
    simp [test, funext_iff]
  simpa only [he, ite_mul, one_mul, zero_mul, sum_ite_eq', hv, ite_true, card_univ] using h

/-- Above six slots the exponential lower bound exceeds 11L/2. -/
theorem tail {L : ℕ} (hL : 7 ≤ L) : 11*L < 3*2^(L-2) := by
  induction L, hL using Nat.le_induction with
  | base => decide
  | succ L hL ih =>
    rw [show L+1-2 = L-2+1 by omega, pow_succ]
    omega

/-- If the independent lines number L−2, a triple excludes all L ≥ 7
under an absolute-sum budget at most 11L. -/
theorem triple_cut [Fintype I] [DecidableEq A]
    (u : Finset (I → A)) (a : (I → A) → ℤ) (v : I → A) (hv : v ∈ u)
    (hz : ∀ i (b : I → Option A), (∑ x ∈ u with eraseAt i x = b, a x) = 0)
    (ht : 3 ≤ |a v|) {L : ℕ} (hd : Fintype.card I = L-2)
    (hc : (∑ x ∈ u, |a x|) ≤ 11 * (L : ℤ)) : L ≤ 6 := by
  have hb := coefficient_bound u a v hv hz
  rw [hd] at hb
  by_contra h
  have hexp : 11 * (L : ℤ) < 3 * 2^(L-2) := by exact_mod_cast tail (L := L) (by omega)
  have hlow := mul_le_mul_of_nonneg_left ht (show 0 ≤ (2 : ℤ)^(L-2) by positivity)
  linarith only [hb, hc, hexp, hlow]

end LineBound

#print axioms LineBound.weighted_zero
#print axioms LineBound.test_bound
#print axioms LineBound.coefficient_bound
#print axioms LineBound.tail
#print axioms LineBound.triple_cut
