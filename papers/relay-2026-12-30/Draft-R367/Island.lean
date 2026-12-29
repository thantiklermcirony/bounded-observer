import Mathlib

/-!
R367. Exact isolation of one spectral component, application to a
direct sum of three-dimensional real Lie algebras, and a separate
central-square test for commuting site operators.
-/

namespace Island367
open Finset Matrix

section Moments
variable {ι K V : Type*} [Field K] [AddCommGroup V] [Module K V]

/-- Subtract a multiple of the preceding moment to annihilate a node. -/
theorem difference (s : Finset ι) (r : ι → K) (v : ι → V) (n : ℕ) (c : K) :
    ∑ j ∈ s, r j ^ n • ((r j - c) • v j) =
      (∑ j ∈ s, r j ^ (n+1) • v j) - c • ∑ j ∈ s, r j ^ n • v j := by
  rw [smul_sum, ← sum_sub_distrib]
  apply sum_congr rfl
  intro j _
  rw [← mul_smul, ← mul_smul, ← sub_smul]
  congr 1
  ring

theorem remove_nodes [DecidableEq ι] (S : Submodule K V) (r : ι → K)
    (i : ι) (s : Finset ι) (v : ι → V) (hi : i ∉ s)
    (sep : ∀ j ∈ s, r i ≠ r j)
    (mom : ∀ n : ℕ, n ≤ s.card → (∑ j ∈ insert i s, r j ^ n • v j) ∈ S) :
    v i ∈ S := by
  induction s using Finset.induction_on generalizing v with
  | empty => simpa using mom 0 (Nat.zero_le _)
  | @insert j s hj ih =>
    have hi' : i ≠ j ∧ i ∉ s := by simpa only [mem_insert,not_or] using hi
    have hne := hi'.1
    have hsep := sep j (mem_insert_self _ _)
    apply (S.smul_mem_iff (sub_ne_zero.mpr hsep)).mp
    apply ih (fun l => (r l - r j) • v l) hi'.2
      (fun l hl => sep l (mem_insert_of_mem hl))
    intro n hn
    rw [card_insert_of_notMem hj] at mom
    have h := S.sub_mem (mom (n+1) (Nat.succ_le_succ hn))
      (S.smul_mem (r j) (mom n (Nat.le_succ_of_le hn)))
    rw [← difference,insert_comm i j,
        sum_insert (show j ∉ insert i s by simp [hne.symm,hj])] at h
    simpa only [sub_self,zero_smul,smul_zero,zero_add] using h

/-- Only the target's strength has to be unique. Other strengths may
coincide and zero is allowed. The first card(s) moments suffice. -/
theorem isolate (S : Submodule K V) (s : Finset ι) (r : ι → K) (v : ι → V)
    {i : ι} (hi : i ∈ s) (sep : ∀ j ∈ s, j ≠ i → r i ≠ r j)
    (mom : ∀ n : ℕ, n < s.card → (∑ j ∈ s, r j ^ n • v j) ∈ S) :
    v i ∈ S := by
  classical
  apply remove_nodes S r i (s.erase i) v (notMem_erase _ _)
  · intro j hj
    exact sep j (mem_erase.mp hj).2 (mem_erase.mp hj).1
  · intro n hn
    rw [insert_erase hi]
    exact mom n (by have := card_erase_add_one hi; omega)

theorem mem_moment_span (s : Finset ι) (r : ι → K) (v : ι → V)
    {i : ι} (hi : i ∈ s) (sep : ∀ j ∈ s, j ≠ i → r i ≠ r j) :
    v i ∈ Submodule.span K
      (Set.range (fun n : Fin s.card => ∑ j ∈ s, r j ^ (n : ℕ) • v j)) := by
  apply isolate _ s r v hi sep
  exact fun n hn => Submodule.subset_span ⟨⟨n,hn⟩,rfl⟩

/-- A linear rule preserving S generates all moments from their sum. -/
theorem invariant_isolate (S : Submodule K V) (L : V →ₗ[K] V)
    (stable : ∀ w ∈ S, L w ∈ S)
    (s : Finset ι) (r : ι → K) (v : ι → V)
    (eigen : ∀ j ∈ s, L (v j) = r j • v j) (seed : ∑ j ∈ s, v j ∈ S)
    {i : ι} (hi : i ∈ s) (sep : ∀ j ∈ s, j ≠ i → r i ≠ r j) :
    v i ∈ S := by
  apply isolate S s r v hi sep
  suffices h : ∀ n : ℕ, (∑ j ∈ s, r j ^ n • v j) ∈ S from fun n _ => h n
  intro n
  induction n with
  | zero => simpa using seed
  | succ n ih =>
    have he : L (∑ j ∈ s, r j ^ n • v j) = ∑ j ∈ s, r j ^ (n+1) • v j := by
      rw [map_sum]
      apply sum_congr rfl
      intro j hj
      rw [map_smul,eigen j hj,← mul_smul,pow_succ]
    rw [← he]
    exact stable _ ih

end Moments

section Cross
variable {ι : Type*}

theorem double_cross (x v : Fin 3 → ℝ) (h : x ⬝ᵥ v = 0) :
    -(x ⨯₃ (x ⨯₃ v)) = (x ⬝ᵥ x) • v := by
  rw [cross_cross_eq_smul_sub_smul',h,zero_smul,zero_sub,neg_neg]

noncomputable def step (x : ι → Fin 3 → ℝ) :
    (ι → Fin 3 → ℝ) →ₗ[ℝ] (ι → Fin 3 → ℝ) where
  toFun w j := -(x j ⨯₃ (x j ⨯₃ w j))
  map_add' u v := by
    funext j
    simp only [Pi.add_apply,map_add,neg_add_rev,add_comm]
  map_smul' c u := by
    funext j
    simp only [Pi.smul_apply,map_smul,smul_neg,RingHom.id_apply]

def site [DecidableEq ι] (i : ι) (v : Fin 3 → ℝ) (j : ι) : Fin 3 → ℝ :=
  if j = i then v else 0

theorem step_site [DecidableEq ι] (x : ι → Fin 3 → ℝ) (j : ι) (v : Fin 3 → ℝ)
    (hp : x j ⬝ᵥ v = 0) :
    step x (site j v) = (x j ⬝ᵥ x j) • site j v := by
  funext l
  change -(x l ⨯₃ (x l ⨯₃ site j v l)) = (x j ⬝ᵥ x j) • site j v l
  by_cases h : l = j
  · subst l
    simp only [site,ite_true]
    exact double_cross (x j) v hp
  · simp only [site,ite_eq_right h,map_zero,neg_zero,smul_zero]

/-- A subspace stable under minus the double bracket with x contains the
target site direction if its squared strength is separated from all others. -/
theorem cross_isolate [DecidableEq ι] (S : Submodule ℝ (ι → Fin 3 → ℝ))
    (s : Finset ι) (x v : ι → Fin 3 → ℝ)
    (stable : ∀ w ∈ S, step x w ∈ S) (perp : ∀ j ∈ s, x j ⬝ᵥ v j = 0)
    (seed : ∑ j ∈ s, site j (v j) ∈ S)
    {i : ι} (hi : i ∈ s)
    (sep : ∀ j ∈ s, j ≠ i → x i ⬝ᵥ x i ≠ x j ⬝ᵥ x j) :
    site i (v i) ∈ S := by
  refine invariant_isolate S (step x) stable s (fun j => x j ⬝ᵥ x j)
    (fun j => site j (v j)) ?_ seed hi sep
  exact fun j hj => step_site x j (v j) (perp j hj)

end Cross

section Square
variable {R ι : Type*} [Ring R]

/-- Flipping a single invertible summand while preserving the square
forces the complementary commuting sum to vanish. -/
theorem flip_square {x y u : R} (h2 : IsUnit (2 : R)) (hx : IsUnit x)
    (hu : IsUnit u) (hxy : Commute x y) (huy : Commute u y)
    (hux : u*x = -x*u) (hc : Commute u ((x+y)^2)) : y = 0 := by
  have hflip : u*(x+y) = (-x+y)*u := by rw [mul_add,hux,huy.eq,add_mul]
  have he : (-x+y)^2 = (x+y)^2 := by
    apply hu.mul_right_cancel
    rw [← hc.eq, pow_two (x+y), ← mul_assoc, hflip, mul_assoc, hflip,
        ← mul_assoc, ← pow_two]
  have hz : (2:R)*(2*(x*y)) = 0 := by
    calc
      _ = 2*(x*y+y*x) := by rw [hxy.eq]; noncomm_ring
      _ = (x+y)^2 - (-x+y)^2 := by noncomm_ring
      _ = 0 := by rw [he,sub_self]
  apply hx.mul_left_cancel
  apply h2.mul_left_cancel
  apply h2.mul_left_cancel
  simpa only [mul_zero] using hz

/-- Abstract Pauli obstruction. At different sites operators commute.
Every nonzero site term is invertible and has an invertible local flip
that anticommutes with it and commutes with all other terms. -/
theorem central_square_support (s : Finset ι) (X : ι → R) (h2 : IsUnit (2:R))
    (comm : ∀ i ∈ s, ∀ j ∈ s, j ≠ i → Commute (X i) (X j))
    (inv : ∀ i ∈ s, X i ≠ 0 → IsUnit (X i))
    (flip : ∀ i ∈ s, X i ≠ 0 → ∃ u : R, IsUnit u ∧ u * X i = -X i * u ∧
      ∀ j ∈ s, j ≠ i → Commute u (X j))
    (central : ∀ u : R, Commute u ((∑ j ∈ s, X j)^2)) :
    ∀ i ∈ s, X i ≠ 0 → ∑ j ∈ s, X j = X i := by
  classical
  intro i hi hne
  obtain ⟨u,hu,hux,hrest⟩ := flip i hi hne
  have hxy : Commute (X i) (∑ j ∈ s.erase i, X j) :=
    Commute.sum_right _ _ _ fun j hj => comm i hi j (mem_erase.mp hj).2 (mem_erase.mp hj).1
  have huy : Commute u (∑ j ∈ s.erase i, X j) :=
    Commute.sum_right _ _ _ fun j hj => hrest j (mem_erase.mp hj).2 (mem_erase.mp hj).1
  have hc := central u
  rw [← add_sum_erase s X hi] at hc ⊢
  rw [flip_square h2 (inv i hi hne) hu hxy huy hux hc,add_zero]

theorem at_most_one (s : Finset ι) (X : ι → R) (h2 : IsUnit (2:R))
    (comm : ∀ i ∈ s, ∀ j ∈ s, j ≠ i → Commute (X i) (X j))
    (inv : ∀ i ∈ s, X i ≠ 0 → IsUnit (X i))
    (flip : ∀ i ∈ s, X i ≠ 0 → ∃ u : R, IsUnit u ∧ u * X i = -X i * u ∧
      ∀ j ∈ s, j ≠ i → Commute u (X j))
    (central : ∀ u : R, Commute u ((∑ j ∈ s, X j)^2))
    {i j : ι} (hi : i ∈ s) (hj : j ∈ s) (hxi : X i ≠ 0) (hxj : X j ≠ 0) :
    i = j := by
  by_contra hij
  have h := central_square_support s X h2 comm inv flip central
  have he := (h j hj hxj).symm.trans (h i hi hxi)
  obtain ⟨u,hu,hux,hrest⟩ := flip i hi hxi
  have hh := (hrest j hj (Ne.symm hij)).eq
  rw [he,hux,neg_mul] at hh
  apply hxi
  apply hu.mul_right_cancel
  apply h2.mul_left_cancel
  rw [zero_mul,mul_zero,two_mul,← sub_neg_eq_add,hh,sub_self]

end Square

#print axioms difference
#print axioms remove_nodes
#print axioms isolate
#print axioms mem_moment_span
#print axioms invariant_isolate
#print axioms double_cross
#print axioms step_site
#print axioms cross_isolate
#print axioms flip_square
#print axioms central_square_support
#print axioms at_most_one

end Island367
