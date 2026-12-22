import InsideKernel.Currency
import InsideKernel.Leftover

/-!
# One law

The kernel began with four rules. Rule 3 was found to follow from rule 2 (`SideWeb.bounded`). Here rule 1 is found to
follow from rule 3, and so from rule 2 as well. What is left is one sentence: **nothing is ever less than nothing, however
many alike travellers go.**

**The start is free.** `start_is_free`: if the signed count of travellers is always zero at some size, then no loop has a
starting point. This is pure algebra. It needs no chances, no size and no echo. The reason is short. At the last size where
the signed count is not always zero, let one traveller at a time also make the trip `x`, and add up the counts. That is the old
count times one number, the value of `x` (`joined_spread`). Numbers do not mind in which order they are multiplied, so `x` after `y` counts
as much as `y` after `x`.

**The law.** `Law` says: send any number of alike travellers, along any ways, in any mixture, and let them finish in one
another's places. The count of what comes back is never below zero. Loops are read from the traveller with the highest
number. That is only a way of writing things down, and `Law.start` shows that it makes no difference.

* `Law.share_whole`: every yes-or-no question has a whole number as its share.
* `one_law_iff_quantum`: **Theorem 1 with one rule, one observer.** The law holds exactly for the traces of a finite quantum
  record.
* `one_law_for_a_web`, `one_law_everywhere`: the same for a web with any number of places.
* `two_are_enough`, `doubt_needs_a_cut`: if staying put counts as one, the law for two travellers already says that loops
  just multiply. Then every question is answered and no loop has a start. So whoever has a doubt or an arrow, and takes their
  own chances for the whole, is found out by two travellers.
* `only_a_whole_can_be_counted`: whoever sees only a part, and takes it for the whole, finds some crowd that counts less
  than nothing. The law holds only if the part is the whole, taken a whole number of times.
-/

namespace InsideKernel.Reconstruction

open scoped ComplexOrder

universe u v

/-! ## The start is free -/

section Start

/-- If the signed count of one traveller more is always zero, let one traveller at a time also make the trip `x`, and add up the
signed counts. That is the old signed count times one number: the value of `x`. -/
theorem joined_spread {M : Type*} [Mul M] {W : M → ℂ} {k : ℕ} (h : ∀ a, joined W (k + 1) a = 0) (x : M)
    (c : Fin k → M) : ∑ j, joined W k (Function.update c j (c j * x)) = W x * joined W k c := by
  have e := h (Fin.cons x c)
  rw [joined] at e
  simp only [Fin.cons_zero, Fin.tail_cons] at e
  exact (sub_eq_zero.mp e).symm

theorem start_is_free_at {M : Type*} [Semigroup M] {W : M → ℂ} {k : ℕ} (h : ∀ a, joined W (k + 1) a = 0)
    {c : Fin k → M} (hc : joined W k c ≠ 0) (x y : M) : W (x * y) = W (y * x) := by
  classical
  have split : ∀ x y, W y * (W x * joined W k c) = W (x * y) * joined W k c
      + ∑ i, ∑ j ∈ Finset.univ.erase i, joined W k (Function.update (Function.update c i (c i * x)) j (c j * y)) := by
    intro x y
    have twice : ∑ i, ∑ j, joined W k (Function.update (Function.update c i (c i * x)) j
        (Function.update c i (c i * x) j * y)) = W y * (W x * joined W k c) := by
      simp only [joined_spread h y]
      rw [← Finset.mul_sum, joined_spread h x]
    rw [← twice, ← joined_spread h (x * y), ← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i)]
    congr 1
    · rw [Function.update_self, Function.update_idem, mul_assoc]
    · exact Finset.sum_congr rfl fun j hj => by rw [Function.update_of_ne (Finset.ne_of_mem_erase hj)]
  have same : ∑ i, ∑ j ∈ Finset.univ.erase i, joined W k (Function.update (Function.update c i (c i * x)) j (c j * y))
      = ∑ i, ∑ j ∈ Finset.univ.erase i, joined W k (Function.update (Function.update c i (c i * y)) j (c j * x)) := by
    rw [Finset.sum_comm' (t' := Finset.univ) (s' := fun j => Finset.univ.erase j)
      (fun i j => by simp [ne_comm])]
    refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i hi => ?_
    rw [Function.update_comm (Finset.ne_of_mem_erase hi)]
  have e1 := split x y
  have e2 := split y x
  rw [same] at e1
  refine mul_right_cancel₀ hc ?_
  linear_combination e2 - e1

/-- **Rule 3 gives rule 1. No loop has a starting point.** If at some size the signed count of travellers is always zero,
then it does not matter where a loop is entered. -/
theorem start_is_free {M : Type*} [Semigroup M] (W : M → ℂ) : ∀ k : ℕ, (∀ a, joined W (k + 1) a = 0) →
    ∀ x y, W (x * y) = W (y * x) := by
  intro k
  induction k with
  | zero => exact fun h => start_is_free_at h (c := Fin.elim0) (by simp [joined])
  | succ k ih =>
    intro h
    by_cases h0 : ∀ a, joined W (k + 1) a = 0
    · exact ih h0
    · push Not at h0
      obtain ⟨c, hc⟩ := h0
      exact start_is_free_at h hc

end Start

/-! ## The law -/

section TheLaw

variable {M : Type*} [Monoid M] [StarMul M]

/-- **The law: nothing is ever less than nothing, however many go.** Journey `i` sends `k` alike travellers, traveller `t`
along `a i t`, and has them finish in one another's places as `σ i` says. The journeys are mixed with any numbers `c`. To
weigh the mixture, go out by one journey and come back by the echo of another. The trips close up into loops, and separate
loops multiply. The law says that the weight is never below zero. Each loop is read from its traveller with the highest
number, because it has to be written down somehow. Nothing is assumed about what happens if one starts elsewhere. -/
def Law (W : M → ℂ) : Prop :=
  ∀ (k m : ℕ) (σ : Fin m → Equiv.Perm (Fin k)) (a : Fin m → Fin k → M) (c : Fin m → ℂ),
    0 ≤ ∑ i, ∑ j, star (c i) * c j *
      side W (σ j * (σ i)⁻¹) fun t => star (a i ((σ i)⁻¹ t)) * a j ((σ i)⁻¹ t)

variable {W : M → ℂ} (H : Law W)
include H

/-- The law, with the journeys listed by any finite set. -/
theorem Law.listed (k : ℕ) {ι : Type} [Fintype ι] (σ : ι → Equiv.Perm (Fin k)) (a : ι → Fin k → M) (c : ι → ℂ) :
    0 ≤ ∑ i, ∑ j, star (c i) * c j *
      side W (σ j * (σ i)⁻¹) fun t => star (a i ((σ i)⁻¹ t)) * a j ((σ i)⁻¹ t) := by
  let e := Fintype.equivFin ι
  have h := H k (Fintype.card ι) (fun i => σ (e.symm i)) (fun i => a (e.symm i)) fun i => c (e.symm i)
  convert h using 1
  rw [← e.symm.sum_comp]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← e.symm.sum_comp]

omit [StarMul M] H in
/-- Comparing every exchange of places with every other, with its sign, counts each exchange once for each of them. -/
theorem sign_twice (k : ℕ) (W : M → ℂ) (e : M) :
    ∑ s : Equiv.Perm (Fin k), ∑ j : Equiv.Perm (Fin k), star ((Equiv.Perm.sign s : ℤ) : ℂ) *
        ((Equiv.Perm.sign j : ℤ) : ℂ) * side W (j * s⁻¹) (fun _ => e)
      = (k.factorial : ℂ) * joined W k fun _ => e := by
  have : ∀ s : Equiv.Perm (Fin k), ∑ j : Equiv.Perm (Fin k), star ((Equiv.Perm.sign s : ℤ) : ℂ) *
      ((Equiv.Perm.sign j : ℤ) : ℂ) * side W (j * s⁻¹) (fun _ => e) = joined W k fun _ => e := by
    intro s
    have shift := Equiv.sum_comp (Equiv.mulRight s⁻¹) fun j : Equiv.Perm (Fin k) =>
      ((Equiv.Perm.sign j : ℤ) : ℂ) * side W j fun _ => e
    simp only [Equiv.coe_mulRight] at shift
    rw [joined_eq_signedSum, signedSum_side, ← shift]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [Equiv.Perm.sign_mul, Equiv.Perm.sign_inv]
    simp only [star_intCast, Units.val_mul, Int.cast_mul]
    ring
  simp only [this, Finset.sum_const, Finset.card_univ, Fintype.card_perm, Fintype.card_fin, nsmul_eq_mul]

/-- **Every yes-or-no question has a whole number as its share.** A yes-or-no question is a way `e` that is its own echo and
changes nothing when it is asked again. Staying put is one of them, so what a place can hold is a whole number. -/
theorem Law.share_whole {e : M} (he : star e * e = e) : ∃ m : ℕ, W e = m := by
  have self : star e = e := by
    have := congrArg star he
    rwa [star_mul, star_star, he, eq_comm] at this
  have again : e * e = e := by rwa [self] at he
  have falls : ∀ k : ℕ, 0 ≤ (k.factorial : ℂ) * ∏ i ∈ Finset.range k, (W e - i) := fun k => by
    have h := H.listed k (fun s : Equiv.Perm (Fin k) => s) (fun _ _ => e) fun s => ((Equiv.Perm.sign s : ℤ) : ℂ)
    rw [← joined_const W e again, ← sign_twice k W e]
    simpa only [he] using h
  have h1 := falls 1
  simp only [Nat.factorial_one, Nat.cast_one, one_mul, Finset.prod_range_one, Nat.cast_zero, sub_zero] at h1
  have hr : W e = ((W e).re : ℂ) := Complex.ext (by simp) (by simpa using (Complex.nonneg_iff.mp h1).2.symm)
  obtain ⟨m, hm⟩ := whole_of_falling (W e).re (Complex.nonneg_iff.mp h1).1 fun k => by
    have h := falls k
    rw [hr] at h
    have e1 : (k.factorial : ℂ) * ∏ i ∈ Finset.range k, (((W e).re : ℂ) - i)
        = (((k.factorial : ℝ) * ∏ i ∈ Finset.range k, ((W e).re - (i : ℝ)) : ℝ) : ℂ) := by
      push_cast; rfl
    rw [e1] at h
    have h' : (0 : ℝ) ≤ (k.factorial : ℝ) * ∏ i ∈ Finset.range k, ((W e).re - (i : ℝ)) := by exact_mod_cast h
    exact (mul_nonneg_iff_of_pos_left (by positivity)).mp h'
  exact ⟨m, by rw [hr, hm]; norm_cast⟩

/-- Nobody can send more travellers than a place can hold: at one more than its size, the signed count is always zero. -/
theorem Law.full {m : ℕ} (hm : W 1 = m) (a : Fin (m + 1) → M) : joined W (m + 1) a = 0 := by
  have zero : ∑ s : Equiv.Perm (Fin (m + 1)), ∑ j : Equiv.Perm (Fin (m + 1)), star ((Equiv.Perm.sign s : ℤ) : ℂ) *
      ((Equiv.Perm.sign j : ℤ) : ℂ) * side W (j * s⁻¹) (fun _ => (1 : M)) = 0 := by
    rw [sign_twice, joined_const W 1 (one_mul 1), hm,
      Finset.prod_eq_zero (Finset.mem_range.mpr (Nat.lt_succ_self m)) (sub_self _), mul_zero]
  rw [joined_eq_signedSum]
  refine slope_zero (side W 1 fun t => star (star (a t)) * star (a t)) (signedSum W (m + 1) a)
    (∑ s : Equiv.Perm (Fin (m + 1)), ((Equiv.Perm.sign s : ℤ) : ℂ) * side W s⁻¹ fun t => star (a (s⁻¹ t))) fun z => ?_
  have h := H.listed (m + 1) (ι := Option (Equiv.Perm (Fin (m + 1)))) (fun o => o.elim 1 id)
    (fun o => o.elim (fun t => star (a t)) fun _ _ => 1) fun o => o.elim 1 fun s => z * ((Equiv.Perm.sign s : ℤ) : ℂ)
  convert h using 1
  simp only [Fintype.sum_option, Option.elim_none, Option.elim_some, id_eq, star_one, one_mul, inv_one, mul_one, star_star,
    Equiv.Perm.one_apply, Finset.sum_add_distrib]
  have e1 : ∑ s : Equiv.Perm (Fin (m + 1)), z * ((Equiv.Perm.sign s : ℤ) : ℂ) * side W s (fun t => a t)
      = z * signedSum W (m + 1) a := by
    rw [signedSum_side, Finset.mul_sum]
    exact Finset.sum_congr rfl fun s _ => mul_assoc _ _ _
  have e2 : ∑ s : Equiv.Perm (Fin (m + 1)), star (z * ((Equiv.Perm.sign s : ℤ) : ℂ)) *
      side W s⁻¹ (fun t => star (a (s⁻¹ t)))
      = star z * ∑ s : Equiv.Perm (Fin (m + 1)), ((Equiv.Perm.sign s : ℤ) : ℂ) *
        side W s⁻¹ fun t => star (a (s⁻¹ t)) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [star_mul', star_intCast, mul_assoc]
  have e3 : ∑ s : Equiv.Perm (Fin (m + 1)), ∑ j : Equiv.Perm (Fin (m + 1)),
      star (z * ((Equiv.Perm.sign s : ℤ) : ℂ)) * (z * ((Equiv.Perm.sign j : ℤ) : ℂ)) *
        side W (j * s⁻¹) (fun _ => (1 : M)) = 0 := by
    have : ∀ s j : Equiv.Perm (Fin (m + 1)),
        star (z * ((Equiv.Perm.sign s : ℤ) : ℂ)) * (z * ((Equiv.Perm.sign j : ℤ) : ℂ)) *
          side W (j * s⁻¹) (fun _ => (1 : M))
        = star z * z * (star ((Equiv.Perm.sign s : ℤ) : ℂ) * ((Equiv.Perm.sign j : ℤ) : ℂ) *
          side W (j * s⁻¹) (fun _ => (1 : M))) := fun s j => by
      rw [star_mul']; ring
    simp only [this, ← Finset.mul_sum]
    rw [zero, mul_zero]
  rw [e1, e2, e3]
  ring

/-- **The start is free.** The law gives rule 1: no loop has a starting point. -/
theorem Law.start (g h : M) : W (g * h) = W (h * g) := by
  obtain ⟨m, hm⟩ := H.share_whole (e := 1) (by rw [star_one, one_mul])
  exact start_is_free W m (H.full hm) g h

/-- The law gives all the rules the kernel began with. -/
theorem Law.rules : ∃ n : ℕ, Rules W n := by
  classical
  obtain ⟨m, hm⟩ := H.share_whole (e := 1) (by rw [star_one, one_mul])
  refine ⟨m, ⟨H.start, fun s c => ?_⟩, H.full hm, hm⟩
  have h := H 1 s.card (fun _ => 1) (fun i _ => (s.equivFin.symm i : M)) fun i => c (s.equivFin.symm i)
  convert h using 1
  rw [← Finset.sum_coe_sort s, ← s.equivFin.symm.sum_comp]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Finset.sum_coe_sort s, ← s.equivFin.symm.sum_comp]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [inv_one, mul_one, side_one, Fin.prod_univ_one]

end TheLaw

/-- Every finite quantum record obeys the law. -/
theorem QuantumWeb.law {M : Type*} [Monoid M] [StarMul M] {n : ℕ} (Q : QuantumWeb M n) :
    Law fun g => (Q.act g).trace := by
  intro k m σ a c
  let T : Fin m → Matrix (Fin k → Fin n) (Fin k → Fin n) ℂ := fun i => Matrix.of fun f g => ∏ t, Q.act (a i t) (f t) (g (σ i t))
  have key : ∀ i j, side (fun g => (Q.act g).trace) (σ j * (σ i)⁻¹)
      (fun t => star (a i ((σ i)⁻¹ t)) * a j ((σ i)⁻¹ t)) = ((T i).conjTranspose * T j).trace := by
    intro i j
    rw [side_map Q.act Matrix.trace, side_trace]
    simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.conjTranspose_apply]
    refine Finset.sum_congr rfl fun f _ => ?_
    have hi : ∀ u, (σ i)⁻¹ (σ i u) = u := (σ i).symm_apply_apply
    rw [← Equiv.prod_comp (σ i)]
    simp only [Equiv.Perm.mul_apply, hi, map_mul, Q.echo, Matrix.mul_apply, Matrix.conjTranspose_apply]
    rw [Finset.prod_univ_sum, Fintype.piFinset_univ]
    refine Finset.sum_congr rfl fun h _ => ?_
    rw [Finset.prod_mul_distrib]
    simp only [T, Matrix.of_apply, star_prod]
  have h := (Matrix.posSemidef_conjTranspose_mul_self (∑ i, c i • T i)).trace_nonneg
  convert h using 1
  rw [Matrix.conjTranspose_sum, Matrix.sum_mul]
  simp only [Matrix.conjTranspose_smul, Matrix.mul_sum, Matrix.trace_sum, Matrix.smul_mul, Matrix.mul_smul,
    Matrix.trace_smul, smul_eq_mul, key, mul_assoc]
  exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => mul_left_comm _ _ _

/-- **Theorem 1 with one rule.** The loops of one observer obey the law exactly if they are the loops of a finite quantum
record: complex matrices, joined by multiplying, with the value of a loop its trace. No size is assumed, no boundedness,
and no freedom of the start. -/
theorem one_law_iff_quantum {M : Type*} [Monoid M] [StarMul M] (W : M → ℂ) :
    Law W ↔ ∃ (n : ℕ) (Q : QuantumWeb M n), ∀ g, (Q.act g).trace = W g := by
  constructor
  · intro H
    obtain ⟨n, h⟩ := H.rules
    exact ⟨n, (rules_iff_quantum W n).mp h⟩
  · rintro ⟨n, Q, hQ⟩
    rw [show W = fun g => (Q.act g).trace from funext fun g => (hQ g).symm]
    exact Q.law

/-! ## The law for a web of many places -/

section Web

variable {V : Type u} {L : Links.{u, v} V}

open Classical in
/-- The value of any step in a web with finitely many places: that of a round trip, nothing for a step that does not return
or cannot be made, and for staying put wherever one is, the sum over all places. -/
noncomputable def anyStep [Fintype V] (W : ∀ x, L.Hom x x → ℂ) : L.Step → ℂ
  | .nil => 0
  | .stay => ∑ x, W x (L.id x)
  | .link (x := x) (y := y) g => if e : y = x then W x (e ▸ g) else 0

theorem anyStep_loop [Fintype V] (W : ∀ x, L.Hom x x → ℂ) {x : V} (g : L.Hom x x) :
    anyStep W (.link g) = W x g := by simp [anyStep]

/-- **One law for a web.** Let the travellers start at any places of the web and finish at one another's places, or
anywhere. The count is never below zero exactly if the web is a web of finite quantum records. That loops have no starting
point, also between different places, is not asked for. It follows. -/
theorem one_law_for_a_web [Fintype V] (L : Links.{u, v} V) (W : ∀ x, L.Hom x x → ℂ) :
    Law (anyStep W) ↔ ∃ (n : V → ℕ) (Q : RecordWeb L n), ∀ x g, (Q.act g).trace = W x g := by
  constructor
  · intro H
    refine (bounded_web_iff_quantum L W).mp ⟨fun {x y} g h => ?_, fun {x y} k g c => ?_, fun x => ?_⟩
    · have := H.start (.link g) (.link h)
      rwa [Links.Step.link_mul, Links.Step.link_mul, anyStep_loop, anyStep_loop] at this
    · have h := H 1 k (fun _ => 1) (fun i _ => .link (g i)) c
      convert h using 1
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [inv_one, mul_one, side_one, Fin.prod_univ_one, Links.Step.star_link, Links.Step.link_mul, anyStep_loop]
    · obtain ⟨m, h⟩ := H.rules
      refine ⟨m, fun a => ?_⟩
      have := h.bounded fun i => .link (a i)
      rw [joined_comp (fun g : L.Hom x x => (.link g : L.Step)) fun g h => (Links.Step.link_mul g h).symm] at this
      rw [← joined_eq_signedSum]
      simpa only [anyStep_loop] using this
  · rintro ⟨n, Q, hQ⟩
    obtain ⟨J, h1, h0, -⟩ := side_by_side n
    obtain ⟨T, -, hT⟩ := Q.whole J h1 h0
    refine (one_law_iff_quantum _).mpr ⟨_, T, fun a => ?_⟩
    rw [hT]
    cases a with
    | nil => rfl
    | stay =>
      rw [total_stay]
      exact Finset.sum_congr rfl fun x _ => by rw [← hQ, Q.act_id, Matrix.trace_one, Fintype.card_fin]
    | @link x y g =>
      by_cases e : y = x
      · subst e; rw [total_loop, anyStep_loop, hQ]
      · rw [total_ne _ e]; simp [anyStep, e]

/-- **One law, everywhere.** A web of any size, also one without end, is a web of finite quantum records exactly if the law
holds in every finite part of it. -/
theorem one_law_everywhere (L : Links.{u, v} V) (W : ∀ x, L.Hom x x → ℂ) :
    (∀ F : Finset V, Law (anyStep (L := L.sub F) fun x g => W x g)) ↔
      ∃ (n : V → ℕ) (Q : RecordWeb L n), ∀ x g, (Q.act g).trace = W x g := by
  classical
  constructor
  · intro H
    have B : ∀ F : Finset V, BoundedWeb (L.sub F) fun x g => W x g := fun F =>
      (bounded_web_iff_quantum _ _).mpr ((one_law_for_a_web _ _).mp (H F))
    refine (bounded_web_iff_quantum L W).mp ⟨fun {x y} g h => ?_, fun {x y} k g c => ?_, fun x => ?_⟩
    · exact (B {x, y}).cyc (x := ⟨x, by simp⟩) (y := ⟨y, by simp⟩) g h
    · exact (B {x, y}).pos (x := ⟨x, by simp⟩) (y := ⟨y, by simp⟩) k g c
    · obtain ⟨k, hk⟩ := (B {x}).bounded ⟨x, by simp⟩
      exact ⟨k, hk⟩
  · rintro ⟨n, Q, hQ⟩ F
    exact (one_law_for_a_web _ _).mpr ⟨fun x => n x, Q.sub F, fun x g => hQ x g⟩

end Web

/-! ## Two are enough -/

section Two

variable {M : Type*} [Monoid M] [StarMul M]

omit [StarMul M] in
/-- Two travellers who finish in each other's places make one loop. -/
theorem side_swap (W : M → ℂ) (x : Fin 2 → M) : side W (Equiv.swap 0 1) x = W (x 1 * x 0) := by
  have h := side_join W (k := 1) 1 0 x
  rw [side_one, Fin.prod_univ_one, Function.update_self] at h
  have e : Equiv.Perm.decomposeFin.symm (((1 : Equiv.Perm (Fin 1)) 0).succ, (1 : Equiv.Perm (Fin 1))) = Equiv.swap 0 1 :=
    Equiv.Perm.decomposeFin_symm_of_one _
  rw [e] at h
  exact h

/-- The law, asked of two travellers only. -/
def LawOfTwo (W : M → ℂ) : Prop :=
  ∀ (m : ℕ) (σ : Fin m → Equiv.Perm (Fin 2)) (a : Fin m → Fin 2 → M) (c : Fin m → ℂ),
    0 ≤ ∑ i, ∑ j, star (c i) * c j *
      side W (σ j * (σ i)⁻¹) fun t => star (a i ((σ i)⁻¹ t)) * a j ((σ i)⁻¹ t)

theorem Law.two {W : M → ℂ} (law : Law W) : LawOfTwo W := law 2

/-- **Two journeys, counted by hand.** In the first journey both travellers stay at home. In the second one goes out by `g`,
the other comes back by its echo, and they finish in each other's places. Take the first `s` times and take the second away.

An example. Let staying put count as one, let out and back leave `p`, and let back and out leave `q`. With `s = p` the count is
`p * (q - p)`. With out and back exchanged it is `q * (p - q)`. Together they come to `-(p - q) ^ 2`. -/
theorem LawOfTwo.by_hand {W : M → ℂ} (two : LawOfTwo W) (g : M) (s : ℝ) :
    0 ≤ (s : ℂ) ^ 2 * W 1 ^ 2 - 2 * s * W (star g * g) + W (g * star g) * W (star g * g) := by
  have h := two 2 ![1, Equiv.swap 0 1] ![![1, 1], ![g, star g]] ![(s : ℂ), -1]
  have s2 : (Equiv.swap (0 : Fin 2) 1) * (Equiv.swap (0 : Fin 2) 1) = 1 := Equiv.swap_mul_self _ _
  simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_fin_one, inv_one, mul_one,
    one_mul, Equiv.swap_inv, s2, side_one, side_swap, Fin.prod_univ_two, Equiv.Perm.one_apply, Equiv.swap_apply_left,
    Equiv.swap_apply_right, star_one, star_star, RCLike.star_def, Complex.conj_ofReal, map_neg, map_one] at h
  convert h using 1
  ring

/-- If a number can be added as often as you like, forwards or backwards, and the sum never falls below zero, it is zero. -/
theorem nothing_to_add {a k : ℂ} (h : ∀ r : ℝ, 0 ≤ (r : ℂ) * a + k) : a = 0 := by
  have h0 := Complex.le_def.mp (h 0)
  have h1 := Complex.le_def.mp (h 1)
  simp only [Complex.ofReal_zero, zero_mul, zero_add, Complex.ofReal_one, one_mul, Complex.add_re, Complex.add_im,
    Complex.zero_re, Complex.zero_im] at h0 h1
  have im : a.im = 0 := by linarith [h0.2, h1.2]
  refine Complex.ext ?_ im
  by_contra re
  have h2 := (Complex.le_def.mp (h (-(k.re + 1) / a.re))).1
  rw [Complex.add_re, Complex.re_ofReal_mul, div_mul_cancel₀ _ re, Complex.zero_re] at h2
  linarith

/-- **Two travellers are enough.** Let staying put count as one, as it does for everyone who reckons with chances, and ask the
law of two travellers only. Then loops just multiply. The reason: let one traveller go by `g` while the other stays, and take
away the same journey with the two exchanged. That counts nothing at all, so it cannot change any other count. -/
theorem two_are_enough {W : M → ℂ} (two : LawOfTwo W) (one : W 1 = 1) (g h : M) : W (g * h) = W g * W h := by
  have A : ∀ c : ℂ, 0 ≤ star c * (W g * W h - W (g * h)) + c * (W (star h) * W (star g) - W (star h * star g))
      + W (star h * h) := fun c => by
    have t := two 3 ![1, Equiv.swap 0 1, 1] ![![star g, 1], ![star g, 1], ![1, h]] ![c, -c, 1]
    have s2 : (Equiv.swap (0 : Fin 2) 1) * (Equiv.swap (0 : Fin 2) 1) = 1 := Equiv.swap_mul_self _ _
    simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two, Matrix.cons_val_fin_one,
      Matrix.tail_cons, Matrix.head_cons, inv_one, mul_one, one_mul, Equiv.swap_inv, s2, side_one, side_swap,
      Fin.prod_univ_two, Equiv.Perm.one_apply, Equiv.swap_apply_left, Equiv.swap_apply_right, star_one, star_star, star_neg,
      one] at t
    convert t using 1
    ring
  have a1 := nothing_to_add (a := (W g * W h - W (g * h)) + (W (star h) * W (star g) - W (star h * star g)))
    (k := W (star h * h)) fun r => by
      have := A r
      rw [RCLike.star_def, Complex.conj_ofReal] at this
      convert this using 1
      ring
  have a2 := nothing_to_add (a := -Complex.I * (W g * W h - W (g * h)) + Complex.I * (W (star h) * W (star g) - W (star h * star g)))
    (k := W (star h * h)) fun r => by
      have := A (r * Complex.I)
      rw [RCLike.star_def, map_mul, Complex.conj_ofReal, Complex.conj_I] at this
      convert this using 1
      ring
  have e : Complex.I * (2 * (W g * W h - W (g * h))) = 0 := by linear_combination Complex.I * a1 - a2
  have := (mul_eq_zero.mp ((mul_eq_zero.mp e).resolve_left Complex.I_ne_zero)).resolve_left two_ne_zero
  exact (sub_eq_zero.mp this).symm

/-- **Doubt needs a cut.** The same in words that matter. If staying put counts as one and the law holds for two travellers,
then every yes-or-no question is answered, and no loop has a starting point. So there is no doubt, no arrow and no clock. -/
theorem doubt_needs_a_cut {W : M → ℂ} (two : LawOfTwo W) (one : W 1 = 1) :
    (∀ e, star e * e = e → W e = 0 ∨ W e = 1) ∧ ∀ g h, W (g * h) = W (h * g) := by
  have mult := two_are_enough two one
  refine ⟨fun e he => ?_, fun g h => by rw [mult, mult, mul_comm]⟩
  have self : star e = e := by
    have := congrArg star he
    rwa [star_mul, star_star, he, eq_comm] at this
  have twice : W e * (W e - 1) = 0 := by
    rw [self] at he
    rw [mul_sub, mul_one, ← mult, he, sub_self]
  rcases mul_eq_zero.mp twice with h | h
  · exact Or.inl h
  · exact Or.inr (sub_eq_zero.mp h)

end Two

/-! ## Who sees only a part -/

open Matrix Kronecker in
/-- **Only a whole can be counted.** What a part has of the whole is a table `ρ`. Read loops with it as if it were
everything. Then the law holds exactly if `ρ` is a whole number of times the table of the whole. Otherwise some crowd of
alike travellers comes back with less than nothing. So someone inside can find out that they do not see everything. -/
theorem only_a_whole_can_be_counted {n : ℕ} (ρ : Matrix (Fin n) (Fin n) ℂ) :
    Law (fun a : Matrix (Fin n) (Fin n) ℂ => trace (ρ * a)) ↔ ∃ m : ℕ, ρ = (m : ℂ) • 1 := by
  constructor
  · intro H
    obtain ⟨c, hc⟩ := (no_start_iff_unsure ρ).mp H.start
    rcases Nat.eq_zero_or_pos n with h0 | h0
    · subst h0; exact ⟨0, Subsingleton.elim _ _⟩
    · let o : Fin n := ⟨0, h0⟩
      obtain ⟨m, hm⟩ := H.share_whole (e := Matrix.single o o 1) (by
        rw [Matrix.star_eq_conjTranspose, Matrix.conjTranspose_single, star_one, Matrix.single_mul_single_same, one_mul])
      refine ⟨m, ?_⟩
      have hm' : trace (ρ * Matrix.single o o 1) = (m : ℂ) := hm
      have hc' : trace (ρ * Matrix.single o o 1) = c := by rw [hc]; simp [Matrix.trace_single_eq_same]
      rw [hc, ← hm', hc']
  · rintro ⟨m, rfl⟩
    refine (one_law_iff_quantum _).mpr ?_
    let e : Fin n × Fin m ≃ Fin (Fintype.card (Fin n × Fin m)) := Fintype.equivFin _
    refine ⟨_, ⟨⟨⟨fun a => (a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)).submatrix e.symm e.symm, ?_⟩, fun a b => ?_⟩,
      fun a => ?_⟩, fun a => ?_⟩
    · rw [Matrix.one_kronecker_one, Matrix.submatrix_one_equiv]
    · rw [Matrix.submatrix_mul_equiv, ← Matrix.mul_kronecker_mul, one_mul]
    · change ((star a) ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)).submatrix e.symm e.symm
        = ((a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)).submatrix e.symm e.symm).conjTranspose
      rw [Matrix.conjTranspose_submatrix, Matrix.conjTranspose_kronecker, Matrix.conjTranspose_one]
      rfl
    · change Matrix.trace ((a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)).submatrix e.symm e.symm) = _
      have : Matrix.trace ((a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)).submatrix e.symm e.symm)
          = Matrix.trace (a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)) :=
        e.symm.sum_comp fun p => (a ⊗ₖ (1 : Matrix (Fin m) (Fin m) ℂ)) p p
      rw [this, Matrix.trace_kronecker, Matrix.trace_one, Fintype.card_fin, Matrix.smul_mul, Matrix.one_mul,
        Matrix.trace_smul, smul_eq_mul, mul_comm]

end InsideKernel.Reconstruction
