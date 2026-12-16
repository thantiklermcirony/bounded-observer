import InsideKernel.Bets
import Mathlib.Analysis.Convex.Birkhoff
import Mathlib.MeasureTheory.Measure.Haar.Unique

/-!
# What is empty gives nothing

The law says: nothing is ever less than nothing, however many alike travellers go. What is *empty* can be told in the same words: nothing can be
won there, however many alike copies one takes.

Let a part weigh its things by `p`, and let a clock on the wall charge `c` for each of them. Then these say the same (`empty_gives_nothing`):

1. Nothing that can be done and undone, with however many alike copies, wins anything from the clock on the wall.
2. No exchange of things wins anything. So it is enough to try exchanges.
3. The part's own clock is the clock on the wall, at some pace, and never backwards.
4. The part is in heat balance.
5. The part is as unsure as it can be at that cost.

Nobody has to bet that there is such a thing. Nobody ever wins from their own clock (`nobody_wins_from_their_own_clock`), and for one observer
something is always empty (`something_is_empty`). The bet is about nature: that what is empty for one is empty for all, however they move.

* For whoever goes straight on, nothing is cut off. What is empty for them is a whole, and there the sentence says that steps turn one way only
  (`a_whole_gives_nothing_iff`). Then nobody overtakes a message, so all kinds of messages without mass go with one speed
  (`nobody_overtakes`, `one_cone_for_all`).
* For whoever stays at an edge or in a ball, it says that the clock on the wall is their own, at some pace, or stands still. From two places together nothing can be won either, so both
  have the same pace (`one_pace_for_all`).
* Counted in room, it says that the edge pays for what is inside, and that an empty ball is as unsure as its room allows (`the_edge_pays`,
  `nothing_to_win_is_at_rest`).

Many copies are needed. No fixed number of them is enough to find out (`no_fixed_crowd_is_enough`). That is as in the law.

Then there is the question why doubt sits on an edge. If it is finite, if it is the same for everyone who moves, and if a part that overlaps another
can be told as usual, then it has no other choice (`doubt_sits_on_the_edge`). And a ruler that adds along an edge and is the same all along it counts
what echoes count, up to one number (`one_ruler_on_an_edge`).

The last bet about gravity says that near enough every place is almost empty. Two things that used to be counted with it are no bets. If small loops leave
little, what they leave adds up (`little_adds`). And if neighbours leave nearly the same, then half the steps each way leave nearly a quarter
(`half_each_way_leaves_a_quarter`).

That only states in heat balance give nothing, for copies of every number, was shown by Pusz and Woronowicz and by Lenard in 1978. That an empty world
is one that gives nothing to whoever moves steadily is Kuckert's thought (2002). That finite doubt which looks the same to everyone who moves sits on
the edge was shown by Casini (2004). What is ours is the wording from inside, that exchanges are enough, and the check by machine.
-/

open Matrix Finset Filter Topology
open scoped ComplexOrder

namespace InsideKernel.Bets

/-! ### What can be won -/

section Winning

variable {ι : Type*} [Fintype ι]

/-- What the clock on the wall charges for a row of `k` copies, if copy `t` is at the thing `x t`. -/
def bill (c : ι → ℝ) {k : ℕ} (x : Fin k → ι) : ℝ := ∑ t, c (x t)

/-- How much a row of `k` alike copies weighs. -/
def weigh (p : ι → ℝ) {k : ℕ} (x : Fin k → ι) : ℝ := ∏ t, p (x t)

/-- **No exchange wins.** Take however many alike copies, and let every row of things change places with some other row, in any way. The bill
does not get smaller. -/
def NoExchangeWins (p c : ι → ℝ) : Prop :=
  ∀ (k : ℕ) (σ : Equiv.Perm (Fin k → ι)), ∑ x : Fin k → ι, weigh p x * bill c x ≤ ∑ x : Fin k → ι, weigh p x * bill c (σ x)

/-- **Nothing wins.** The same for everything that can be done and undone, not only for exchanges. -/
def NothingWins [DecidableEq ι] (p c : ι → ℝ) : Prop :=
  ∀ (k : ℕ) (u : Matrix (Fin k → ι) (Fin k → ι) ℂ), uᴴ * u = 1 → ∑ x : Fin k → ι, weigh p x * bill c x ≤
    (trace (diagonal (fun x : Fin k → ι => (weigh p x : ℂ)) * (uᴴ * diagonal (fun x : Fin k → ι => (bill c x : ℂ)) * u))).re

/-- What is charged after something was done: each thing is charged by the share in which it ends up at the others. -/
theorem charged_after {κ : Type*} [Fintype κ] [DecidableEq κ] (w b : κ → ℝ) (u : Matrix κ κ ℂ) :
    (trace (diagonal (fun i => (w i : ℂ)) * (uᴴ * diagonal (fun i => (b i : ℂ)) * u))).re = ∑ i, ∑ j, ‖u j i‖ ^ 2 * (w i * b j) := by
  rw [Matrix.trace, Complex.re_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [diag_apply, diagonal_mul, Matrix.mul_apply, Finset.mul_sum, Complex.re_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [mul_diagonal, conjTranspose_apply]
  have e : (w i : ℂ) * (star (u j i) * (b j : ℂ) * u j i) = ((‖u j i‖ ^ 2 * (w i * b j) : ℝ) : ℂ) := by
    have n : star (u j i) * u j i = ((‖u j i‖ ^ 2 : ℝ) : ℂ) := by
      rw [Complex.star_def, ← Complex.normSq_eq_conj_mul_self, Complex.normSq_eq_norm_sq]
    push_cast at n ⊢
    linear_combination (w i : ℂ) * (b j : ℂ) * n
  rw [e, Complex.ofReal_re]

/-- **Mixing never wins.** If what is dearer is never heavier, no mixing makes the whole cheaper, as long as everything ends up somewhere and every
place is filled as before. A mixture is made of exchanges (Birkhoff), and for exchanges it is the oldest rule of trade. -/
theorem mixing_never_wins {κ : Type*} [Fintype κ] [DecidableEq κ] {w b : κ → ℝ} (rare : Antivary w b) {M : Matrix κ κ ℝ}
    (hM : M ∈ doublyStochastic ℝ κ) : ∑ i, w i * b i ≤ ∑ i, ∑ j, M i j * (w i * b j) := by
  obtain ⟨v, v0, v1, rfl⟩ := exists_eq_sum_perm_of_mem_doublyStochastic hM
  have each : ∀ σ : Equiv.Perm κ, ∑ i, ∑ j, σ.permMatrix ℝ i j * (w i * b j) = ∑ i, w i * b (σ i) := fun σ => by
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_eq_single (σ i)]
    · simp [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply]
    · intro j _ h
      simp [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply, Ne.symm h]
    · intro h
      exact absurd (Finset.mem_univ _) h
  calc ∑ i, w i * b i = ∑ σ, v σ * ∑ i, w i * b i := by rw [← Finset.sum_mul, v1, one_mul]
    _ ≤ ∑ σ, v σ * ∑ i, w i * b (σ i) := Finset.sum_le_sum fun σ _ => mul_le_mul_of_nonneg_left rare.sum_mul_le_sum_mul_comp_perm (v0 σ)
    _ = ∑ i, ∑ j, (∑ σ, v σ • σ.permMatrix ℝ) i j * (w i * b j) := by
        simp only [← each, Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul, Finset.sum_mul, Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun σ _ => by ring

/-- What can be undone moves everything in fair shares: each thing ends up somewhere, and every place is filled as before. -/
theorem shares_are_fair {κ : Type*} [Fintype κ] [DecidableEq κ] {u : Matrix κ κ ℂ} (hu : uᴴ * u = 1) :
    Matrix.of (fun i j => ‖u j i‖ ^ 2) ∈ doublyStochastic ℝ κ := by
  have hu' : u * uᴴ = 1 := mul_eq_one_comm.mp hu
  have n : ∀ i j, star (u j i) * u j i = ((‖u j i‖ ^ 2 : ℝ) : ℂ) := fun i j => by
    rw [Complex.star_def, ← Complex.normSq_eq_conj_mul_self, Complex.normSq_eq_norm_sq]
  refine mem_doublyStochastic_iff_sum.mpr ⟨fun i j => sq_nonneg _, fun i => ?_, fun j => ?_⟩
  · have e : (uᴴ * u) i i = 1 := by rw [hu, Matrix.one_apply_eq]
    rw [Matrix.mul_apply] at e
    simp only [conjTranspose_apply, n] at e
    simp only [Matrix.of_apply]
    exact_mod_cast e
  · have e : (u * uᴴ) j j = 1 := by rw [hu', Matrix.one_apply_eq]
    rw [Matrix.mul_apply] at e
    simp only [conjTranspose_apply, mul_comm (u j _), n] at e
    simp only [Matrix.of_apply]
    exact_mod_cast e

/-- If nothing wins, no exchange does. -/
theorem no_exchange_wins [DecidableEq ι] {p c : ι → ℝ} (h : NothingWins p c) : NoExchangeWins p c := by
  intro k σ
  have back : (σ.permMatrix ℂ)ᵀᴴ * (σ.permMatrix ℂ)ᵀ = 1 := by
    ext x y
    simp only [Matrix.mul_apply, conjTranspose_apply, transpose_apply, Equiv.Perm.permMatrix, PEquiv.toMatrix_apply, Equiv.toPEquiv_apply,
      Option.mem_def, Option.some.injEq]
    rw [Finset.sum_eq_single (σ x)]
    · by_cases e : x = y
      · subst e
        simp
      · have e' : σ y ≠ σ x := fun q => e (σ.injective q).symm
        simp [Matrix.one_apply_ne e, e']
    · intro z _ hz
      simp [Ne.symm hz]
    · intro q
      exact absurd (Finset.mem_univ _) q
  have now := h k (σ.permMatrix ℂ)ᵀ back
  rw [charged_after] at now
  refine now.trans_eq (Finset.sum_congr rfl fun x _ => ?_)
  rw [Finset.sum_eq_single (σ x)]
  · simp [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply]
  · intro y _ hy
    simp [Equiv.Perm.permMatrix, PEquiv.toMatrix_apply, Ne.symm hy]
  · intro q
    exact absurd (Finset.mem_univ _) q

/-- **What is dearer is never heavier.** If no exchange wins, a row that costs more weighs no more. Otherwise the two would change places. -/
theorem dearer_is_rarer {p c : ι → ℝ} (h : NoExchangeWins p c) {k : ℕ} {x y : Fin k → ι} (dear : bill c y < bill c x) :
    weigh p x ≤ weigh p y := by
  classical
  have xy : x ≠ y := by
    rintro rfl
    exact lt_irrefl _ dear
  have now := h k (Equiv.swap x y)
  rw [← sub_nonneg, ← Finset.sum_sub_distrib, Fintype.sum_eq_add x y xy fun z hz => by
    rw [Equiv.swap_apply_of_ne_of_ne hz.1 hz.2, sub_self], Equiv.swap_apply_left, Equiv.swap_apply_right] at now
  by_contra hw
  rw [not_le] at hw
  nlinarith [mul_pos (sub_pos.mpr hw) (sub_pos.mpr dear)]

/-- The same, told by what the own clock reads. A row of `r` copies at `i` and `s` copies at `l` is set against one at `j` and `m`. -/
theorem rows_in_order {p c : ι → ℝ} (hp : ∀ i, 0 < p i) (h : NoExchangeWins p c) (i j l m : ι) (r s : ℕ)
    (dear : r * c j + s * c m < r * c i + s * c l) :
    r * -Real.log (p j) + s * -Real.log (p m) ≤ r * -Real.log (p i) + s * -Real.log (p l) := by
  have cost : ∀ i l : ι, bill c (Fin.append (fun _ : Fin r => i) fun _ : Fin s => l) = r * c i + s * c l := fun i l => by
    simp [bill, Fin.sum_univ_add, Fin.append_left, Fin.append_right]
  have heavy : ∀ i l : ι, Real.log (weigh p (Fin.append (fun _ : Fin r => i) fun _ : Fin s => l))
      = r * Real.log (p i) + s * Real.log (p l) := fun i l => by
    rw [weigh, Real.log_prod fun t _ => (hp _).ne']
    simp [Fin.sum_univ_add, Fin.append_left, Fin.append_right]
  have now := dearer_is_rarer h (x := Fin.append (fun _ : Fin r => i) fun _ : Fin s => l) (y := Fin.append (fun _ : Fin r => j) fun _ : Fin s => m)
    (by rw [cost, cost]; exact dear)
  have pos : 0 < weigh p (Fin.append (fun _ : Fin r => i) fun _ : Fin s => l) := Finset.prod_pos fun t _ => hp _
  have logs := Real.log_le_log pos now
  rw [heavy, heavy] at logs
  linarith

/-- **The clock on the wall is your own.** No exchange wins anything from the clock on the wall, however many alike copies are taken, and that clock does
not charge the same for everything. Then what the own clock reads is what the clock on the wall charges, at one pace, and never backwards. -/
theorem own_clock_is_on_the_wall {p c : ι → ℝ} (hp : ∀ i, 0 < p i) (h : NoExchangeWins p c) {a b : ι} (ab : c b < c a) :
    ∃ β, 0 ≤ β ∧ ∀ i, -Real.log (p i) - -Real.log (p b) = β * (c i - c b) := by
  set L : ι → ℝ := fun i => -Real.log (p i) with hL
  have D : 0 ≤ L a - L b := by
    have := rows_in_order hp h a b a a 1 0 (by simpa using ab)
    simp only [Nat.cast_one, one_mul, Nat.cast_zero, zero_mul, add_zero] at this
    simp only [hL]
    linarith
  have gap : 0 < c a - c b := sub_pos.mpr ab
  have above : ∀ (i : ι) (m : ℕ) (z : ℤ), z * (c a - c b) < m * (c i - c b) → z * (L a - L b) ≤ m * (L i - L b) := by
    intro i m z hz
    obtain ⟨s, rfl | rfl⟩ := z.eq_nat_or_neg
    · have := rows_in_order hp h i b b a m s (by push_cast at hz; linarith)
      simp only [hL]
      push_cast
      linarith
    · have := rows_in_order hp h i b a b m s (by push_cast at hz; linarith)
      simp only [hL]
      push_cast
      linarith
  have below : ∀ (i : ι) (m : ℕ) (z : ℤ), m * (c i - c b) < z * (c a - c b) → m * (L i - L b) ≤ z * (L a - L b) := by
    intro i m z hz
    obtain ⟨s, rfl | rfl⟩ := z.eq_nat_or_neg
    · have := rows_in_order hp h b i a b m s (by push_cast at hz; linarith)
      simp only [hL]
      push_cast
      linarith
    · have := rows_in_order hp h b i b a m s (by push_cast at hz; linarith)
      simp only [hL]
      push_cast
      linarith
  refine ⟨(L a - L b) / (c a - c b), div_nonneg D gap.le, fun i => ?_⟩
  set X := (c i - c b) / (c a - c b) with hX
  have cX : c i - c b = X * (c a - c b) := by rw [hX, div_mul_cancel₀ _ gap.ne']
  have close : ∀ m : ℕ, m * |L i - L b - X * (L a - L b)| ≤ L a - L b := by
    intro m
    have up := above i m (⌈(m : ℝ) * X⌉ - 1) (by
      rw [cX, ← mul_assoc]
      refine mul_lt_mul_of_pos_right ?_ gap
      push_cast
      linarith [Int.ceil_lt_add_one ((m : ℝ) * X)])
    have down := below i m (⌊(m : ℝ) * X⌋ + 1) (by
      rw [cX, ← mul_assoc]
      refine mul_lt_mul_of_pos_right ?_ gap
      push_cast
      exact Int.lt_floor_add_one _)
    push_cast at up down
    have u1 := mul_le_mul_of_nonneg_right (Int.le_ceil ((m : ℝ) * X)) D
    have d1 := mul_le_mul_of_nonneg_right (Int.floor_le ((m : ℝ) * X)) D
    rw [← abs_of_nonneg (Nat.cast_nonneg (α := ℝ) m), ← abs_mul, abs_le]
    constructor <;> nlinarith
  have none : L i - L b - X * (L a - L b) = 0 := by
    by_contra hne
    obtain ⟨m, hm⟩ := exists_nat_gt ((L a - L b) / |L i - L b - X * (L a - L b)|)
    rw [div_lt_iff₀ (abs_pos.mpr hne)] at hm
    exact absurd (close m) (not_le.mpr hm)
  have e : L i - L b = X * (L a - L b) := by linarith
  change L i - L b = _
  rw [e, hX]
  field_simp

omit [Fintype ι] in
/-- A part in heat balance weighs a row of copies by what the row costs, and by nothing else. So what is dearer is never heavier. -/
theorem balance_is_rare {p c : ι → ℝ} {β Z : ℝ} (hβ : 0 ≤ β) (hZ : 0 < Z) (h : ∀ i, p i = Real.exp (-β * c i) / Z) (k : ℕ) :
    Antivary (fun x : Fin k → ι => weigh p x) fun x => bill c x := by
  have each : ∀ x : Fin k → ι, weigh p x = Real.exp (-β * bill c x) / Z ^ k := fun x => by
    simp only [weigh, h, Finset.prod_div_distrib, Finset.prod_const, Finset.card_univ, Fintype.card_fin, ← Real.exp_sum, bill, Finset.mul_sum]
  intro x y hxy
  simp only [each]
  refine div_le_div_of_nonneg_right (Real.exp_le_exp.mpr ?_) (by positivity)
  nlinarith [mul_le_mul_of_nonneg_left hxy.le hβ]

/-- In heat balance nothing wins. -/
theorem balance_gives_nothing [DecidableEq ι] {p c : ι → ℝ} {β Z : ℝ} (hβ : 0 ≤ β) (hZ : 0 < Z) (h : ∀ i, p i = Real.exp (-β * c i) / Z) :
    NothingWins p c := by
  intro k u hu
  rw [charged_after]
  exact mixing_never_wins (balance_is_rare hβ hZ h k) (shares_are_fair hu)

/-- If the own clock reads what the clock on the wall charges, the part is in heat balance. -/
theorem balanced_weights {p c : ι → ℝ} (hp : ∀ i, 0 < p i) (one : ∑ i, p i = 1) {β : ℝ} {b : ι}
    (h : ∀ i, -Real.log (p i) - -Real.log (p b) = β * (c i - c b)) : ∀ i, p i = Real.exp (-β * c i) / ∑ j, Real.exp (-β * c j) := by
  have e : ∀ i, p i = p b * Real.exp (β * c b) * Real.exp (-β * c i) := fun i => by
    rw [← Real.exp_log (hp i), ← Real.exp_log (hp b), ← Real.exp_add, ← Real.exp_add]
    congr 1
    linarith [h i]
  have s : p b * Real.exp (β * c b) * ∑ j, Real.exp (-β * c j) = 1 := by
    rw [Finset.mul_sum, ← one]
    exact Finset.sum_congr rfl fun i _ => (e i).symm
  intro i
  have Z : ∑ j, Real.exp (-β * c j) ≠ 0 := fun z => by rw [z, mul_zero] at s; exact zero_ne_one s
  rw [eq_div_iff Z]
  calc p i * ∑ j, Real.exp (-β * c j) = Real.exp (-β * c i) * (p b * Real.exp (β * c b) * ∑ j, Real.exp (-β * c j)) := by
        rw [e i]; ring
    _ = Real.exp (-β * c i) := by rw [s, mul_one]

end Winning

/-! ### Five ways to say it -/

/-- **As unsure as the cost allows.** Whoever pays no more is no more unsure. -/
def AsUnsureAsAllowed {n : ℕ} (p c : Fin n → ℝ) : Prop :=
  ∀ q : Fin n → ℝ, (∀ i, 0 ≤ q i) → ∑ i, q i = 1 → ∑ i, q i * c i ≤ ∑ i, p i * c i → ∑ i, Real.negMulLog (q i) ≤ ∑ i, Real.negMulLog (p i)

/-- Whoever is as unsure as the cost allows has only one clock: the own one is the one on the wall, at some pace and never backwards. -/
theorem unsure_means_balance {n : ℕ} {p c : Fin n → ℝ} (hp : ∀ i, 0 < p i) (one : ∑ i, p i = 1) (h : AsUnsureAsAllowed p c) :
    ∃ β, 0 ≤ β ∧ ∀ i, p i = Real.exp (-β * c i) / ∑ j, Real.exp (-β * c j) := by
  set L : Fin n → ℝ := fun i => -Real.log (p i) with hL
  have downhill : ∀ d : Fin n → ℝ, ∑ i, d i = 0 → ∑ i, d i * c i ≤ 0 → ∑ i, d i * L i ≤ 0 := by
    intro d d0 dc
    have slope := (Reconstruction.first_law_of_the_cut p d hp d0).tendsto_slope_zero_right
    refine le_of_tendsto slope ?_
    have near : ∀ᶠ t : ℝ in 𝓝[>] 0, ∀ i, 0 ≤ p i + t * d i := by
      refine Filter.eventually_all.mpr fun i => ?_
      have k : ContinuousAt (fun t : ℝ => p i + t * d i) 0 := by fun_prop
      exact ((k.eventually (lt_mem_nhds (by simpa using hp i))).mono fun t ht => le_of_lt ht).filter_mono nhdsWithin_le_nhds
    filter_upwards [near, self_mem_nhdsWithin] with t ht t0
    have t0 : 0 < t := t0
    have now := h (fun i => p i + t * d i) ht (by rw [Finset.sum_add_distrib, ← Finset.mul_sum, d0, mul_zero, add_zero, one]) (by
      have : ∑ i, (p i + t * d i) * c i = ∑ i, p i * c i + t * ∑ i, d i * c i := by
        rw [Finset.mul_sum, ← Finset.sum_add_distrib]
        exact Finset.sum_congr rfl fun i _ => by ring
      rw [this]
      nlinarith)
    simp only [zero_add, zero_mul, add_zero, smul_eq_mul]
    exact mul_nonpos_of_nonneg_of_nonpos (inv_nonneg.mpr t0.le) (by linarith)
  have three : ∀ (i j l : Fin n) (x y z : ℝ), x + y + z = 0 → x * c i + y * c j + z * c l ≤ 0 → x * L i + y * L j + z * L l ≤ 0 := by
    intro i j l x y z s cost
    have add : ∀ f : Fin n → ℝ, ∑ k, (x * (if k = i then 1 else 0) + y * (if k = j then 1 else 0) + z * (if k = l then 1 else 0)) * f k
        = x * f i + y * f j + z * f l := fun f => by
      simp [add_mul, Finset.sum_add_distrib]
    have e := add fun _ => 1
    simp only [mul_one] at e
    have := downhill (fun k => x * (if k = i then 1 else 0) + y * (if k = j then 1 else 0) + z * (if k = l then 1 else 0)) (by rw [e, s]) (by
      rw [add]
      exact cost)
    rwa [add] at this
  have some_place : Nonempty (Fin n) := by
    by_contra e
    rw [not_nonempty_iff] at e
    simp at one
  by_cases flat : ∃ a b, c b < c a
  · obtain ⟨a, b, ab⟩ := flat
    have gap : 0 < c a - c b := sub_pos.mpr ab
    have D : 0 ≤ L a - L b := by
      have := three b a a 1 (-1) 0 (by ring) (by linarith)
      linarith
    refine ⟨(L a - L b) / (c a - c b), div_nonneg D gap.le, balanced_weights hp one (b := b) fun i => ?_⟩
    have up := three i b a (c a - c b) (-(c a - c b) + (c i - c b)) (-(c i - c b)) (by ring) (by nlinarith)
    have down := three i b a (-(c a - c b)) (c a - c b - (c i - c b)) (c i - c b) (by ring) (by nlinarith)
    have e : (c a - c b) * (L i - L b) = (c i - c b) * (L a - L b) := by linarith
    change L i - L b = _
    field_simp
    linarith
  · push Not at flat
    obtain ⟨b⟩ := some_place
    refine ⟨0, le_rfl, balanced_weights hp one (b := b) fun i => ?_⟩
    have same : c i = c b := le_antisymm (flat i b) (flat b i)
    have up := three i b b 1 (-1) 0 (by ring) (by linarith)
    have down := three i b b (-1) 1 0 (by ring) (by linarith)
    change L i - L b = _
    linarith

/-- **What is empty gives nothing.** A part weighs its things by `p`. A clock on the wall charges `c` for each, and not the same for all. Then five
sentences are one:

1. nothing that can be done and undone, with however many alike copies, wins anything from the clock on the wall,
2. no exchange of things does,
3. the part's own clock is the clock on the wall, at some pace, and never backwards,
4. the part is in heat balance,
5. the part is as unsure as that cost allows.

The way from 2 to 4 needs copies without end (`no_fixed_crowd_is_enough`). -/
theorem empty_gives_nothing {n : ℕ} {p c : Fin n → ℝ} (hp : ∀ i, 0 < p i) (one : ∑ i, p i = 1) (runs : ∃ a b, c a ≠ c b) :
    [NothingWins p c, NoExchangeWins p c, ∃ β, 0 ≤ β ∧ ∀ t a, Reconstruction.tick p t a = Reconstruction.wallClock c (β * t) a,
      ∃ β, 0 ≤ β ∧ ∀ i, p i = Real.exp (-β * c i) / ∑ j, Real.exp (-β * c j), AsUnsureAsAllowed p c].TFAE := by
  have Z : ∀ β, 0 < ∑ j, Real.exp (-β * c j) := fun β => by
    obtain ⟨a, _⟩ := runs
    exact Finset.sum_pos (fun j _ => Real.exp_pos _) ⟨a, Finset.mem_univ _⟩
  tfae_have 1 → 2 := no_exchange_wins
  tfae_have 2 → 4 := fun h => by
    obtain ⟨a, b, ab⟩ := runs
    rcases lt_or_gt_of_ne ab with l | l
    · obtain ⟨β, hβ, e⟩ := own_clock_is_on_the_wall hp h l
      exact ⟨β, hβ, balanced_weights hp one e⟩
    · obtain ⟨β, hβ, e⟩ := own_clock_is_on_the_wall hp h l
      exact ⟨β, hβ, balanced_weights hp one e⟩
  tfae_have 4 → 1 := fun ⟨β, hβ, h⟩ => balance_gives_nothing hβ (Z β) h
  tfae_have 3 ↔ 4 := by
    constructor
    · rintro ⟨β, hβ, h⟩
      exact ⟨β, hβ, (Reconstruction.wall_clock_iff_balance p c β hp one).mp h⟩
    · rintro ⟨β, hβ, h⟩
      exact ⟨β, hβ, (Reconstruction.wall_clock_iff_balance p c β hp one).mpr h⟩
  tfae_have 4 → 5 := fun ⟨β, hβ, h⟩ q q0 q1 cost => by
    have bound := Reconstruction.clock_bounds_the_news p q hp q0 (by rw [q1, one])
    have l : ∀ i, -Real.log (p i) = β * c i + Real.log (∑ j, Real.exp (-β * c j)) := fun i => by
      rw [h i, Real.log_div (Real.exp_pos _).ne' (Z β).ne', Real.log_exp]
      ring
    have e : ∑ i, (q i - p i) * -Real.log (p i) = β * (∑ i, q i * c i - ∑ i, p i * c i) := by
      have : ∀ i, (q i - p i) * -Real.log (p i)
          = β * (q i * c i) - β * (p i * c i) + (q i * Real.log (∑ j, Real.exp (-β * c j)) - p i * Real.log (∑ j, Real.exp (-β * c j))) :=
        fun i => by rw [l i]; ring
      simp only [this, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, q1, one]
      ring
    rw [e] at bound
    have := mul_nonneg hβ (sub_nonneg.mpr cost)
    linarith
  tfae_have 5 → 4 := unsure_means_balance hp one
  tfae_finish

/-- **Nobody wins from their own clock.** No bet goes in here. Let the clock on the wall charge what your own clock reads. Then nothing that you can do and
undo wins you anything, with however many alike copies. -/
theorem nobody_wins_from_their_own_clock {ι : Type*} [Fintype ι] [DecidableEq ι] {p : ι → ℝ} (hp : ∀ i, 0 < p i) :
    NothingWins p fun i => -Real.log (p i) :=
  balance_gives_nothing zero_le_one one_pos fun i => by rw [neg_mul_neg, one_mul, Real.exp_log (hp i), div_one]

/-- **A whole gives nothing exactly if steps turn one way only.** Where nothing is cut off, one thing is the case and all the others are not. Then nothing
can be won exactly if nothing is cheaper than what is the case. Count from there, and every step turns one way only. -/
theorem a_whole_gives_nothing_iff {ι : Type*} [Fintype ι] [DecidableEq ι] (e : ι) (c : ι → ℝ) :
    NoExchangeWins (Pi.single e 1) c ↔ ∀ i, c e ≤ c i := by
  have still : ∀ (k : ℕ) (x : Fin k → ι), x ≠ (fun _ => e) → weigh (Pi.single e 1) x = 0 := fun k x hx => by
    obtain ⟨t, ht⟩ := Function.ne_iff.mp hx
    exact Finset.prod_eq_zero (Finset.mem_univ t) (by simp [ht])
  have sure : ∀ k : ℕ, weigh (Pi.single e 1) (fun _ : Fin k => e) = 1 := fun k => by simp [weigh]
  have whole : ∀ (k : ℕ) (f : (Fin k → ι) → ℝ), ∑ x, weigh (Pi.single e 1) x * f x = f fun _ => e := fun k f => by
    rw [Finset.sum_eq_single fun _ => e]
    · rw [sure, one_mul]
    · intro x _ hx
      rw [still k x hx, zero_mul]
    · intro q
      exact absurd (Finset.mem_univ _) q
  constructor
  · intro h i
    have now := h 1 (Equiv.swap (fun _ => e) fun _ => i)
    rw [whole, whole 1 fun x => bill c ((Equiv.swap (fun _ => e) fun _ => i) x), Equiv.swap_apply_left] at now
    simpa [bill] using now
  · intro h k σ
    rw [whole, whole k fun x => bill c (σ x)]
    exact Finset.sum_le_sum fun t _ => h _

/-- **For one observer something is always empty.** Whatever a clock on the wall charges, there is something from which nothing can be won: the cheapest there is.
So the bet is not that something is empty. It is that what is empty for one is empty for all, however they move. -/
theorem something_is_empty {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι] (c : ι → ℝ) : ∃ e, NoExchangeWins (Pi.single e 1) c :=
  (Finite.exists_min c).imp fun e h => (a_whole_gives_nothing_iff e c).mpr h

/-- **Nobody overtakes a message.** Here `E` is what things cost whoever stays, and `P` what a step of each costs. Whoever moves with the speed `v` is charged
`E + v P`. Let what is empty give nothing to anyone who is slower than `s`. Then a step of any thing costs at least `s` times as much to have as to take. So no
message is slower than `s`. (Otherwise whoever overtakes it wins from what is empty, as a ship that overtakes its own waves.) -/
theorem nobody_overtakes {ι : Type*} [Fintype ι] [DecidableEq ι] {e : ι} {E P : ι → ℝ} (hE : E e = 0) (hP : P e = 0) {s : ℝ} (hs : 0 < s)
    (nothing : ∀ v, |v| < s → NoExchangeWins (Pi.single e 1) fun i => E i + v * P i) (i : ι) : s * |P i| ≤ E i := by
  have up : ∀ v, |v| < s → 0 ≤ E i + v * P i := fun v hv => by
    simpa [hE, hP] using (a_whole_gives_nothing_iff e _).mp (nothing v hv) i
  by_contra low
  rw [not_le] at low
  have E0 : 0 ≤ E i := by simpa using up 0 (by simpa using hs)
  have P0 : 0 < |P i| := by
    by_contra z
    have : |P i| = 0 := le_antisymm (not_lt.mp z) (abs_nonneg _)
    rw [this, mul_zero] at low
    linarith
  obtain ⟨t, t1, t2⟩ := exists_between ((div_lt_iff₀ P0).mpr low)
  have t0 : 0 ≤ t := (div_nonneg E0 P0.le).trans t1.le
  rw [div_lt_iff₀ P0] at t1
  rcases abs_cases (P i) with ⟨q, _⟩ | ⟨q, _⟩
  · have := up (-t) (by rw [abs_neg, abs_of_nonneg t0]; exact t2)
    rw [q] at t1
    linarith
  · have := up t (by rw [abs_of_nonneg t0]; exact t2)
    rw [q] at t1
    linarith

/-- **One cone for all.** There are several kinds of messages, and those of the kind `k` go with the speed `s k`. Let what is empty give nothing to anyone who is slower
than the messages of some kind. Then all kinds go with the same speed. -/
theorem one_cone_for_all {κ ι : Type*} [Fintype ι] [DecidableEq ι] {e : ι} {E P : ι → ℝ} (hE : E e = 0) (hP : P e = 0) {s : κ → ℝ} (hs : ∀ k, 0 < s k)
    (message : ∀ k, ∃ i, P i ≠ 0 ∧ E i = s k * |P i|)
    (nothing : ∀ k v, |v| < s k → NoExchangeWins (Pi.single e 1) fun i => E i + v * P i) (k l : κ) : s k = s l := by
  have le : ∀ k l, s k ≤ s l := fun k l => by
    obtain ⟨i, hi, m⟩ := message l
    have now := nobody_overtakes hE hP (hs k) (nothing k) i
    rw [m] at now
    exact le_of_mul_le_mul_right now (abs_pos.mpr hi)
  exact le_antisymm (le k l) (le l k)

/-- **One pace for all.** Two places have nothing to do with each other, and from both together nothing can be won. Then both clocks go at the same pace. (For
bodies that are warm this is the zeroth law.) -/
theorem one_pace_for_all {ι κ : Type*} [Fintype ι] [Fintype κ] {p c : ι → ℝ} {q e : κ → ℝ} (hp : ∀ i, 0 < p i) (hq : ∀ j, 0 < q j)
    (runs : ∃ a b, c b < c a) (other : Nonempty κ) (h : NoExchangeWins (fun x : ι × κ => p x.1 * q x.2) fun x => c x.1 + e x.2) :
    ∃ β, 0 ≤ β ∧ (∀ i i', -Real.log (p i) - -Real.log (p i') = β * (c i - c i')) ∧
      ∀ j j', -Real.log (q j) - -Real.log (q j') = β * (e j - e j') := by
  obtain ⟨a, b, ab⟩ := runs
  obtain ⟨o⟩ := other
  obtain ⟨β, hβ, all⟩ := own_clock_is_on_the_wall (a := (a, o)) (b := (b, o)) (fun x : ι × κ => mul_pos (hp x.1) (hq x.2)) h (by simpa using ab)
  have l : ∀ i j, Real.log (p i * q j) = Real.log (p i) + Real.log (q j) := fun i j => Real.log_mul (hp i).ne' (hq j).ne'
  refine ⟨β, hβ, fun i i' => ?_, fun j j' => ?_⟩
  · have x := all (i, o)
    have y := all (i', o)
    simp only [l] at x y
    linarith
  · have x := all (b, j)
    have y := all (b, j')
    simp only [l] at x y
    linarith

/-- **The edge pays.** A ball has an edge, whose things weigh `p`, and an inside, whose things weigh `q`. Nothing can be won from it in room. Now change it a
little in any way that keeps its room. Then what the clock inside reads more, the clock of the edge reads less. And for small changes what a clock
reads is doubt (`first_law_of_the_cut`). -/
theorem the_edge_pays {ι κ : Type*} [Fintype ι] [Fintype κ] {p : ι → ℝ} {q : κ → ℝ} (hp : ∀ i, 0 < p i) (hq : ∀ j, 0 < q j) (room : ι × κ → ℝ)
    (runs : ∃ a b, room b < room a) (h : NoExchangeWins (fun x : ι × κ => p x.1 * q x.2) room) (d : ι × κ → ℝ) (same : ∑ x, d x = 0)
    (kept : ∑ x, d x * room x = 0) : ∑ i, (∑ j, d (i, j)) * -Real.log (p i) + ∑ j, (∑ i, d (i, j)) * -Real.log (q j) = 0 := by
  obtain ⟨a, b, ab⟩ := runs
  obtain ⟨β, _, all⟩ := own_clock_is_on_the_wall (fun x : ι × κ => mul_pos (hp x.1) (hq x.2)) h ab
  have e : ∀ x : ι × κ, d x * -Real.log (p x.1) + d x * -Real.log (q x.2)
      = β * (d x * room x) + (-Real.log (p b.1 * q b.2) - β * room b) * d x := fun x => by
    have y := all x
    rw [Real.log_mul (hp x.1).ne' (hq x.2).ne'] at y
    linear_combination d x * y
  have s : ∑ x : ι × κ, (d x * -Real.log (p x.1) + d x * -Real.log (q x.2)) = 0 := by
    simp only [e, Finset.sum_add_distrib, ← Finset.mul_sum, same, kept, mul_zero, add_zero]
  rw [Finset.sum_add_distrib, Fintype.sum_prod_type, Fintype.sum_prod_type_right] at s
  simpa only [Finset.sum_mul] using s

/-- **Nothing to win, so at rest.** The same ball. If nothing can be won from it in room, its doubt, inside and at the edge taken together, is as large as it can be
nearby. This is what the statement about gravity asks of an empty ball (`RulersAgreeAtRest`). -/
theorem nothing_to_win_is_at_rest {m n : ℕ} {p : Fin m → ℝ} {q : Fin n → ℝ} (hp : ∀ i, 0 < p i) (hq : ∀ j, 0 < q j) (room : Fin m × Fin n → ℝ)
    (runs : ∃ a b, room b < room a) (h : NoExchangeWins (fun x : Fin m × Fin n => p x.1 * q x.2) room) (d : Fin m × Fin n → ℝ) (same : ∑ x, d x = 0)
    (kept : ∑ x, d x * room x = 0) :
    IsLocalMax (fun t : ℝ => ∑ i, Real.negMulLog (p i + t * ∑ j, d (i, j)) + ∑ j, Real.negMulLog (q j + t * ∑ i, d (i, j))) 0 := by
  have pays := the_edge_pays hp hq room runs h d same kept
  have s1 : ∑ i, ∑ j, d (i, j) = 0 := by rw [← Fintype.sum_prod_type, same]
  have s2 : ∑ j, ∑ i, d (i, j) = 0 := by rw [← Fintype.sum_prod_type_right, same]
  have near : ∀ {k : ℕ} {r f : Fin k → ℝ}, (∀ i, 0 < r i) → ∀ᶠ t : ℝ in 𝓝 0, ∀ i, 0 ≤ r i + t * f i := fun {k r f} hr => by
    refine Filter.eventually_all.mpr fun i => ?_
    have c : ContinuousAt (fun t : ℝ => r i + t * f i) 0 := by fun_prop
    exact (c.eventually (lt_mem_nhds (by simpa using hr i))).mono fun t ht => le_of_lt ht
  have bound : ∀ {k : ℕ} {r f : Fin k → ℝ}, (∀ i, 0 < r i) → ∑ i, f i = 0 → ∀ t : ℝ, (∀ i, 0 ≤ r i + t * f i) →
      ∑ i, Real.negMulLog (r i + t * f i) - ∑ i, Real.negMulLog (r i) ≤ t * ∑ i, f i * -Real.log (r i) := fun {k r f} hr f0 t ht => by
    refine (Reconstruction.clock_bounds_the_news r (fun i => r i + t * f i) hr ht (by
      rw [Finset.sum_add_distrib, ← Finset.mul_sum, f0, mul_zero, add_zero])).trans_eq ?_
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  filter_upwards [near (f := fun i => ∑ j, d (i, j)) hp, near (f := fun j => ∑ i, d (i, j)) hq] with t t1 t2
  have b1 := bound hp s1 t t1
  have b2 := bound hq s2 t t2
  simp only [zero_mul, add_zero]
  have : t * ∑ i, (∑ j, d (i, j)) * -Real.log (p i) + t * ∑ j, (∑ i, d (i, j)) * -Real.log (q j) = 0 := by rw [← mul_add, pays, mul_zero]
  linarith

/-- **No fixed number of copies is enough.** Take any number you like. There is a part from which no crowd up to that size wins anything, and yet a larger
crowd does. So *however many* cannot be left out, as in the law. -/
theorem no_fixed_crowd_is_enough (K : ℕ) : ∃ p c : Fin 3 → ℝ, (∀ i, 0 < p i) ∧ ∑ i, p i = 1 ∧
    (∀ k ≤ K, ∀ σ : Equiv.Perm (Fin k → Fin 3), ∑ x : Fin k → Fin 3, weigh p x * bill c x ≤ ∑ x : Fin k → Fin 3, weigh p x * bill c (σ x)) ∧
      ¬ NoExchangeWins p c := by
  set ε : ℝ := 1 / (K + 1) with hε
  have K1 : (0 : ℝ) < K + 1 := by positivity
  have ε0 : 0 < ε := by positivity
  set L : Fin 3 → ℝ := fun i => (i.val : ℝ) + if i = 1 then ε else 0 with hL
  set Z : ℝ := ∑ i, Real.exp (-L i) with hZ
  have Z0 : 0 < Z := Finset.sum_pos (fun i _ => Real.exp_pos _) ⟨0, Finset.mem_univ _⟩
  have p0 : ∀ i, 0 < Real.exp (-L i) / Z := fun i => by positivity
  refine ⟨fun i => Real.exp (-L i) / Z, fun i => (i.val : ℝ), p0, by rw [← Finset.sum_div, div_self Z0.ne'], fun k hk σ => ?_, fun h => ?_⟩
  · refine Antivary.sum_mul_le_sum_mul_comp_perm fun x y hxy => ?_
    have each : ∀ x : Fin k → Fin 3, weigh (fun i => Real.exp (-L i) / Z) x = Real.exp (-∑ t, L (x t)) / Z ^ k := fun x => by
      simp only [weigh, Finset.prod_div_distrib, Finset.prod_const, Finset.card_univ, Fintype.card_fin, ← Real.exp_sum, Finset.sum_neg_distrib]
    simp only [each]
    refine div_le_div_of_nonneg_right (Real.exp_le_exp.mpr (neg_le_neg ?_)) (by positivity)
    have low : ∀ z : Fin k → Fin 3, ((∑ t, (z t).val : ℕ) : ℝ) ≤ ∑ t, L (z t) := fun z => by
      push_cast
      refine Finset.sum_le_sum fun t _ => ?_
      simp only [hL]
      split_ifs <;> linarith
    have high : ∀ z : Fin k → Fin 3, ∑ t, L (z t) ≤ ((∑ t, (z t).val : ℕ) : ℝ) + k * ε := fun z => by
      have : ∀ t, L (z t) ≤ ((z t).val : ℝ) + ε := fun t => by
        simp only [hL]
        split_ifs <;> linarith
      refine (Finset.sum_le_sum fun t _ => this t).trans_eq ?_
      rw [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      push_cast
      ring
    have small : (k : ℝ) * ε ≤ 1 := by
      rw [hε, mul_one_div, div_le_one K1]
      have : (k : ℝ) ≤ K := by exact_mod_cast hk
      linarith
    have whole : (∑ t, (x t).val) + 1 ≤ ∑ t, (y t).val := by
      have : ((∑ t, (x t).val : ℕ) : ℝ) < ((∑ t, (y t).val : ℕ) : ℝ) := by
        simpa [bill] using hxy
      exact_mod_cast this
    have whole' : ((∑ t, (x t).val : ℕ) : ℝ) + 1 ≤ ((∑ t, (y t).val : ℕ) : ℝ) := by exact_mod_cast whole
    linarith [high x, low y]
  · obtain ⟨β, _, all⟩ := own_clock_is_on_the_wall (a := 2) (b := 0) p0 h (by norm_num)
    have l : ∀ i, -Real.log (Real.exp (-L i) / Z) = L i + Real.log Z := fun i => by
      rw [Real.log_div (Real.exp_pos _).ne' Z0.ne', Real.log_exp]
      ring
    have x := all 1
    have y := all 2
    rw [l, l] at x y
    simp [hL] at x y
    linarith

/-! ### Why doubt sits on the edge -/

/-- Something is never below nothing, and at every place it is at least half of what it is a step before and a step after, for steps of any size. Then it
is the same everywhere. A slope would lead it below nothing, on one side or the other. -/
theorem nothing_slopes {f : ℝ → ℝ} (never_less : ∀ x, 0 ≤ f x) (between : ∀ x h, f x + f (x + 2 * h) ≤ 2 * f (x + h)) (x y : ℝ) : f x = f y := by
  have up : ∀ x h, f x ≤ f (x + h) := by
    intro x h
    by_contra down
    rw [not_le] at down
    have steps : ∀ k : ℕ, f (x + (k + 1) * h) - f (x + k * h) ≤ f (x + h) - f x ∧ f (x + k * h) ≤ f x + k * (f (x + h) - f x) := by
      intro k
      induction k with
      | zero => simp
      | succ k ih =>
        have b := between (x + k * h) h
        rw [show x + (k : ℝ) * h + 2 * h = x + ((k : ℝ) + 1 + 1) * h by ring, show x + (k : ℝ) * h + h = x + ((k : ℝ) + 1) * h by ring] at b
        push_cast
        constructor
        · linarith [ih.1]
        · linarith [ih.1, ih.2]
    obtain ⟨k, hk⟩ := exists_nat_gt (f x / (f x - f (x + h)))
    rw [div_lt_iff₀ (sub_pos.mpr down)] at hk
    linarith [(steps k).2, never_less (x + k * h)]
  refine le_antisymm ?_ ?_
  · simpa using up x (y - x)
  · simpa using up y (x - y)

/-- **Doubt sits on the edge.** A stretch is told by how far it reaches along the two rays of light, `a` and `b`. `S a b` is how unsure it makes. Three things go in:

* doubt is never less than nothing, and it is a number (so it is finite),
* it is the same for everyone who moves: they see the one reach stretched and the other drawn in by the same factor,
* two stretches that overlap make at least as unsure as what they have in common and what they span, taken together. (That holds for every quantum
  record: Lieb and Ruskai, 1973.)

Then doubt does not depend on how long the stretch is. It can only sit at its two ends. (Casini, 2004, also for edges that have an area.) -/
theorem doubt_sits_on_the_edge {S : ℝ → ℝ → ℝ} (never_less : ∀ a b, 0 < a → 0 < b → 0 ≤ S a b)
    (moving : ∀ r a b, 0 < r → 0 < a → 0 < b → S (r * a) (b / r) = S a b)
    (overlap : ∀ a a' b b', 0 < a → a ≤ a' → 0 < b → b ≤ b' → S a b + S a' b' ≤ S a b' + S a' b) {a b a' b' : ℝ} (ha : 0 < a) (hb : 0 < b)
    (ha' : 0 < a') (hb' : 0 < b') : S a b = S a' b' := by
  set f : ℝ → ℝ := fun x => S (Real.exp x) 1 with hf
  have told : ∀ a b, 0 < a → 0 < b → S a b = f (Real.log a + Real.log b) := fun a b ha hb => by
    simp only [hf]
    rw [Real.exp_add, Real.exp_log ha, Real.exp_log hb, ← moving b a b hb ha hb, div_self hb.ne', mul_comm]
  have up : ∀ x h, 0 ≤ h → f x + f (x + 2 * h) ≤ 2 * f (x + h) := fun x h hh => by
    have now := overlap (Real.exp x) (Real.exp (x + h)) (Real.exp 0) (Real.exp h) (Real.exp_pos _) (Real.exp_le_exp.mpr (by linarith))
      (Real.exp_pos _) (Real.exp_le_exp.mpr hh)
    rw [told _ _ (Real.exp_pos _) (Real.exp_pos _), told _ _ (Real.exp_pos _) (Real.exp_pos _), told _ _ (Real.exp_pos _) (Real.exp_pos _),
      told _ _ (Real.exp_pos _) (Real.exp_pos _)] at now
    simp only [Real.log_exp, add_zero] at now
    rw [show x + h + h = x + 2 * h by ring] at now
    linarith
  have between : ∀ x h, f x + f (x + 2 * h) ≤ 2 * f (x + h) := fun x h => by
    rcases le_total 0 h with hh | hh
    · exact up x h hh
    · have now := up (x + 2 * h) (-h) (by linarith)
      rw [show x + 2 * h + 2 * -h = x by ring, show x + 2 * h + -h = x + h by ring] at now
      linarith
  rw [told a b ha hb, told a' b' ha' hb']
  exact nothing_slopes (fun x => never_less _ _ (Real.exp_pos _) one_pos) between _ _

/-- **One ruler on an edge.** Two rulers count pieces of an edge. Each of them adds, gives a number to whatever is bounded, and does not notice if a piece is moved
along the edge. Then they are one ruler, up to a number. So if doubt sits on an edge that is the same all along, it counts what echoes count, `η` to
one. (This is Haar's theorem, in a version that Mathlib has.) -/
theorem one_ruler_on_an_edge {E : Type*} [AddGroup E] [TopologicalSpace E] [IsTopologicalAddGroup E] [LocallyCompactSpace E]
    [SecondCountableTopology E] [MeasurableSpace E] [BorelSpace E] (echoes doubt : MeasureTheory.Measure E) [echoes.IsAddHaarMeasure]
    [MeasureTheory.IsFiniteMeasureOnCompacts doubt] [doubt.IsAddLeftInvariant] : ∃ η : NNReal, doubt = η • echoes :=
  ⟨_, MeasureTheory.Measure.isAddLeftInvariant_eq_smul doubt echoes⟩

/-! ### Near enough, every place is almost empty -/

/-- **Little things add.** Small loops leave something that is nearly nothing, `1 + x` with a small `x`. Walk one after the other. Then what they leave is nearly
the sum, and what is missing is smaller by one order. -/
theorem little_adds {R : Type*} [NormedRing R] (l : List R) :
    ‖(l.map fun x => 1 + x).prod - 1‖ ≤ Real.exp (l.map fun x => ‖x‖).sum - 1 ∧
      ‖(l.map fun x => 1 + x).prod - 1 - l.sum‖ ≤ Real.exp (l.map fun x => ‖x‖).sum - 1 - (l.map fun x => ‖x‖).sum := by
  induction l with
  | nil => simp
  | cons x l ih =>
    simp only [List.map_cons, List.prod_cons, List.sum_cons]
    set P := (l.map fun x => 1 + x).prod
    set s := (l.map fun x => ‖x‖).sum
    obtain ⟨h1, h2⟩ := ih
    have n := norm_nonneg x
    have e : (1 + ‖x‖) * Real.exp s ≤ Real.exp (‖x‖ + s) := by
      rw [Real.exp_add]
      exact mul_le_mul_of_nonneg_right (by linarith [Real.add_one_le_exp ‖x‖]) (Real.exp_pos _).le
    have m : ‖x * (P - 1)‖ ≤ ‖x‖ * (Real.exp s - 1) := (norm_mul_le _ _).trans (mul_le_mul_of_nonneg_left h1 n)
    constructor
    · calc ‖(1 + x) * P - 1‖ = ‖(P - 1) + x * (P - 1) + x‖ := by congr 1; noncomm_ring
        _ ≤ ‖P - 1‖ + ‖x * (P - 1)‖ + ‖x‖ := norm_add₃_le
        _ ≤ _ := by nlinarith
    · calc ‖(1 + x) * P - 1 - (x + l.sum)‖ = ‖(P - 1 - l.sum) + x * (P - 1)‖ := by congr 1; noncomm_ring
        _ ≤ ‖P - 1 - l.sum‖ + ‖x * (P - 1)‖ := norm_add_le _ _
        _ ≤ _ := by nlinarith

/-- **Half the steps each way leave a quarter.** A loop is paved with `k` times `k` small ones. What they leave adds up to what the loop leaves, and no two of
them differ by more than `ε`. Then each of them leaves one part in `k` times `k`, to within `ε`. So the quarter is no bet of its own. What is bet is that
neighbours leave nearly the same. -/
theorem half_each_way_leaves_a_quarter {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] {k : ℕ} (hk : 0 < k) {small : Fin k × Fin k → V} {loop : V}
    {ε : ℝ} (paved : ∑ x, small x = loop) (alike : ∀ x y, ‖small x - small y‖ ≤ ε) (x : Fin k × Fin k) :
    ‖small x - ((k : ℝ) * k)⁻¹ • loop‖ ≤ ε := by
  have k0 : (0 : ℝ) < (k : ℝ) * k := by positivity
  have e : small x - ((k : ℝ) * k)⁻¹ • loop = ((k : ℝ) * k)⁻¹ • ∑ y, (small x - small y) := by
    rw [Finset.sum_sub_distrib, paved, Finset.sum_const, Finset.card_univ, Fintype.card_prod, Fintype.card_fin, smul_sub, ← Nat.cast_smul_eq_nsmul ℝ, smul_smul,
      Nat.cast_mul, inv_mul_cancel₀ k0.ne', one_smul]
  rw [e, norm_smul, Real.norm_of_nonneg (inv_nonneg.mpr k0.le), inv_mul_le_iff₀ k0]
  refine (norm_sum_le _ _).trans ((Finset.sum_le_sum fun y _ => alike x y).trans_eq ?_)
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_prod, Fintype.card_fin, nsmul_eq_mul, Nat.cast_mul]

end InsideKernel.Bets
