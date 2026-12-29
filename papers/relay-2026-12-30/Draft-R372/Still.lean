import Mathlib

/-!
R372. Spectral witnesses from a decreasing population law.
The finite sums use ordered pairs, including degenerate energies.
-/

namespace Still372
open Finset Matrix

noncomputable section

variable {ι : Type*}

def Decreasing (E p : ι → ℝ) : Prop :=
  ∀ i j, E i < E j → p j < p i

def Margin (E p : ι → ℝ) (μ : ℝ) : Prop :=
  ∀ i j, μ*(E i-E j)^2 ≤ (p i-p j)*(E j-E i)

variable {E p : ι → ℝ} {μ : ℝ}

theorem strict_pair (hp : Decreasing E p) {i j : ι} (hne : E i ≠ E j) :
    0 < (p i-p j)*(E j-E i) := by
  rcases lt_or_gt_of_ne hne with h | h
  · exact mul_pos (sub_pos.mpr (hp i j h)) (sub_pos.mpr h)
  · exact mul_pos_of_neg_of_neg (sub_neg.mpr (hp j i h)) (sub_neg.mpr h)

variable [Fintype ι]

/-- Finiteness gives a strictly positive uniform divided-difference
margin. No restriction is placed on populations within equal energies. -/
theorem margin_exists (hp : Decreasing E p) : ∃ μ > 0, Margin E p μ := by
  classical
  suffices aux : ∀ s : Finset (ι × ι), ∃ m : ℝ, 0 < m ∧ ∀ z ∈ s,
      m * (E z.1-E z.2)^2 ≤ (p z.1-p z.2)*(E z.2-E z.1) by
    obtain ⟨m,hm,h⟩ := aux univ
    exact ⟨m,hm,fun i j => h (i,j) (mem_univ _)⟩
  intro s
  induction s using Finset.induction_on with
  | empty => exact ⟨1,one_pos,by simp⟩
  | @insert z s _ ih =>
    obtain ⟨m,hm,h⟩ := ih
    by_cases he : E z.1 = E z.2
    · refine ⟨m,hm,?_⟩
      intro w hw
      rcases mem_insert.mp hw with rfl | hs
      · simp [he]
      · exact h w hs
    · let d := (p z.1-p z.2)*(E z.2-E z.1)/(E z.1-E z.2)^2
      have hpos := sq_pos_of_ne_zero (sub_ne_zero.mpr he)
      have hd : 0 < d := div_pos (strict_pair hp he) hpos
      refine ⟨min m d,lt_min hm hd,?_⟩
      intro w hw
      rcases mem_insert.mp hw with rfl | hs
      · exact (le_div_iff₀ hpos).mp (min_le_right _ _)
      · exact (mul_le_mul_of_nonneg_right (min_le_left _ _) (sq_nonneg _)).trans (h w hs)

def response (E p : ι → ℝ) (P : ι → ι → ℝ) :=
  ∑ i, ∑ j, (p i-p j)*(E j-E i)*P i j

def spread (E : ι → ℝ) (P : ι → ι → ℝ) :=
  ∑ i, ∑ j, (E i-E j)^2 * P i j

def work (E p : ι → ℝ) (P : ι → ι → ℝ) :=
  ∑ i, ∑ j, (E i-E j)*p j*P i j

def weights (B : Matrix ι ι ℂ) (i j : ι) := ‖B i j‖^2

def commSq (E : ι → ℝ) (B : Matrix ι ι ℂ) :=
  ∑ i, ∑ j, ‖((E i : ℂ) - (E j : ℂ))*B i j‖^2

variable {P : ι → ι → ℝ} {B : Matrix ι ι ℂ}

theorem weighted_bound (hm : 0 < μ) (slope : Margin E p μ)
    (nonneg : ∀ i j, 0 ≤ P i j) : spread E P ≤ response E p P / μ := by
  apply (le_div_iff₀ hm).mpr
  unfold spread response
  rw [sum_mul]
  apply sum_le_sum
  intro i _
  rw [sum_mul]
  apply sum_le_sum
  intro j _
  rw [mul_comm _ μ,← mul_assoc]
  exact mul_le_mul_of_nonneg_right (slope i j) (nonneg i j)

theorem spread_comm (E : ι → ℝ) (B : Matrix ι ι ℂ) :
    spread E (weights B) = commSq E B := by
  unfold spread commSq weights
  simp only [← Complex.ofReal_sub,norm_mul,Complex.norm_real,Real.norm_eq_abs,mul_pow,sq_abs]

theorem comm_bound (hm : 0 < μ) (slope : Margin E p μ) (B : Matrix ι ι ℂ) :
    commSq E B ≤ response E p (weights B) / μ := by
  rw [← spread_comm]
  exact weighted_bound hm slope (fun _ _ => sq_nonneg _)

theorem vanish_entries (hb : commSq E B ≤ 0) :
    ∀ i j, ((E i : ℂ) - (E j : ℂ))*B i j = 0 := by
  have he : commSq E B = 0 := le_antisymm hb
    (sum_nonneg (fun _ _ => sum_nonneg (fun _ _ => sq_nonneg _)))
  intro i j
  unfold commSq at he
  have hi := (sum_eq_zero_iff_of_nonneg
    (fun _ _ => sum_nonneg (fun _ _ => sq_nonneg _))).mp he i (mem_univ i)
  have hj := (sum_eq_zero_iff_of_nonneg (fun _ _ => sq_nonneg _)).mp hi j (mem_univ j)
  exact norm_eq_zero.mp (sq_eq_zero_iff.mp hj)

theorem zero_iff (hp : Decreasing E p) :
    response E p (weights B) = 0 ↔
    ∀ i j, ((E i : ℂ) - (E j : ℂ))*B i j = 0 := by
  constructor
  · intro h
    obtain ⟨m,hm,hs⟩ := margin_exists hp
    have hb := comm_bound hm hs B
    rw [h,zero_div] at hb
    exact vanish_entries hb
  · intro h
    apply sum_eq_zero
    intro i _
    apply sum_eq_zero
    intro j _
    by_cases he : E i = E j
    · simp [he]
    · have hz : B i j = 0 := (mul_eq_zero.mp (h i j)).resolve_left
        (sub_ne_zero.mpr (by exact_mod_cast he))
      simp [weights,hz]

/-- The reversed experiment transposes the transition weights. This
identity is algebraic and does not assume normalization of rows or columns. -/
theorem paired_identity (E p : ι → ℝ) (P : ι → ι → ℝ) :
    work E p P + work E p (fun i j => P j i) = response E p P := by
  have hr : work E p (fun i j => P j i) = ∑ i, ∑ j, (E j-E i)*p i*P i j := by
    unfold work
    rw [sum_comm]
  rw [hr]
  unfold work response
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  rw [← sum_add_distrib]
  apply sum_congr rfl
  intro j _
  ring

theorem paired_bound (hm : 0 < μ) (slope : Margin E p μ)
    (nonneg : ∀ i j, 0 ≤ P i j) :
    spread E P ≤ (work E p P + work E p (fun i j => P j i)) / μ := by
  rw [paired_identity]
  exact weighted_bound hm slope nonneg

theorem paired_adjoint (E p : ι → ℝ) (B : Matrix ι ι ℂ) :
    work E p (weights B) + work E p (weights Bᴴ) = response E p (weights B) := by
  have hw : weights Bᴴ = fun i j => weights B j i := by
    funext i j
    simp [weights]
  rw [hw,paired_identity]

theorem adjoint_bound (hm : 0 < μ) (slope : Margin E p μ) (B : Matrix ι ι ℂ) :
    commSq E B ≤ (work E p (weights B) + work E p (weights Bᴴ)) / μ := by
  rw [paired_adjoint]
  exact comm_bound hm slope B

omit [Fintype ι] in
/-- A finite concave potential for decreasing slopes. Remove a point
of maximal energy with the least slope among ties, and extend the
potential there by the least preceding tangent value. -/
theorem potential (E q : ι → ℝ) (mono : ∀ i j, E i < E j → q j ≤ q i)
    (s : Finset ι) : ∃ F : ι → ℝ, ∀ i ∈ s, ∀ j ∈ s,
      F i - F j ≤ (E i-E j)*q j := by
  classical
  induction s using Finset.strongInduction with
  | H s ih =>
    by_cases hs : s.Nonempty
    · obtain ⟨l,hl,hmax⟩ := s.exists_max_image E hs
      obtain ⟨k,hk,hmin⟩ := (s.filter (fun i => E i = E l)).exists_min_image q
        ⟨l,mem_filter.mpr ⟨hl,rfl⟩⟩
      obtain ⟨hks,hkl⟩ := mem_filter.mp hk
      have hE : ∀ i ∈ s, E i ≤ E k := fun i hi => (hmax i hi).trans_eq hkl.symm
      have hq : ∀ i ∈ s, q k ≤ q i := by
        intro i hi
        rcases (hmax i hi).eq_or_lt with he | he
        · exact hmin i (mem_filter.mpr ⟨hi,he⟩)
        · exact mono i k (he.trans_eq hkl.symm)
      obtain ⟨F,hF⟩ := ih (s.erase k) (erase_ssubset hks)
      by_cases ho : (s.erase k).Nonempty
      · obtain ⟨u,hu,hu'⟩ := (s.erase k).exists_min_image
          (fun j => F j + (E k-E j)*q j) ho
        refine ⟨fun j => if j = k then F u + (E k-E u)*q u else F j,?_⟩
        intro i hi j hj
        by_cases hi' : i = k
        · subst i
          by_cases hj' : j = k
          · subst j; simp
          · simp only [ite_true,ite_eq_right hj']
            linarith only [hu' j (mem_erase.mpr ⟨hj',hj⟩)]
        · simp only [ite_eq_right hi']
          by_cases hj' : j = k
          · subst j
            simp only [ite_true]
            linarith only [hF i (mem_erase.mpr ⟨hi',hi⟩) u hu,
              mul_nonneg (sub_nonneg.mpr (hE i hi))
                (sub_nonneg.mpr (hq u (mem_erase.mp hu).2))]
          · rw [ite_eq_right hj']
            exact hF i (mem_erase.mpr ⟨hi',hi⟩) j (mem_erase.mpr ⟨hj',hj⟩)
      · have only : ∀ i ∈ s, i = k := fun i hi => by
          by_contra hne
          exact ho ⟨i,mem_erase.mpr ⟨hne,hi⟩⟩
        refine ⟨fun _ => 0,?_⟩
        intro i hi j hj
        simp [only i hi,only j hj]
    · exact ⟨fun _ => 0,fun i hi => False.elim (hs ⟨i,hi⟩)⟩

def Balanced (P : ι → ι → ℝ) : Prop :=
  ∀ i, (∑ j, P i j) = ∑ j, P j i

theorem balance_cancel (bal : Balanced P) (F : ι → ℝ) :
    ∑ i, ∑ j, (F i-F j)*P i j = 0 := by
  simp only [sub_mul,sum_sub_distrib]
  rw [sub_eq_zero]
  conv_rhs => rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [← mul_sum,← mul_sum,bal i]

/-- One-way passivity with a quantitative gain. Balance alone suffices
for nonnegative weights, including doubly stochastic arrays. -/
theorem single_lower (slope : Margin E p μ) (bal : Balanced P)
    (nonneg : ∀ i j, 0 ≤ P i j) :
    μ/2 * spread E P ≤ work E p P := by
  let q := fun i => p i + μ * E i
  have hm : ∀ i j, E i < E j → q j ≤ q i := by
    intro i j hij
    apply le_of_mul_le_mul_right _ (sub_pos.mpr hij)
    unfold q
    linarith only [slope i j]
  obtain ⟨F,hF⟩ := potential E q hm univ
  let A := fun i => F i - μ/2 * (E i)^2
  have h : ∀ i j, A i - A j + μ/2*(E i-E j)^2 ≤ (E i-E j)*p j := by
    intro i j
    have hf := hF i (mem_univ i) j (mem_univ j)
    unfold A
    unfold q at hf
    linarith only [hf]
  calc
    _ = (∑ i, ∑ j, (A i-A j)*P i j) + μ/2 * spread E P := by
      rw [balance_cancel bal,zero_add]
    _ ≤ _ := by
      unfold spread work
      rw [mul_sum,← sum_add_distrib]
      apply sum_le_sum
      intro i _
      rw [mul_sum,← sum_add_distrib]
      apply sum_le_sum
      intro j _
      rw [← mul_assoc,← add_mul]
      exact mul_le_mul_of_nonneg_right (h i j) (nonneg i j)

theorem single_bound (hm : 0 < μ) (slope : Margin E p μ) (bal : Balanced P)
    (nonneg : ∀ i j, 0 ≤ P i j) : spread E P ≤ 2 * work E p P / μ := by
  rw [le_div_iff₀ hm]
  linarith only [single_lower slope bal nonneg]

theorem single_comm_bound (hm : 0 < μ) (slope : Margin E p μ)
    (bal : Balanced (weights B)) :
    commSq E B ≤ 2 * work E p (weights B) / μ := by
  rw [← spread_comm]
  exact single_bound hm slope bal (fun _ _ => sq_nonneg _)

/-- It is enough for the complex matrix to be normal. In particular,
a unitary has balanced squared entry norms. -/
theorem normal_balance (hn : B*Bᴴ = Bᴴ*B) : Balanced (weights B) := by
  intro i
  have h := congrArg (fun M : Matrix ι ι ℂ => M i i) hn
  apply Complex.ofReal_injective
  simpa only [Matrix.mul_apply,Matrix.conjTranspose_apply,Complex.star_def,
    Complex.mul_conj',Complex.conj_mul',weights,Complex.ofReal_sum,Complex.ofReal_pow] using h

theorem unitary_bound [DecidableEq ι] (hm : 0 < μ) (slope : Margin E p μ)
    (left : Bᴴ*B = 1) (right : B*Bᴴ = 1) :
    commSq E B ≤ 2 * work E p (weights B) / μ :=
  single_comm_bound hm slope (normal_balance (right.trans left.symm))

theorem single_zero_iff (hp : Decreasing E p) (bal : Balanced (weights B)) :
    work E p (weights B) = 0 ↔ ∀ i j, ((E i : ℂ) - (E j : ℂ))*B i j = 0 := by
  constructor
  · intro h
    obtain ⟨m,hm,hs⟩ := margin_exists hp
    have hb := single_comm_bound hm hs bal
    rw [h,mul_zero,zero_div] at hb
    exact vanish_entries hb
  · intro h
    apply sum_eq_zero
    intro i _
    apply sum_eq_zero
    intro j _
    by_cases he : E i = E j
    · simp [he]
    · have hz : B i j = 0 := (mul_eq_zero.mp (h i j)).resolve_left
        (sub_ne_zero.mpr (by exact_mod_cast he))
      simp [weights,hz]

omit [Fintype ι] in
/-- An explicit thermal margin using any positive lower bound on all
populations. The factor C includes the normalization. -/
theorem gibbs_margin {β C a : ℝ} (hβ : 0 < β) (ha : 0 < a)
    (floorPop : ∀ i, a ≤ p i) (law : ∀ i, p i = C * Real.exp (-β * E i)) :
    Margin E p (β * a) := by
  have up (i j : ι) (hij : E i ≤ E j) :
      β * a * (E i-E j)^2 ≤ (p i-p j)*(E j-E i) := by
    have ht : p j * Real.exp (β*(E j-E i)) = p i := by
      rw [law i,law j,mul_assoc,← Real.exp_add]
      ring_nf
    have h₁ := mul_le_mul_of_nonneg_left (Real.add_one_le_exp (β*(E j-E i)))
      (ha.le.trans (floorPop j))
    rw [ht] at h₁
    have h₂ := mul_le_mul_of_nonneg_left (floorPop j)
      (mul_nonneg hβ.le (sub_nonneg.mpr hij))
    have h₃ : β*a*(E j-E i) ≤ p i-p j := by linarith only [h₁,h₂]
    linarith only [mul_le_mul_of_nonneg_right h₃ (sub_nonneg.mpr hij)]
  intro i j
  rcases le_total (E i) (E j) with h | h
  · exact up i j h
  · linarith only [up j i h]

/-- Balanced weights attain the factor one half on affine population
laws. This includes any strictly decreasing distribution on two levels. -/
theorem affine_equality {a : ℝ} (bal : Balanced P) (law : ∀ i, p i = a-μ*E i) :
    work E p P = μ/2 * spread E P := by
  let A := fun i => a*E i - μ/2*(E i)^2
  calc
    _ = (∑ i, ∑ j, (A i-A j)*P i j) + μ/2 * spread E P := by
      unfold work spread
      rw [mul_sum,← sum_add_distrib]
      apply sum_congr rfl
      intro i _
      rw [mul_sum,← sum_add_distrib]
      apply sum_congr rfl
      intro j _
      rw [law j]
      unfold A
      ring
    _ = _ := by rw [balance_cancel bal,zero_add]

#print axioms vanish_entries
#print axioms gibbs_margin
#print axioms affine_equality
#print axioms normal_balance
#print axioms unitary_bound
#print axioms single_zero_iff
#print axioms potential
#print axioms balance_cancel
#print axioms single_lower
#print axioms single_bound
#print axioms single_comm_bound
#print axioms strict_pair
#print axioms margin_exists
#print axioms weighted_bound
#print axioms spread_comm
#print axioms comm_bound
#print axioms zero_iff
#print axioms paired_identity
#print axioms paired_bound
#print axioms paired_adjoint
#print axioms adjoint_bound

end
end Still372
