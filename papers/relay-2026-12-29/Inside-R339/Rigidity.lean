import Mathlib.Tactic.LinearCombination
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R339. Rigidity on the balanced sign slice.

The four marked coordinates receive opposite pairs of signs. A balanced
assignment to the remaining coordinates is an explicit premise. Three
distinct anchors suffice for the additive off-diagonal representation.
No centering assumption on the two coefficient lists is required.
-/

namespace Rigidity339
noncomputable section
open Finset

variable {ι : Type*}

def distinct4 (i j k l : ι) : Prop :=
  i ≠ j ∧ i ≠ k ∧ i ≠ l ∧ j ≠ k ∧ j ≠ l ∧ k ≠ l

def fourPoint (Q : ι → ι → ℝ) : Prop :=
  ∀ i j k l, distinct4 i j k l → Q i k - Q i l - Q j k + Q j l = 0

def kernel (a b : ι → ℝ) (i j : ι) := a i * b j + b i * a j

/-- Only the mixed coefficient survives the alternating sum. -/
theorem alternating (A B x y z w : ℝ)
    (ht : ∀ p q : ℝ, p^2 = 1 → q^2 = 1 →
      (A + p*x + q*y) * (B + p*z + q*w) = 0) :
    x*w + z*y = 0 := by
  linarith [ht 1 1 (by norm_num) (by norm_num), ht 1 (-1) (by norm_num) (by norm_num),
    ht (-1) 1 (by norm_num) (by norm_num), ht (-1) (-1) (by norm_num) (by norm_num)]

section Slice

variable [Fintype ι]

def slice (a b : ι → ℝ) : Prop := ∀ s : ι → ℝ, (∀ i, s i ^ 2 = 1) →
    (∑ i, s i) = 0 → (∑ i, a i * s i) * (∑ i, b i * s i) = 0

def remainder (i j k l : ι) (r : ι → ℝ) : Prop :=
  (∑ t, r t) = 0 ∧ r i = 0 ∧ r j = 0 ∧ r k = 0 ∧ r l = 0 ∧
    ∀ t, t ≠ i → t ≠ j → t ≠ k → t ≠ l → r t ^ 2 = 1

def extend [DecidableEq ι] (i j k l : ι) (r : ι → ℝ) (p q : ℝ) (t : ι) : ℝ :=
  r t + (if t = i then p else 0) - (if t = j then p else 0) +
    (if t = k then q else 0) - (if t = l then q else 0)

theorem evaluate [DecidableEq ι] (i j k l : ι) (r a : ι → ℝ) (p q : ℝ) :
    ∑ t, a t * extend i j k l r p q t =
      (∑ t, a t * r t) + p*(a i - a j) + q*(a k - a l) := by
  simp [extend, mul_add, mul_sub, mul_ite, sum_add_distrib, sum_sub_distrib]
  ring

variable {i j k l : ι} {r a b : ι → ℝ}

theorem balanced [DecidableEq ι] (hd : distinct4 i j k l) (hr : remainder i j k l r)
    {p q : ℝ} (hp : p^2 = 1) (hq : q^2 = 1) :
    (∀ t, extend i j k l r p q t ^ 2 = 1) ∧ (∑ t, extend i j k l r p q t) = 0 := by
  obtain ⟨hij, hik, hil, hjk, hjl, hkl⟩ := hd
  obtain ⟨hs, hi, hj, hk, hl, ho⟩ := hr
  constructor
  · intro t
    by_cases h₁ : t = i
    · subst t; simp [extend, hi, hij, hik, hil, hp]
    by_cases h₂ : t = j
    · subst t; simp [extend, hj, h₁, hjk, hjl, hp]
    by_cases h₃ : t = k
    · subst t; simp [extend, hk, h₁, h₂, hkl, hq]
    by_cases h₄ : t = l
    · subst t; simp [extend, hl, h₁, h₂, h₃, hq]
    simp [extend, h₁, h₂, h₃, h₄, ho t h₁ h₂ h₃ h₄]
  · simpa [hs] using evaluate i j k l r (fun _ => 1) p q

theorem swap (hs : slice a b) (hd : distinct4 i j k l) (hr : remainder i j k l r) :
    (a i-a j)*(b k-b l) + (b i-b j)*(a k-a l) = 0 := by
  classical
  apply alternating (∑ t, a t * r t) (∑ t, b t * r t)
  intro p q hp hq
  obtain ⟨hu, hz⟩ := balanced hd hr hp hq
  rw [← evaluate, ← evaluate]
  exact hs _ hu hz

def remainders (ι : Type*) [Fintype ι] : Prop :=
  ∀ i j k l : ι, distinct4 i j k l → ∃ r, remainder i j k l r

theorem slice_four (hs : slice a b) (hr : remainders ι) : fourPoint (kernel a b) := by
  intro i j k l hd
  obtain ⟨r, h⟩ := hr i j k l hd
  unfold kernel
  linarith [swap hs hd h]

end Slice

section Additive

variable {Q : ι → ι → ℝ} {a b c i j k : ι}

def offset (Q : ι → ι → ℝ) (a i j : ι) := Q a i + Q a j - Q i j

theorem fixed_anchor (hf : fourPoint Q) (hi : i ≠ a)
    (hj : j ≠ a) (hk : k ≠ a) (hij : i ≠ j) (hik : i ≠ k) :
    offset Q a i j = offset Q a i k := by
  by_cases he : j = k
  · rw [he]
  unfold offset
  linarith [hf i a j k ⟨hi, hij, hik, hj.symm, hk.symm, he⟩]

theorem additive (hs : ∀ i j, Q i j = Q j i) (hf : fourPoint Q)
    (hab : a ≠ b) (hac : a ≠ c) (hbc : b ≠ c) :
    ∃ u : ι → ℝ, ∀ i j, i ≠ j → Q i j = u i + u j := by
  classical
  let d := offset Q a b c
  have same (i j : ι) (hi : i ≠ a) (hj : j ≠ a) (hij : i ≠ j) :
      offset Q a i j = d := by
    by_cases he : i = b
    · subst i
      exact fixed_anchor hf hi hj hac.symm hij hbc
    calc
      _ = offset Q a i b := fixed_anchor hf hi hj hab.symm hij he
      _ = offset Q a b i := by unfold offset; rw [hs i b, add_comm (Q a i)]
      _ = _ := fixed_anchor hf hab.symm hi hac.symm (Ne.symm he) hbc
  refine ⟨fun i => if i = a then d/2 else Q a i - d/2, ?_⟩
  intro i j hij
  by_cases hi : i = a
  · subst i
    simp [Ne.symm hij]
  by_cases hj : j = a
  · subst j
    simp [hi, hs i a]
  simp only [ite_eq_right hi, ite_eq_right hj]
  have he := same i j hi hj hij
  unfold offset at he
  linarith

end Additive

section Compression
variable [Fintype ι]

theorem split_even (S : Finset ι) (he : Even S.card) :
    ∃ r : ι → ℝ, (∑ i, r i) = 0 ∧ (∀ i ∈ S, r i ^ 2 = 1) ∧ ∀ i ∉ S, r i = 0 := by
  classical
  obtain ⟨n, hn⟩ := he
  obtain ⟨T, ht, htn⟩ := exists_subset_card_eq (show n ≤ S.card by omega)
  refine ⟨fun i => (if i ∈ T then 2 else 0) - (if i ∈ S then 1 else 0), ?_, ?_, ?_⟩
  · rw [sum_sub_distrib, ← sum_filter, ← sum_filter]
    simp [hn, htn]
    ring
  · intro i hi
    by_cases h : i ∈ T <;> norm_num [h, hi]
  · intro i hi
    have h : i ∉ T := fun h => hi (ht h)
    simp [h, hi]

theorem even_remainders (he : Even (Fintype.card ι)) : remainders ι := by
  classical
  intro i j k l hd
  obtain ⟨hij, hik, hil, hjk, hjl, hkl⟩ := hd
  let S := (((univ.erase i).erase j).erase k).erase l
  have hs : S.card = Fintype.card ι - 4 := by
    unfold S
    rw [card_erase_of_mem (by simp [hkl.symm, hjl.symm, hil.symm]),
        card_erase_of_mem (by simp [hjk.symm, hik.symm]),
        card_erase_of_mem (by simp [hij.symm]), card_erase_of_mem (mem_univ i),
        card_univ]
    omega
  have ev : Even S.card := by
    obtain ⟨n, hn⟩ := he
    exact ⟨n-2, by omega⟩
  obtain ⟨r, hz, hin, hout⟩ := split_even S ev
  exact ⟨r, hz, hout i (by simp [S]), hout j (by simp [S]), hout k (by simp [S]),
    hout l (by simp [S]), fun t hi hj hk hl => hin t (by simp [S, hi, hj, hk, hl])⟩

theorem diagonal {a b u : ι → ℝ}
    (hu : ∀ i j, i ≠ j → kernel a b i j = u i + u j)
    (x : ι → ℝ) (hz : ∑ i, x i = 0) :
    (∑ i, a i * x i) * (∑ i, b i * x i) = ∑ i, (a i*b i-u i) * x i^2 := by
  classical
  have he (i j : ι) :
      (a i*x i)*(b j*x j) + (b i*x i)*(a j*x j) =
      (u i*x i)*x j + x i*(u j*x j) +
        (if j = i then 2*((a i*b i-u i)*x i^2) else 0) := by
    by_cases h : j = i
    · subst j; simp; ring
    rw [ite_eq_right h]
    have hh := hu i j (Ne.symm h)
    unfold kernel at hh
    linear_combination x i * x j * hh
  have ht := sum_congr (s₁ := univ) rfl fun i _ =>
    sum_congr (s₁ := univ) rfl fun j _ => he i j
  simp only [sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul, hz,
    zero_mul, mul_zero, zero_add, sum_ite_eq', mem_univ, ite_true] at ht
  linarith

theorem rigidity {a b : ι → ℝ} (hs : slice a b) (he : Even (Fintype.card ι))
    {i j k : ι} (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    ∃ w : ι → ℝ, (∑ l, w l) = 0 ∧ ∀ x : ι → ℝ, (∑ l, x l) = 0 →
      (∑ l, a l * x l) * (∑ l, b l * x l) = ∑ l, w l * x l^2 := by
  have hsym (i j : ι) : kernel a b i j = kernel a b j i := by unfold kernel; ring
  obtain ⟨u, hu⟩ := additive hsym (slice_four hs (even_remainders he)) hij hik hjk
  refine ⟨fun l => a l*b l-u l, ?_, diagonal hu⟩
  obtain ⟨s, hz, h, _⟩ := split_even (univ : Finset ι) (by simpa using he)
  have hsq (l : ι) := h l (mem_univ l)
  have ht := hs s hsq hz
  rw [diagonal hu s hz] at ht
  simpa only [hsq, mul_one] using ht

theorem characterization {a b : ι → ℝ} (he : Even (Fintype.card ι))
    {i j k : ι} (hij : i ≠ j) (hik : i ≠ k) (hjk : j ≠ k) :
    slice a b ↔ ∃ w : ι → ℝ, (∑ l, w l) = 0 ∧ ∀ x : ι → ℝ, (∑ l, x l) = 0 →
      (∑ l, a l * x l) * (∑ l, b l * x l) = ∑ l, w l * x l^2 := by
  refine ⟨fun hs => rigidity hs he hij hik hjk, ?_⟩
  rintro ⟨w, hw, h⟩ s hs hz
  rw [h s hz]
  simpa only [hs, mul_one] using hw

end Compression
end

#print axioms alternating
#print axioms evaluate
#print axioms balanced
#print axioms swap
#print axioms slice_four
#print axioms fixed_anchor
#print axioms additive
#print axioms split_even
#print axioms even_remainders
#print axioms diagonal
#print axioms rigidity
#print axioms characterization

end Rigidity339
