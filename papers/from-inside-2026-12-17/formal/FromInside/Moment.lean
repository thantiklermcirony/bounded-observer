import FromInside.Nested
/-!
# A moment has an edge

`Nested.lean` left one guess open: that what an observer cannot hold of themselves is an edge in space, with a clock. Here is what can be proved of it.

An observer has one clock of their own and a finite room for notes. They know a place only by an echo: when it was sent, and when it was back.

1. `to_be_a_point_takes_endless_room`: whoever could tell every place from themselves would need endless room. So with a finite room, *here* is never a point.
2. `some_note_lasts`: a life of the length `T` with `N` notes has a note that lasts at least `T / N`.
3. `what_one_note_hears`: what cannot be told from *me* while a note lasts is everything whose echo is out and back within that note. That is a ball round me, as small balls are drawn everywhere in this library. Its edge is where what is sent as the note begins is back as it ends.
4. `one_clock_for_a_stretch`, `it_stands_still_at_the_edge`: such a stretch has one clock and no other, and off me that clock stands still at the edge alone.
5. `a_moment_within_a_life`: if no single note lasts half a life, there is a moment that lies strictly within the life. The life has an edge too, the far one. So by `once_round_leaves_a_sign` the two clocks make a loop, and once round leaves a sign. Two notes are too few for that (`two_notes_are_too_few`), and three are enough: one before, one now, one after (`three_notes_are_enough`).

So the near edge is the length of a moment, and the far edge is the length of a life.

**What is put in:** notes are kept in order, a life has a length, and the observer is one line with one clock, who knows places by echoes only. A body is many such lines. **What is not shown here:** whether whatever can be asked of me during a note is the same as whatever can be asked in that ball. The exact rule for it is in `MyLine.lean`, and the webs for which it holds are in `Meetings.lean`. For fields in smooth space something like it holds: what can be asked in a thin tube round a line is all that can be asked in a larger region round it (Borchers, Araki; Strohmaier and Witten, 2023, 2302.02709). That a life of finite length has a far edge with a clock, and is warm by it, was found by Martinetti and Rovelli (2002, gr-qc/0212074), for what looks the same at every size, like light. And a finite room has no exact edge (`no_exact_boost`). So the same finite room that gives the near edge its size keeps it from being exact.
-/
open Matrix Set

namespace InsideKernel.Moment
open Nested

/-- **An echo:** sent at one time of my own clock, and back at another. Nothing more is said of where it has been. -/
structure Echo where
  out : ℝ
  back : ℝ
  later : out ≤ back

/-! ## Here is not a point -/

/-- **To be a point takes endless room.** Suppose that the notes of a life tell every place from me: if an echo took any time at all, then the note at its return is not the note at its start. Then there are endlessly many notes. -/
theorem to_be_a_point_takes_endless_room {Note : Type*} {a b : ℝ} (life : a < b) (note : ℝ → Note) (tells : ∀ e : Echo, a ≤ e.out → e.back ≤ b → note e.out = note e.back → e.out = e.back) : Infinite Note := by
  have : Infinite (Icc a b) := (Icc_infinite life).to_subtype
  refine Infinite.of_injective (fun t : Icc a b => note t) fun s t h => Subtype.ext ?_
  rcases le_total (s : ℝ) t with l | l
  · exact tells ⟨s, t, l⟩ s.2.1 t.2.2 h
  · exact (tells ⟨t, s, l⟩ t.2.1 s.2.2 h.symm).symm

/-- **Some note lasts.** In a life from `a` to `b` with room for `N` notes, some note is there at two times that lie at least the `N`-th part of the life apart. -/
theorem some_note_lasts {N : ℕ} {a b : ℝ} (life : a < b) (note : ℝ → Fin N) : ∃ x y, a ≤ x ∧ y ≤ b ∧ (b - a) / N ≤ y - x ∧ x < y ∧ note x = note y := by
  have N0 : 0 < N := (note a).pos
  have N1 : (0 : ℝ) < N := by exact_mod_cast N0
  have part : 0 < (b - a) / N := div_pos (by linarith) N1
  let p : Fin (N + 1) → ℝ := fun k => a + k * ((b - a) / N)
  obtain ⟨j, k, ne, same⟩ := Fintype.exists_ne_map_eq_of_card_lt (fun k => note (p k)) (by simp)
  wlog lt : j < k generalizing j k
  · exact this k j ne.symm same.symm (lt_of_le_of_ne (not_lt.mp lt) ne.symm)
  have jk : (j : ℝ) + 1 ≤ k := by exact_mod_cast lt
  have kN : (k : ℝ) ≤ N := by exact_mod_cast Nat.lt_succ_iff.mp k.2
  have j0 : (0 : ℝ) ≤ j := by positivity
  have far : (b - a) / N ≤ p k - p j := by
    have : p k - p j = ((k : ℝ) - j) * ((b - a) / N) := by simp only [p]; ring
    rw [this]
    nlinarith
  refine ⟨p j, p k, ?_, ?_, far, by linarith, same⟩
  · simp only [p]; nlinarith
  · have : (N : ℝ) * ((b - a) / N) = b - a := by field_simp
    simp only [p]; nlinarith

/-! ## What one note hears -/

/-- The times of a life at which the note `i` is there. -/
def during {Note : Type*} (note : ℝ → Note) (a b : ℝ) (i : Note) : Set ℝ := {t | t ∈ Icc a b ∧ note t = i}

/-- **A moment** of a life: a note that lasts, from `c` to `d`. -/
structure IsMoment {Note : Type*} (note : ℝ → Note) (a b : ℝ) (i : Note) (c d : ℝ) : Prop where
  lasts : c < d
  begins : IsGLB (during note a b i) c
  ends : IsLUB (during note a b i) d

/-- A note that is there at two times is a moment. -/
theorem moment_of_two {Note : Type*} {note : ℝ → Note} {a b x y : ℝ} (hx : a ≤ x) (hy : y ≤ b) (lt : x < y) (same : note x = note y) : ∃ c d, IsMoment note a b (note x) c d ∧ c ≤ x ∧ y ≤ d := by
  have mx : x ∈ during note a b (note x) := ⟨⟨hx, by linarith⟩, rfl⟩
  have my : y ∈ during note a b (note x) := ⟨⟨by linarith, hy⟩, same.symm⟩
  obtain ⟨c, hc⟩ := Real.exists_isGLB ⟨x, mx⟩ ⟨a, fun t ht => ht.1.1⟩
  obtain ⟨d, hd⟩ := Real.exists_isLUB ⟨x, mx⟩ ⟨b, fun t ht => ht.1.2⟩
  have cx := hc.1 mx
  have yd := hd.1 my
  exact ⟨c, d, ⟨by linarith, hc, hd⟩, cx, yd⟩

/-- **What one note hears.** Let the notes be kept in order. While the note `i` lasts, from `c` to `d`, I take for *here* whatever went out and came back under that same note. That is the ball of the stretch from `c` to `d`: all whose echo goes out after `c` and is back before `d`, and nothing whose echo goes out before `c` or is back after `d`. (The edge itself belongs to it or not, as the note does.) -/
theorem what_one_note_hears {N : ℕ} {note : ℝ → Fin N} {a b c d : ℝ} {i : Fin N} (order : MonotoneOn note (Icc a b)) (m : IsMoment note a b i c d) (e : Echo) (ha : a ≤ e.out) (hb : e.back ≤ b) :
    (c < e.out ∧ e.back < d → note e.out = i ∧ note e.back = i) ∧ (note e.out = i ∧ note e.back = i → c ≤ e.out ∧ e.back ≤ d) := by
  have l := e.later
  have io : e.out ∈ Icc a b := ⟨ha, by linarith⟩
  have ib : e.back ∈ Icc a b := ⟨by linarith, hb⟩
  constructor
  · rintro ⟨h1, h2⟩
    obtain ⟨s, hs, s1⟩ := (isGLB_lt_iff m.begins).mp h1
    obtain ⟨t, ht, t1⟩ := (lt_isLUB_iff m.ends).mp h2
    have p := order hs.1 io s1.le
    have q := order io ib l
    have r := order ib ht.1 t1.le
    rw [hs.2] at p
    rw [ht.2] at r
    exact ⟨le_antisymm (q.trans r) p, le_antisymm r (p.trans q)⟩
  · rintro ⟨h1, h2⟩
    exact ⟨m.begins.1 ⟨io, h1⟩, m.ends.1 ⟨ib, h2⟩⟩

/-! ## The clock of a stretch -/

/-- How fast the clock of the stretch from `a` to `b` moves on what comes in, or goes out, at the time `u` of my own clock. -/
noncomputable def clockOf (a b u : ℝ) : ℝ := (u - a) * (b - u) / (b - a)

/-- **A stretch of my time has one clock and no other.** It takes light to light, treats all directions alike, stands still at both ends of the stretch, and turns round the edge at the rate `1`. (`only_one_clock_for_a_ball`, for a stretch anywhere and of any length.) -/
theorem one_clock_for_a_stretch {a b : ℝ} (h : a < b) (f f' : ℝ → ℝ) :
    ((∀ u v, 2 * (f u - f v) = (u - v) * (f' u + f' v)) ∧ f a = 0 ∧ f b = 0 ∧ f' b = -1) ↔ f = clockOf a b ∧ f' = fun u => (a + b - 2 * u) / (b - a) := by
  have k0 : b - a ≠ 0 := by linarith
  have key := Balls.only_one_clock_for_a_ball (fun x => f ((a + b) / 2 + (b - a) / 2 * x) / ((b - a) / 2)) (fun x => f' ((a + b) / 2 + (b - a) / 2 * x))
  have e1 : (a + b) / 2 + (b - a) / 2 * (-1) = a := by ring
  have e2 : (a + b) / 2 + (b - a) / 2 * 1 = b := by ring
  have there : ∀ u, (a + b) / 2 + (b - a) / 2 * ((2 * u - (a + b)) / (b - a)) = u := fun u => by field_simp; ring
  constructor
  · rintro ⟨light, fa, fb, rate⟩
    obtain ⟨k1, k2⟩ := key.mp ⟨fun u v => by
      have := light ((a + b) / 2 + (b - a) / 2 * u) ((a + b) / 2 + (b - a) / 2 * v)
      have h0 : (b - a) / 2 ≠ 0 := div_ne_zero k0 two_ne_zero
      rw [← sub_div, ← mul_div_assoc, this, div_eq_iff h0]
      ring, by simp only [e1, fa, zero_div], by simp only [e2, fb, zero_div], by simp only [e2, rate]⟩
    constructor
    · funext u
      have := congrFun k1 ((2 * u - (a + b)) / (b - a))
      simp only [there] at this
      rw [clockOf]
      field_simp at this ⊢
      linear_combination this / 4
    · funext u
      have := congrFun k2 ((2 * u - (a + b)) / (b - a))
      simp only [there] at this
      rw [this]
      ring
  · rintro ⟨rfl, rfl⟩
    refine ⟨fun u v => ?_, by simp [clockOf], by simp [clockOf], ?_⟩
    · simp only [clockOf]
      field_simp
      ring
    · field_simp
      ring

/-- The small sheet of `Nested.lean` is that clock: a place `x` moves as the clock of the stretch says. -/
theorem the_sheet_is_that_clock {a b : ℝ} (h : a < b) (x : ℝ) : (dial a b *ᵥ ![x, 1]) 0 - x * (dial a b *ᵥ ![x, 1]) 1 = clockOf a b x := by
  have k0 : b - a ≠ 0 := by linarith
  simp [dial, clockOf, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  field_simp
  ring

/-- **The clock stands still at the edge.** It moves the going out and the coming back of an echo. Both stand still at three echoes only: me as the stretch begins, me as it ends, and the one that is sent at the beginning and is back at the end. That last one is the edge, and it is the only one that is not me. -/
theorem it_stands_still_at_the_edge {a b : ℝ} (h : a < b) (e : Echo) : (clockOf a b e.out = 0 ∧ clockOf a b e.back = 0) ↔ (e.out = a ∧ e.back = a) ∨ (e.out = b ∧ e.back = b) ∨ (e.out = a ∧ e.back = b) := by
  have k0 : b - a ≠ 0 := by linarith
  have zero : ∀ u, clockOf a b u = 0 ↔ u = a ∨ u = b := fun u => by
    rw [clockOf, div_eq_zero_iff, or_iff_left k0, mul_eq_zero, sub_eq_zero, sub_eq_zero, eq_comm (a := b)]
  have l := e.later
  rw [zero, zero]
  constructor
  · rintro ⟨p | p, q | q⟩
    · exact Or.inl ⟨p, q⟩
    · exact Or.inr (Or.inr ⟨p, q⟩)
    · exact absurd l (by rw [p, q]; linarith)
    · exact Or.inr (Or.inl ⟨p, q⟩)
  · rintro (⟨p, q⟩ | ⟨p, q⟩ | ⟨p, q⟩)
    · exact ⟨Or.inl p, Or.inl q⟩
    · exact ⟨Or.inr p, Or.inr q⟩
    · exact ⟨Or.inl p, Or.inr q⟩

/-- **Every place that is not me is the edge of exactly one stretch of my time.** So edges are nothing besides places. Near places are the edges of short stretches, and far ones of long stretches. -/
theorem every_place_is_an_edge (e : Echo) (off : e.out < e.back) {a b : ℝ} (h : a < b) : (clockOf a b e.out = 0 ∧ clockOf a b e.back = 0) ↔ a = e.out ∧ b = e.back := by
  rw [it_stands_still_at_the_edge h]
  constructor
  · rintro (⟨p, q⟩ | ⟨p, q⟩ | ⟨p, q⟩)
    · linarith
    · linarith
    · exact ⟨p.symm, q.symm⟩
  · rintro ⟨rfl, rfl⟩
    exact Or.inr (Or.inr ⟨rfl, rfl⟩)

/-- The clock of a stretch reads most in the middle, and there it reads a quarter of the length. -/
theorem most_in_the_middle {a b : ℝ} (h : a < b) (u : ℝ) : clockOf a b u ≤ (b - a) / 4 := by
  have k : 0 < b - a := by linarith
  rw [clockOf, div_le_iff₀ k]
  nlinarith [sq_nonneg (2 * u - a - b)]

/-- **A note takes time and energy.** A part that weighed things by `p` weighs them by `q` after the note. Let its clock be the clock of the stretch from `c` to `d`, and let it read what an edge reads: `2 π` for each unit of energy, times what the clock counts where the energy is (`the_clock_reads_energy`). Then what the note adds to what can be held is at most `π / 2` of the energy times the length of the note. So with little energy a moment is long. (Bekenstein's bound, as Casini has it.) -/
theorem a_note_takes_time_and_energy {n : ℕ} (p q : Fin n → ℝ) (hp : ∀ i, 0 < p i) (hq : ∀ i, 0 ≤ q i) (same : ∑ i, q i = ∑ i, p i) {c d x E : ℝ} (h : c < d) (hE : 0 ≤ E)
    (reads : ∑ i, (q i - p i) * -Real.log (p i) = 2 * Real.pi * clockOf c d x * E) : ∑ i, Real.negMulLog (q i) - ∑ i, Real.negMulLog (p i) ≤ Real.pi / 2 * (d - c) * E := by
  have news := InsideKernel.Reconstruction.clock_bounds_the_news p q hp hq same
  have top := most_in_the_middle h x
  have pi := Real.pi_pos
  rw [reads] at news
  have : 2 * Real.pi * clockOf c d x * E ≤ 2 * Real.pi * ((d - c) / 4) * E := by gcongr
  linarith

/-! ## A moment within a life -/

/-- **There is a moment strictly within the life.** The room for notes is finite, and no note lasts half the life. Then some note begins after the life began, lasts, and ends before the life ends. -/
theorem a_moment_within_a_life {N : ℕ} {a b L : ℝ} (life : a < b) (note : ℝ → Fin N) (short : ∀ x ∈ Icc a b, ∀ y ∈ Icc a b, note x = note y → y - x ≤ L) (half : 2 * L < b - a) :
    ∃ i c d, IsMoment note a b i c d ∧ a < c ∧ d < b := by
  have L0 : 0 ≤ L := by simpa using short a ⟨le_refl a, life.le⟩ a ⟨le_refl a, life.le⟩ rfl
  obtain ⟨x, y, hx, hy, -, lt, same⟩ := some_note_lasts (a := a + L + (b - a - 2 * L) / 4) (b := b - L - (b - a - 2 * L) / 4) (by linarith) note
  have ix : x ∈ Icc a b := ⟨by linarith, by linarith⟩
  have iy : y ∈ Icc a b := ⟨by linarith, by linarith⟩
  obtain ⟨c, d, m, -, -⟩ := moment_of_two ix.1 iy.2 lt same
  refine ⟨note x, c, d, m, ?_, ?_⟩
  · have : y - L ≤ c := m.begins.2 fun t ht => by linarith [short t ht.1 y iy (ht.2.trans same)]
    linarith
  · have : d ≤ x + L := m.ends.2 fun t ht => by linarith [short x ix t ht.1 ht.2.symm]
    linarith

/-- **The near edge and the far edge.** An observer has a life from `a` to `b`, a finite room for notes, keeps them in order, and no single note lasts half the life. Then there is a moment, from `c` to `d`, strictly within the life, and

* while it lasts, what cannot be told from *me* is the ball of that moment: what goes out after `c` and is back before `d`,
* the edge of that ball and the edge of the life make a loop: let both clocks run, the one of the life forwards and the one of the moment as it is read from outside. After one round every place is home, and the sheet has become its own negative. After two rounds it is what it was.

Nothing is put in about where the observer ends. The near edge comes from the finite room. -/
theorem the_near_edge_is_there {N : ℕ} {a b L : ℝ} (life : a < b) (note : ℝ → Fin N) (order : MonotoneOn note (Icc a b)) (short : ∀ x ∈ Icc a b, ∀ y ∈ Icc a b, note x = note y → y - x ≤ L) (half : 2 * L < b - a) :
    ∃ i c d, (a < c ∧ c < d ∧ d < b) ∧
      (∀ e : Echo, a ≤ e.out → e.back ≤ b → (c < e.out ∧ e.back < d → note e.out = i ∧ note e.back = i) ∧ (note e.out = i ∧ note e.back = i → c ≤ e.out ∧ e.back ≤ d)) ∧
      ∀ M, Follows (both a b c d) M → 0 < oneRound a b c d ∧ M (oneRound a b c d) = -1 ∧ M (2 * oneRound a b c d) = 1 := by
  obtain ⟨i, c, d, m, ac, db⟩ := a_moment_within_a_life life note short half
  exact ⟨i, c, d, ⟨ac, m.lasts, db⟩, fun e ha hb => what_one_note_hears order m e ha hb, fun M hM => once_round_leaves_a_sign life m.lasts (Or.inl ⟨ac, db⟩) hM⟩

/-- **The first moment and the last one are different.** A moment that begins as the life begins, or ends as the life ends, shares an end with it, and then there is no loop: nobody comes home. (Unless the moment is the whole life. Then the two clocks cancel, and nothing moves.) -/
theorem the_first_and_the_last_moment {a b c d : ℝ} (life : a < b) (m : c < d) (shares : a = c ∨ b = d) (not_all : ¬(a = c ∧ b = d)) {M : ℝ → Matrix (Fin 2) (Fin 2) ℝ} (hM : Follows (both a b c d) M) :
    ¬∃ t, 0 < t ∧ ∃ r : ℝ, M t = r • 1 := by
  rw [a_loop_iff_one_within_the_other life m not_all hM]
  rintro (⟨p, q⟩ | ⟨p, q⟩) <;> rcases shares with s | s <;> linarith

/-- **Two notes are too few.** Whoever has room for two notes, and keeps them in order, has a first one and a last one. No moment of theirs lies strictly within the life. -/
theorem two_notes_are_too_few {a b c d : ℝ} {note : ℝ → Fin 2} {i : Fin 2} (order : MonotoneOn note (Icc a b)) (m : IsMoment note a b i c d) : c = a ∨ d = b := by
  obtain ⟨t, ht, -⟩ := (isGLB_lt_iff m.begins).mp m.lasts
  have ab : a ≤ b := ht.1.1.trans ht.1.2
  have ia : a ∈ Icc a b := ⟨le_refl a, ab⟩
  have ib : b ∈ Icc a b := ⟨ab, le_refl b⟩
  have p := order ia ht.1 ht.1.1
  have q := order ht.1 ib ht.1.2
  rw [ht.2] at p q
  by_cases h : note a = i
  · exact Or.inl (le_antisymm (m.begins.1 ⟨ia, h⟩) (m.begins.2 fun s hs => hs.1.1))
  · refine Or.inr (le_antisymm (m.ends.2 fun s hs => hs.1.2) (m.ends.1 ⟨ib, ?_⟩))
    omega

/-- **Three notes are enough:** one before, one now, one after. So there are observers as `the_near_edge_is_there` asks for them. -/
theorem three_notes_are_enough : ∃ note : ℝ → Fin 3, MonotoneOn note (Icc 0 3) ∧ ∃ i c d, IsMoment note 0 3 i c d ∧ 0 < c ∧ d < 3 := by
  refine ⟨fun t => if t < 1 then 0 else if t < 2 then 1 else 2, fun x _ y _ l => ?_, a_moment_within_a_life (L := 1) (by norm_num) _ (fun x hx y hy e => ?_) (by norm_num)⟩
  · dsimp only
    split_ifs <;> first | exact le_refl _ | decide | (exfalso; linarith)
  · try dsimp only at e
    obtain ⟨x0, x3⟩ := hx
    obtain ⟨y0, y3⟩ := hy
    split_ifs at e <;> first | linarith | (exact absurd e (by decide))

end InsideKernel.Moment