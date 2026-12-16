import InsideKernel.Patterns

/-!
# Leaps: what the rules say about minds, machines and living things

Short statements behind `LEAPS.md`. Most are known in their own fields under other names. What is ours is
that they are stated together and checked against the same definitions as the kernel.

**Seeing**
* `blind_spot`, `always_wrong_somewhere`: a bounded observer in a larger world must mistake one world for
  another, whatever rule it judges by.
* `second_look`: another observer's record can always tell those two apart.
* `no_full_self_portrait`: no bounded observer holds a full record of itself and of anything else.
* `bottleneck_table_zero`: the size test for anything that squeezes the world through `d` numbers.

**Loops that do not close**
* `closes_iff_scale`: steps fit one scale exactly when every triangle closes.

**Asking in order**
* `same_answers_balance`: for yes or no questions, the total chance of two equal answers does not depend on
  the order.
* `order_or_memory`: if asking a second question never shakes the first answer, the order cannot matter.

**Full and edge**
* `full_is_edge`: the signed sum of all loops of a system vanishes exactly when some push never dies away.
* `no_edge_without_a_feeding_loop`: if every part fades by itself and no loop feeds itself, there is no
  such push.
* `one_rest_without_a_feeding_loop`: if besides every push keeps its direction, such a system cannot settle in two different ways.

**One answer or many**
* `every_size_allowed`: the rules admit a world of every size, so they fix the form and not the world.
* `one_view`: if each round of comparing shrinks every difference, all starting views end at one.
* `world_corrects`, `echo_keeps`: letting the world correct a fixed share does that. Listening only to
  oneself keeps every view.
* `agreement_keeps_the_average`: a group that listens only to itself can agree and stay just as wrong.
-/

namespace InsideKernel.Reconstruction

open scoped ComplexOrder

universe u v

/-! ## Seeing -/

section Seeing

variable {World Record : Type*} [Fintype World] [Fintype Record]

/-- **Illusions are unavoidable.** If the world can be in more states than the record, two different
worlds leave the same record. -/
theorem blind_spot (h : Fintype.card Record < Fintype.card World) (see : World → Record) :
    ∃ a b, a ≠ b ∧ see a = see b :=
  Fintype.exists_ne_map_eq_of_card_lt see h

/-- **They cannot be found from inside.** Whatever rule the observer uses to say which world it is in, it
is wrong about some world. -/
theorem always_wrong_somewhere (h : Fintype.card Record < Fintype.card World) (see : World → Record)
    (judge : Record → World) : ∃ w, judge (see w) ≠ w := by
  obtain ⟨a, b, hab, he⟩ := blind_spot h see
  by_contra hc
  push Not at hc
  exact hab ((hc a).symm.trans ((congrArg judge he).trans (hc b)))

omit [Fintype World] [Fintype Record] in
/-- **Another route can find them.** For any two worlds an observer confuses, one yes or no from somewhere
else is enough to tell them apart, and the two records together then do. -/
theorem second_look (see : World → Record) {a b : World} (hab : a ≠ b) :
    ∃ other : World → Bool, (see a, other a) ≠ (see b, other b) := by
  classical
  exact ⟨fun w => decide (w = a), fun h => by simpa [hab.symm] using congrArg Prod.snd h⟩

/-- **No full self-portrait.** An observer with finitely many states cannot hold a record of its own state
together with anything else that can vary. -/
theorem no_full_self_portrait {Self Rest : Type*} [Fintype Self] [Fintype Rest] [Nonempty Self]
    (h : 1 < Fintype.card Rest) (portrait : Self × Rest → Self) : ¬ Function.Injective portrait := by
  intro hi
  have h1 := Fintype.card_le_of_injective portrait hi
  rw [Fintype.card_prod] at h1
  have h2 : 0 < Fintype.card Self := Fintype.card_pos
  nlinarith

open Matrix in
/-- **The size test for any bottleneck.** If every answer is worked out from `d` numbers, then every table
of `d + 1` situations against `d + 1` answers has determinant zero. The eye (`d = 3`) and the last layer
of a language model are examples. -/
theorem bottleneck_table_zero {d : ℕ} (situations : Matrix (Fin (d + 1)) (Fin d) ℝ)
    (answers : Matrix (Fin d) (Fin (d + 1)) ℝ) : (situations * answers).det = 0 := by
  by_contra h
  have h1 := Matrix.rank_of_isUnit _ ((Matrix.isUnit_iff_isUnit_det _).mpr (isUnit_iff_ne_zero.mpr h))
  have h2 := Matrix.rank_mul_le_left situations answers
  have h3 := Matrix.rank_le_width situations
  rw [h1, Fintype.card_fin] at h2
  omega

end Seeing

/-! ## Loops that do not close -/

/-- **One scale, or a loop that does not close.** Give every ordered pair a step. The steps come from
places on a single scale exactly when every triangle adds up to zero. Where a triangle does not close,
each step can be fine by itself and the whole still has no place to stand, as in an impossible drawing,
a circle of exchange rates that makes money, or a circle of votes. -/
theorem closes_iff_scale {P : Type*} [Nonempty P] (step : P → P → ℝ) :
    (∀ x y z, step x y + step y z + step z x = 0) ↔ ∃ place : P → ℝ, ∀ x y, step x y = place y - place x := by
  constructor
  · intro h
    let o := Classical.arbitrary P
    refine ⟨step o, fun x y => ?_⟩
    have h0 : step o o = 0 := by linarith [h o o o]
    linarith [h o x y, h o y o]
  · rintro ⟨place, h⟩ x y z
    rw [h, h, h]
    ring

/-! ## Asking in order -/

section Asking

variable {R : Type*} [Ring R]

/-- **The same-answer balance.** `A` and `B` are yes or no questions. Asking `A` and then `B` is `A B A`
for two yeses and `(1 - A) (1 - B) (1 - A)` for two noes. Their sum is the same in the other order. So the
chance of two equal answers cannot depend on which question came first. -/
theorem same_answers_balance {A B : R} (hA : A * A = A) (hB : B * B = B) :
    A * B * A + (1 - A) * (1 - B) * (1 - A) = B * A * B + (1 - B) * (1 - A) * (1 - B) := by
  have e1 : (1 - A) * (1 - B) * (1 - A) = 1 - A - B + A * B + B * A - A * B * A + (A * A - A) := by
    noncomm_ring
  have e2 : (1 - B) * (1 - A) * (1 - B) = 1 - A - B + A * B + B * A - B * A * B + (B * B - B) := by
    noncomm_ring
  rw [e1, e2, hA, hB]
  abel

/-- **Order or memory.** If a yes to `A` always survives the asking of `B`, then `A` and `B` can be asked
in either order with the same result. So a mind whose answers depend on the order, and which still stands
by what it has said, must be keeping a further record of having said it. -/
theorem order_or_memory [StarRing R] {A B : R} (hA : star A = A) (hB : star B = B)
    (keeps : (1 - A) * B * A = 0) : A * B = B * A := by
  have h1 : B * A = A * B * A := by
    have : B * A - A * B * A = 0 := by rw [← keeps]; noncomm_ring
    exact sub_eq_zero.mp this
  have h2 : A * B = A * B * A := by
    have := congrArg star h1
    simpa only [star_mul, hA, hB, mul_assoc] using this
  rw [h2, ← h1]

end Asking

/-! ## Full and edge -/

section Edge

open Matrix

/-- **Full and edge are the same equation.** Let `A` say how the parts of a system push one another. The
signed sum over all its loops, the sum that rule 3 sets to zero above the size of a record, is zero
exactly when there is a push that is never answered: the edge, where return stops. -/
theorem full_is_edge {n : ℕ} (A : Matrix (Fin n) (Fin n) ℂ) :
    signedSum trace n (fun _ => A) = 0 ↔ ∃ v ≠ 0, A *ᵥ v = 0 := by
  rw [meter_last, Matrix.exists_mulVec_eq_zero_iff, mul_eq_zero, or_iff_right]
  exact_mod_cast n.factorial_ne_zero

variable {n : ℕ}

/-- The strength of the loops in `σ`: the product of the pushes along every part that `σ` moves. -/
noncomputable def loop (J : Matrix (Fin n) (Fin n) ℝ) (σ : Equiv.Perm (Fin n)) : ℝ :=
  ∏ i, if σ i = i then 1 else J (σ i) i

theorem loop_disjoint (J : Matrix (Fin n) (Fin n) ℝ) {σ τ : Equiv.Perm (Fin n)} (h : σ.Disjoint τ) :
    loop J (σ * τ) = loop J σ * loop J τ := by
  rw [loop, loop, loop, ← Finset.prod_mul_distrib]
  refine Finset.prod_congr rfl fun i _ => ?_
  rcases h i with hi | hi
  · by_cases ht : τ i = i
    · simp [Equiv.Perm.mul_apply, ht, hi]
    · have hs : σ (τ i) = τ i := (h (τ i)).resolve_right fun h' => ht (τ.injective h')
      simp [Equiv.Perm.mul_apply, hs, hi, ht]
  · simp [Equiv.Perm.mul_apply, hi]

/-- Reversing every push multiplies a loop by `-1` for each part it moves. -/
theorem loop_neg (J : Matrix (Fin n) (Fin n) ℝ) (σ : Equiv.Perm (Fin n)) :
    loop (-J) σ = (-1) ^ (Finset.univ.filter fun i => σ i ≠ i).card * loop J σ := by
  have : ∏ i, (if σ i = i then (1 : ℝ) else -1) = (-1) ^ (Finset.univ.filter fun i => σ i ≠ i).card := by
    rw [Finset.prod_ite, Finset.prod_const_one, one_mul, Finset.prod_const]
  rw [← this, loop, loop, ← Finset.prod_mul_distrib]
  refine Finset.prod_congr rfl fun i _ => ?_
  by_cases h : σ i = i <;> simp [h]

/-- If no loop feeds itself, every way of covering the system with separate loops counts the same way. -/
theorem covers_agree (J : Matrix (Fin n) (Fin n) ℝ)
    (h : ∀ σ : Equiv.Perm (Fin n), σ.IsCycle → loop J σ ≤ 0) (σ : Equiv.Perm (Fin n)) :
    0 ≤ ((Equiv.Perm.sign σ : ℤ) : ℝ) * loop (-J) σ := by
  induction σ using Equiv.Perm.cycle_induction_on with
  | base_one => simp [loop]
  | base_cycles σ hσ =>
    have hs : ((Equiv.Perm.sign σ : ℤ) : ℝ) = -(-1) ^ (Finset.univ.filter fun i => σ i ≠ i).card := by
      have hf : σ.supportFinset = Finset.univ.filter fun i => σ i ≠ i := by
        ext i; simp
      rw [hσ.sign, hf]; push_cast; rfl
    rw [hs, loop_neg, ← mul_assoc, neg_mul, ← mul_pow, neg_one_mul, neg_neg, one_pow, neg_one_mul]
    linarith [h σ hσ]
  | induction_disjoint σ τ hd _ h1 h2 =>
    rw [Equiv.Perm.sign_mul, loop_disjoint _ hd]
    have := mul_nonneg h1 h2
    push_cast
    linarith

/-- If every part fades by itself and no loop feeds itself, the signed sum of all loops cannot vanish. -/
theorem covers_pos (J : Matrix (Fin n) (Fin n) ℝ) (fades : ∀ i, J i i < 0)
    (h : ∀ σ : Equiv.Perm (Fin n), σ.IsCycle → loop J σ ≤ 0) : 0 < (-J).det := by
  rw [Matrix.det_apply']
  have split : ∀ σ : Equiv.Perm (Fin n), ((Equiv.Perm.sign σ : ℤ) : ℝ) * ∏ i, (-J) (σ i) i
      = (∏ i, if σ i = i then -J i i else 1) * (((Equiv.Perm.sign σ : ℤ) : ℝ) * loop (-J) σ) := by
    intro σ
    have : ∏ i, (-J) (σ i) i = (∏ i, if σ i = i then -J i i else 1) * loop (-J) σ := by
      rw [loop, ← Finset.prod_mul_distrib]
      refine Finset.prod_congr rfl fun i _ => ?_
      by_cases hi : σ i = i <;> simp [hi]
    rw [this]; ring
  simp only [split]
  have front : ∀ σ : Equiv.Perm (Fin n), 0 < ∏ i, if σ i = i then -J i i else 1 := fun σ =>
    Finset.prod_pos fun i _ => by split_ifs <;> linarith [fades i]
  refine Finset.sum_pos' (fun σ _ => mul_nonneg (front σ).le (covers_agree J h σ))
    ⟨1, Finset.mem_univ _, ?_⟩
  have : ((Equiv.Perm.sign (1 : Equiv.Perm (Fin n)) : ℤ) : ℝ) * loop (-J) 1 = 1 := by simp [loop]
  rw [this, mul_one]
  exact front 1

/-- **No edge without a loop that feeds itself.** If every part fades by itself and every loop of pushes
opposes itself, then every push is answered: no direction is left where return stops. So at any edge, some
loop must be feeding itself. Biologists know this as the first rule of Thomas. -/
theorem no_edge_without_a_feeding_loop (J : Matrix (Fin n) (Fin n) ℝ) (fades : ∀ i, J i i < 0)
    (h : ∀ σ : Equiv.Perm (Fin n), σ.IsCycle → loop J σ ≤ 0) {v : Fin n → ℝ} (hv : J *ᵥ v = 0) :
    v = 0 := by
  by_contra hn
  have h0 : J.det = 0 := Matrix.exists_mulVec_eq_zero_iff.mp ⟨v, hn, hv⟩
  have := covers_pos J fades h
  rw [Matrix.det_neg, h0, mul_zero] at this
  exact lt_irrefl _ this

/-- **Two ways to settle need a loop that feeds itself.** Let `f x i` be how fast part `i` changes when the
system is in state `x`. Suppose every part fades by itself, each part pushes each other part in one fixed
direction `s`, and no loop of those pushes feeds itself. Then no two states change in the same way. In
particular there is at most one state of rest. Nothing is assumed smooth. -/
theorem one_rest_without_a_feeding_loop (f : (Fin n → ℝ) → Fin n → ℝ) (s : Matrix (Fin n) (Fin n) ℝ)
    (fades : ∀ i x a b, a < b → f (Function.update x i b) i < f (Function.update x i a) i)
    (pushes : ∀ i j, i ≠ j → ∀ x a b, ∃ c, 0 ≤ c ∧
      f (Function.update x j b) i - f (Function.update x j a) i = c * s i j * (b - a))
    (h : ∀ σ : Equiv.Perm (Fin n), σ.IsCycle → loop s σ ≤ 0) {x y : Fin n → ℝ} (hxy : f x = f y) :
    x = y := by
  classical
  let z : ℕ → Fin n → ℝ := fun k j => if (j : ℕ) < k then x j else y j
  have z0 : z 0 = y := by funext j; simp [z]
  have zn : z n = x := by funext j; simp [z]
  have zx : ∀ j : Fin n, z (j + 1) = Function.update (z j) j (x j) := by
    intro j
    funext l
    by_cases hl : l = j
    · subst hl; simp [z]
    · have hl' : (l : ℕ) ≠ j := fun h' => hl (Fin.ext h')
      have : (l : ℕ) < j + 1 ↔ (l : ℕ) < j := by omega
      simp [z, Function.update_of_ne hl, this]
  have zy : ∀ j : Fin n, Function.update (z j) j (y j) = z j := by
    intro j
    funext l
    by_cases hl : l = j
    · subst hl; simp [z]
    · simp [Function.update_of_ne hl]
  choose c hc0 hc using fun (i j : Fin n) (hij : i ≠ j) => pushes i j hij (z j) (y j) (x j)
  let A : Matrix (Fin n) (Fin n) ℝ := Matrix.of fun i j => if hij : i = j then
      (if x j = y j then -1 else (f (z (j + 1)) i - f (z j) i) / (x j - y j)) else c i j hij * s i j
  have step : ∀ i j : Fin n, f (z (j + 1)) i - f (z j) i = A i j * (x j - y j) := by
    intro i j
    by_cases hij : i = j
    · subst hij
      by_cases hx : x i = y i
      · have : z (i + 1) = z i := by rw [zx, hx, zy]
        simp [this, hx]
      · have : x i - y i ≠ 0 := sub_ne_zero.mpr hx
        simp [A, hx, div_mul_cancel₀ _ this]
    · have := hc i j hij
      rw [← zx, zy] at this
      rw [this]
      simp [A, hij]
  have hdiag : ∀ i, A i i < 0 := by
    intro i
    by_cases hx : x i = y i
    · simp [A, hx]
    · rw [show A i i = (f (z (i + 1)) i - f (z i) i) / (x i - y i) by simp [A, hx], zx]
      nth_rewrite 2 [← zy i]
      rcases lt_or_gt_of_ne hx with hlt | hgt
      · exact div_neg_of_pos_of_neg (by linarith [fades i (z i) _ _ hlt]) (by linarith)
      · exact div_neg_of_neg_of_pos (by linarith [fades i (z i) _ _ hgt]) (by linarith)
  have hloop : ∀ σ : Equiv.Perm (Fin n), σ.IsCycle → loop A σ ≤ 0 := by
    intro σ hσ
    have : loop A σ = (∏ i, if hi : σ i = i then 1 else c (σ i) i hi) * loop s σ := by
      rw [loop, loop, ← Finset.prod_mul_distrib]
      refine Finset.prod_congr rfl fun i _ => ?_
      by_cases hi : σ i = i <;> simp [A, hi]
    rw [this]
    refine mul_nonpos_of_nonneg_of_nonpos (Finset.prod_nonneg fun i _ => ?_) (h σ hσ)
    split_ifs with hi
    · exact zero_le_one
    · exact hc0 _ _ hi
  have total : A *ᵥ (x - y) = 0 := by
    funext i
    have t : ∑ j : Fin n, (f (z (j + 1)) i - f (z j) i) = f (z n) i - f (z 0) i := by
      rw [Fin.sum_univ_eq_sum_range (fun k => f (z (k + 1)) i - f (z k) i) n,
        Finset.sum_range_sub fun k => f (z k) i]
    have e : (A *ᵥ (x - y)) i = ∑ j : Fin n, (f (z (j + 1)) i - f (z j) i) := by
      simp only [Matrix.mulVec, dotProduct, Pi.sub_apply, step]
    rw [e, t, zn, z0, hxy, sub_self]
    rfl
  exact sub_eq_zero.mp (no_edge_without_a_feeding_loop A hdiag hloop total)

end Edge

/-! ## One answer or many -/

section Answers

/-- **The rules allow a world of every size.** Whatever the observers and their links, and for every whole
number `m`, there are values that obey both rules with size `m` for everyone. So the rules fix the form of a
world. They do not pick one world. -/
theorem every_size_allowed {V : Type u} (L : Links.{u, v} V) (m : ℕ) : SideWeb L fun _ _ => (m : ℂ) := by
  let Q : RecordWeb L fun _ => m :=
    { act := fun _ => 1
      act_id := fun _ => rfl
      act_comp := fun _ _ => (Matrix.one_mul 1).symm
      act_echo := fun _ => Matrix.conjTranspose_one.symm }
  have h := Q.side_web
  have e : (fun (x : V) (g : L.Hom x x) => (Q.act g).trace) = fun _ _ => (m : ℂ) := by
    funext x g
    change Matrix.trace (1 : Matrix (Fin m) (Fin m) ℂ) = m
    rw [Matrix.trace_one, Fintype.card_fin]
  rwa [e] at h

open Filter Topology NNReal in
/-- **When there is only one view.** If each round of comparing shrinks every difference by at least a
fixed share, there is exactly one view that comparing leaves alone, and every starting view ends there. -/
theorem one_view {X : Type*} [MetricSpace X] [CompleteSpace X] [Nonempty X] {K : ℝ≥0} {compare : X → X}
    (h : ContractingWith K compare) :
    ∃! x, compare x = x ∧ ∀ start, Tendsto (fun k => compare^[k] start) atTop (𝓝 x) :=
  ⟨ContractingWith.fixedPoint compare h,
    ⟨h.fixedPoint_isFixedPt, fun start => h.tendsto_iterate_fixedPoint start⟩,
    fun _ hy => h.fixedPoint_unique hy.1⟩

section Round

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- One round: move a share `a` of the way from the present view to what the world shows. -/
def round (a : ℝ) (world x : E) : E := x + a • (world - x)

theorem round_iterate (a : ℝ) (world start : E) (k : ℕ) :
    (round a world)^[k] start = world + (1 - a) ^ k • (start - world) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [Function.iterate_succ_apply', ih, round, pow_succ]
    module

open Filter Topology in
/-- **If the world corrects some share of every round, every starting view ends at the world.** -/
theorem world_corrects {a : ℝ} (h0 : 0 < a) (h1 : a ≤ 1) (world start : E) :
    Tendsto (fun k => (round a world)^[k] start) atTop (𝓝 world) := by
  simp only [round_iterate]
  have h := (tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith : (0 : ℝ) ≤ 1 - a)
    (by linarith)).smul_const (start - world)
  simpa using h.const_add world

/-- **If it corrects nothing, every view stays as it was**, however many rounds are made. -/
theorem echo_keeps (world start : E) (k : ℕ) : (round 0 world)^[k] start = start := by
  simp [round_iterate]

end Round

open Matrix in
/-- **Agreement is not correction.** Let a group replace its views by mixtures of its own views, so that
each member is listened to as much as any other. However close they come to one another, the average view
never moves, so neither does its distance from the truth. -/
theorem agreement_keeps_the_average {n : ℕ} (listen : Matrix (Fin n) (Fin n) ℝ)
    (equal : ∀ j, ∑ i, listen i j = 1) (view : Fin n → ℝ) (k : ℕ) :
    ∑ i, ((listen.mulVec)^[k] view) i = ∑ i, view i := by
  have one : ∀ w : Fin n → ℝ, ∑ i, (listen *ᵥ w) i = ∑ i, w i := fun w => by
    simp only [Matrix.mulVec, dotProduct]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun j _ => by rw [← Finset.sum_mul, equal, one_mul]
  induction k with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', one, ih]

end Answers

end InsideKernel.Reconstruction
