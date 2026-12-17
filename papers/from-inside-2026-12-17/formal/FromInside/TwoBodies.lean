import FromInside.AllRound

/-!
# How two bodies act on each other

Whoever acts on another is acted on, and just as strongly. And two bodies that turn a little whenever they meet can hold together. Then the pair goes its way as one body, by the same law, with a turn at rest of its own.
-/

open Matrix
open scoped Kronecker ComplexOrder

namespace InsideKernel.TwoBodies

open SeeingAlike AllRound

/-! ## As you act on me, so I on you -/

section Mutual

variable {α β n : Type*} [Fintype α] [DecidableEq α] [Fintype β] [DecidableEq β] [Fintype n] [DecidableEq n]

/-- What I ask of myself, with you left alone. -/
def mine (a : Matrix α α ℂ) : Matrix (α × β) (α × β) ℂ := a ⊗ₖ 1

/-- What you ask of yourself, with me left alone. -/
def yours (b : Matrix β β ℂ) : Matrix (α × β) (α × β) ℂ := 1 ⊗ₖ b

/-- All the squares of a table, added. -/
noncomputable def weight {m : Type*} [Fintype m] (X : Matrix n m ℂ) : ℝ := ∑ i, ∑ j, ‖X i j‖ ^ 2

theorem weight_is {m : Type*} [Fintype m] (X : Matrix n m ℂ) : ((weight X : ℝ) : ℂ) = (Xᴴ * X).trace := by
  rw [weight, Finset.sum_comm]; push_cast
  simp only [trace, diag_apply, Matrix.mul_apply, conjTranspose_apply]
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
  rw [← Complex.ofReal_pow, ← Complex.normSq_eq_norm_sq, Complex.normSq_eq_conj_mul_self]; rfl

/-- How strongly I disturb you when `U` happens to us: all that you may ask afterwards, against all that I may ask before. -/
noncomputable def I_disturb_you (U : Matrix (α × β) (α × β) ℂ) : ℝ :=
  ∑ i, ∑ j, ∑ k, ∑ l, weight (Uᴴ * yours (single k l 1) * U * mine (single i j 1) - mine (single i j 1) * (Uᴴ * yours (single k l 1) * U))

/-- How strongly you disturb me. -/
noncomputable def you_disturb_me (U : Matrix (α × β) (α × β) ℂ) : ℝ :=
  ∑ k, ∑ l, ∑ i, ∑ j, weight (Uᴴ * mine (single i j 1) * U * yours (single k l 1) - yours (single k l 1) * (Uᴴ * mine (single i j 1) * U))

theorem times_mine (X : Matrix (α × β) (α × β) ℂ) (i j p r : α) (q s : β) : (X * (mine (single i j 1) : Matrix (α × β) (α × β) ℂ)) (p, q) (r, s) = if j = r then X (p, q) (i, s) else 0 := by
  rw [Matrix.mul_apply, Fintype.sum_prod_type, Finset.sum_eq_single i, Finset.sum_eq_single s]
  · by_cases h : j = r <;> simp [mine, kroneckerMap_apply, single_apply, h]
  · intro b _ hb; simp [mine, kroneckerMap_apply, one_apply_ne hb]
  · simp
  · intro a _ ha; refine Finset.sum_eq_zero fun b _ => ?_; simp [mine, kroneckerMap_apply, single_apply, ha.symm]
  · simp

theorem mine_times (X : Matrix (α × β) (α × β) ℂ) (i j p r : α) (q s : β) : ((mine (single i j 1) : Matrix (α × β) (α × β) ℂ) * X) (p, q) (r, s) = if p = i then X (j, q) (r, s) else 0 := by
  rw [Matrix.mul_apply, Fintype.sum_prod_type, Finset.sum_eq_single j, Finset.sum_eq_single q]
  · by_cases h : p = i
    · simp [mine, kroneckerMap_apply, single_apply, h]
    · simp [mine, kroneckerMap_apply, single_apply, h, Ne.symm h]
  · intro b _ hb; simp [mine, kroneckerMap_apply, one_apply_ne hb.symm]
  · simp
  · intro a _ ha; refine Finset.sum_eq_zero fun b _ => ?_; simp [mine, kroneckerMap_apply, single_apply, ha.symm]
  · simp

theorem square_apart (c d : Prop) [Decidable c] [Decidable d] (x y : ℂ) : ‖(if c then x else 0) - (if d then y else 0)‖ ^ 2 = (if c then ‖x‖ ^ 2 else 0) + (if d then ‖y‖ ^ 2 else 0) - 2 * (if d then (if c then (x * star y).re else 0) else 0) := by
  have e : ‖x - y‖ ^ 2 = ‖x‖ ^ 2 + ‖y‖ ^ 2 - 2 * (x * star y).re := by
    rw [← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq, ← Complex.normSq_eq_norm_sq, Complex.normSq_sub]; rfl
  by_cases h1 : c <;> by_cases h2 : d <;> simp [h1, h2, e]

theorem the_gap (X : Matrix (α × β) (α × β) ℂ) (i j p r : α) (q s : β) : ‖(X * (mine (single i j 1) : Matrix (α × β) (α × β) ℂ) - (mine (single i j 1) : Matrix (α × β) (α × β) ℂ) * X) (p, q) (r, s)‖ ^ 2 = (if j = r then ‖X (p, q) (i, s)‖ ^ 2 else 0) + (if p = i then ‖X (j, q) (r, s)‖ ^ 2 else 0) - 2 * (if p = i then (if j = r then (X (p, q) (i, s) * star (X (j, q) (r, s))).re else 0) else 0) := by
  rw [Matrix.sub_apply, times_mine, mine_times, square_apart]

/-- All my questions against one thing: its weight counted twice over for each of my sides, less what of it is alike for all of them. -/
theorem all_my_questions (X : Matrix (α × β) (α × β) ℂ) : ∑ i, ∑ j, weight (X * mine (single i j 1) - mine (single i j 1) * X) = 2 * Fintype.card α * weight X - 2 * weight (of fun q s => ∑ p, X (p, q) (p, s)) := by
  have step : ∀ i j : α, weight (X * mine (single i j 1) - mine (single i j 1) * X) = ∑ p, ∑ q, ∑ r, ∑ s, ((if j = r then ‖X (p, q) (i, s)‖ ^ 2 else 0) + (if p = i then ‖X (j, q) (r, s)‖ ^ 2 else 0) - 2 * (if p = i then (if j = r then (X (p, q) (i, s) * star (X (j, q) (r, s))).re else 0) else 0)) := fun i j => by
    rw [weight, Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun p _ => Finset.sum_congr rfl fun q _ => ?_
    rw [Fintype.sum_prod_type]
    refine Finset.sum_congr rfl fun r _ => Finset.sum_congr rfl fun s _ => ?_
    exact the_gap X i j p r q s
  have w : weight X = ∑ p, ∑ q, ∑ r, ∑ s, ‖X (p, q) (r, s)‖ ^ 2 := by
    rw [weight, Fintype.sum_prod_type]; exact Finset.sum_congr rfl fun p _ => Finset.sum_congr rfl fun q _ => Fintype.sum_prod_type _
  have one : ∑ i : α, ∑ j : α, ∑ p : α, ∑ q : β, ∑ r : α, ∑ s : β, (if j = r then ‖X (p, q) (i, s)‖ ^ 2 else 0) = Fintype.card α * weight X := by
    have : ∀ i : α, ∑ j, ∑ p, ∑ q, ∑ r, ∑ s, (if j = r then ‖X (p, q) (i, s)‖ ^ 2 else 0) = Fintype.card α * ∑ p, ∑ q, ∑ s, ‖X (p, q) (i, s)‖ ^ 2 := fun i => by
      have : ∀ j : α, ∑ p, ∑ q, ∑ r, ∑ s, (if j = r then ‖X (p, q) (i, s)‖ ^ 2 else 0) = ∑ p, ∑ q, ∑ s, ‖X (p, q) (i, s)‖ ^ 2 := fun j => by
        refine Finset.sum_congr rfl fun p _ => Finset.sum_congr rfl fun q _ => ?_
        rw [Finset.sum_comm]; exact Finset.sum_congr rfl fun s _ => by rw [Finset.sum_ite_eq]; simp
      rw [Finset.sum_congr rfl fun j _ => this j, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
    rw [Finset.sum_congr rfl fun i _ => this i, ← Finset.mul_sum, w, Finset.sum_comm]
    congr 1; exact Finset.sum_congr rfl fun p _ => by rw [Finset.sum_comm]
  have two : ∑ i : α, ∑ j : α, ∑ p : α, ∑ q : β, ∑ r : α, ∑ s : β, (if p = i then ‖X (j, q) (r, s)‖ ^ 2 else 0) = Fintype.card α * weight X := by
    have : ∀ i : α, ∑ j, ∑ p, ∑ q, ∑ r, ∑ s, (if p = i then ‖X (j, q) (r, s)‖ ^ 2 else 0) = weight X := fun i => by
      rw [w]; refine Finset.sum_congr rfl fun j _ => ?_
      rw [Finset.sum_eq_single i]
      · simp
      · intro p _ hp; simp [hp]
      · simp
    rw [Finset.sum_congr rfl fun i _ => this i, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  have three : ∑ i : α, ∑ j : α, ∑ p : α, ∑ q : β, ∑ r : α, ∑ s : β, (if p = i then (if j = r then (X (p, q) (i, s) * star (X (j, q) (r, s))).re else 0) else 0) = weight (of fun q s => ∑ p, X (p, q) (p, s)) := by
    have : ∀ i j : α, ∑ p, ∑ q, ∑ r, ∑ s, (if p = i then (if j = r then (X (p, q) (i, s) * star (X (j, q) (r, s))).re else 0) else 0) = ∑ q, ∑ s, (X (i, q) (i, s) * star (X (j, q) (j, s))).re := fun i j => by
      rw [Finset.sum_eq_single i]
      · refine Finset.sum_congr rfl fun q _ => ?_
        rw [Finset.sum_comm]; exact Finset.sum_congr rfl fun s _ => by simp
      · intro p _ hp; simp [hp]
      · simp
    rw [Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => this i j, weight]
    rw [Finset.sum_congr rfl fun i _ => Finset.sum_comm, Finset.sum_comm]
    refine Finset.sum_congr rfl fun q _ => ?_
    rw [Finset.sum_congr rfl fun i _ => Finset.sum_comm, Finset.sum_comm]
    refine Finset.sum_congr rfl fun s _ => ?_
    have e : ‖∑ p, X (p, q) (p, s)‖ ^ 2 = ((∑ p, X (p, q) (p, s)) * star (∑ p, X (p, q) (p, s))).re := by
      rw [← Complex.normSq_eq_norm_sq, Complex.star_def, Complex.mul_conj, Complex.ofReal_re]
    rw [of_apply, e, star_sum, Finset.sum_mul_sum, Complex.re_sum]
    exact Finset.sum_congr rfl fun i _ => (Complex.re_sum _ _).symm
  simp only [step, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, one, two, three]; ring

theorem in_either_order {ι κ ι' κ' A : Type*} [Fintype ι] [Fintype κ] [Fintype ι'] [Fintype κ'] [AddCommMonoid A] (F : ι → κ → ι' → κ' → A) : ∑ i, ∑ j, ∑ k, ∑ l, F i j k l = ∑ k, ∑ l, ∑ i, ∑ j, F i j k l := by
  rw [Finset.sum_congr rfl fun i _ => Finset.sum_comm, Finset.sum_comm]; refine Finset.sum_congr rfl fun k _ => ?_
  rw [Finset.sum_congr rfl fun i _ => Finset.sum_comm, Finset.sum_comm]

theorem weight_moved {m m' n' : Type*} [Fintype m] [Fintype m'] [Fintype n'] (X : Matrix n m ℂ) (e : n' ≃ n) (f : m' ≃ m) : weight (X.submatrix e f) = weight X := by
  rw [weight, weight, ← Equiv.sum_comp e]; exact Finset.sum_congr rfl fun i _ => Equiv.sum_comp f fun j => ‖X (e i) j‖ ^ 2

/-- The same for your questions. -/
theorem all_your_questions (X : Matrix (α × β) (α × β) ℂ) : ∑ k, ∑ l, weight (X * yours (single k l 1) - yours (single k l 1) * X) = 2 * Fintype.card β * weight X - 2 * weight (of fun p r => ∑ q, X (p, q) (r, q)) := by
  have h := all_my_questions (X.submatrix (Equiv.prodComm β α) (Equiv.prodComm β α))
  rw [weight_moved] at h; refine Eq.trans ?_ h
  refine Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => ?_
  rw [← weight_moved (X * yours (single k l 1) - yours (single k l 1) * X) (Equiv.prodComm β α) (Equiv.prodComm β α)]
  have y : (yours (single k l 1) : Matrix (α × β) (α × β) ℂ).submatrix (Equiv.prodComm β α) (Equiv.prodComm β α) = mine (single k l 1) := by
    ext ⟨a, b⟩ ⟨c, d⟩; simp [yours, mine, kroneckerMap_apply, mul_comm]
  congr 1; rw [submatrix_sub, ← y, Pi.sub_apply, Pi.sub_apply, submatrix_mul_equiv, submatrix_mul_equiv]

theorem weight_kept {U : Matrix n n ℂ} (hU : U ∈ unitaryGroup n ℂ) (A : Matrix n n ℂ) : weight (Uᴴ * A * U) = weight A := by
  have u : U * Uᴴ = 1 := mem_unitaryGroup_iff.mp hU
  apply Complex.ofReal_injective
  rw [weight_is, weight_is, conjTranspose_mul, conjTranspose_mul, conjTranspose_conjTranspose]
  rw [show Uᴴ * (Aᴴ * U) * (Uᴴ * A * U) = Uᴴ * (Aᴴ * (U * Uᴴ) * A * U) by simp only [Matrix.mul_assoc], u, Matrix.mul_one, Matrix.trace_mul_comm, Matrix.mul_assoc, u, Matrix.mul_one]

theorem weight_of_yours (k l : β) : weight (yours (single k l 1) : Matrix (α × β) (α × β) ℂ) = Fintype.card α := by
  apply Complex.ofReal_injective
  rw [weight_is, yours, conjTranspose_kronecker, ← mul_kronecker_mul, trace_kronecker, conjTranspose_one, Matrix.mul_one, trace_one, conjTranspose_single, single_mul_single_same]; simp

theorem weight_of_mine (i j : α) : weight (mine (single i j 1) : Matrix (α × β) (α × β) ℂ) = Fintype.card β := by
  apply Complex.ofReal_injective
  rw [weight_is, mine, conjTranspose_kronecker, ← mul_kronecker_mul, trace_kronecker, conjTranspose_one, Matrix.mul_one, trace_one, conjTranspose_single, single_mul_single_same]; simp

/-- What happens to us, laid out the other way: my before and after along one side, yours along the other. -/
def laid (U : Matrix (α × β) (α × β) ℂ) : Matrix (α × α) (β × β) ℂ := of fun a b => U (a.1, b.1) (a.2, b.2)

theorem yours_after (U : Matrix (α × β) (α × β) ℂ) (k l : β) (x y : α × β) : (Uᴴ * (yours (single k l 1) : Matrix (α × β) (α × β) ℂ) * U) x y = ∑ a, star (U (a, k) x) * U (a, l) y := by
  rw [Matrix.mul_assoc, Matrix.mul_apply, Fintype.sum_prod_type]
  refine Finset.sum_congr rfl fun a _ => ?_
  rw [Finset.sum_eq_single k]
  · rw [conjTranspose_apply]; congr 1
    rw [Matrix.mul_apply, Fintype.sum_prod_type, Finset.sum_eq_single a, Finset.sum_eq_single l]
    · simp [yours, kroneckerMap_apply]
    · intro b _ hb; simp [yours, kroneckerMap_apply, single_apply, hb.symm]
    · simp
    · intro b _ hb; simp [yours, kroneckerMap_apply, one_apply_ne hb.symm]
    · simp
  · intro b _ hb; rw [Matrix.mul_apply, Finset.sum_eq_zero, mul_zero]; intro z _; simp [yours, kroneckerMap_apply, single_apply, hb.symm]
  · simp

theorem mine_after (U : Matrix (α × β) (α × β) ℂ) (i j : α) (x y : α × β) : (Uᴴ * (mine (single i j 1) : Matrix (α × β) (α × β) ℂ) * U) x y = ∑ b, star (U (i, b) x) * U (j, b) y := by
  rw [Matrix.mul_assoc, Matrix.mul_apply, Fintype.sum_prod_type, Finset.sum_eq_single i]
  · refine Finset.sum_congr rfl fun b _ => ?_
    rw [conjTranspose_apply]; congr 1
    rw [Matrix.mul_apply, Fintype.sum_prod_type, Finset.sum_eq_single j, Finset.sum_eq_single b]
    · simp [mine, kroneckerMap_apply]
    · intro c _ hc; simp [mine, kroneckerMap_apply, one_apply_ne hc.symm]
    · simp
    · intro c _ hc; refine Finset.sum_eq_zero fun d _ => ?_; simp [mine, kroneckerMap_apply, single_apply, hc.symm]
    · simp
  · intro a _ ha; refine Finset.sum_eq_zero fun b _ => ?_; rw [Matrix.mul_apply, Finset.sum_eq_zero, mul_zero]; intro z _; simp [mine, kroneckerMap_apply, single_apply, ha.symm]
  · simp

theorem left_of_yours (U : Matrix (α × β) (α × β) ℂ) : ∑ k, ∑ l, weight (of fun q s => ∑ p, (Uᴴ * (yours (single k l 1) : Matrix (α × β) (α × β) ℂ) * U) (p, q) (p, s)) = weight ((laid U)ᴴ * laid U) := by
  have e : ∀ k l q s, ∑ p, (Uᴴ * (yours (single k l 1) : Matrix (α × β) (α × β) ℂ) * U) (p, q) (p, s) = ((laid U)ᴴ * laid U) (k, q) (l, s) := fun k l q s => by
    rw [Matrix.mul_apply, Fintype.sum_prod_type, Finset.sum_comm]; exact Finset.sum_congr rfl fun p _ => by rw [yours_after]; rfl
  simp only [weight, of_apply, e, Fintype.sum_prod_type]
  exact Finset.sum_congr rfl fun k _ => Finset.sum_comm

theorem left_of_mine (U : Matrix (α × β) (α × β) ℂ) : ∑ i, ∑ j, weight (of fun p r => ∑ q, (Uᴴ * (mine (single i j 1) : Matrix (α × β) (α × β) ℂ) * U) (p, q) (r, q)) = weight (laid U * (laid U)ᴴ) := by
  have e : ∀ i j p r, ∑ q, (Uᴴ * (mine (single i j 1) : Matrix (α × β) (α × β) ℂ) * U) (p, q) (r, q) = (laid U * (laid U)ᴴ) (j, r) (i, p) := fun i j p r => by
    rw [Matrix.mul_apply, Fintype.sum_prod_type, Finset.sum_comm]; exact Finset.sum_congr rfl fun q _ => by rw [mine_after]; exact Finset.sum_congr rfl fun b _ => mul_comm _ _
  simp only [weight, of_apply, e, Fintype.sum_prod_type]
  rw [Finset.sum_comm]; refine Finset.sum_congr rfl fun j _ => ?_
  rw [Finset.sum_congr rfl fun i _ => Finset.sum_comm, Finset.sum_comm]

theorem either_way_round {m : Type*} [Fintype m] (A : Matrix n m ℂ) : weight (Aᴴ * A) = weight (A * Aᴴ) := by
  classical
  apply Complex.ofReal_injective
  rw [weight_is, weight_is, conjTranspose_mul, conjTranspose_mul, conjTranspose_conjTranspose, show Aᴴ * A * (Aᴴ * A) = Aᴴ * (A * Aᴴ * A) by simp only [Matrix.mul_assoc], Matrix.trace_mul_comm, Matrix.mul_assoc]

/-- How strongly I disturb you, in one number. -/
theorem how_strongly {U : Matrix (α × β) (α × β) ℂ} (hU : U ∈ unitaryGroup (α × β) ℂ) : I_disturb_you U = 2 * (Fintype.card α * Fintype.card β) ^ 2 - 2 * weight ((laid U)ᴴ * laid U) := by
  have swap : I_disturb_you U = ∑ k, ∑ l, ∑ i, ∑ j, weight (Uᴴ * yours (single k l 1) * U * mine (single i j 1) - mine (single i j 1) * (Uᴴ * yours (single k l 1) * U)) := in_either_order _
  rw [swap, ← left_of_yours]
  simp only [all_my_questions, weight_kept hU, weight_of_yours, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← Finset.mul_sum]; ring

/-- **As you act on me, so I on you.** Whatever happens between two, the one disturbs the other exactly as strongly as the other disturbs the one, when all questions are counted. It holds for two of any sizes. -/
theorem as_you_on_me_so_I_on_you {U : Matrix (α × β) (α × β) ℂ} (hU : U ∈ unitaryGroup (α × β) ℂ) : I_disturb_you U = you_disturb_me U := by
  have b : you_disturb_me U = 2 * (Fintype.card α * Fintype.card β) ^ 2 - 2 * weight (laid U * (laid U)ᴴ) := by
    have swap : you_disturb_me U = ∑ i, ∑ j, ∑ k, ∑ l, weight (Uᴴ * mine (single i j 1) * U * yours (single k l 1) - yours (single k l 1) * (Uᴴ * mine (single i j 1) * U)) := in_either_order _
    rw [swap, ← left_of_mine]
    simp only [all_your_questions, weight_kept hU, weight_of_mine, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, ← Finset.mul_sum]; ring
  rw [how_strongly hU, b, either_way_round]

theorem weight_zero {m : Type*} [Fintype m] {X : Matrix n m ℂ} : weight X = 0 ↔ X = 0 := by
  rw [weight, Finset.sum_eq_zero_iff_of_nonneg fun i _ => Finset.sum_nonneg fun j _ => by positivity]
  constructor
  · intro h; ext i j
    have := (Finset.sum_eq_zero_iff_of_nonneg fun j _ => by positivity).mp (h i (Finset.mem_univ _)) j (Finset.mem_univ _)
    simpa using this
  · rintro rfl i _; simp

theorem weight_nonneg {m : Type*} [Fintype m] (X : Matrix n m ℂ) : 0 ≤ weight X := Finset.sum_nonneg fun _ _ => Finset.sum_nonneg fun _ _ => by positivity

/-- I do not disturb you at all exactly if nothing I ask before can be told from anything you ask afterwards. -/
theorem not_at_all (U : Matrix (α × β) (α × β) ℂ) : I_disturb_you U = 0 ↔ ∀ a b, Uᴴ * yours b * U * mine a = mine a * (Uᴴ * yours b * U) := by
  have n4 : ∀ i j k l, 0 ≤ weight (Uᴴ * yours (single k l 1) * U * mine (single i j 1) - mine (single i j 1) * (Uᴴ * yours (single k l 1) * U)) := fun _ _ _ _ => weight_nonneg _
  constructor
  · intro h a b
    have z : ∀ i j k l, Uᴴ * yours (single k l 1) * U * mine (single i j 1) = mine (single i j 1) * (Uᴴ * yours (single k l 1) * U) := fun i j k l => by
      have h1 := (Finset.sum_eq_zero_iff_of_nonneg fun i _ => Finset.sum_nonneg fun j _ => Finset.sum_nonneg fun k _ => Finset.sum_nonneg fun l _ => n4 i j k l).mp h i (Finset.mem_univ _)
      have h2 := (Finset.sum_eq_zero_iff_of_nonneg fun j _ => Finset.sum_nonneg fun k _ => Finset.sum_nonneg fun l _ => n4 i j k l).mp h1 j (Finset.mem_univ _)
      have h3 := (Finset.sum_eq_zero_iff_of_nonneg fun k _ => Finset.sum_nonneg fun l _ => n4 i j k l).mp h2 k (Finset.mem_univ _)
      have h4 := (Finset.sum_eq_zero_iff_of_nonneg fun l _ => n4 i j k l).mp h3 l (Finset.mem_univ _)
      exact sub_eq_zero.mp (weight_zero.mp h4)
    have ea : (mine a : Matrix (α × β) (α × β) ℂ) = ∑ i, ∑ j, a i j • mine (single i j 1) := by
      ext ⟨p, q⟩ ⟨r, s⟩; simp [mine, Matrix.sum_apply, kroneckerMap_apply, single_apply, ite_and, mul_ite, ite_mul]
    have eb : (yours b : Matrix (α × β) (α × β) ℂ) = ∑ k, ∑ l, b k l • yours (single k l 1) := by
      ext ⟨p, q⟩ ⟨r, s⟩; simp [yours, Matrix.sum_apply, kroneckerMap_apply, single_apply, ite_and, mul_ite, ite_mul]; exact mul_comm _ _
    rw [ea, eb]
    simp only [Finset.mul_sum, Finset.sum_mul, Matrix.mul_smul, Matrix.smul_mul, z]
    refine (in_either_order _).trans ?_
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => Finset.sum_congr rfl fun l _ => smul_comm _ _ _
  · intro h; simp only [I_disturb_you]
    exact Finset.sum_eq_zero fun i _ => Finset.sum_eq_zero fun j _ => Finset.sum_eq_zero fun k _ => Finset.sum_eq_zero fun l _ => by rw [h, sub_self]; exact weight_zero.mpr rfl

end Mutual

/-! ## Two bodies in an even row -/

section Pair

/-- Which way a side goes: one place on, or one place back. -/
def way : Fin 2 → ℤ := ![1, -1]

/-- What a body does with itself before it goes. -/
noncomputable def coin (m : ℝ) : Matrix (Fin 2) (Fin 2) ℂ := !![(Real.cos m : ℂ), -(Real.sin m : ℂ); (Real.sin m : ℂ), (Real.cos m : ℂ)]

/-- A tick of one body alone. -/
noncomputable def alone (m : ℝ) (φ : ℤ → Fin 2 → ℂ) : ℤ → Fin 2 → ℂ := fun x a => ∑ a', coin m a a' * φ (x - way a) a'

/-- A tick of two bodies. Each does what it does alone, and if both are then at one place, they turn by `g` more. -/
noncomputable def both (m g : ℝ) (ψ : ℤ → ℤ → Fin 2 → Fin 2 → ℂ) : ℤ → ℤ → Fin 2 → Fin 2 → ℂ := fun x y a b =>
  (if x = y then Complex.exp (g * Complex.I) else 1) * ∑ a', ∑ b', coin m a a' * coin m b b' * ψ (x - way a) (y - way b) a' b'

/-- The body alone is the body in a row of before. -/
theorem alone_is_as_before (m k : ℝ) (u : Fin 2 → ℂ) : alone m (fun x a => Complex.exp (-(k * x * Complex.I)) * u a) = fun (x : ℤ) a => Complex.exp (-(k * x * Complex.I)) * (tickOf k m *ᵥ u) a := by
  funext x a
  have e1 : Complex.exp (-(k * ((x - 1 : ℤ) : ℂ) * Complex.I)) = Complex.exp (-(k * x * Complex.I)) * Complex.exp (k * Complex.I) := by rw [← Complex.exp_add]; congr 1; push_cast; ring
  have e2 : Complex.exp (-(k * ((x - -1 : ℤ) : ℂ) * Complex.I)) = Complex.exp (-(k * x * Complex.I)) * Complex.exp (-(k * Complex.I)) := by rw [← Complex.exp_add]; congr 1; push_cast; ring
  fin_cases a
  · simp only [alone, way, coin, tickOf, Fin.sum_univ_two, mulVec, dotProduct, Fin.zero_eta, Fin.isValue, cons_val_zero, cons_val_one, of_apply, cons_val', cons_val_fin_one, e1, Complex.ofReal_cos, Complex.ofReal_sin]; ring
  · simp only [alone, way, coin, tickOf, Fin.sum_univ_two, mulVec, dotProduct, Fin.mk_one, Fin.isValue, cons_val_zero, cons_val_one, of_apply, cons_val', cons_val_fin_one, e2, Complex.ofReal_cos, Complex.ofReal_sin]; ring

/-- Where they do not meet, each goes as if it were alone. -/
theorem they_act_only_where_they_meet (m g : ℝ) (φ χ : ℤ → Fin 2 → ℂ) {x y : ℤ} (apart : x ≠ y) (a b : Fin 2) : both m g (fun x y a b => φ x a * χ y b) x y a b = alone m φ x a * alone m χ y b := by
  simp only [both, ite_eq_right apart, one_mul, alone, Finset.sum_mul_sum]
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring

/-- Two bodies told by their middle, which turns by `K` from place to place, and by half of what lies between them. -/
noncomputable def spread (K : ℝ) (f : ℤ → Fin 2 → Fin 2 → ℂ) : ℤ → ℤ → Fin 2 → Fin 2 → ℂ := fun x y a b =>
  if 2 ∣ y - x then Complex.exp (-(K * ((x + (y - x) / 2 : ℤ) : ℂ) * Complex.I)) * f ((y - x) / 2) a b else 0

/-- What a tick does to what lies between them. -/
noncomputable def between (m g K : ℝ) (f : ℤ → Fin 2 → Fin 2 → ℂ) : ℤ → Fin 2 → Fin 2 → ℂ := fun j a b =>
  (if j = 0 then Complex.exp (g * Complex.I) else 1) * Complex.exp (K * (((way a + way b) / 2 : ℤ) : ℂ) * Complex.I) * ∑ a', ∑ b', coin m a a' * coin m b b' * f (j + (way a - way b) / 2) a' b'

/-- **What the one gains, the other loses.** A meeting may change the way of each. The way of their middle it never changes. -/
theorem what_the_one_gains_the_other_loses (m g K : ℝ) (f : ℤ → Fin 2 → Fin 2 → ℂ) : both m g (spread K f) = spread K (between m g K f) := by
  funext x y a b
  have ha : way a = 1 ∨ way a = -1 := by fin_cases a <;> simp [way]
  have hb : way b = 1 ∨ way b = -1 := by fin_cases b <;> simp [way]
  by_cases h : (2 : ℤ) ∣ y - x
  · obtain ⟨j, hj⟩ := h
    have y_is : y = x + 2 * j := by omega
    have h' : (2 : ℤ) ∣ y - way b - (x - way a) := by rcases ha with h | h <;> rcases hb with h' | h' <;> rw [h, h'] <;> omega
    have s : (y - way b - (x - way a)) / 2 = j + (way a - way b) / 2 := by rcases ha with h | h <;> rcases hb with h' | h' <;> rw [h, h'] <;> omega
    have q : (y - x) / 2 = j := by omega
    have mid : x - way a + (j + (way a - way b) / 2) = x + j - (way a + way b) / 2 := by rcases ha with h | h <;> rcases hb with h' | h' <;> rw [h, h'] <;> omega
    have z : x = y ↔ j = 0 := by omega
    simp only [both, spread, between, ite_eq_left h', ite_eq_left (Dvd.intro j hj.symm : (2 : ℤ) ∣ y - x), s, q, mid, z]
    have e : Complex.exp (-(K * ((x + j - (way a + way b) / 2 : ℤ) : ℂ) * Complex.I)) = Complex.exp (-(K * ((x + j : ℤ) : ℂ) * Complex.I)) * Complex.exp (K * (((way a + way b) / 2 : ℤ) : ℂ) * Complex.I) := by
      rw [← Complex.exp_add]; congr 1; push_cast; ring
    simp only [e, Finset.mul_sum]
    exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring
  · have h' : ¬ (2 : ℤ) ∣ y - way b - (x - way a) := by rcases ha with h1 | h1 <;> rcases hb with h2 | h2 <;> rw [h1, h2] <;> omega
    simp only [both, spread, ite_eq_right h, ite_eq_right h', mul_zero, Finset.sum_const_zero]

/-- Alike bodies: to change places turns only the sign. -/
def Alike (f : ℤ → Fin 2 → Fin 2 → ℂ) : Prop := ∀ j a b, f (-j) a b = -f j b a

theorem alike_they_stay (m g K : ℝ) {f : ℤ → Fin 2 → Fin 2 → ℂ} (h : Alike f) : Alike (between m g K f) := fun j a b => by
  have hw : (way a - way b) / 2 = -((way b - way a) / 2) := by fin_cases a <;> fin_cases b <;> simp [way]
  have e : -j + (way a - way b) / 2 = -(j + (way b - way a) / 2) := by rw [hw]; ring
  simp only [between, e, h _ _ _, neg_eq_zero, add_comm (way a) (way b)]
  rw [Finset.sum_comm]
  simp only [mul_neg, Finset.sum_neg_distrib]
  congr 2
  exact Finset.sum_congr rfl fun _ _ => Finset.sum_congr rfl fun _ _ => by ring

/-- A pair that holds: what lies between them fades by `z` from place to place. -/
noncomputable def held (z κ : ℂ) (M : Matrix (Fin 2) (Fin 2) ℂ) : ℤ → Fin 2 → Fin 2 → ℂ := fun j a b =>
  if j = 0 then κ * !![0, 1; -1, 0] a b else if 0 < j then z ^ (j.toNat - 1) * M a b else -(z ^ ((-j).toNat - 1) * M b a)

theorem held_middle (z κ : ℂ) (M : Matrix (Fin 2) (Fin 2) ℂ) (a b : Fin 2) : held z κ M 0 a b = κ * !![0, 1; -1, 0] a b := ite_eq_left rfl

theorem held_on (z κ : ℂ) (M : Matrix (Fin 2) (Fin 2) ℂ) (n : ℕ) (a b : Fin 2) : held z κ M (n + 1) a b = z ^ n * M a b := by
  have h : (n + 1 : ℤ) ≠ 0 := by omega
  have h' : (0 : ℤ) < n + 1 := by omega
  rw [held, ite_eq_right h, ite_eq_left h', show ((n : ℤ) + 1).toNat - 1 = n by omega]

theorem held_alike (z κ : ℂ) (M : Matrix (Fin 2) (Fin 2) ℂ) : Alike (held z κ M) := fun j a b => by
  rcases lt_trichotomy j 0 with h | rfl | h
  · have h1 : -j ≠ 0 := by omega
    have h2 : 0 < -j := by omega
    have h3 : ¬ 0 < j := by omega
    rw [held, held, ite_eq_right h1, ite_eq_left h2, ite_eq_right h.ne, ite_eq_right h3, neg_neg]
  · rw [neg_zero, held_middle, held_middle]; fin_cases a <;> fin_cases b <;> simp
  · have h1 : -j ≠ 0 := by omega
    have h2 : ¬ 0 < -j := by omega
    rw [held, held, ite_eq_right h1, ite_eq_right h2, ite_eq_right h.ne', ite_eq_left h, neg_neg]

theorem held_back (z κ : ℂ) (M : Matrix (Fin 2) (Fin 2) ℂ) (n : ℕ) (a b : Fin 2) : held z κ M (-(n + 1)) a b = -(z ^ n * M b a) := by
  rw [held_alike, held_on]

/-- What the parts do while they hold: `L` turns the pair, `E` its middle, `G` the meeting. -/
noncomputable def parts (L E G c s : ℂ) : Matrix (Fin 2) (Fin 2) ℂ := !![c * (L * E - 1) * (s * (1 - G) * E), c * (L * E - 1) * (c * (E - L)); s * (1 - G) * (s * (1 - G) * E), s * (1 - G) * (c * (E - L))]

/-- **A pair holds.** If the turns `L`, `E`, `G` fit together, a tick gives the pair back as it was, turned by `L`. -/
theorem the_pair_comes_back {m g K : ℝ} {L E G z : ℂ} (hE : E = Complex.exp (K * Complex.I)) (hG : G = Complex.exp (g * Complex.I)) (L0 : L ≠ 0) (G1 : G ≠ 1)
    (law : G * (L * E - 1) * (L - E) = (Real.sin m : ℂ) ^ 2 * ((L * E - G) * (L - G * E))) (hz : z * (L * (G - 1)) = G - L ^ 2) :
    between m g K (held z (-(L * E * (Real.sin m : ℂ) ^ 2 * (1 - G) ^ 2)) (parts L E G (Real.cos m) (Real.sin m))) = fun j a b => L * held z (-(L * E * (Real.sin m : ℂ) ^ 2 * (1 - G) ^ 2)) (parts L E G (Real.cos m) (Real.sin m)) j a b := by
  have one : (Real.cos m : ℂ) ^ 2 + (Real.sin m : ℂ) ^ 2 = 1 := by rw [← Complex.ofReal_pow, ← Complex.ofReal_pow, ← Complex.ofReal_add, Real.cos_sq_add_sin_sq, Complex.ofReal_one]
  have E0 : E ≠ 0 := hE ▸ Complex.exp_ne_zero _
  have LG : L * (G - 1) ≠ 0 := mul_ne_zero L0 (sub_ne_zero.mpr G1)
  set c : ℂ := (Real.cos m : ℂ) with hc
  set s : ℂ := (Real.sin m : ℂ) with hs
  set κ : ℂ := -(L * E * s ^ 2 * (1 - G) ^ 2) with hκ
  set M := parts L E G c s with hM
  have m00 : M 0 0 = c * (L * E - 1) * (s * (1 - G) * E) := rfl
  have m01 : M 0 1 = c * (L * E - 1) * (c * (E - L)) := rfl
  have m10 : M 1 0 = s * (1 - G) * (s * (1 - G) * E) := rfl
  have m11 : M 1 1 = s * (1 - G) * (c * (E - L)) := rfl
  have c00 : coin m 0 0 = c := rfl
  have c01 : coin m 0 1 = -s := rfl
  have c10 : coin m 1 0 = s := rfl
  have c11 : coin m 1 1 = c := rfl
  have E1 : Complex.exp (K * ((1 : ℤ) : ℂ) * Complex.I) = E := by rw [hE]; push_cast; rw [mul_one]
  have E2 : Complex.exp (K * ((-1 : ℤ) : ℂ) * Complex.I) = E⁻¹ := by rw [hE, ← Complex.exp_neg]; congr 1; push_cast; ring
  have E3 : Complex.exp (K * ((0 : ℤ) : ℂ) * Complex.I) = 1 := by simp
  have far : ∀ f : ℤ → Fin 2 → Fin 2 → ℂ, ∀ j, (between m g K f j 0 0 = (if j = 0 then G else 1) * E * (c * c * f j 0 0 + c * -s * f j 0 1 + (-s * c * f j 1 0 + -s * -s * f j 1 1))) ∧ (between m g K f j 0 1 = (if j = 0 then G else 1) * (c * s * f (j + 1) 0 0 + c * c * f (j + 1) 0 1 + (-s * s * f (j + 1) 1 0 + -s * c * f (j + 1) 1 1))) ∧
      (between m g K f j 1 0 = (if j = 0 then G else 1) * (s * c * f (j - 1) 0 0 + s * -s * f (j - 1) 0 1 + (c * c * f (j - 1) 1 0 + c * -s * f (j - 1) 1 1))) ∧ (between m g K f j 1 1 = (if j = 0 then G else 1) * E⁻¹ * (s * s * f j 0 0 + s * c * f j 0 1 + (c * s * f j 1 0 + c * c * f j 1 1))) := fun f j => by
    refine ⟨?_, ?_, ?_, ?_⟩
    · rw [between, show (way 0 + way 0) / 2 = 1 from rfl, show (way 0 - way 0) / 2 = 0 from rfl, E1, add_zero, Fin.sum_univ_two, Fin.sum_univ_two, Fin.sum_univ_two, c00, c01, hG]
    · rw [between, show (way 0 + way 1) / 2 = 0 from rfl, show (way 0 - way 1) / 2 = 1 from rfl, E3, mul_one, Fin.sum_univ_two, Fin.sum_univ_two, Fin.sum_univ_two, c00, c01, c10, c11, hG]
    · rw [between, show (way 1 + way 0) / 2 = 0 from rfl, show (way 1 - way 0) / 2 = -1 from rfl, E3, mul_one, Fin.sum_univ_two, Fin.sum_univ_two, Fin.sum_univ_two, c00, c01, c10, c11, hG, ← sub_eq_add_neg]
    · rw [between, show (way 1 + way 1) / 2 = -1 from rfl, show (way 1 - way 1) / 2 = 0 from rfl, E2, add_zero, Fin.sum_univ_two, Fin.sum_univ_two, Fin.sum_univ_two, c10, c11, hG]
  -- the four fits
  have f00 : L * M 0 0 = E * (c * c * M 0 0 + c * -s * M 0 1 + (-s * c * M 1 0 + -s * -s * M 1 1)) := by
    rw [m00, m01, m10, m11]; linear_combination (-E * s * c) * law - E * s * c * (L - G * E) * (L * E - 1) * one
  have f11 : E * (L * M 1 1) = s * s * M 0 0 + s * c * M 0 1 + (c * s * M 1 0 + c * c * M 1 1) := by
    rw [m00, m01, m10, m11]; linear_combination (s * c) * law - s * c * (L * E - G) * (E - L) * one
  have f01 : L * M 0 1 = z * (c * s * M 0 0 + c * c * M 0 1 + (-s * s * M 1 0 + -s * c * M 1 1)) := by
    apply mul_left_cancel₀ LG; rw [m00, m01, m10, m11]
    linear_combination (1 - L ^ 2 - (G - L ^ 2) * s ^ 2) * law + (L ^ 2 * (G - 1) * (L * E - 1) * (E - L) - (G - L ^ 2) * (((L * E - 1) - s ^ 2 * (L * E - G)) * (E - L) + (L * E - 1) * ((E - L) + s ^ 2 * (L - G * E)) + (L * E - 1) * (E - L) * (c ^ 2 + s ^ 2 - 1))) * one - ((c ^ 2 * (L * E - 1) - s ^ 2 * (1 - G)) * (s ^ 2 * (1 - G) * E + c ^ 2 * (E - L))) * hz
  have f10 : L * (z * M 1 0) = s * c * M 0 0 + s * -s * M 0 1 + (c * c * M 1 0 + c * -s * M 1 1) := by
    rw [m00, m01, m10, m11]; linear_combination (-s ^ 2) * law - s ^ 2 * (L - G * E) * (L * E - G) * one - (1 - G) * s ^ 2 * E * hz
  have g01 : L * κ = G * (c * s * M 0 0 + c * c * M 0 1 + (-s * s * M 1 0 + -s * c * M 1 1)) := by
    rw [m00, m01, m10, m11, hκ]
    linear_combination (1 - G * s ^ 2) * law - G * (((L * E - 1) - s ^ 2 * (L * E - G)) * (E - L) + (L * E - 1) * ((E - L) + s ^ 2 * (L - G * E)) + (L * E - 1) * (E - L) * (c ^ 2 + s ^ 2 - 1)) * one
  have j00 : (!![0, 1; -1, 0] : Matrix (Fin 2) (Fin 2) ℂ) 0 0 = 0 := rfl
  have j01 : (!![0, 1; -1, 0] : Matrix (Fin 2) (Fin 2) ℂ) 0 1 = 1 := rfl
  have j10 : (!![0, 1; -1, 0] : Matrix (Fin 2) (Fin 2) ℂ) 1 0 = -1 := rfl
  have j11 : (!![0, 1; -1, 0] : Matrix (Fin 2) (Fin 2) ℂ) 1 1 = 0 := rfl
  have right : ∀ n : ℕ, ∀ a b, between m g K (held z κ M) n a b = L * held z κ M n a b := fun n a b => by
    obtain ⟨b00, b01, b10, b11⟩ := far (held z κ M) n
    rcases n with _ | n
    · have r : ∀ a b, held z κ M (((0 : ℕ) : ℤ) + 1) a b = M a b := fun a b => by have := held_on z κ M 0 a b; simpa using this
      have l : ∀ a b, held z κ M (((0 : ℕ) : ℤ) - 1) a b = -M b a := fun a b => by have := held_back z κ M 0 a b; simpa using this
      have o : ∀ a b, held z κ M ((0 : ℕ) : ℤ) a b = κ * !![0, 1; -1, 0] a b := held_middle z κ M
      have g0 : (if ((0 : ℕ) : ℤ) = 0 then G else 1) = G := ite_eq_left rfl
      fin_cases a <;> fin_cases b
      · refine b00.trans ?_; simp only [Fin.zero_eta, Fin.isValue, o, g0, j00, j01, j10, j11]; ring
      · refine b01.trans ?_; simp only [Fin.zero_eta, Fin.mk_one, Fin.isValue, o, r, g0, j00, j01, j10, j11]; linear_combination -g01
      · refine b10.trans ?_; simp only [Fin.zero_eta, Fin.mk_one, Fin.isValue, o, l, g0, j00, j01, j10, j11]; linear_combination g01
      · refine b11.trans ?_; simp only [Fin.mk_one, Fin.isValue, o, g0, j00, j01, j10, j11]; ring
    · have g0 : (if ((n + 1 : ℕ) : ℤ) = 0 then G else 1) = 1 := ite_eq_right (by omega)
      have o : ∀ a b, held z κ M ((n + 1 : ℕ) : ℤ) a b = z ^ n * M a b := fun a b => by have := held_on z κ M n a b; simpa using this
      have r : ∀ a b, held z κ M (((n + 1 : ℕ) : ℤ) + 1) a b = z ^ (n + 1) * M a b := fun a b => held_on z κ M (n + 1) a b
      fin_cases a <;> fin_cases b
      · refine b00.trans ?_; simp only [Fin.zero_eta, Fin.isValue, o, g0]; linear_combination (-z ^ n) * f00
      · refine b01.trans ?_; simp only [Fin.zero_eta, Fin.mk_one, Fin.isValue, o, r, g0, pow_succ]; linear_combination (-z ^ n) * f01
      · refine b10.trans ?_
        rcases n with _ | n
        · have l : ∀ a b, held z κ M (((0 + 1 : ℕ) : ℤ) - 1) a b = κ * !![0, 1; -1, 0] a b := fun a b => by have := held_middle z κ M a b; simpa using this
          simp only [Fin.zero_eta, Fin.mk_one, Fin.isValue, o, l, g0, j00, j01, j10, j11, m10]; rw [hκ]; linear_combination (L * E * s ^ 2 * (1 - G) ^ 2) * one
        · have l : ∀ a b, held z κ M (((n + 1 + 1 : ℕ) : ℤ) - 1) a b = z ^ n * M a b := fun a b => by have := held_on z κ M n a b; simpa using this
          simp only [Fin.zero_eta, Fin.mk_one, Fin.isValue, o, l, g0, pow_succ]; linear_combination (-z ^ n) * f10
      · refine b11.trans ?_; simp only [Fin.mk_one, Fin.isValue, o, g0]
        have : E⁻¹ * E = 1 := inv_mul_cancel₀ E0
        linear_combination (-z ^ n * E⁻¹) * f11 + z ^ n * L * M 1 1 * this
  funext j a b
  obtain ⟨n, rfl | rfl⟩ := j.eq_nat_or_neg
  · exact right n a b
  · rw [alike_they_stay m g K (held_alike z κ M), right, held_alike]; ring

/-! ## When a pair holds -/

theorem the_turns_fit {m g K W : ℝ} (h : Real.cos W = Real.cos m ^ 2 * Real.cos K + Real.sin m ^ 2 * Real.cos (W - g)) :
    Complex.exp (g * Complex.I) * (Complex.exp (W * Complex.I) * Complex.exp (K * Complex.I) - 1) * (Complex.exp (W * Complex.I) - Complex.exp (K * Complex.I)) = (Real.sin m : ℂ) ^ 2 * ((Complex.exp (W * Complex.I) * Complex.exp (K * Complex.I) - Complex.exp (g * Complex.I)) * (Complex.exp (W * Complex.I) - Complex.exp (g * Complex.I) * Complex.exp (K * Complex.I))) := by
  have inv : ∀ x : ℝ, Complex.exp (x * Complex.I) * Complex.exp (-(x * Complex.I)) = 1 := fun x => by rw [← Complex.exp_add, add_neg_cancel, Complex.exp_zero]
  have two : ∀ x : ℝ, (Real.cos x : ℂ) = (Complex.exp (x * Complex.I) + Complex.exp (-(x * Complex.I))) / 2 := fun x => by rw [Complex.ofReal_cos, Complex.cos, neg_mul]
  have wg : (Real.cos (W - g) : ℂ) = (Complex.exp (W * Complex.I) * Complex.exp (-(g * Complex.I)) + Complex.exp (g * Complex.I) * Complex.exp (-(W * Complex.I))) / 2 := by
    rw [two, ← Complex.exp_add, ← Complex.exp_add]; congr 3 <;> push_cast <;> ring
  have one : (Real.cos m : ℂ) ^ 2 + (Real.sin m : ℂ) ^ 2 = 1 := by rw [← Complex.ofReal_pow, ← Complex.ofReal_pow, ← Complex.ofReal_add, Real.cos_sq_add_sin_sq, Complex.ofReal_one]
  have h' : (Real.cos W : ℂ) = (Real.cos m : ℂ) ^ 2 * (Real.cos K : ℂ) + (Real.sin m : ℂ) ^ 2 * (Real.cos (W - g) : ℂ) := by exact_mod_cast h
  rw [wg, two W, two K] at h'
  have hL := inv W
  have hE := inv K
  have hG := inv g
  generalize Complex.exp (W * Complex.I) = L at *
  generalize Complex.exp (-(W * Complex.I)) = L' at *
  generalize Complex.exp (K * Complex.I) = E at *
  generalize Complex.exp (-(K * Complex.I)) = E' at *
  generalize Complex.exp (g * Complex.I) = G at *
  generalize Complex.exp (-(g * Complex.I)) = G' at *
  generalize (Real.sin m : ℂ) = s at *
  generalize (Real.cos m : ℂ) = c at *
  linear_combination (2 * L * E * G) * h' + (-E * G + s ^ 2 * G ^ 2 * E) * hL + c ^ 2 * L * G * hE + s ^ 2 * L ^ 2 * E * hG + (E ^ 2 + 1) * L * G * one

/-- How fast it fades. -/
theorem how_it_fades {g W : ℝ} (g0 : Real.sin (g / 2) ≠ 0) : ((Real.sin (g / 2 - W) / Real.sin (g / 2) : ℝ) : ℂ) * (Complex.exp (W * Complex.I) * (Complex.exp (g * Complex.I) - 1)) = Complex.exp (g * Complex.I) - Complex.exp (W * Complex.I) ^ 2 := by
  have inv : ∀ x : ℂ, Complex.exp (x * Complex.I) * Complex.exp (-(x * Complex.I)) = 1 := fun x => by rw [← Complex.exp_add, add_neg_cancel, Complex.exp_zero]
  have hz : ((Real.sin (g / 2 - W) / Real.sin (g / 2) : ℝ) : ℂ) * (2 * Complex.sin (g / 2)) = 2 * Complex.sin (g / 2 - W) := by
    have : ((Real.sin (g / 2) : ℝ) : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr g0
    have e1 : Complex.sin (g / 2) = ((Real.sin (g / 2) : ℝ) : ℂ) := by push_cast; rfl
    have e2 : Complex.sin (g / 2 - W) = ((Real.sin (g / 2 - W) : ℝ) : ℂ) := by push_cast; rfl
    rw [e1, e2, Complex.ofReal_div]; field_simp
  rw [Complex.two_sin, Complex.two_sin] at hz
  have e1 : Complex.exp (-((g : ℂ) / 2 - W) * Complex.I) = Complex.exp (-((g : ℂ) / 2 * Complex.I)) * Complex.exp (W * Complex.I) := by rw [← Complex.exp_add]; congr 1; ring
  have e2 : Complex.exp (((g : ℂ) / 2 - W) * Complex.I) = Complex.exp ((g : ℂ) / 2 * Complex.I) * Complex.exp (-(W * Complex.I)) := by rw [← Complex.exp_add]; congr 1; ring
  have e3 : Complex.exp (g * Complex.I) = Complex.exp ((g : ℂ) / 2 * Complex.I) * Complex.exp ((g : ℂ) / 2 * Complex.I) := by rw [← Complex.exp_add]; congr 1; ring
  have hh := inv ((g : ℂ) / 2)
  have hL := inv W
  have hI := Complex.I_mul_I
  rw [e1, e2, neg_mul] at hz
  rw [e3]
  generalize ((Real.sin (g / 2 - W) / Real.sin (g / 2) : ℝ) : ℂ) = z at *
  generalize Complex.exp ((g : ℂ) / 2 * Complex.I) = h at *
  generalize Complex.exp (-((g : ℂ) / 2 * Complex.I)) = h' at *
  generalize Complex.exp ((W : ℂ) * Complex.I) = L at *
  generalize Complex.exp (-((W : ℂ) * Complex.I)) = L' at *
  linear_combination (Complex.I * h * L) * hz - (h * L * (z * (h' - h) - (h' * L - h * L'))) * hI + (z * L - L ^ 2) * hh + h ^ 2 * hL

/-- A pair holds together, with `K` as the turn of its middle from place to place and `W` as its turn in a tick: there is something between the two that fades to nothing with what lies between them, and a tick gives it back as it was. -/
def Holds (m g K W : ℝ) : Prop := ∃ f : ℤ → Fin 2 → Fin 2 → ℂ, Alike f ∧ (∃ j a b, f j a b ≠ 0) ∧ (∀ a b, Summable fun j => ‖f j a b‖ ^ 2) ∧ both m g (spread K f) = fun x y a b => Complex.exp (W * Complex.I) * spread K f x y a b

theorem it_stays_near {z : ℂ} (hz : ‖z‖ < 1) (κ : ℂ) (M : Matrix (Fin 2) (Fin 2) ℂ) (a b : Fin 2) : Summable fun j => ‖held z κ M j a b‖ ^ 2 := by
  have geo : ∀ x : ℂ, Summable fun n : ℕ => ‖z ^ n * x‖ ^ 2 := fun x => by
    have : (fun n : ℕ => ‖z ^ n * x‖ ^ 2) = fun n : ℕ => (‖z‖ ^ 2) ^ n * ‖x‖ ^ 2 := by funext n; rw [norm_mul, norm_pow]; ring
    rw [this]; exact (summable_geometric_of_lt_one (by positivity) (pow_lt_one₀ (norm_nonneg _) hz two_ne_zero)).mul_right _
  refine Summable.of_nat_of_neg_add_one ?_ ?_
  · refine (summable_nat_add_iff 1).mp ((geo (M a b)).congr fun n => ?_)
    rw [← held_on z κ M n a b]; push_cast; rfl
  · refine (geo (M b a)).congr fun n => ?_
    rw [held_back, norm_neg]

theorem they_hold {m g K W : ℝ} (hm : Real.sin m ≠ 0) (W0 : 0 < W) (Wg : W < g) (g1 : g ≤ Real.pi) (law : Real.cos W = Real.cos m ^ 2 * Real.cos K + Real.sin m ^ 2 * Real.cos (W - g)) : Holds m g K W := by
  have pi := Real.pi_pos
  have sg : 0 < Real.sin (g / 2) := Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
  have G1 : Complex.exp (g * Complex.I) ≠ 1 := fun h => by
    have := congrArg Complex.re h
    rw [Complex.exp_ofReal_mul_I_re, Complex.one_re] at this
    have c : Real.cos g < 1 := by rw [← Real.cos_zero]; exact Real.cos_lt_cos_of_nonneg_of_le_pi le_rfl g1 (W0.trans Wg)
    exact c.ne this
  have hz : ‖((Real.sin (g / 2 - W) / Real.sin (g / 2) : ℝ) : ℂ)‖ < 1 := by
    rw [Complex.norm_real, Real.norm_eq_abs, abs_div, abs_of_pos sg, div_lt_one sg, abs_lt]
    constructor
    · rw [← Real.sin_neg]; exact Real.sin_lt_sin_of_lt_of_le_pi_div_two (by linarith) (by linarith) (by linarith)
    · exact Real.sin_lt_sin_of_lt_of_le_pi_div_two (by linarith) (by linarith) (by linarith)
  have key : ∃ κ M, M 1 0 ≠ 0 ∧ between m g K (held ((Real.sin (g / 2 - W) / Real.sin (g / 2) : ℝ) : ℂ) κ M) = fun j a b => Complex.exp (W * Complex.I) * held ((Real.sin (g / 2 - W) / Real.sin (g / 2) : ℝ) : ℂ) κ M j a b := by
    refine ⟨_, _, ?_, the_pair_comes_back (m := m) (g := g) (K := K) rfl rfl (Complex.exp_ne_zero (W * Complex.I)) G1 (the_turns_fit law) (how_it_fades sg.ne')⟩
    have n : (1 : ℂ) - Complex.exp (g * Complex.I) ≠ 0 := sub_ne_zero.mpr G1.symm
    have s0 : (Real.sin m : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hm
    exact mul_ne_zero (mul_ne_zero s0 n) (mul_ne_zero (mul_ne_zero s0 n) (Complex.exp_ne_zero _))
  obtain ⟨κ, M, some, back⟩ := key
  refine ⟨held ((Real.sin (g / 2 - W) / Real.sin (g / 2) : ℝ) : ℂ) κ M, held_alike _ _ _, ⟨1, 1, 0, ?_⟩, it_stays_near hz κ M, ?_⟩
  · have := held_on ((Real.sin (g / 2 - W) / Real.sin (g / 2) : ℝ) : ℂ) κ M 0 1 0
    rw [pow_zero, one_mul] at this
    rw [show (1 : ℤ) = ((0 : ℕ) : ℤ) + 1 by norm_num, this]; exact some
  · rw [what_the_one_gains_the_other_loses, back]
    funext x y a b
    simp only [spread]; split_ifs <;> ring

theorem there_is_a_turn {m g K b : ℝ} (b0 : 0 < b) (low : Real.cos m ^ 2 * Real.cos K + Real.sin m ^ 2 * Real.cos g < 1) (high : Real.cos b < Real.cos m ^ 2 * Real.cos K + Real.sin m ^ 2 * Real.cos (b - g)) :
    ∃ W, 0 < W ∧ W < b ∧ Real.cos W = Real.cos m ^ 2 * Real.cos K + Real.sin m ^ 2 * Real.cos (W - g) := by
  have c : ContinuousOn (fun W => Real.cos m ^ 2 * Real.cos K + Real.sin m ^ 2 * Real.cos (W - g) - Real.cos W) (Set.Icc 0 b) := by fun_prop
  have mem : (0 : ℝ) ∈ Set.Ioo (Real.cos m ^ 2 * Real.cos K + Real.sin m ^ 2 * Real.cos (0 - g) - Real.cos 0) (Real.cos m ^ 2 * Real.cos K + Real.sin m ^ 2 * Real.cos (b - g) - Real.cos b) := ⟨by rw [zero_sub, Real.cos_neg, Real.cos_zero]; linarith, by linarith⟩
  obtain ⟨W, ⟨h0, h1⟩, h⟩ := intermediate_value_Ioo b0.le c mem
  exact ⟨W, h0, h1, by simp only at h; linarith⟩

theorem not_all_the_way {m g K : ℝ} (hm : Real.sin m ≠ 0) (g0 : 0 < g) (g1 : g ≤ Real.pi) : Real.cos m ^ 2 * Real.cos K + Real.sin m ^ 2 * Real.cos g < 1 := by
  have c : Real.cos g < 1 := by rw [← Real.cos_zero]; exact Real.cos_lt_cos_of_nonneg_of_le_pi le_rfl g1 g0
  have s : 0 < Real.sin m ^ 2 := by positivity
  nlinarith [Real.cos_sq_add_sin_sq m, Real.cos_le_one K, sq_nonneg (Real.cos m), mul_lt_mul_of_pos_left c s, mul_le_mul_of_nonneg_left (Real.cos_le_one K) (sq_nonneg (Real.cos m))]

/-- **Any meeting that turns at all can hold two together.** And the pair at rest turns less than its two parts at rest. -/
theorem lighter_than_its_parts {m g : ℝ} (m0 : 0 < m) (m1 : m < Real.pi / 2) (g0 : 0 < g) (g1 : g ≤ Real.pi) : ∃ W, 0 < W ∧ W < 2 * m ∧ W < g ∧ Holds m g 0 W ∧ Real.cos W = Real.cos m ^ 2 * Real.cos 0 + Real.sin m ^ 2 * Real.cos (W - g) := by
  have pi := Real.pi_pos
  have sm : 0 < Real.sin m := Real.sin_pos_of_pos_of_lt_pi m0 (by linarith)
  have s2 : 0 < Real.sin m ^ 2 := by positivity
  have one := Real.cos_sq_add_sin_sq m
  have high : Real.cos (min (2 * m) g) < Real.cos m ^ 2 * Real.cos 0 + Real.sin m ^ 2 * Real.cos (min (2 * m) g - g) := by
    rw [Real.cos_zero, mul_one]
    rcases le_total (2 * m) g with h | h
    · rw [min_eq_left h]
      have c : -1 < Real.cos (2 * m - g) := by
        rw [← Real.cos_neg, ← Real.cos_pi]; exact Real.cos_lt_cos_of_nonneg_of_le_pi (by linarith) le_rfl (by linarith)
      rw [Real.cos_two_mul]; nlinarith [mul_lt_mul_of_pos_left c s2]
    · rw [min_eq_right h, sub_self, Real.cos_zero, mul_one, one, ← Real.cos_zero]; exact Real.cos_lt_cos_of_nonneg_of_le_pi le_rfl g1 g0
  obtain ⟨W, h0, h1, h⟩ := there_is_a_turn (lt_min (by linarith) g0) (not_all_the_way sm.ne' g0 g1) high
  have hg := h1.trans_le (min_le_right _ _)
  exact ⟨W, h0, h1.trans_le (min_le_left _ _), hg, they_hold sm.ne' h0 hg g1 h, h⟩

/-! ## The pair is one body -/

/-- The turn of the pair at rest, as one body. -/
noncomputable def rest (m g : ℝ) : ℝ := Real.arctan (2 * Real.sin m * Real.sin (g / 2) / Real.cos m ^ 2)

/-- What it turns less at every tick, whatever its way. -/
noncomputable def steady (m g : ℝ) : ℝ := Real.arctan (Real.sin m ^ 2 * Real.sin g / (1 - Real.sin m ^ 2 * Real.cos g))

theorem never_empty {m : ℝ} (hm : 0 < Real.cos m) (g : ℝ) : Real.cos m ^ 2 ≤ 1 - Real.sin m ^ 2 * Real.cos g := by
  nlinarith [Real.cos_sq_add_sin_sq m, Real.cos_le_one g, sq_nonneg (Real.sin m), mul_le_mul_of_nonneg_left (Real.cos_le_one g) (sq_nonneg (Real.sin m))]

theorem one_turn_for_both {m g : ℝ} (hm : 0 < Real.cos m) : Real.cos (steady m g) * Real.cos m ^ 2 = Real.cos (rest m g) * (1 - Real.sin m ^ 2 * Real.cos g) := by
  have hD := (pow_pos hm 2).trans_le (never_empty hm g)
  have c2 := pow_pos hm 2
  have p1 : 0 < Real.cos (steady m g) := Real.cos_arctan_pos _
  have p2 : 0 < Real.cos (rest m g) := Real.cos_arctan_pos _
  have half : Real.cos g = 1 - 2 * Real.sin (g / 2) ^ 2 := by
    have h1 := Real.cos_sq_add_sin_sq (g / 2)
    have h2 := Real.cos_two_mul (g / 2)
    rw [mul_div_cancel₀ g two_ne_zero] at h2; rw [h2]; linarith
  have key : (1 - Real.sin m ^ 2 * Real.cos g) ^ 2 + (Real.sin m ^ 2 * Real.sin g) ^ 2 = (Real.cos m ^ 2) ^ 2 + (2 * Real.sin m * Real.sin (g / 2)) ^ 2 := by
    have h1 : Real.cos m ^ 2 = 1 - Real.sin m ^ 2 := by linarith [Real.cos_sq_add_sin_sq m]
    have h2 : Real.sin g ^ 2 = 1 - Real.cos g ^ 2 := by linarith [Real.cos_sq_add_sin_sq g]
    rw [mul_pow, h2, h1, half]; ring
  refine (sq_eq_sq₀ (by positivity) (by positivity)).mp ?_
  rw [mul_pow, mul_pow, steady, rest, Real.cos_sq_arctan, Real.cos_sq_arctan]
  generalize Real.sin m ^ 2 * Real.sin g = N at *
  generalize 1 - Real.sin m ^ 2 * Real.cos g = D at *
  generalize 2 * Real.sin m * Real.sin (g / 2) = S at *
  generalize Real.cos m ^ 2 = C at *
  have q1 : 0 < D ^ 2 + N ^ 2 := by positivity
  have q2 : 0 < C ^ 2 + S ^ 2 := by positivity
  have e1 : 1 + (N / D) ^ 2 = (D ^ 2 + N ^ 2) / D ^ 2 := by field_simp
  have e2 : 1 + (S / C) ^ 2 = (C ^ 2 + S ^ 2) / C ^ 2 := by field_simp
  rw [e1, e2, one_div_div, one_div_div, key]; ring

theorem the_rest_is_a_rest {m g : ℝ} (m0 : 0 < m) (m1 : m < Real.pi / 2) (g0 : 0 < g) (g1 : g ≤ Real.pi) : 0 < rest m g ∧ rest m g < Real.pi / 2 := by
  have cm : 0 < Real.cos m := Real.cos_pos_of_mem_Ioo ⟨by linarith, m1⟩
  have sm : 0 < Real.sin m := Real.sin_pos_of_pos_of_lt_pi m0 (by linarith)
  have sg : 0 < Real.sin (g / 2) := Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
  exact ⟨Real.arctan_pos.mpr (by positivity), Real.arctan_lt_pi_div_two _⟩

/-- **The pair is one body.** Its turn in a tick is the turn of one body with a rest of its own, by the law of one body alone, less what is the same at every tick. -/
theorem the_pair_is_one_body {m g K W : ℝ} (m0 : 0 < m) (m1 : m < Real.pi / 2) (W0 : 0 < W) (Wg : W < g) (g1 : g ≤ Real.pi) (law : Real.cos W = Real.cos m ^ 2 * Real.cos K + Real.sin m ^ 2 * Real.cos (W - g)) : W = turn (rest m g) K - steady m g := by
  have pi := Real.pi_pos
  have cm : 0 < Real.cos m := Real.cos_pos_of_mem_Ioo ⟨by linarith, m1⟩
  have sm : 0 < Real.sin m := Real.sin_pos_of_pos_of_lt_pi m0 (by linarith)
  have D := (pow_pos cm 2).trans_le (never_empty cm g)
  have sg : 0 ≤ Real.sin g := Real.sin_nonneg_of_nonneg_of_le_pi (W0.trans Wg).le g1
  have φ0 : 0 ≤ steady m g := Real.arctan_nonneg.mpr (by positivity)
  have φ1 : steady m g < Real.pi / 2 := Real.arctan_lt_pi_div_two _
  have cφ : 0 < Real.cos (steady m g) := Real.cos_arctan_pos _
  have sφ : Real.sin (steady m g) * (1 - Real.sin m ^ 2 * Real.cos g) = Real.cos (steady m g) * (Real.sin m ^ 2 * Real.sin g) := by
    have h := Real.tan_arctan (Real.sin m ^ 2 * Real.sin g / (1 - Real.sin m ^ 2 * Real.cos g))
    rw [← steady, Real.tan_eq_sin_div_cos, div_eq_div_iff cφ.ne' D.ne'] at h; linarith
  have fits : Real.cos (W + steady m g) = Real.cos (rest m g) * Real.cos K := by
    refine mul_right_cancel₀ D.ne' ?_
    have o := one_turn_for_both (g := g) cm
    rw [Real.cos_sub] at law
    rw [Real.cos_add]
    linear_combination Real.cos (steady m g) * law - Real.sin W * sφ + Real.cos K * o
  have up : 0 < Real.sin (W + steady m g) := by
    refine pos_of_mul_pos_left (b := 1 - Real.sin m ^ 2 * Real.cos g) ?_ D.le
    have e : Real.sin (W + steady m g) * (1 - Real.sin m ^ 2 * Real.cos g) = Real.cos (steady m g) * (Real.sin W + Real.sin m ^ 2 * Real.sin (g - W)) := by
      rw [Real.sin_add, Real.sin_sub]; linear_combination Real.cos W * sφ
    rw [e]
    have h1 : 0 < Real.sin W := Real.sin_pos_of_pos_of_lt_pi W0 (by linarith)
    have h2 : 0 < Real.sin (g - W) := Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
    positivity
  have lt : W + steady m g ≤ Real.pi := by
    by_contra h; push Not at h
    have : Real.sin (W + steady m g) < 0 := by
      rw [show W + steady m g = (W + steady m g - Real.pi) + Real.pi by ring, Real.sin_add_pi, neg_lt_zero]
      exact Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith)
    linarith
  rw [turn, ← fits, Real.arccos_cos (by linarith) lt]; ring

/-- A pair on its way: if the meeting turns enough for its way, it holds, and goes as one body. At rest any meeting is enough. -/
theorem a_pair_on_its_way {m g K : ℝ} (m0 : 0 < m) (m1 : m < Real.pi / 2) (g0 : 0 < g) (g1 : g ≤ Real.pi) (enough : Real.cos g < Real.sin m ^ 2 + Real.cos m ^ 2 * Real.cos K) :
    Holds m g K (turn (rest m g) K - steady m g) := by
  have sm : 0 < Real.sin m := Real.sin_pos_of_pos_of_lt_pi m0 (by linarith)
  obtain ⟨W, h0, h1, h⟩ := there_is_a_turn (K := K) g0 (not_all_the_way sm.ne' g0 g1) (by rw [sub_self, Real.cos_zero]; linarith)
  rw [← the_pair_is_one_body m0 m1 h0 h1 g1 h]; exact they_hold sm.ne' h0 h1 g1 h

theorem at_rest {m : ℝ} (m0 : 0 ≤ m) (m1 : m ≤ Real.pi) : turn m 0 = m := by rw [turn, Real.cos_zero, mul_one, Real.arccos_cos m0 m1]

theorem what_it_weighs {m g : ℝ} (m0 : 0 < m) (m1 : m < Real.pi / 2) (g0 : 0 < g) (g1 : g ≤ Real.pi) : 0 < rest m g - steady m g ∧ rest m g - steady m g < 2 * m ∧ Holds m g 0 (rest m g - steady m g) := by
  obtain ⟨W, h0, h2, h1, h, e⟩ := lighter_than_its_parts m0 m1 g0 g1
  have r := the_rest_is_a_rest m0 m1 g0 g1
  have := the_pair_is_one_body m0 m1 h0 h1 g1 e
  rw [at_rest r.1.le (by linarith [Real.pi_pos])] at this
  rw [← this]; exact ⟨h0, h2, h⟩

/-- Two bodies that are not held turn at least as much as both at rest, whatever their ways. So a held pair at rest has less than any two such bodies that go apart, and cannot come apart into them by itself. -/
theorem apart_they_turn_more {m : ℝ} (m0 : 0 < m) (m1 : m < Real.pi / 2) (k k' : ℝ) : 2 * m ≤ turn m k + turn m k' := by
  have cm : 0 < Real.cos m := Real.cos_pos_of_mem_Ioo ⟨by linarith, m1⟩
  have h : ∀ k, m ≤ turn m k := fun k => by
    calc m = Real.arccos (Real.cos m) := (Real.arccos_cos m0.le (by linarith [Real.pi_pos])).symm
      _ ≤ turn m k := Real.arccos_le_arccos (mul_le_of_le_one_right cm.le (Real.cos_le_one k))
  linarith [h k, h k']

/-- The wave of a body can also turn back instead of on. One of each kind, with ways that make up for each other, turn nothing together. So a held pair at rest has less than two that both turn on, and more than one of each. With a small turn at the meeting it is mostly one of each. -/
theorem one_of_each_turns_nothing (m k : ℝ) : turn m k - turn m (-k) = 0 := by rw [turn, turn, Real.cos_neg, sub_self]

/-- What is the same at every tick is small. -/
theorem steady_is_small {m g : ℝ} (m0 : 0 < m) (m1 : m < Real.pi / 2) (g0 : 0 < g) (g1 : g ≤ Real.pi) : 0 ≤ steady m g ∧ steady m g ≤ Real.tan m ^ 2 := by
  have cm : 0 < Real.cos m := Real.cos_pos_of_mem_Ioo ⟨by linarith, m1⟩
  have D := (pow_pos cm 2).trans_le (never_empty cm g)
  have sg : 0 ≤ Real.sin g := Real.sin_nonneg_of_nonneg_of_le_pi g0.le g1
  have x0 : 0 ≤ Real.sin m ^ 2 * Real.sin g / (1 - Real.sin m ^ 2 * Real.cos g) := by positivity
  refine ⟨Real.arctan_nonneg.mpr x0, ?_⟩
  have a : steady m g ≤ Real.sin m ^ 2 * Real.sin g / (1 - Real.sin m ^ 2 * Real.cos g) := by
    have := Real.le_tan (Real.arctan_nonneg.mpr x0) (Real.arctan_lt_pi_div_two _)
    rwa [Real.tan_arctan] at this
  refine a.trans ?_
  rw [Real.tan_eq_sin_div_cos, div_pow]
  exact div_le_div₀ (sq_nonneg _) (mul_le_of_le_one_right (sq_nonneg _) (Real.sin_le_one g)) (pow_pos cm 2) (never_empty cm g)

/-- **The pair keeps its own time.** Its turn along its own way is that of a body at rest, slowed as for one body, less what is the same at every tick. The pair is never as fast as light. -/
theorem the_pair_keeps_its_own_time {m g K : ℝ} (m0 : 0 < m) (m1 : m < Real.pi / 2) (g0 : 0 < g) (g1 : g ≤ Real.pi) (k0 : 0 ≤ K) (k1 : K ≤ 1) (small : turn (rest m g) K ≤ 1) :
    HasDerivAt (fun K => turn (rest m g) K - steady m g) (speed (rest m g) K) K ∧ speed (rest m g) K ^ 2 < 1 ∧ |((turn (rest m g) K - steady m g) - K * speed (rest m g) K) - (rest m g * √(1 - speed (rest m g) K ^ 2) - steady m g)| ≤ 3 * turn (rest m g) K ^ 3 := by
  have r := the_rest_is_a_rest m0 m1 g0 g1
  have sr : 0 < Real.sin (rest m g) := Real.sin_pos_of_pos_of_lt_pi r.1 (by linarith [Real.pi_pos])
  have r1 : rest m g ≤ 1 := by
    refine le_trans ?_ small
    have cr : 0 < Real.cos (rest m g) := Real.cos_pos_of_mem_Ioo ⟨by linarith [r.1, Real.pi_pos], r.2⟩
    calc rest m g = Real.arccos (Real.cos (rest m g)) := (Real.arccos_cos r.1.le (by linarith [r.2, Real.pi_pos])).symm
      _ ≤ turn (rest m g) K := Real.arccos_le_arccos (mul_le_of_le_one_right cr.le (Real.cos_le_one K))
  refine ⟨(speed_is_its_speed sr K).sub_const _, (what_is_exact sr K).1, ?_⟩
  have := its_own_clock_goes_slow r.1 k0 k1 small r1
  convert this using 2; ring
/-! ## What holds them -/

/-- The meeting by itself: each is here or not, and if both are here it turns by `g`. -/
noncomputable def meeting (g : ℝ) : Matrix (Fin 2 × Fin 2) (Fin 2 × Fin 2) ℂ := diagonal fun p => if p.1 = 1 ∧ p.2 = 1 then Complex.exp (g * Complex.I) else 1

theorem a_meeting_loses_nothing (g : ℝ) : meeting g ∈ unitaryGroup (Fin 2 × Fin 2) ℂ := by
  rw [mem_unitaryGroup_iff, meeting, star_eq_conjTranspose, diagonal_conjTranspose, diagonal_mul_diagonal, ← diagonal_one]
  congr 1; funext p
  by_cases h : p.1 = 1 ∧ p.2 = 1
  · simp only [Pi.star_apply, h, and_self, ite_true, Complex.star_def, ← Complex.exp_conj, map_mul, Complex.conj_ofReal, Complex.conj_I, mul_neg, ← Complex.exp_add, add_neg_cancel, Complex.exp_zero]
  · simp [h]

/-- How strongly a meeting lets each disturb the other. -/
theorem how_a_meeting_disturbs (g : ℝ) : I_disturb_you (meeting g) = 16 * Real.sin (g / 2) ^ 2 := by
  have half : Real.cos g = 1 - 2 * Real.sin (g / 2) ^ 2 := by
    have h1 := Real.cos_sq_add_sin_sq (g / 2)
    have h2 := Real.cos_two_mul (g / 2)
    rw [mul_div_cancel₀ g two_ne_zero] at h2; rw [h2]; linarith
  have a1 : ‖1 + Complex.exp (g * Complex.I)‖ ^ 2 = 2 + 2 * Real.cos g := by
    rw [← Complex.normSq_eq_norm_sq, Complex.normSq_add, Complex.normSq_one, Complex.normSq_eq_norm_sq, Complex.norm_exp_ofReal_mul_I, one_mul, Complex.conj_re, Complex.exp_ofReal_mul_I_re]; ring
  have a2 : ‖1 + star (Complex.exp (g * Complex.I))‖ ^ 2 = 2 + 2 * Real.cos g := by
    rw [← a1, ← norm_star, star_add, star_star, star_one]
  have a3 : star (Complex.exp (g * Complex.I)) * Complex.exp (g * Complex.I) = 1 := by
    rw [Complex.star_def, Complex.conj_mul', Complex.norm_exp_ofReal_mul_I]; simp
  have w : weight ((laid (meeting g))ᴴ * laid (meeting g)) = 12 + 4 * Real.cos g := by
    have e : ∀ x y : Fin 2 × Fin 2, ((laid (meeting g))ᴴ * laid (meeting g)) x y = if x.1 = x.2 ∧ y.1 = y.2 then (1 + (if x.1 = 1 then star (Complex.exp (g * Complex.I)) else 1) * (if y.1 = 1 then Complex.exp (g * Complex.I) else 1)) else 0 := fun x y => by
      obtain ⟨a, b⟩ := x; obtain ⟨c, d⟩ := y
      rw [Matrix.mul_apply, Fintype.sum_prod_type]
      simp only [Fin.sum_univ_two, conjTranspose_apply, laid, meeting, of_apply, diagonal_apply]
      fin_cases a <;> fin_cases b <;> fin_cases c <;> fin_cases d <;> simp
    simp only [weight, Fintype.sum_prod_type, Fin.sum_univ_two, e]
    simp only [zero_ne_one, one_ne_zero, and_true, and_false, false_and, and_self, ite_true, ite_false, mul_one, one_mul, a1, a2, a3, norm_zero]
    norm_num; ring
  rw [how_strongly (a_meeting_loses_nothing g), w, half]; norm_num [Fintype.card_fin]; ring

/-- **What a pair turns at rest is told by how strongly the meeting lets each disturb the other.** -/
theorem what_holds_them {m : ℝ} (hm : Real.cos m ≠ 0) (g : ℝ) : 4 * Real.cos m ^ 4 * Real.tan (rest m g) ^ 2 = Real.sin m ^ 2 * I_disturb_you (meeting g) := by
  rw [how_a_meeting_disturbs, rest, Real.tan_arctan]; field_simp; ring

end Pair

end InsideKernel.TwoBodies