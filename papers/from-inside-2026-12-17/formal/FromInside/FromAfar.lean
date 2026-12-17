import FromInside.TwoBodies

/-!
# From afar

Two bodies that never meet act on each other only by what goes to and fro between them. The pull counts the ways from the one to the other. It is mutual, it draws alike bodies together, it holds a large one the more the larger it is, and if what goes to and fro does not fade, what goes out is the same through every edge. At the end stand the small things that were left open before.
-/

open Matrix
open scoped ComplexOrder Kronecker

namespace InsideKernel.FromAfar

open SeeingAlike AllRound TwoBodies Reconstruction

/-! ## What goes between -/

section OnItsWay

variable {A : Type*} [Ring A] [StarRing A]

/-- **One passing goes one way.** Something meets me, and then you. What you ask before cannot be told from what I ask after: you have not disturbed me yet. -/
theorem you_have_not_disturbed_me_yet {first second a b : A} (h2 : star second * second = 1) (ha : Commute a second) (hb1 : Commute b first) (hb2 : Commute b (star first)) (hab : Commute a b) :
    Commute (star (second * first) * a * (second * first)) b := by
  have e : star (second * first) * a * (second * first) = star first * a * first := by
    calc star (second * first) * a * (second * first) = star first * (star second * (a * second)) * first := by simp only [star_mul, mul_assoc]
      _ = star first * a * first := by rw [ha.eq, ← mul_assoc (star second), h2, one_mul]
  rw [e]; exact ((hb2.symm.mul_left hab).mul_left hb1.symm)

/-- The same for what I ask of myself and what you ask of yourself. -/
theorem not_yet {α β : Type*} [Fintype α] [DecidableEq α] [Fintype β] [DecidableEq β] {first second : Matrix (α × β) (α × β) ℂ} (h2 : star second * second = 1)
    (ha : ∀ a : Matrix α α ℂ, Commute (mine a) second) (hb : ∀ b : Matrix β β ℂ, Commute (yours b) first) (a : Matrix α α ℂ) (b : Matrix β β ℂ) : Commute (star (second * first) * mine a * (second * first)) (yours b) := by
  refine you_have_not_disturbed_me_yet h2 (ha a) (hb b) ?_ ?_
  · have := (hb bᴴ).star_star
    rwa [show star (yours bᴴ : Matrix (α × β) (α × β) ℂ) = yours b by rw [yours, yours, star_eq_conjTranspose, conjTranspose_kronecker, conjTranspose_one, conjTranspose_conjTranspose]] at this
  · change mine a * yours b = yours b * mine a
    rw [mine, yours, ← mul_kronecker_mul, ← mul_kronecker_mul, Matrix.one_mul, Matrix.mul_one, Matrix.one_mul, Matrix.mul_one]

end OnItsWay

/-! ## The pull -/

section Pull

variable {V : Type*} [Fintype V] [DecidableEq V]

/-- What holds the messenger down: `d` at every place, less the links along which it goes. -/
def down (d : ℝ) (A : Matrix V V ℝ) : Matrix V V ℝ := d • 1 - A

/-- What it costs to have the messenger as `φ` while the bodies `J` push it. -/
noncomputable def cost (D : Matrix V V ℝ) (J φ : V → ℝ) : ℝ := φ ⬝ᵥ D *ᵥ φ / 2 - J ⬝ᵥ φ

/-- The least that it can cost. -/
noncomputable def least (G : Matrix V V ℝ) (J : V → ℝ) : ℝ := -(J ⬝ᵥ G *ᵥ J) / 2

/-- How the one draws the other. -/
def pull (G : Matrix V V ℝ) (J K : V → ℝ) : ℝ := J ⬝ᵥ G *ᵥ K

theorem both_ways {M : Matrix V V ℝ} (h : Mᵀ = M) (x y : V → ℝ) : x ⬝ᵥ M *ᵥ y = y ⬝ᵥ M *ᵥ x := by
  rw [dotProduct_mulVec, ← mulVec_transpose, h, dotProduct_comm]

theorem undone_alike {D G : Matrix V V ℝ} (hD : Dᵀ = D) (hG : D * G = 1) : Gᵀ = G := by
  have h1 : G * D = 1 := mul_eq_one_comm.mp hG
  have h2 : Gᵀ * D = 1 := by rw [← hD, ← transpose_mul, hG, transpose_one]
  calc Gᵀ = Gᵀ * (D * G) := by rw [hG, mul_one]
    _ = G := by rw [← mul_assoc, h2, one_mul]

/-- **The least cost.** Nothing that the messenger may do costs less, and what `G` makes of the bodies costs just that. -/
theorem the_least_it_can_cost {D G : Matrix V V ℝ} (hD : Dᵀ = D) (hG : D * G = 1) (pos : ∀ x, 0 ≤ x ⬝ᵥ D *ᵥ x) (J φ : V → ℝ) : least G J ≤ cost D J φ ∧ cost D J (G *ᵥ J) = least G J := by
  have back : D *ᵥ (G *ᵥ J) = J := by rw [mulVec_mulVec, hG, one_mulVec]
  have e : cost D J (G *ᵥ J) = least G J := by rw [cost, least, back, dotProduct_comm (G *ᵥ J)]; ring
  refine ⟨?_, e⟩
  have h := pos (φ - G *ᵥ J)
  rw [mulVec_sub, dotProduct_sub, sub_dotProduct, sub_dotProduct, back, both_ways hD (G *ᵥ J) φ, back] at h
  rw [least, cost, dotProduct_comm J φ, dotProduct_comm J (G *ᵥ J)]; rw [dotProduct_comm (G *ᵥ J) J] at h; rw [dotProduct_comm (G *ᵥ J) J]; linarith

/-- **As I draw you, so you draw me.** -/
theorem the_pull_is_mutual {G : Matrix V V ℝ} (hG : Gᵀ = G) (J K : V → ℝ) : pull G J K = pull G K J := both_ways hG J K

/-- Together they cost less than apart, by just the pull. -/
theorem what_they_save {G : Matrix V V ℝ} (hG : Gᵀ = G) (J K : V → ℝ) : least G (J + K) = least G J + least G K - pull G J K := by
  rw [least, least, least, pull, mulVec_add, dotProduct_add, add_dotProduct, add_dotProduct, both_ways hG K J]; ring

/-- If the one pushes against the other, the pull is a push. -/
theorem opposites_push {G : Matrix V V ℝ} (hG : Gᵀ = G) (J K : V → ℝ) : least G (J - K) = least G J + least G K + pull G J K := by
  rw [sub_eq_add_neg, what_they_save hG]; simp only [least, pull, mulVec_neg, dotProduct_neg, neg_dotProduct, neg_neg]; ring

/-- **The pull counts the ways.** Up to any number of steps it is the ways from place to place, each step for `1 / d`, and what is still under way. -/
theorem the_pull_counts_the_ways {d : ℝ} (hd : d ≠ 0) {A G : Matrix V V ℝ} (hG : down d A * G = 1) (N : ℕ) : G = ∑ n ∈ Finset.range N, (d⁻¹) ^ (n + 1) • A ^ n + (d⁻¹) ^ N • (A ^ N * G) := by
  have one : G = d⁻¹ • (1 + A * G) := by
    have : d • G - A * G = 1 := by rw [← hG, down, sub_mul, smul_mul_assoc, one_mul]
    rw [← this, sub_add_cancel, smul_smul, inv_mul_cancel₀ hd, one_smul]
  induction N with
  | zero => simp
  | succ N ih =>
    rw [Finset.sum_range_succ, add_assoc]
    have : (d⁻¹) ^ N • (A ^ N * G) = (d⁻¹) ^ (N + 1) • A ^ N + (d⁻¹) ^ (N + 1) • (A ^ (N + 1) * G) := by
      conv_lhs => rw [one]
      rw [mul_smul_comm, mul_add, mul_one, smul_smul, ← pow_succ, smul_add, ← mul_assoc, ← pow_succ]
    rw [← this]; exact ih

/-- Where nothing pushes down, nothing lies below. -/
theorem nothing_lies_below {d r : ℝ} {A : Matrix V V ℝ} (hA : ∀ x y, 0 ≤ A x y) (hr : ∀ x, ∑ y, A x y ≤ r) (hd : r < d) {φ : V → ℝ} (h : ∀ x, 0 ≤ (down d A *ᵥ φ) x) (x : V) : 0 ≤ φ x := by
  haveI : Nonempty V := ⟨x⟩
  obtain ⟨z, hz⟩ := Finite.exists_min φ
  refine le_trans ?_ (hz x)
  by_contra neg; push Not at neg
  have e : (down d A *ᵥ φ) z = d * φ z - ∑ y, A z y * φ y := by
    rw [down, sub_mulVec, smul_mulVec, one_mulVec]; rfl
  have s : (∑ y, A z y) * φ z ≤ ∑ y, A z y * φ y := by rw [Finset.sum_mul]; exact Finset.sum_le_sum fun y _ => mul_le_mul_of_nonneg_left (hz y) (hA z y)
  have := h z
  rw [e] at this
  nlinarith [mul_le_mul_of_nonpos_right (hr z) neg.le]

/-- **Alike bodies draw each other**, wherever they are. It is never a push. -/
theorem alike_draw_each_other {d r : ℝ} {A G : Matrix V V ℝ} (hA : ∀ x y, 0 ≤ A x y) (hr : ∀ x, ∑ y, A x y ≤ r) (hd : r < d) (hG : down d A * G = 1) : (∀ x y, 0 ≤ G x y) ∧ ∀ J K : V → ℝ, (∀ x, 0 ≤ J x) → (∀ x, 0 ≤ K x) → 0 ≤ pull G J K := by
  have g : ∀ x y, 0 ≤ G x y := fun x y => nothing_lies_below (φ := fun x => G x y) hA hr hd (fun z => by
    have : (down d A *ᵥ fun x => G x y) z = (1 : Matrix V V ℝ) z y := by rw [← hG]; rfl
    rw [this, Matrix.one_apply]; split_ifs <;> norm_num) x
  exact ⟨g, fun J K hJ hK => Finset.sum_nonneg fun x _ => mul_nonneg (hJ x) (Finset.sum_nonneg fun y _ => mul_nonneg (g x y) (hK y))⟩

/-- From anywhere, all pulls together are no more than `1 / (d - r)`. -/
theorem all_of_the_pull {d r : ℝ} {A G : Matrix V V ℝ} (hA : ∀ x y, 0 ≤ A x y) (hr : ∀ x, ∑ y, A x y ≤ r) (hd : r < d) (hG : down d A * G = 1) (x : V) : ∑ y, G x y ≤ 1 / (d - r) := by
  have h := nothing_lies_below (φ := fun x => 1 / (d - r) - ∑ y, G x y) hA hr hd (fun z => ?_) x
  · linarith
  · have e : (down d A *ᵥ fun x => 1 / (d - r) - ∑ y, G x y) z = (d - ∑ y, A z y) * (1 / (d - r)) - 1 := by
      have one : (down d A *ᵥ (G *ᵥ fun _ => 1)) z = 1 := by rw [mulVec_mulVec, hG, one_mulVec]
      have two : (down d A *ᵥ fun _ => 1 / (d - r)) z = (d - ∑ y, A z y) * (1 / (d - r)) := by
        rw [down, sub_mulVec, smul_mulVec, one_mulVec, Pi.sub_apply, Pi.smul_apply, smul_eq_mul, mulVec, dotProduct, ← Finset.sum_mul, sub_mul]
      have f : (fun x => 1 / (d - r) - ∑ y, G x y) = (fun _ => 1 / (d - r)) - G *ᵥ fun _ => 1 := by funext x; simp [mulVec, dotProduct]
      rw [f, mulVec_sub, Pi.sub_apply, one, two]
    rw [e, sub_nonneg, mul_one_div, le_div_iff₀ (by linarith)]; linarith [hr z]

theorem steps_at_most {r : ℝ} {A : Matrix V V ℝ} (hA : ∀ x y, 0 ≤ A x y) (r0 : 0 ≤ r) (hr : ∀ x, ∑ y, A x y ≤ r) (N : ℕ) : (∀ x y, 0 ≤ (A ^ N) x y) ∧ ∀ x, ∑ y, (A ^ N) x y ≤ r ^ N := by
  induction N with
  | zero => exact ⟨fun x y => by rw [pow_zero, Matrix.one_apply]; split_ifs <;> norm_num, fun x => by simp [Matrix.one_apply]⟩
  | succ N ih =>
    refine ⟨fun x y => by rw [pow_succ, Matrix.mul_apply]; exact Finset.sum_nonneg fun z _ => mul_nonneg (ih.1 x z) (hA z y), fun x => ?_⟩
    simp only [pow_succ, Matrix.mul_apply]
    rw [Finset.sum_comm]
    calc ∑ z, ∑ y, (A ^ N) x z * A z y = ∑ z, (A ^ N) x z * ∑ y, A z y := Finset.sum_congr rfl fun z _ => (Finset.mul_sum _ _ _).symm
      _ ≤ ∑ z, (A ^ N) x z * r := Finset.sum_le_sum fun z _ => mul_le_mul_of_nonneg_left (hr z) (ih.1 x z)
      _ ≤ r ^ N * r := by rw [← Finset.sum_mul]; exact mul_le_mul_of_nonneg_right (ih.2 x) r0

/-- **The farther, the less.** If no way from me to you has fewer than `N` steps, the pull is smaller than `(r / d) ^ N / (d - r)`. Far is counted in steps, and in nothing else. -/
theorem the_farther_the_less {d r : ℝ} {A G : Matrix V V ℝ} (hA : ∀ x y, 0 ≤ A x y) (r0 : 0 ≤ r) (hr : ∀ x, ∑ y, A x y ≤ r) (hd : r < d) (hG : down d A * G = 1) {x y : V} {N : ℕ} (far : ∀ n < N, (A ^ n) x y = 0) : G x y ≤ (r / d) ^ N * (1 / (d - r)) := by
  have d0 : 0 < d := r0.trans_lt hd
  have g := (alike_draw_each_other hA hr hd hG).1
  have s := steps_at_most hA r0 hr N
  have e : G x y = (d⁻¹) ^ N * ∑ z, (A ^ N) x z * G z y := by
    conv_lhs => rw [the_pull_counts_the_ways d0.ne' hG N]
    rw [Matrix.add_apply, Matrix.sum_apply, Finset.sum_eq_zero fun n hn => by rw [Matrix.smul_apply, far n (Finset.mem_range.mp hn), smul_zero], zero_add, Matrix.smul_apply, Matrix.mul_apply, smul_eq_mul]
  have one : ∀ z, G z y ≤ 1 / (d - r) := fun z => (Finset.single_le_sum (f := fun y => G z y) (fun y _ => g z y) (Finset.mem_univ y)).trans (all_of_the_pull hA hr hd hG z)
  have p : 0 ≤ 1 / (d - r) := by have := sub_pos.mpr hd; positivity
  rw [e, div_pow, div_eq_inv_mul, ← inv_pow, mul_assoc]
  refine mul_le_mul_of_nonneg_left ?_ (by positivity)
  calc ∑ z, (A ^ N) x z * G z y ≤ ∑ z, (A ^ N) x z * (1 / (d - r)) := Finset.sum_le_sum fun z _ => mul_le_mul_of_nonneg_left (one z) (s.1 x z)
    _ ≤ r ^ N * (1 / (d - r)) := by rw [← Finset.sum_mul]; exact mul_le_mul_of_nonneg_right (s.2 x) p

/-- **What holds a large one together.** Any number of alike bodies: all of them together cost less than each for itself, by the pull of every one on every other. -/
theorem what_holds_a_large_one {ι : Type*} [Fintype ι] [DecidableEq ι] (G : Matrix V V ℝ) (J : ι → V → ℝ) : least G (∑ i, J i) = ∑ i, least G (J i) - (∑ i, ∑ j ∈ Finset.univ.erase i, pull G (J i) (J j)) / 2 := by
  have e : (∑ i, J i) ⬝ᵥ G *ᵥ ∑ i, J i = ∑ i, ∑ j, pull G (J i) (J j) := by
    rw [mulVec_sum, sum_dotProduct]; exact Finset.sum_congr rfl fun i _ => dotProduct_sum _ _ _
  rw [least, e]
  have s : ∀ i, ∑ j, pull G (J i) (J j) = pull G (J i) (J i) + ∑ j ∈ Finset.univ.erase i, pull G (J i) (J j) := fun i => (Finset.add_sum_erase _ _ (Finset.mem_univ i)).symm
  rw [Finset.sum_congr rfl fun i _ => s i, Finset.sum_add_distrib]; simp only [least, ← Finset.sum_div, Finset.sum_neg_distrib, pull]; ring

/-- One more body never loosens it. -/
theorem one_more_holds_better {d r : ℝ} {A G : Matrix V V ℝ} (hA : ∀ x y, 0 ≤ A x y) (hr : ∀ x, ∑ y, A x y ≤ r) (hd : r < d) (sym : Aᵀ = A) (hG : down d A * G = 1) {J K : V → ℝ} (hJ : ∀ x, 0 ≤ J x) (hK : ∀ x, 0 ≤ K x) : least G (J + K) ≤ least G J + least G K := by
  have D : (down d A)ᵀ = down d A := by rw [down, transpose_sub, transpose_smul, transpose_one, sym]
  rw [what_they_save (undone_alike D hG)]; linarith [(alike_draw_each_other hA hr hd hG).2 J K hJ hK]

/-! ## What a messenger keeps obeys the law -/

/-- **The pull is what is left over** when the echoes of two pushes are told together. -/
theorem the_pull_is_what_is_left_over {G : Matrix V V ℝ} (hG : Gᵀ = G) (J K : V → ℝ) : Real.exp (least G (J + K)) = Real.exp (least G J) * Real.exp (least G K) * Real.exp (-pull G J K) := by
  rw [what_they_save hG, ← Real.exp_add, ← Real.exp_add]; congr 1

theorem no_pull_below_nothing {D G : Matrix V V ℝ} (hD : Dᵀ = D) (hG : D * G = 1) (pos : ∀ x, 0 ≤ x ⬝ᵥ D *ᵥ x) (x : V → ℝ) : 0 ≤ pull G x x := by
  have := pos (G *ᵥ x)
  rwa [mulVec_mulVec, hG, one_mulVec, dotProduct_comm] at this

theorem sums_of_powers {n : ℕ} {P : Matrix (Fin n) (Fin n) ℂ} (hP : P.PosSemidef) : (of fun i j => Complex.exp (P i j)).PosSemidef := by
  have pow : ∀ N : ℕ, (of fun i j => P i j ^ N : Matrix (Fin n) (Fin n) ℂ).PosSemidef := fun N => by
    induction N with
    | zero =>
      have := posSemidef_vecMulVec_self_star (fun _ : Fin n => (1 : ℂ))
      convert this using 1; ext i j; simp [vecMulVec_apply]
    | succ N ih =>
      have := ih.hadamard hP
      convert this using 1; ext i j; rw [of_apply, hadamard_apply, of_apply, pow_succ]
  refine PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun x => ?_
  · ext i j
    have := congrFun (congrFun hP.isHermitian i) j
    rw [conjTranspose_apply] at this ⊢
    rw [of_apply, of_apply, ← this, Complex.star_def, ← Complex.exp_conj]
  · have s : ∀ i j, HasSum (fun N : ℕ => P i j ^ N / (N.factorial : ℂ)) (Complex.exp (P i j)) := fun i j => by
      rw [Complex.exp_eq_exp_ℂ]; exact NormedSpace.expSeries_div_hasSum_exp (P i j)
    have all : HasSum (fun N : ℕ => ∑ i, star (x i) * ∑ j, P i j ^ N / (N.factorial : ℂ) * x j) (∑ i, star (x i) * ∑ j, Complex.exp (P i j) * x j) :=
      hasSum_sum fun i _ => (hasSum_sum fun j _ => (s i j).mul_right (x j)).mul_left (star (x i))
    refine all.nonneg fun N => ?_
    have h := (pow N).dotProduct_mulVec_nonneg x
    have e : ∑ i, star (x i) * ∑ j, P i j ^ N / (N.factorial : ℂ) * x j = ((N.factorial : ℂ))⁻¹ * (star x ⬝ᵥ (of fun i j => P i j ^ N : Matrix (Fin n) (Fin n) ℂ) *ᵥ x) := by
      simp only [dotProduct, mulVec, of_apply, Pi.star_apply, Finset.mul_sum]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    rw [e]; exact mul_nonneg (by rw [← Complex.ofReal_natCast, ← Complex.ofReal_inv]; exact_mod_cast (by positivity : (0 : ℝ) ≤ ((N.factorial : ℝ))⁻¹)) h

/-- **What a messenger keeps of pushes obeys the law.** List any pushes. Push by one, take back by another, and note what comes home. No mixture of these is ever less than nothing. -/
theorem what_a_messenger_keeps {G : Matrix V V ℝ} (hG : Gᵀ = G) (pos : ∀ x, 0 ≤ pull G x x) {n : ℕ} (J : Fin n → V → ℝ) : (of fun i j => ((Real.exp (least G (J i - J j)) : ℝ) : ℂ)).PosSemidef := by
  have hP : (of fun i j => ((pull G (J i) (J j) : ℝ) : ℂ)).PosSemidef := by
    refine PosSemidef.of_dotProduct_mulVec_nonneg ?_ fun x => ?_
    · ext i j; rw [conjTranspose_apply, of_apply, of_apply, Complex.star_def, Complex.conj_ofReal, the_pull_is_mutual hG]
    · have bil : ∀ p q : Fin n → ℝ, ∑ i, ∑ j, p i * pull G (J i) (J j) * q j = pull G (∑ i, p i • J i) (∑ i, q i • J i) := fun p q => by
        rw [pull, mulVec_sum, sum_dotProduct]; refine Finset.sum_congr rfl fun i _ => ?_
        rw [dotProduct_sum]; refine Finset.sum_congr rfl fun j _ => ?_
        rw [mulVec_smul, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul, pull]; ring
      have e : star x ⬝ᵥ (of fun i j => ((pull G (J i) (J j) : ℝ) : ℂ)) *ᵥ x = ((pull G (∑ i, (x i).re • J i) (∑ i, (x i).re • J i) + pull G (∑ i, (x i).im • J i) (∑ i, (x i).im • J i) : ℝ) : ℂ) := by
        rw [← bil, ← bil]
        have cross : ∑ i, ∑ j, (x i).re * pull G (J i) (J j) * (x j).im = ∑ i, ∑ j, (x i).im * pull G (J i) (J j) * (x j).re := by
          rw [bil, bil, the_pull_is_mutual hG]
        have c : ∑ i, ∑ j, (((x i).re * pull G (J i) (J j) * (x j).im : ℝ) : ℂ) = ∑ i, ∑ j, (((x i).im * pull G (J i) (J j) * (x j).re : ℝ) : ℂ) := by simp only [← Complex.ofReal_sum]; rw [cross]
        have split : star x ⬝ᵥ (of fun i j => ((pull G (J i) (J j) : ℝ) : ℂ)) *ᵥ x = ∑ i, ∑ j, (((x i).re * pull G (J i) (J j) * (x j).re + (x i).im * pull G (J i) (J j) * (x j).im : ℝ) : ℂ) + Complex.I * (∑ i, ∑ j, (((x i).re * pull G (J i) (J j) * (x j).im : ℝ) : ℂ) - ∑ i, ∑ j, (((x i).im * pull G (J i) (J j) * (x j).re : ℝ) : ℂ)) := by
          simp only [dotProduct, mulVec, of_apply, Pi.star_apply, Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
          refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
          apply Complex.ext <;> simp <;> ring
        rw [split, c, sub_self, mul_zero, add_zero]; push_cast; simp only [Finset.sum_add_distrib]
      rw [e]; exact_mod_cast add_nonneg (pos _) (pos _)
  have h := (sums_of_powers hP).mul_mul_conjTranspose_same (diagonal fun i => ((Real.exp (least G (J i)) : ℝ) : ℂ))
  convert h using 1
  ext i j
  rw [diagonal_conjTranspose, mul_diagonal, diagonal_mul, of_apply, of_apply, opposites_push hG, Real.exp_add, Real.exp_add]
  simp only [Pi.star_apply, Complex.star_def, Complex.conj_ofReal, Complex.ofReal_mul, Complex.ofReal_exp, of_apply, ← Complex.exp_conj]; ring

/-- So it is one side of a whole that obeys the law for crowds of every size. -/
theorem a_messenger_is_part_of_a_lawful_whole {G : Matrix V V ℝ} (hG : Gᵀ = G) (pos : ∀ x, 0 ≤ pull G x x) {n : ℕ} (n0 : n ≠ 0) (J : Fin n → V → ℝ) : ∃ ψ : Matrix (Fin n) (Fin n) ℂ, ψ * ψᴴ = ((n : ℂ))⁻¹ • (of fun i j => ((Real.exp (least G (J i - J j)) : ℝ) : ℂ)) ∧ Law (fun a : Matrix (Fin n × Fin n) (Fin n × Fin n) ℂ => trace a) := by
  have h := (what_a_messenger_keeps hG pos J).smul (α := ℂ) (a := ((n : ℂ))⁻¹) (by rw [← Complex.ofReal_natCast, ← Complex.ofReal_inv]; exact_mod_cast (by positivity : (0 : ℝ) ≤ ((n : ℝ))⁻¹))
  obtain ⟨ψ, e, law, _⟩ := the_way_back h (by
    rw [trace_smul, trace]; simp [least, n0])
  exact ⟨ψ, e, law⟩

/-! ## Through every edge -/

/-- What goes out along the links of a place. -/
def goes_out (A : Matrix V V ℝ) (φ : V → ℝ) (x : V) : ℝ := ∑ y, A x y * (φ x - φ y)

/-- **What goes out is the same through every edge.** Take any part of the web. What its places give out is what crosses its edge, link by link, and nothing else. -/
theorem the_same_through_every_edge {A : Matrix V V ℝ} (sym : Aᵀ = A) (φ : V → ℝ) (S : Finset V) : ∑ x ∈ S, goes_out A φ x = ∑ x ∈ S, ∑ y ∈ Sᶜ, A x y * (φ x - φ y) := by
  have inner : ∑ x ∈ S, ∑ y ∈ S, A x y * (φ x - φ y) = 0 := by
    have swap : ∑ x ∈ S, ∑ y ∈ S, A x y * (φ x - φ y) = -∑ x ∈ S, ∑ y ∈ S, A x y * (φ x - φ y) := by
      conv_lhs => rw [Finset.sum_comm]
      rw [← Finset.sum_neg_distrib]; refine Finset.sum_congr rfl fun x _ => ?_
      rw [← Finset.sum_neg_distrib]; refine Finset.sum_congr rfl fun y _ => ?_
      rw [show A y x = A x y from congrFun (congrFun sym x) y]; ring
    linarith
  rw [← zero_add (∑ x ∈ S, ∑ y ∈ Sᶜ, _), ← inner, ← Finset.sum_add_distrib]
  exact Finset.sum_congr rfl fun x _ => (Finset.sum_add_sum_compl S _).symm

/-- A whole has no edge, so all that its places give out makes nothing. -/
theorem a_whole_gives_nothing_out {A : Matrix V V ℝ} (sym : Aᵀ = A) (φ : V → ℝ) : ∑ x, goes_out A φ x = 0 := by
  rw [the_same_through_every_edge sym φ Finset.univ, Finset.compl_univ]; simp

/-- If nothing holds the messenger down but its links, it does not fade, and what pushes it goes out. -/
theorem what_does_not_fade {A : Matrix V V ℝ} {d : ℝ} (even : ∀ x, ∑ y, A x y = d) (φ : V → ℝ) : down d A *ᵥ φ = goes_out A φ := by
  funext x
  have : (down d A *ᵥ φ) x = d * φ x - ∑ y, A x y * φ y := by rw [down, sub_mulVec, smul_mulVec, one_mulVec]; rfl
  rw [this, goes_out, ← even x, Finset.sum_mul, ← Finset.sum_sub_distrib]; exact Finset.sum_congr rfl fun y _ => by ring

/-- **Why the pull grows weak.** If it is alike on all links of an edge, then pull times links is what is inside. Twice as many links, half the pull on each. With three ways across, the links of an edge go by the square of how far it is. -/
theorem pull_times_links {A : Matrix V V ℝ} (sym : Aᵀ = A) (φ : V → ℝ) (S : Finset V) {p : ℝ} (alike : ∀ x ∈ S, ∀ y ∉ S, A x y ≠ 0 → φ x - φ y = p) : ∑ x ∈ S, goes_out A φ x = p * ∑ x ∈ S, ∑ y ∈ Sᶜ, A x y := by
  rw [the_same_through_every_edge sym, Finset.mul_sum]; refine Finset.sum_congr rfl fun x hx => ?_
  rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun y hy => ?_
  by_cases h : A x y = 0
  · rw [h]; ring
  · rw [alike x hx y (Finset.mem_compl.mp hy) h]; ring

/-- The links of a space of any shape: how many doors go from here to there. -/
def links {X K : Type*} [Fintype K] [DecidableEq X] (S : AnyShape.Shape X K) : Matrix X X ℝ := of fun x y => ((Finset.univ.filter fun k => (S.door (x, k)).1 = y).card : ℝ)

theorem no_way_so_short {X K : Type*} [Fintype X] [DecidableEq X] [Fintype K] [DecidableEq K] (S : AnyShape.Shape X K) (o : X) {y : X} {n : ℕ} (far : y ∉ AnyShape.near S o n) : (links S ^ n) o y = 0 := by
  induction n generalizing y with
  | zero => rw [pow_zero]; exact Matrix.one_apply_ne fun h => far (show y = o from h.symm)
  | succ n ih =>
    rw [pow_succ, Matrix.mul_apply]
    refine Finset.sum_eq_zero fun z _ => ?_
    by_cases hz : z ∈ AnyShape.near S o n
    · have : links S z y = 0 := by
        rw [links, of_apply, Nat.cast_eq_zero, Finset.card_eq_zero, Finset.filter_eq_empty_iff]
        intro k _ hk
        refine far (Or.inr ⟨(S.door (z, k)).2, ?_⟩)
        have : S.door (y, (S.door (z, k)).2) = (z, k) := by rw [← hk]; exact S.both_ways (z, k)
        rw [this]; exact hz
      rw [this, mul_zero]
    · rw [ih hz, zero_mul]

/-- **The pull goes by how far you are**, and by the same *far* as before: the one that can be read from when we begin to disturb each other. -/
theorem the_pull_goes_by_how_far_you_are {X K : Type*} [Fintype X] [DecidableEq X] [Fintype K] [DecidableEq K] (S : AnyShape.Shape X K) {d r : ℝ} (r0 : 0 ≤ r) (hr : ∀ x, ∑ y, links S x y ≤ r) (hd : r < d) {G : Matrix X X ℝ} (hG : down d (links S) * G = 1) {o y : X} {h : ℕ} (far : y ∉ AnyShape.near S o h) : G o y ≤ (r / d) ^ (h + 1) * (1 / (d - r)) :=
  the_farther_the_less (fun _ _ => Nat.cast_nonneg _) r0 hr hd hG fun n hn => no_way_so_short S o fun hy => far (AnyShape.near_mono S o (Nat.lt_succ_iff.mp hn) hy)

end Pull

/-! ## Small things that were left open -/

section Left

/-- The seven other kinds of slow waves are bodies of the same kind. Turn the way from door to door by half a round along some of the ways. If they are even in number, the wave turns just as before, and if odd, it turns back by as much as it turned on. -/
theorem the_doubles_are_alike {ι : Type*} [Fintype ι] [DecidableEq ι] (m : ℝ) (k : ι → ℝ) (S : Finset ι) : turnOf m (fun i => if i ∈ S then k i + Real.pi else k i) = if Even S.card then turnOf m k else Real.pi - turnOf m k := by
  have e : ∏ i, Real.cos (if i ∈ S then k i + Real.pi else k i) = (-1) ^ S.card * ∏ i, Real.cos (k i) := by
    have : ∀ i, Real.cos (if i ∈ S then k i + Real.pi else k i) = (if i ∈ S then -1 else 1) * Real.cos (k i) := fun i => by split_ifs <;> simp [Real.cos_add_pi]
    simp only [this, Finset.prod_mul_distrib, Finset.prod_ite_mem, Finset.univ_inter, Finset.prod_const]
  rw [turnOf, e]; split_ifs with h
  · rw [h.neg_one_pow, one_mul, turnOf]
  · rw [(Nat.not_even_iff_odd.mp h).neg_one_pow, turnOf, ← Real.arccos_neg]; congr 1; ring

/-- They go as fast, on or back. -/
theorem the_doubles_go_as_fast {ι : Type*} [Fintype ι] [DecidableEq ι] (m : ℝ) (k : ι → ℝ) (S : Finset ι) (i : ι) : speedOf m (fun i => if i ∈ S then k i + Real.pi else k i) i = if Even S.card then speedOf m k i else -speedOf m k i := by
  have t : Real.tan (if i ∈ S then k i + Real.pi else k i) = Real.tan (k i) := by split_ifs <;> simp [Real.tan_add_pi]
  rw [speedOf, the_doubles_are_alike, t]; split_ifs
  · rfl
  · rw [Real.tan_pi_sub, div_neg, speedOf]

/-- **When a pair on its way has a turn.** Exactly if the meeting turns enough for its way. -/
theorem just_enough {m g K : ℝ} (hm : Real.sin m ≠ 0) (g0 : 0 < g) (g1 : g ≤ Real.pi) : (∃ W, 0 < W ∧ W < g ∧ Real.cos W = Real.cos m ^ 2 * Real.cos K + Real.sin m ^ 2 * Real.cos (W - g)) ↔ Real.cos g < Real.sin m ^ 2 + Real.cos m ^ 2 * Real.cos K := by
  constructor
  · rintro ⟨W, W0, Wg, h⟩
    have c : Real.cos g < Real.cos W := Real.cos_lt_cos_of_nonneg_of_le_pi W0.le g1 Wg
    nlinarith [mul_le_mul_of_nonneg_left (Real.cos_le_one (W - g)) (sq_nonneg (Real.sin m))]
  · intro h; exact there_is_a_turn g0 (not_all_the_way hm g0 g1) (by rw [sub_self, Real.cos_zero]; linarith)

/-- **Nearly round is round enough.** Two who parted go their steady ways `a` and `b`. The one sends news at `T`. If light went exactly alike in all directions, it would come at `t`. It goes at some speed `s` between `1 - ε` and `1` the way it has to go. Then it comes no sooner, and later by no more than this. -/
theorem nearly_round_is_enough {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {a b : E} {T t t' s ε : ℝ} (hT : T ≤ t) (s0 : 1 - ε ≤ s) (s1 : s ≤ 1) (hb : ‖b‖ < 1 - ε) (exact_light : ‖t • b - T • a‖ = t - T) (real_light : ‖t' • b - T • a‖ = s * (t' - T)) (hT' : T ≤ t') :
    t ≤ t' ∧ t' - t ≤ ε * (t - T) / (1 - ε - ‖b‖) := by
  have up : ‖t' • b - T • a‖ ≤ ‖t • b - T • a‖ + |t' - t| * ‖b‖ := by
    have : t' • b - T • a = (t • b - T • a) + (t' - t) • b := by rw [sub_smul]; abel
    rw [this]; exact (norm_add_le _ _).trans (by rw [norm_smul, Real.norm_eq_abs])
  have down : ‖t • b - T • a‖ ≤ ‖t' • b - T • a‖ + |t' - t| * ‖b‖ := by
    have : t • b - T • a = (t' • b - T • a) - (t' - t) • b := by rw [sub_smul]; abel
    rw [this]; exact (norm_sub_le _ _).trans (by rw [norm_smul, Real.norm_eq_abs])
  have b0 := norm_nonneg b
  rw [exact_light, real_light] at up down
  have le : t ≤ t' := by
    by_contra h; push Not at h
    rw [abs_of_neg (by linarith)] at down
    nlinarith [mul_nonneg (sub_nonneg.mpr s1) (sub_nonneg.mpr hT'), mul_pos (sub_pos.mpr h) (by linarith [le_trans s0 s1] : 0 < 1 - ‖b‖)]
  refine ⟨le, ?_⟩
  rw [abs_of_nonneg (by linarith)] at up
  rw [le_div_iff₀ (by linarith)]
  nlinarith [mul_nonneg (sub_nonneg.mpr s0) (sub_nonneg.mpr hT')]

/-- News between two bodies in the web with three ways across: light goes there at its own speed, which is nearly the same all round, and so it comes nearly when it should. -/
theorem news_comes_nearly_when_it_should {κ : Fin 3 → ℝ} (h : Gentle 0 κ) {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {a b : E} {T t t' : ℝ} (hT : T ≤ t) (hb : ‖b‖ < 1 - Real.tan (turnOf 0 κ) ^ 2) (exact_light : ‖t • b - T • a‖ = t - T)
    (real_light : ‖t' • b - T • a‖ = √(∑ i, speedOf 0 κ i ^ 2) * (t' - T)) (hT' : T ≤ t') : t ≤ t' ∧ t' - t ≤ Real.tan (turnOf 0 κ) ^ 2 * (t - T) / (1 - Real.tan (turnOf 0 κ) ^ 2 - ‖b‖) := by
  obtain ⟨lo, hi⟩ := light_goes_nearly_alike h
  have n : 0 ≤ ∑ i, speedOf 0 κ i ^ 2 := Finset.sum_nonneg fun _ _ => sq_nonneg _
  exact nearly_round_is_enough hT (lo.trans (Real.le_sqrt_of_sq_le (by nlinarith))) (Real.sqrt_le_one.mpr hi) hb exact_light real_light hT'

end Left

end InsideKernel.FromAfar