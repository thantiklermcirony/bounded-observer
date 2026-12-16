/-
# Asking: what tells a mind from a stone

**Why comparing?** Because where no names come from outside there is nothing else to do. One answer alone says nothing
(`one_answer_says_nothing`). Two say *same* or *different* (`two_say_same_or_different`), and two readings without a ruler say *less*, *as
much* or *more* (`without_a_ruler_more_or_less`).

**What does it take to find out whether two answers differ?** A step that cannot be undone. A finite thing that forgets nothing comes back to
where it was (`said_again_it_comes_back`), so it cannot find out (`a_whole_cannot_find_out`). The law itself says the same of every whole that
obeys it (`no_whole_of_the_law_finds_out`). And in balance no verdict is ever reached (`in_balance_no_verdict`). The smallest thing that finds
out is known, there is only one (`finder_needs`, `finder_is_one`), and what it keeps is exactly the *thing* in the sense of `Twist.lean`
(`finder_is_the_thing`).

**How often can something look at its own looking?** Each further storey doubles what it needs (`storey_needs`, `storey_is_enough`). So in
anything finite there is a last one who looks (`there_is_a_last_looker`).

**What is it good for?** To get to where it is good, from wherever one starts. Who keeps nothing gathers nowhere
(`who_keeps_nothing_gathers_nowhere`). Neither does who forgets nothing (`nobody_beats_the_mean_from_everywhere`), and they run out where the
mean does not feed (`whoever_forgets_nothing_runs_out`). Who compares gets there (`whoever_compares_gets_there`). Without a compass and a
ruler there is no other way (`only_looking_back_gets_there`).

**Whose notes are they?** Exchange them between two alike and see. In a world of four places each goes on for ever with its own note, and both
end with the other's (`exchange_their_notes`). In the same world there is a stone that keeps the same notes and does not care
(`who_does_not_look_does_not_care`). Where the edge of a thing runs is not up to us (`its_edge_is_not_up_to_us`). And whatever is not its own can be
replaced, plank by plank (`still_the_same_ship`).

**What can be shown?** That there is a mind, sometimes. That there is none, never (`no_trial_shows_a_stone`).

**Why do we remember yesterday and not tomorrow?** Because something is left over round a loop (`notes_tell_both_ways_iff_every_loop`).

None of this says why it should feel like anything. The world of four places has 24 states, and the one who compares there passes both tests.
-/
import InsideKernel.Everyday

namespace InsideKernel.Reconstruction

open Matrix

/-! ## Without names from outside -/

section Names

variable {A : Type*}

/-- **One answer alone says nothing.** If the names of the answers do not matter, then what holds of one answer holds of every
other. -/
theorem one_answer_says_nothing {tells : A → Prop} (names : ∀ (σ : Equiv.Perm A) a, tells (σ a) ↔ tells a) (a b : A) :
    tells a ↔ tells b := by
  classical
  have := names (Equiv.swap a b) b
  rwa [Equiv.swap_apply_right] at this

/-- **Two answers say *same* or *different*, and no more.** If the names of the answers do not matter, then whatever holds of two
answers depends only on whether they are the same. So where no names come from outside, all finding out is comparing. -/
theorem two_say_same_or_different {tells : A → A → Prop} (names : ∀ (σ : Equiv.Perm A) a b, tells (σ a) (σ b) ↔ tells a b)
    {a b a' b' : A} (h : a = b ↔ a' = b') : tells a b ↔ tells a' b' := by
  classical
  by_cases e : a = b
  · subst e
    obtain rfl := h.mp rfl
    have := names (Equiv.swap a a') a' a'
    rwa [Equiv.swap_apply_right] at this
  · have e' : a' ≠ b' := fun x => e (h.mpr x)
    have hc : Equiv.swap a a' b ≠ a' := fun x => e (by
      have := congrArg (Equiv.swap a a') x
      rw [Equiv.swap_apply_self, Equiv.swap_apply_right] at this
      exact this.symm)
    have := names (Equiv.swap (Equiv.swap a a' b) b' * Equiv.swap a a') a b
    rw [Equiv.Perm.mul_apply, Equiv.Perm.mul_apply, Equiv.swap_apply_left a a', Equiv.swap_apply_left,
      Equiv.swap_apply_of_ne_of_ne hc.symm e'] at this
    exact this.symm

/-- **Without a ruler, two readings say *less*, *as much* or *more*.** If stretching the scale does not matter, as long as more
stays more, then whatever holds of two readings depends only on which of them is more. -/
theorem without_a_ruler_more_or_less {tells : ℝ → ℝ → Prop}
    (ruler : ∀ g : ℝ → ℝ, StrictMono g → ∀ a b, tells (g a) (g b) ↔ tells a b) {a b a' b' : ℝ} (h : a < b ↔ a' < b')
    (h' : b < a ↔ b' < a') : tells a b ↔ tells a' b' := by
  have move : ∀ {c d c' d' : ℝ}, c < d → c' < d' → ∃ g : ℝ → ℝ, StrictMono g ∧ g c = c' ∧ g d = d' := by
    intro c d c' d' l l'
    have pos : 0 < (d' - c') / (d - c) := div_pos (by linarith) (by linarith)
    refine ⟨fun x => c' + (x - c) * ((d' - c') / (d - c)), fun x y xy => ?_, by simp, ?_⟩
    · have := mul_lt_mul_of_pos_right (sub_lt_sub_right xy c) pos
      simpa using this
    · have : d - c ≠ 0 := by linarith
      simp only
      rw [mul_div_cancel₀ _ this]; ring
  rcases lt_trichotomy a b with l | e | l
  · obtain ⟨g, mono, ga, gb⟩ := move l (h.mp l)
    have := ruler g mono a b
    rw [ga, gb] at this
    exact this.symm
  · have e' : a' = b' := le_antisymm (not_lt.mp fun x => by have := h'.mpr x; linarith) (not_lt.mp fun x => by have := h.mpr x; linarith)
    subst e e'
    have := ruler (fun x => x + (a' - a)) (fun x y xy => by simpa using xy) a a
    simp only [add_sub_cancel] at this
    exact this.symm
  · obtain ⟨g, mono, gb, ga⟩ := move l (h'.mp l)
    have := ruler g mono a b
    rw [ga, gb] at this
    exact this.symm

end Names

/-! ## Finding out -/

section FindingOut

variable {A S : Type*}

/-- Where a row of answers leads. `step s a` is where one gets from `s` when the answer is `a`. -/
def after (step : S → A → S) (s : S) (w : List A) : S := w.foldl step s

/-- First one row, then another. -/
theorem after_append (step : S → A → S) (s : S) (v w : List A) :
    after step s (v ++ w) = after step (after step s v) w := List.foldl_append

/-- Two different answers have come. -/
def Differ (w : List A) : Prop := ∃ x ∈ w, ∃ y ∈ w, x ≠ y

/-- If each step can be undone, then so can a row of steps. -/
theorem after_bijective {step : S → A → S} (undo : ∀ a, Function.Bijective fun s => step s a) (w : List A) :
    Function.Bijective fun s => after step s w := by
  induction w with
  | nil => exact Function.bijective_id
  | cons a w ih => exact ih.comp (undo a)

/-- A row said `n` times is `n` times the step that the row makes. -/
theorem after_repeat (step : S → A → S) (s : S) (w : List A) (n : ℕ) :
    after step s (List.replicate n w).flatten = (fun s => after step s w)^[n] s := by
  induction n generalizing s with
  | zero => rfl
  | succ n ih => rw [List.replicate_succ, List.flatten_cons, after_append, ih, Function.iterate_succ_apply]

/-- **Said again and again, it is as if nothing had been said.** In anything finite, if every step can be undone, then any row of
answers, gone through often enough, leads back to where one was before. -/
theorem said_again_it_comes_back [Finite S] {step : S → A → S} (undo : ∀ a, Function.Bijective fun s => step s a) (s : S)
    (w : List A) : ∃ n, 0 < n ∧ after step s (List.replicate n w).flatten = s := by
  obtain ⟨n, hn, h⟩ := Function.mem_periodicPts.mp ((after_bijective undo w).injective.mem_periodicPts s)
  exact ⟨n, hn, by rw [after_repeat]; exact h⟩

/-- **Where every step can be undone, no verdict is kept.** Say that a verdict, once given, stands. If it is not there from the
start, then it is never given. -/
theorem undoable_keeps_no_verdict [Finite S] {step : S → A → S} (undo : ∀ a, Function.Bijective fun s => step s a)
    (start : S) (V : Set S) (kept : ∀ s ∈ V, ∀ a, step s a ∈ V) (fresh : start ∉ V) (w : List A) :
    after step start w ∉ V := by
  have stay : ∀ (z : List A) (s : S), s ∈ V → after step s z ∈ V := by
    intro z
    induction z with
    | nil => exact fun s h => h
    | cons a z ih => exact fun s h => ih _ (kept s h a)
  intro h
  obtain ⟨n, hn, back⟩ := said_again_it_comes_back undo start w
  obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
  rw [List.replicate_succ, List.flatten_cons, after_append] at back
  exact fresh (back ▸ stay _ _ h)

/-- **What forgets nothing cannot find out.** In anything finite, if every step can be undone, then nothing inside says for every
row whether two different answers have come. -/
theorem a_whole_cannot_find_out [Finite S] [Nontrivial A] {step : S → A → S}
    (undo : ∀ a, Function.Bijective fun s => step s a) (start : S) (V : Set S) :
    ¬ ∀ w, after step start w ∈ V ↔ Differ w := by
  intro h
  obtain ⟨a, b, ab⟩ := exists_pair_ne A
  obtain ⟨n, hn, back⟩ := said_again_it_comes_back undo start [a, b]
  obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
  have yes := (h (List.replicate (m + 1) [a, b]).flatten).mpr
    ⟨a, by simp [List.replicate_succ], b, by simp [List.replicate_succ], ab⟩
  rw [back] at yes
  obtain ⟨x, hx, -⟩ := (h []).mp yes
  simp at hx

/-- **The same where not everything is settled.** Let each step keep how well any two things can be told apart, and let there be
only so much room. Then any row of answers, gone through often enough, leads back as near as one likes. -/
theorem said_again_it_comes_near [PseudoMetricSpace S] {step : S → A → S} (keeps : ∀ a, Isometry fun s => step s a) {K : Set S}
    (room : IsCompact K) (stays : ∀ a, ∀ s ∈ K, step s a ∈ K) {s : S} (hs : s ∈ K) (w : List A) {ε : ℝ} (hε : 0 < ε) :
    ∃ n, 0 < n ∧ dist (after step s (List.replicate n w).flatten) s < ε := by
  have iso : ∀ w : List A, Isometry fun s => after step s w := fun w => by
    induction w with
    | nil => exact isometry_id
    | cons a w ih => exact ih.comp (keeps a)
  have inK : ∀ (w : List A), ∀ s ∈ K, after step s w ∈ K := fun w => by
    induction w with
    | nil => exact fun s h => h
    | cons a w ih => exact fun s h => ih _ (stays a s h)
  have many : ∀ n, (fun s => after step s w)^[n] s ∈ K := fun n => by rw [← after_repeat]; exact inK _ s hs
  obtain ⟨x, -, φ, mono, lim⟩ := room.tendsto_subseq many
  obtain ⟨N, hN⟩ := Metric.cauchySeq_iff'.mp lim.cauchySeq ε hε
  have lt : φ N < φ (N + 1) := mono (Nat.lt_succ_self N)
  have itIso : ∀ n, Isometry (fun s => after step s w)^[n] := fun n => by
    induction n with
    | zero => exact isometry_id
    | succ n ih => exact ih.comp (iso w)
  refine ⟨φ (N + 1) - φ N, Nat.sub_pos_of_lt lt, ?_⟩
  have h := hN (N + 1) (Nat.le_succ N)
  simp only [Function.comp_apply] at h
  rw [← Nat.add_sub_cancel' lt.le, Function.iterate_add_apply, (itIso (φ N)).dist_eq] at h
  rwa [after_repeat]

/-- **No whole finds out, not even nearly.** Let each step keep how well any two things can be told apart, and let there be only
so much room. Then no question has a higher chance of *yes*, by a fixed amount, after every row with two different answers than
after every row without. -/
theorem no_whole_finds_out [PseudoMetricSpace S] [Nontrivial A] {step : S → A → S} (keeps : ∀ a, Isometry fun s => step s a)
    {K : Set S} (room : IsCompact K) (stays : ∀ a, ∀ s ∈ K, step s a ∈ K) {start : S} (hs : start ∈ K) {chance : S → ℝ}
    (smooth : Continuous chance) {lo hi : ℝ} (gap : lo < hi) :
    ¬ ((∀ w, Differ w → hi ≤ chance (after step start w)) ∧ ∀ w, ¬ Differ w → chance (after step start w) ≤ lo) := by
  rintro ⟨yes, no⟩
  obtain ⟨a, b, ab⟩ := exists_pair_ne A
  have h0 : chance start ≤ lo := no [] fun ⟨x, hx, _⟩ => by simp at hx
  obtain ⟨δ, hδ, near⟩ := Metric.continuous_iff.mp smooth start (hi - lo) (by linarith)
  obtain ⟨n, hn, h⟩ := said_again_it_comes_near keeps room stays hs [a, b] hδ
  obtain ⟨m, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hn.ne'
  have h1 := yes (List.replicate (m + 1) [a, b]).flatten ⟨a, by simp [List.replicate_succ], b, by simp [List.replicate_succ], ab⟩
  have h2 := near _ h
  rw [Real.dist_eq, abs_lt] at h2
  linarith [h2.2]

/-- What is done in all when the answers `w` have come one after the other, if `answer a` is what the answer `a` does. -/
def inAll {M : Type*} [Monoid M] (answer : A → M) (w : List A) : M := after (fun g a => answer a * g) 1 w

open scoped Matrix.Norms.L2Operator in
/-- **No whole that obeys the law finds out.** Let each answer do something that can be undone: there and back again is staying put.
Begin with anything, `s`. Let the answers come, ask any question `v`, and go back. Then no fixed gap in the weight of that loop tells
the rows with two different answers from those without. -/
theorem no_whole_of_the_law_finds_out {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ} (law : Law W) [Nontrivial A] (answer : A → M)
    (undo : ∀ a, star (answer a) * answer a = 1) (s v : M) {lo hi : ℝ} (gap : lo < hi) :
    ¬ ((∀ w, Differ w → hi ≤ (W (s * (star (inAll answer w) * (v * inAll answer w)))).re) ∧
      ∀ w, ¬ Differ w → (W (s * (star (inAll answer w) * (v * inAll answer w)))).re ≤ lo) := by
  obtain ⟨n, Q, hQ⟩ := (one_law_iff_quantum W).mp law
  have one : ∀ a, star (Q.act (answer a)) * Q.act (answer a) = 1 := fun a => by
    rw [Matrix.star_eq_conjTranspose, ← Q.echo, ← map_mul, undo, map_one]
  have uni : ∀ a, Q.act (answer a) ∈ unitary (Matrix (Fin n) (Fin n) ℂ) := fun a =>
    Unitary.mem_iff.mpr ⟨one a, mul_eq_one_comm.mp (one a)⟩
  have len : ∀ (a : A) (X : Matrix (Fin n) (Fin n) ℂ), ‖Q.act (answer a) * X‖ = ‖X‖ := fun a X =>
    CStarRing.norm_coe_unitary_mul ⟨_, uni a⟩ X
  have go : ∀ (w : List A) (g : M),
      Q.act (after (fun g a => answer a * g) g w) = after (fun X a => Q.act (answer a) * X) (Q.act g) w := by
    intro w
    induction w with
    | nil => exact fun g => rfl
    | cons a w ih =>
      intro g
      change Q.act (after (fun g a => answer a * g) (answer a * g) w) = after _ (Q.act (answer a) * Q.act g) w
      rw [ih, map_mul]
  have walk : ∀ w, Q.act (inAll answer w) = after (fun X a => Q.act (answer a) * X) 1 w := fun w => by
    rw [inAll, go, map_one]
  have val : ∀ w, W (s * (star (inAll answer w) * (v * inAll answer w)))
      = trace (Q.act s * ((after (fun X a => Q.act (answer a) * X) 1 w)ᴴ * (Q.act v * after (fun X a => Q.act (answer a) * X) 1 w))) :=
    fun w => by rw [← hQ, map_mul, map_mul, map_mul, Q.echo, walk]
  simp only [val]
  have : ProperSpace (Matrix (Fin n) (Fin n) ℂ) := FiniteDimensional.proper ℂ _
  refine no_whole_finds_out (step := fun X a => Q.act (answer a) * X)
    (chance := fun X => (trace (Q.act s * (Xᴴ * (Q.act v * X)))).re) (fun a => ?_)
    (isCompact_closedBall (0 : Matrix (Fin n) (Fin n) ℂ) ‖(1 : Matrix (Fin n) (Fin n) ℂ)‖) (fun a X hX => ?_) (by simp) ?_ gap
  · refine Isometry.of_dist_eq fun X Y => ?_
    rw [dist_eq_norm, dist_eq_norm, ← mul_sub, len]
  · rw [mem_closedBall_zero_iff] at hX ⊢
    rwa [len]
  · exact Complex.continuous_re.comp (by fun_prop)

/-- The smallest thing that finds out: nothing yet (`none`), only `a` so far (`some (some a)`), or two different answers
(`some none`). -/
def findStep [DecidableEq A] : Option (Option A) → A → Option (Option A)
  | none, a => some (some a)
  | some none, _ => some none
  | some (some b), a => if a = b then some (some b) else some none

/-- The verdict stands. -/
theorem findStep_verdict [DecidableEq A] (w : List A) : after findStep (some none) w = some none := by
  induction w with
  | nil => rfl
  | cons a w ih => exact ih

/-- After `b` the verdict comes with the first answer that is not `b`. -/
theorem findStep_one [DecidableEq A] (b : A) (w : List A) :
    after findStep (some (some b)) w = some none ↔ ∃ x ∈ w, x ≠ b := by
  induction w with
  | nil => simp [after]
  | cons a w ih =>
    change after findStep (if a = b then some (some b) else some none) w = some none ↔ _
    by_cases h : a = b
    · rw [ite_eq_left h, ih]
      simp [h]
    · rw [ite_eq_right h, findStep_verdict]
      exact ⟨fun _ => ⟨a, by simp, h⟩, fun _ => rfl⟩

/-- **Three kinds of state are enough to find out.** -/
theorem finder_finds [DecidableEq A] (w : List A) : after findStep none w = some none ↔ Differ w := by
  cases w with
  | nil => simp [after, Differ]
  | cons a w =>
    change after findStep (some (some a)) w = some none ↔ _
    rw [findStep_one]
    constructor
    · rintro ⟨x, hx, h⟩
      exact ⟨x, List.mem_cons_of_mem _ hx, a, by simp, h⟩
    · rintro ⟨x, hx, y, hy, h⟩
      by_cases xa : x = a
      · have ya : y ≠ a := fun e => h (xa.trans e.symm)
        exact ⟨y, (List.mem_cons.mp hy).resolve_left ya, ya⟩
      · exact ⟨x, (List.mem_cons.mp hx).resolve_left xa, xa⟩

/-- **What it keeps is the thing.** Take for *the same* whatever no going on can tell apart: two rows are the same if every row that may still
come brings the same verdict after both. Then what the smallest one keeps of a row is exactly what that row *is*. -/
theorem finder_is_the_thing [Nontrivial A] [DecidableEq A] :
    ∃ e : Option (Option A) ≃ Thing (fun x y : List A => Differ (x ++ y)), ∀ x, e (after findStep none x) = thing _ x := by
  obtain ⟨a, b, ab⟩ := exists_pair_ne A
  have other : ∀ x : A, ∃ y, y ≠ x := fun x => by
    by_cases e : a = x
    · exact ⟨b, fun e' => ab (e.trans e'.symm)⟩
    · exact ⟨a, e⟩
  refine things_are_unique (fun x y : List A => Differ (x ++ y)) (after findStep none) ?_ (fun s y => after findStep s y = some none)
    (fun x y => propext (by rw [← finder_finds, after_append])) ?_
  · rintro (_ | _ | x)
    · exact ⟨[], rfl⟩
    · exact ⟨[a, b], (finder_finds _).mpr ⟨a, by simp, b, by simp, ab⟩⟩
    · exact ⟨[x], rfl⟩
  · intro s s' h
    have h0 := iff_of_eq (h [])
    have h1 := fun y => iff_of_eq (h [y])
    rcases s with _ | _ | x <;> rcases s' with _ | _ | x'
    · rfl
    · simp [after] at h0
    · obtain ⟨y, hy⟩ := other x'
      have := h1 y
      simp [after, findStep, hy] at this
    · simp [after] at h0
    · rfl
    · simp [after] at h0
    · obtain ⟨y, hy⟩ := other x
      have := h1 y
      simp [after, findStep, hy] at this
    · simp [after] at h0
    · by_cases e : x = x'
      · rw [e]
      · have := h1 x
        simp [after, findStep, e] at this

/-- Where the smallest one's things sit in any other thing that finds out. -/
def seat (step : S → A → S) (start : S) (a b : A) : Option (Option A) → S
  | none => start
  | some (some x) => step start x
  | some none => after step start [a, b]

/-- None of them sit in the same place. -/
theorem seat_injective {step : S → A → S} {start : S} {V : Set S} (h : ∀ w, after step start w ∈ V ↔ Differ w) {a b : A}
    (ab : a ≠ b) : Function.Injective (seat step start a b) := by
  have no : ∀ x z, step start x = start → after step start z = after step start (x :: z) := fun x z e => by
    change _ = after step (step start x) z
    rw [e]
  have n0 : start ∉ V := fun m => by
    obtain ⟨x, hx, -⟩ := (h []).mp m
    simp at hx
  have n1 : ∀ x, step start x ∉ V := fun x m => by
    obtain ⟨y, hy, z, hz, e⟩ := (h [x]).mp m
    simp only [List.mem_singleton] at hy hz
    exact e (hy.trans hz.symm)
  have y2 : after step start [a, b] ∈ V := (h _).mpr ⟨a, by simp, b, by simp, ab⟩
  have other : ∀ x : A, ∃ y, y ≠ x := fun x => by
    by_cases e : a = x
    · exact ⟨b, fun e' => ab (e.trans e'.symm)⟩
    · exact ⟨a, e⟩
  have n01 : ∀ x, step start x ≠ start := fun x e => by
    obtain ⟨y, hy⟩ := other x
    have m : after step start [x, y] ∈ V := (h _).mpr ⟨x, by simp, y, by simp, hy.symm⟩
    rw [← no x [y] e] at m
    exact n1 y m
  have n11 : ∀ x y, step start x = step start y → x = y := fun x y e => by
    by_contra xy
    have m : after step start [x, y] ∈ V := (h _).mpr ⟨x, by simp, y, by simp, xy⟩
    have m' : after step start [y, y] ∈ V := by
      change step (step start y) y ∈ V
      rw [← e]
      exact m
    obtain ⟨p, hp, q, hq, e'⟩ := (h _).mp m'
    simp only [List.mem_cons, List.not_mem_nil, or_false, or_self] at hp hq
    exact e' (hp.trans hq.symm)
  intro s t e
  rcases s with _ | _ | x <;> rcases t with _ | _ | y
  · rfl
  · exact absurd (Set.mem_of_eq_of_mem (show start = after step start [a, b] from e) y2) n0
  · exact absurd e.symm (n01 y)
  · exact absurd (Set.mem_of_eq_of_mem (show start = after step start [a, b] from e.symm) y2) n0
  · rfl
  · exact absurd (Set.mem_of_eq_of_mem (show step start y = after step start [a, b] from e.symm) y2) (n1 y)
  · exact absurd e (n01 x)
  · exact absurd (Set.mem_of_eq_of_mem (show step start x = after step start [a, b] from e) y2) (n1 x)
  · rw [n11 x y e]

/-- **To find out, one needs a place for every answer, one for the start and one for the verdict.** With two answers that
makes four things. `finder_finds` says that this is enough. -/
theorem finder_needs [Finite S] [Nontrivial A] {step : S → A → S} {start : S} {V : Set S}
    (h : ∀ w, after step start w ∈ V ↔ Differ w) : Nat.card A + 2 ≤ Nat.card S := by
  obtain ⟨a, b, ab⟩ := exists_pair_ne A
  have inj := seat_injective h ab
  have fin : Finite (Option (Option A)) := Finite.of_injective _ inj
  have finA : Finite A := Finite.of_injective (fun x : A => some (some x)) fun x y e => by simpa using e
  have := Nat.card_le_card_of_injective _ inj
  rwa [Finite.card_option, Finite.card_option, add_assoc] at this

/-- **And there is only one.** Whatever finds out, and has no more things than it needs, is the smallest one under other
names. -/
theorem finder_is_one [Finite S] [Nontrivial A] [DecidableEq A] {step : S → A → S} {start : S} {V : Set S}
    (h : ∀ w, after step start w ∈ V ↔ Differ w) (lean : Nat.card S = Nat.card A + 2) :
    ∃ e : Option (Option A) ≃ S, e none = start ∧ (∀ s a, e (findStep s a) = step (e s) a) ∧
      ∀ s, e s ∈ V ↔ s = some none := by
  obtain ⟨a, b, ab⟩ := exists_pair_ne A
  have inj := seat_injective h ab
  have fin : Finite (Option (Option A)) := Finite.of_injective _ inj
  have finA : Finite A := Finite.of_injective (fun x : A => some (some x)) fun x y e => by simpa using e
  have bij : Function.Bijective (seat step start a b) := by
    refine (Nat.bijective_iff_injective_and_card _).mpr ⟨inj, ?_⟩
    rw [Finite.card_option, Finite.card_option, lean]
  have n0 : start ∉ V := fun m => by
    obtain ⟨x, hx, -⟩ := (h []).mp m
    simp at hx
  have n1 : ∀ x, step start x ∉ V := fun x m => by
    obtain ⟨y, hy, z, hz, e⟩ := (h [x]).mp m
    simp only [List.mem_singleton] at hy hz
    exact e (hy.trans hz.symm)
  have y2 : after step start [a, b] ∈ V := (h _).mpr ⟨a, by simp, b, by simp, ab⟩
  have mem : ∀ s, seat step start a b s ∈ V ↔ s = some none := by
    rintro (_ | _ | x)
    · exact ⟨fun m => absurd m n0, fun e => by simp at e⟩
    · exact ⟨fun _ => rfl, fun _ => y2⟩
    · exact ⟨fun m => absurd m (n1 x), fun e => by simp at e⟩
  have one : ∀ s ∈ V, s = after step start [a, b] := fun s hs => by
    obtain ⟨t, rfl⟩ := bij.2 s
    rw [(mem t).mp hs]; rfl
  refine ⟨Equiv.ofBijective _ bij, rfl, ?_, mem⟩
  rintro (_ | _ | x) y
  · rfl
  · refine (one _ ?_).symm
    exact (h [a, b, y]).mpr ⟨a, by simp, b, by simp, ab⟩
  · change seat step start a b (if y = x then some (some x) else some none) = step (step start x) y
    by_cases xy : y = x
    · subst xy
      rw [ite_eq_left rfl]
      obtain ⟨t, ht⟩ := bij.2 (step (step start y) y)
      have nV : step (step start y) y ∉ V := fun m => by
        obtain ⟨p, hp, q, hq, e⟩ := (h [y, y]).mp m
        simp only [List.mem_cons, List.not_mem_nil, or_false, or_self] at hp hq
        exact e (hp.trans hq.symm)
      have other : ∃ z, z ≠ y := by
        by_cases e : a = y
        · exact ⟨b, fun e' => ab (e.trans e'.symm)⟩
        · exact ⟨a, e⟩
      obtain ⟨z, zy⟩ := other
      have found : after step start [y, y, z] ∈ V := (h _).mpr ⟨y, by simp, z, by simp, zy.symm⟩
      rcases t with _ | _ | x
      · exfalso
        have e : start = step (step start y) y := ht
        have : step start z ∈ V := by rw [e]; exact found
        exact n1 z this
      · exact absurd (ht ▸ y2) nV
      · have e : step start x = step (step start y) y := ht
        by_cases xy : x = y
        · subst xy; exact e
        · exfalso
          have twice : after step start [y, y, x] ∈ V := (h _).mpr ⟨y, by simp, x, by simp, fun e => xy e.symm⟩
          have : after step start [x, x] ∈ V := by
            change step (step start x) x ∈ V
            rw [e]; exact twice
          obtain ⟨p, hp, q, hq, e'⟩ := (h _).mp this
          simp only [List.mem_cons, List.not_mem_nil, or_false, or_self] at hp hq
          exact e' (hp.trans hq.symm)
    · rw [ite_eq_right xy]
      exact (one _ ((h [x, y]).mpr ⟨x, by simp, y, by simp, fun e => xy e.symm⟩)).symm

end FindingOut

/-! ## Looking at one's looking -/

section Storeys

/-- What changes from one entry to the next. -/
def change : List Bool → List Bool
  | [] => []
  | [_] => []
  | a :: b :: w => (a ^^ b) :: change (b :: w)

/-- Storey `k` is surprised. Storey `0` is surprised by a `true`. Each further storey looks at what changes in what the one
below it looks at. So storey 1 compares answers, storey 2 compares comparisons, and so on. -/
def Surprised (k : ℕ) (w : List Bool) : Prop := true ∈ change^[k] w

/-- Where something changes, both answers have come. -/
theorem true_of_change : ∀ w : List Bool, true ∈ change w → true ∈ w ∧ false ∈ w
  | [], h => by simp [change] at h
  | [_], h => by simp [change] at h
  | a :: b :: w, h => by
    rcases List.mem_cons.mp h with h | h
    · revert h; cases a <;> cases b <;> simp
    · have := true_of_change (b :: w) h
      exact ⟨List.mem_cons_of_mem _ this.1, List.mem_cons_of_mem _ this.2⟩

/-- And where both have come, something changes. -/
theorem change_of_both : ∀ w : List Bool, true ∈ w → false ∈ w → true ∈ change w
  | [], h, _ => by simp at h
  | [a], h, h' => by cases a <;> simp_all
  | a :: b :: w, h, h' => by
    change true ∈ (a ^^ b) :: change (b :: w)
    by_cases e : a = b
    · subst e
      refine List.mem_cons_of_mem _ (change_of_both (a :: w) ?_ ?_)
      · rcases List.mem_cons.mp h with h | h
        · exact h ▸ List.mem_cons_self
        · exact h
      · rcases List.mem_cons.mp h' with h' | h'
        · exact h' ▸ List.mem_cons_self
        · exact h'
    · have : (a ^^ b) = true := by cases a <;> cases b <;> simp_all
      rw [this]; exact List.mem_cons_self

/-- Storey 1 is finding out: it is surprised exactly if two different answers have come. -/
theorem first_storey_finds_out (w : List Bool) : Surprised 1 w ↔ Differ w := by
  constructor
  · intro h
    have := true_of_change w h
    exact ⟨true, this.1, false, this.2, by simp⟩
  · rintro ⟨x, hx, y, hy, e⟩
    refine change_of_both w ?_ ?_
    · cases x <;> cases y <;> simp_all
    · cases x <;> cases y <;> simp_all

/-- **Each storey rests on the one below.** Whoever is never surprised at one storey is never surprised at any storey above
it. -/
theorem storey_rests_on_the_one_below {k : ℕ} {w : List Bool} (h : Surprised (k + 1) w) : Surprised k w := by
  unfold Surprised at h ⊢
  rw [Function.iterate_succ_apply'] at h
  exact (true_of_change _ h).1

/-- What has to be kept for storey `k`, as long as it has not been surprised. At storey 0 it is nothing. At each further storey
it is either nothing yet, or the last entry and what the storey below keeps. -/
inductive Kept : ℕ → Type
  | ground : Kept 0
  | fresh (k : ℕ) : Kept (k + 1)
  | entry {k : ℕ} (last : Bool) (below : Kept k) : Kept (k + 1)

/-- What is kept at storey 0 is nothing. -/
def keptGround : Kept 0 ≃ Unit where
  toFun _ := ()
  invFun _ := .ground
  left_inv | .ground => rfl
  right_inv _ := rfl

/-- What is kept at the next storey: nothing yet, or an entry and what the storey below keeps. -/
def keptUp (k : ℕ) : Kept (k + 1) ≃ Option (Bool × Kept k) where
  toFun
    | .fresh _ => none
    | .entry a s => some (a, s)
  invFun
    | none => .fresh k
    | some (a, s) => .entry a s
  left_inv | .fresh _ => rfl | .entry _ _ => rfl
  right_inv | none => rfl | some (_, _) => rfl

/-- What is kept is finite. -/
instance keptFinite : ∀ k, Finite (Kept k)
  | 0 => Finite.of_equiv _ keptGround.symm
  | k + 1 => haveI := keptFinite k; Finite.of_equiv _ (keptUp k).symm

/-- With the surprise itself, storey `k` has `2 ^ (k + 1)` states. -/
theorem card_kept : ∀ k, Nat.card (Option (Kept k)) = 2 ^ (k + 1)
  | 0 => by rw [Finite.card_option, Nat.card_congr keptGround]; simp
  | k + 1 => by
    have ih := card_kept k
    rw [Finite.card_option] at ih
    rw [Finite.card_option, Nat.card_congr (keptUp k), Finite.card_option, Nat.card_prod, pow_succ, ← ih]
    simp
    ring

/-- Nothing has been heard yet. -/
def unheard : ∀ k, Kept k
  | 0 => .ground
  | k + 1 => .fresh k

/-- Storey `k` hears one more entry. `none`: it is surprised. -/
def hear : ∀ {k : ℕ}, Kept k → Bool → Option (Kept k)
  | _, .ground, b => if b then none else some .ground
  | _, .fresh k, b => some (.entry b (unheard k))
  | _, .entry a s, b => (hear s (a ^^ b)).map (.entry b)

/-- The smallest thing that can tell whether storey `k` was surprised. Once it was, it stays so. -/
def tower (k : ℕ) (o : Option (Kept k)) (b : Bool) : Option (Kept k) := o.bind fun s => hear s b

/-- Once surprised, always surprised. -/
theorem tower_none (k : ℕ) (w : List Bool) : after (tower k) none w = none := by
  induction w with
  | nil => rfl
  | cons a w ih => exact ih

/-- One entry more. -/
theorem tower_some {k : ℕ} (s : Kept k) (b : Bool) (w : List Bool) :
    after (tower k) (some s) (b :: w) = after (tower k) (hear s b) w := rfl

/-- The last entry of a row that begins with `a`. -/
def lastOf (a : Bool) (w : List Bool) : Bool := w.foldl (fun _ b => b) a

/-- A storey hears what changes in what the one below it hears. -/
theorem tower_up {k : ℕ} (a : Bool) (s : Kept k) (w : List Bool) :
    after (tower (k + 1)) (some (.entry a s)) w = (after (tower k) (some s) (change (a :: w))).map (.entry (lastOf a w)) := by
  induction w generalizing a s with
  | nil => rfl
  | cons b w ih =>
    change after (tower (k + 1)) ((hear s (a ^^ b)).map (.entry b)) w
      = (after (tower k) (hear s (a ^^ b)) (change (b :: w))).map (.entry (lastOf b w))
    cases h : hear s (a ^^ b) with
    | none => rw [Option.map_none, tower_none, tower_none, Option.map_none]
    | some s' => rw [Option.map_some, ih]

/-- So the upper one is surprised exactly when the lower one is surprised by the changes. -/
theorem tower_up_none {k : ℕ} (a : Bool) (s : Kept k) (w : List Bool) :
    after (tower (k + 1)) (some (.entry a s)) w = none ↔ after (tower k) (some s) (change (a :: w)) = none := by
  rw [tower_up, Option.map_eq_none_iff]

/-- It does tell whether storey `k` was surprised. -/
theorem tower_tells (k : ℕ) (w : List Bool) : after (tower k) (some (unheard k)) w = none ↔ Surprised k w := by
  induction k generalizing w with
  | zero =>
    change _ ↔ true ∈ w
    induction w with
    | nil => simp [after]
    | cons a w ih =>
      rw [tower_some]
      cases a
      · change after (tower 0) (some (unheard 0)) w = none ↔ _
        rw [ih]; simp
      · change after (tower 0) none w = none ↔ _
        rw [tower_none]; simp
  | succ k ih =>
    cases w with
    | nil =>
      have : change^[k + 1] [] = [] := Function.iterate_fixed rfl _
      simp [Surprised, this, after]
    | cons a w =>
      change after (tower (k + 1)) (some (.entry a (unheard k))) w = none ↔ true ∈ change^[k + 1] (a :: w)
      rw [tower_up_none, ih, Function.iterate_succ_apply]
      rfl

/-- From a first entry one can go on with any changes one likes. -/
theorem any_change_after (a : Bool) (r : List Bool) : ∃ w, change (a :: w) = r := by
  induction r generalizing a with
  | nil => exact ⟨[], rfl⟩
  | cons c r ih =>
    obtain ⟨w, hw⟩ := ih (a ^^ c)
    refine ⟨(a ^^ c) :: w, ?_⟩
    change (a ^^ (a ^^ c)) :: change ((a ^^ c) :: w) = c :: r
    rw [hw]; cases a <;> cases c <;> rfl

/-- To a last entry one can come with any changes one likes. -/
theorem any_change_before (b : Bool) (r : List Bool) : ∃ a w, change (a :: w) = r ∧ lastOf a w = b := by
  induction r with
  | nil => exact ⟨b, [], rfl, rfl⟩
  | cons c r ih =>
    obtain ⟨a, w, hw, hb⟩ := ih
    refine ⟨a ^^ c, a :: w, ?_, hb⟩
    change ((a ^^ c) ^^ a) :: change (a :: w) = c :: r
    rw [hw]; cases a <;> cases c <;> rfl

/-- Everything that can be kept does come up. -/
theorem all_reached {k : ℕ} (s : Kept k) : ∃ w, after (tower k) (some (unheard k)) w = some s := by
  induction s with
  | ground => exact ⟨[], rfl⟩
  | fresh k => exact ⟨[], rfl⟩
  | @entry k b s ih =>
    obtain ⟨r, hr⟩ := ih
    obtain ⟨a, w, hw, hb⟩ := any_change_before b r
    refine ⟨a :: w, ?_⟩
    change after (tower (k + 1)) (some (.entry a (unheard k))) w = _
    rw [tower_up, hw, hr, hb]; rfl

/-- There is always an answer that does not surprise. -/
theorem never_stuck {k : ℕ} (s : Kept k) : ∃ b, hear s b ≠ none := by
  induction s with
  | ground => exact ⟨false, by simp [hear]⟩
  | fresh k => exact ⟨false, by simp [hear]⟩
  | @entry k a s ih =>
    obtain ⟨b, hb⟩ := ih
    refine ⟨a ^^ b, ?_⟩
    have : (a ^^ (a ^^ b)) = b := by cases a <;> cases b <;> rfl
    simpa [hear, this] using hb

/-- No two answers both lead back to the start. -/
theorem never_both_unheard {k : ℕ} (s : Kept k) : ¬ ∀ b, hear s b = some (unheard k) := by
  intro h
  have := h true
  cases s with
  | ground => simp [hear] at this
  | fresh k => simp [hear, unheard] at this
  | entry a s => simp [hear, unheard] at this

/-- No two states differ only in what they call *same* and *different*. -/
theorem never_crossed {k : ℕ} (s s' : Kept k) : ¬ ∀ c, hear s c = hear s' (!c) := by
  intro h
  obtain ⟨b, hb⟩ := never_stuck s
  have hb' := h b
  cases s with
  | ground => cases s'; have := h true; simp [hear] at this
  | fresh k =>
    cases s' with
    | fresh => simp [hear] at hb'
    | entry a s' =>
      obtain ⟨t, -, ht⟩ := Option.map_eq_some_iff.mp
        (show (hear s' (a ^^ !b)).map (Kept.entry (!b)) = some (Kept.entry b (unheard k)) from hb'.symm)
      simp at ht
  | @entry k a s =>
    obtain ⟨t, ht⟩ := Option.ne_none_iff_exists'.mp hb
    obtain ⟨u, -, hu⟩ := Option.map_eq_some_iff.mp (ht : (hear s (a ^^ b)).map (.entry b) = some t)
    have h2 := hb'.symm.trans ht
    subst hu
    cases s' with
    | fresh => simp [hear] at h2
    | entry a' s' =>
      obtain ⟨u', -, hu'⟩ := Option.map_eq_some_iff.mp
        (show (hear s' (a' ^^ !b)).map (Kept.entry (!b)) = some (Kept.entry b u) from h2)
      simp at hu'

/-- Nothing in the tower is kept in vain: what no going on can tell apart is the same. -/
theorem tower_is_lean (k : ℕ) (o o' : Option (Kept k))
    (h : ∀ z, after (tower k) o z = none ↔ after (tower k) o' z = none) : o = o' := by
  have turn : ∀ a c : Bool, (a ^^ (a ^^ c)) = c := by decide
  have flip : ∀ a a' : Bool, a ≠ a' → a' = !a := by decide
  induction k with
  | zero =>
    have nil := h []
    rcases o with _ | ⟨⟨⟩⟩ <;> rcases o' with _ | ⟨⟨⟩⟩
    · rfl
    · simp [after] at nil
    · simp [after] at nil
    · rfl
  | succ k ih =>
    have nil := h []
    rcases o with _ | s <;> rcases o' with _ | s'
    · rfl
    · simp [after] at nil
    · simp [after] at nil
    · have one : ∀ (b : Bool) (r : List Bool), ∃ w, change (b :: w) = r ∧
          (after (tower (k + 1)) (hear s b) w = none ↔ after (tower (k + 1)) (hear s' b) w = none) := fun b r => by
        obtain ⟨w, hw⟩ := any_change_after b r
        exact ⟨w, hw, h (b :: w)⟩
      have go : ∀ (a : Bool) (t : Kept k) (b : Bool) (w : List Bool),
          after (tower (k + 1)) (hear (.entry a t) b) w = none ↔ after (tower k) (hear t (a ^^ b)) (change (b :: w)) = none :=
        fun a t b w => tower_up_none a t (b :: w)
      have go' : ∀ (b : Bool) (w : List Bool),
          after (tower (k + 1)) (hear (.fresh k) b) w = none ↔ after (tower k) (some (unheard k)) (change (b :: w)) = none :=
        fun b w => tower_up_none b (unheard k) w
      cases s with
      | fresh =>
        cases s' with
        | fresh => rfl
        | entry a' s' =>
          exfalso
          refine never_both_unheard s' fun c => (ih (some (unheard k)) (hear s' c) fun r => ?_).symm
          obtain ⟨w, hw, e⟩ := one (a' ^^ c) r
          rwa [go', go, hw, turn] at e
      | entry a s =>
        cases s' with
        | fresh =>
          exfalso
          refine never_both_unheard s fun c => ih (hear s c) (some (unheard k)) fun r => ?_
          obtain ⟨w, hw, e⟩ := one (a ^^ c) r
          rwa [go', go, hw, turn] at e
        | entry a' s' =>
          by_cases e : a = a'
          · subst e
            have := ih (some s) (some s') fun r => by
              obtain ⟨w, hw⟩ := any_change_after a r
              have := h w
              rwa [tower_up_none, tower_up_none, hw] at this
            rw [Option.some.inj this]
          · exfalso
            have e' : a' = !a := flip a a' e
            subst e'
            refine never_crossed s s' fun c => ih _ _ fun r => ?_
            obtain ⟨w, hw, e1⟩ := one (a ^^ c) r
            have e2 : (!a ^^ (a ^^ c)) = !c := by cases a <;> cases c <;> rfl
            rwa [go, go, hw, turn, e2] at e1

/-- Every storey can be surprised. -/
theorem some_surprise (k : ℕ) : ∃ w, Surprised k w := by
  suffices h : ∀ r : List Bool, ∃ w, change^[k] w = r by
    obtain ⟨w, hw⟩ := h [true]
    exact ⟨w, by unfold Surprised; rw [hw]; simp⟩
  induction k with
  | zero => exact fun r => ⟨r, rfl⟩
  | succ k ih =>
    intro r
    obtain ⟨v, hv⟩ := ih r
    obtain ⟨w, hw⟩ := any_change_after true v
    exact ⟨true :: w, by rw [Function.iterate_succ_apply, hw, hv]⟩

/-- **Every storey doubles the house.** To tell whether storey `k` was ever surprised, a thing needs `2 ^ (k + 1)` states: one
more yes-or-no mark for every storey. -/
theorem storey_needs {S : Type*} [Finite S] {step : S → Bool → S} {start : S} {V : Set S} {k : ℕ}
    (h : ∀ w, after step start w ∈ V ↔ Surprised k w) : 2 ^ (k + 1) ≤ Nat.card S := by
  have all : ∀ o : Option (Kept k), ∃ w, after (tower k) (some (unheard k)) w = o := by
    rintro (_ | s)
    · obtain ⟨w, hw⟩ := some_surprise k
      exact ⟨w, (tower_tells k w).mpr hw⟩
    · exact all_reached s
  choose w hw using all
  rw [← card_kept]
  refine Nat.card_le_card_of_injective (fun o => after step start (w o)) fun o o' e => ?_
  refine tower_is_lean k o o' fun z => ?_
  have e1 : ∀ o, after (tower k) o z = none ↔ after step start (w o ++ z) ∈ V := fun o => by
    rw [h, ← tower_tells, after_append, hw]
  rw [e1, e1, after_append, after_append]
  change after step (after step start (w o)) z ∈ V ↔ after step (after step start (w o')) z ∈ V
  rw [show after step start (w o) = after step start (w o') from e]

/-- **And that is enough.** -/
theorem storey_is_enough (k : ℕ) : ∃ (S : Type) (_ : Finite S) (step : S → Bool → S) (start : S) (V : Set S),
    Nat.card S = 2 ^ (k + 1) ∧ ∀ w, after step start w ∈ V ↔ Surprised k w :=
  ⟨Option (Kept k), inferInstance, tower k, some (unheard k), {none}, card_kept k, fun w => tower_tells k w⟩

/-- **What is kept at each storey is the thing.** Two rows are the same if no going on makes storey `k` surprised after the one and not after
the other. What the tower keeps of a row is exactly what that row is, and nothing besides. -/
theorem storey_is_the_thing (k : ℕ) : ∃ e : Option (Kept k) ≃ Thing (fun x y : List Bool => Surprised k (x ++ y)),
    ∀ x, e (after (tower k) (some (unheard k)) x) = thing _ x := by
  refine things_are_unique (fun x y : List Bool => Surprised k (x ++ y)) (after (tower k) (some (unheard k))) ?_
    (fun s y => after (tower k) s y = none) (fun x y => propext (by rw [← tower_tells, after_append]))
    fun s s' h => tower_is_lean k s s' fun z => iff_of_eq (h z)
  rintro (_ | s)
  · obtain ⟨w, hw⟩ := some_surprise k
    exact ⟨w, (tower_tells k w).mpr hw⟩
  · exact all_reached s

/-- **There is a last one who looks.** With `m` yes-or-no marks there are at most `m - 1` storeys. So in anything finite there is
a storey that nobody inside looks at. -/
theorem there_is_a_last_looker {S : Type*} [Finite S] {m : ℕ} (room : Nat.card S ≤ 2 ^ m) {step : S → Bool → S} {start : S}
    {V : Set S} {k : ℕ} (h : ∀ w, after step start w ∈ V ↔ Surprised k w) : k + 1 ≤ m :=
  (Nat.pow_le_pow_iff_right (by norm_num)).mp ((storey_needs h).trans room)

/-- What changes in a row without end. -/
def changes (f : ℕ → Bool) (n : ℕ) : Bool := f n ^^ f (n + 1)

/-- Storey `2 ^ m` compares with what was `2 ^ m` steps ago. -/
theorem storey_two_to_the (m : ℕ) (f : ℕ → Bool) (n : ℕ) : changes^[2 ^ m] f n = (f n ^^ f (n + 2 ^ m)) := by
  induction m generalizing f n with
  | zero => rfl
  | succ m ih =>
    rw [pow_succ, mul_two, Function.iterate_add_apply, ih, ih, ih, ← add_assoc]
    cases f n <;> cases f (n + 2 ^ m) <;> cases f (n + 2 ^ m + 2 ^ m) <;> rfl

/-- **The tower comes to rest on twos only.** Some storey is never surprised exactly if the row repeats after 1, 2, 4, 8, ...
steps. -/
theorem tower_rests_on_twos (f : ℕ → Bool) : (∃ k, ∀ n, changes^[k] f n = false) ↔ ∃ m, ∀ n, f (n + 2 ^ m) = f n := by
  have up : ∀ k j, (∀ n, changes^[k] f n = false) → ∀ n, changes^[k + j] f n = false := by
    intro k j h
    induction j with
    | zero => exact h
    | succ j ih =>
      intro n
      rw [← add_assoc, Function.iterate_succ_apply']
      simp [changes, ih]
  constructor
  · rintro ⟨k, h⟩
    refine ⟨k, fun n => ?_⟩
    have := up k (2 ^ k - k) h n
    rw [Nat.add_sub_cancel' Nat.lt_two_pow_self.le, storey_two_to_the] at this
    revert this
    cases f n <;> cases f (n + 2 ^ k) <;> simp
  · rintro ⟨m, h⟩
    exact ⟨2 ^ m, fun n => by rw [storey_two_to_the, h]; simp⟩

/-- **In a waltz it never rests.** If a row repeats after three steps and some storey is never surprised, then the row was always the
same. So a waltz leaves no storey in peace. -/
theorem a_waltz_never_rests {f : ℕ → Bool} (three : ∀ n, f (n + 3) = f n) {k : ℕ} (rest : ∀ n, changes^[k] f n = false) (n : ℕ) :
    f (n + 1) = f n := by
  obtain ⟨m, h⟩ := (tower_rests_on_twos f).mp ⟨k, rest⟩
  have many : ∀ j n, f (n + 3 * j) = f n := fun j => by
    induction j with
    | zero => exact fun n => rfl
    | succ j ih => exact fun n => by rw [mul_add, mul_one, ← add_assoc, three, ih]
  have cases3 : ∀ m : ℕ, 2 ^ m % 3 = 1 ∨ 2 ^ m % 3 = 2 := fun m => by
    induction m with
    | zero => left; rfl
    | succ m ih => rw [pow_succ]; omega
  have split : 2 ^ m = 2 ^ m % 3 + 3 * (2 ^ m / 3) := (Nat.mod_add_div _ _).symm
  have back : ∀ n, f (n + 2 ^ m % 3) = f n := fun n => by
    rw [← many (2 ^ m / 3) (n + 2 ^ m % 3), add_assoc, ← split, h]
  rcases cases3 m with e | e
  · rw [e] at back; exact back n
  · rw [e] at back
    rw [← back (n + 1), add_assoc]; exact three n

end Storeys

/-! ## Going to where it is good -/

section Gathering

variable {X M A : Type*}

/-- One step of someone who walks. They take in what is here, that does something inside, and from there they go on. -/
def goOn (here : X → A) (inner : A → M → M) (way : M → X → X) (p : X × M) : X × M :=
  (way (inner (here p.1) p.2) p.1, inner (here p.1) p.2)

/-- Many such steps. What happens inside may be another at each step, as if lots were thrown. -/
def walk (here : X → A) (inner : ℕ → A → M → M) (way : M → X → X) : ℕ → X × M → X × M
  | 0, p => p
  | t + 1, p => goOn here (inner t) way (walk here inner way t p)

/-- If what happens inside can be undone, then so can the step. -/
theorem goOn_bijective {here : X → A} {inner : A → M → M} {way : M → X → X} (hi : ∀ a, Function.Bijective (inner a))
    (hw : ∀ m, Function.Bijective (way m)) : Function.Bijective (goOn here inner way) := by
  constructor
  · rintro ⟨x, m⟩ ⟨x', m'⟩ e
    simp only [goOn, Prod.mk.injEq] at e
    obtain ⟨e1, e2⟩ := e
    rw [e2] at e1
    obtain rfl := (hw _).1 e1
    rw [(hi _).1 e2]
  · rintro ⟨y, n⟩
    obtain ⟨x, rfl⟩ := (hw n).2 y
    obtain ⟨m, rfl⟩ := (hi (here x)).2 n
    exact ⟨(x, m), rfl⟩

/-- And so can the walk. -/
theorem walk_bijective {here : X → A} {inner : ℕ → A → M → M} {way : M → X → X}
    (hi : ∀ t a, Function.Bijective (inner t a)) (hw : ∀ m, Function.Bijective (way m)) (t : ℕ) :
    Function.Bijective (walk here inner way t) := by
  induction t with
  | zero => exact Function.bijective_id
  | succ t ih => exact (goOn_bijective (hi t) hw).comp ih

variable [Fintype X] [Fintype M]

/-- **Who forgets nothing gathers nowhere.** Let many walkers start, one from every place in every state. If each step inside
can be undone, then at every later time they find, all together, what they would have found by staying where they were. Lots
may be thrown, and walkers may compare as much as they like. -/
theorem even_spread_stays {here : X → A} {inner : ℕ → A → M → M} {way : M → X → X}
    (hi : ∀ t a, Function.Bijective (inner t a)) (hw : ∀ m, Function.Bijective (way m)) (good : X → ℝ) (t : ℕ) :
    ∑ p, good (walk here inner way t p).1 = Fintype.card M * ∑ x, good x := by
  rw [(walk_bijective hi hw t).sum_comp fun p => good p.1, Fintype.sum_prod_type]
  simp [Finset.mul_sum]

/-- **So nobody who forgets nothing does better than the mean from everywhere.** Whatever the rule and however long the walk,
there is a start from which they find no more than the mean. -/
theorem nobody_beats_the_mean_from_everywhere [Nonempty X] [Nonempty M] {here : X → A} {inner : ℕ → A → M → M}
    {way : M → X → X} (hi : ∀ t a, Function.Bijective (inner t a)) (hw : ∀ m, Function.Bijective (way m)) (good : X → ℝ)
    (T : ℕ) : ∃ p, Fintype.card X * ∑ t ∈ Finset.range T, good (walk here inner way t p).1 ≤ T * ∑ x, good x := by
  by_contra h
  push Not at h
  have lt := Finset.sum_lt_sum_of_nonempty (s := (Finset.univ : Finset (X × M))) Finset.univ_nonempty fun p _ => h p
  have all : ∑ p, (Fintype.card X : ℝ) * ∑ t ∈ Finset.range T, good (walk here inner way t p).1
      = Fintype.card X * (T * (Fintype.card M * ∑ x, good x)) := by
    rw [← Finset.mul_sum, Finset.sum_comm, Finset.sum_congr rfl fun t _ => even_spread_stays hi hw good t]
    simp
  rw [all] at lt
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul, Fintype.card_prod, Nat.cast_mul] at lt
  exact lt.ne (by ring)

/-- **Who keeps nothing gathers nowhere.** Someone without a compass can only turn round or go on. If all they go by is what is here now, then
turning can always be undone. So there is a start from which they find no more than the mean. -/
theorem who_keeps_nothing_gathers_nowhere [Nonempty X] (here : X → A) (turn : A → Bool) {way : Bool → X → X}
    (hw : ∀ m, Function.Bijective (way m)) (good : X → ℝ) (T : ℕ) :
    ∃ p, Fintype.card X * ∑ t ∈ Finset.range T, good (walk here (fun _ a m => m ^^ turn a) way t p).1 ≤ T * ∑ x, good x :=
  nobody_beats_the_mean_from_everywhere
    (fun _ a => Function.Involutive.bijective fun m => by cases m <;> cases turn a <;> rfl) hw good T

/-- **Where the mean does not feed, whoever forgets nothing runs out.** Let the mean of what there is to eat be less than what is
burnt at each step. Then, however much they have in store, there is a start from which it is used up one day. -/
theorem whoever_forgets_nothing_runs_out [Nonempty X] [Nonempty M] {here : X → A} {inner : ℕ → A → M → M}
    {way : M → X → X} (hi : ∀ t a, Function.Bijective (inner t a)) (hw : ∀ m, Function.Bijective (way m)) (good : X → ℝ)
    {burn : ℝ} (lean : ∑ x, good x < Fintype.card X * burn) (s : ℝ) :
    ∃ p T, s + ∑ t ∈ Finset.range T, (good (walk here inner way t p).1 - burn) < 0 := by
  have pos : (0 : ℝ) < Fintype.card X := by exact_mod_cast Fintype.card_pos
  have gap : 0 < Fintype.card X * burn - ∑ x, good x := by linarith
  obtain ⟨T, hT⟩ := exists_nat_gt (Fintype.card X * s / (Fintype.card X * burn - ∑ x, good x))
  obtain ⟨p, hp⟩ := nobody_beats_the_mean_from_everywhere hi hw good T
  refine ⟨p, T, ?_⟩
  rw [div_lt_iff₀ gap] at hT
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
  by_contra h
  have := mul_nonneg pos.le (not_lt.mp h)
  nlinarith

omit [Fintype X] [Fintype M] in
/-- **To arrive from everywhere is to forget where one came from.** If a walk brings everyone into a part of what there is, then
some step inside cannot be undone. -/
theorem arriving_is_forgetting [Finite X] [Finite M] {here : X → A} {inner : ℕ → A → M → M} {way : M → X → X}
    (hw : ∀ m, Function.Bijective (way m)) {B : Set (X × M)} (part : B ≠ Set.univ) (t : ℕ)
    (arrive : ∀ p, walk here inner way t p ∈ B) : ¬ ∀ t a, Function.Bijective (inner t a) := fun hi =>
  part (Set.eq_univ_of_forall fun q => by
    obtain ⟨p, hp⟩ := (walk_bijective (here := here) hi hw t).2 q
    exact hp ▸ arrive p)

end Gathering

/-! ## Exchange -/

section Exchange

/-- **Exchange shows exactly where two things meet.** `L x m` is how it goes for someone at `x` who has noted `m`. Let two such
exchange their notes. What one gains the other loses, always, exactly if place and note each do their part alone and never meet.
Then going round the square leaves nothing over. -/
theorem exchange_shows_where_they_meet {X M : Type*} [Nonempty X] [Nonempty M] (L : X → M → ℝ) :
    (∀ x x' m m', L x m + L x' m' = L x m' + L x' m) ↔ ∃ (a : X → ℝ) (b : M → ℝ), ∀ x m, L x m = a x + b m := by
  constructor
  · intro h
    obtain ⟨o⟩ := ‹Nonempty X›
    obtain ⟨n⟩ := ‹Nonempty M›
    exact ⟨fun x => L x n, fun m => L o m - L o n, fun x m => by linarith [h x o m n]⟩
  · rintro ⟨a, b, h⟩ x x' m m'
    rw [h, h, h, h]; ring

/-- **Same or different cannot be had by adding.** Give every first answer a weight and every second answer a weight, and say
*different* when the sum is large enough. No weights do it. So two answers that are compared have to meet. -/
theorem same_or_different_must_meet : ¬ ∃ (a b : Bool → ℝ) (θ : ℝ), ∀ x y, θ < a x + b y ↔ x ≠ y := by
  rintro ⟨a, b, θ, h⟩
  have e := (exchange_shows_where_they_meet fun x y => a x + b y).mpr ⟨a, b, fun _ _ => rfl⟩ true false false true
  have h1 := (h true false).mpr (by simp)
  have h2 := (h false true).mpr (by simp)
  have h3 := not_lt.mp fun m => (h true true).mp m rfl
  have h4 := not_lt.mp fun m => (h false false).mp m rfl
  linarith

end Exchange

/-! ## An edge of its own -/

section Edge

variable {I Y V : Type*} {M : I → Type*}

open Classical in
/-- Take the marks in `J` from the one who carries `y`, and keep the others. -/
noncomputable def taking (J : Set I) (y x : ∀ i, M i) : ∀ i, M i := fun i => if i ∈ J then y i else x i

theorem taking_in {J : Set I} (y x : ∀ i, M i) {i : I} (h : i ∈ J) : taking J y x i = y i := ite_eq_left h

theorem taking_out {J : Set I} (y x : ∀ i, M i) {i : I} (h : i ∉ J) : taking J y x i = x i := ite_eq_right h

/-- `T x y` is what comes of it when it carries the marks `x` and is asked `y`. The marks in `J` are *not its own*: take them from any alike,
and it is still the same thing. -/
def NotItsOwn (T : (∀ i, M i) → Y → V) (J : Set I) : Prop := ∀ x y, thing T (taking J y x) = thing T x

/-- Fewer of them are not its own either. -/
theorem not_its_own_less {T : (∀ i, M i) → Y → V} {J J' : Set I} (h : NotItsOwn T J) (less : J' ⊆ J) : NotItsOwn T J' := by
  intro x y
  have e : taking J x (taking J' y x) = x := by
    funext i
    by_cases hi : i ∈ J
    · rw [taking_in _ _ hi]
    · rw [taking_out _ _ hi, taking_out _ _ fun k => hi (less k)]
  have := h (taking J' y x) x
  rw [e] at this
  exact this.symm

/-- And two lots of marks that are not its own are not its own together. -/
theorem not_its_own_adds {T : (∀ i, M i) → Y → V} {J J' : Set I} (h : NotItsOwn T J) (h' : NotItsOwn T J') :
    NotItsOwn T (J ∪ J') := by
  intro x y
  have e : taking (J ∪ J') y x = taking J y (taking J' y x) := by
    funext i
    by_cases hi : i ∈ J
    · rw [taking_in _ _ (Or.inl hi), taking_in _ _ hi]
    · rw [taking_out _ (taking J' y x) hi]
      by_cases hi' : i ∈ J'
      · rw [taking_in _ _ (Or.inr hi'), taking_in _ _ hi']
      · have no : i ∉ J ∪ J' := fun k => k.elim hi hi'
        rw [taking_out _ _ no, taking_out _ _ hi']
  rw [e, h, h']

/-- **One mark at a time is enough.** To see whether many marks are its own, exchange them one by one. -/
theorem one_mark_at_a_time [Finite I] (T : (∀ i, M i) → Y → V) (J : Set I) : NotItsOwn T J ↔ ∀ i ∈ J, NotItsOwn T {i} := by
  constructor
  · exact fun h i hi => not_its_own_less h (Set.singleton_subset_iff.mpr hi)
  · refine Set.Finite.induction_on (motive := fun J _ => (∀ i ∈ J, NotItsOwn T {i}) → NotItsOwn T J) J (Set.toFinite J) ?_ ?_
    · intro _ x y
      have : taking ∅ y x = x := funext fun i => taking_out _ _ (Set.notMem_empty i)
      rw [this]
    · intro i J _ _ ih h
      rw [Set.insert_eq]
      exact not_its_own_adds (h i (Set.mem_insert _ _)) (ih fun j hj => h j (Set.mem_insert_of_mem _ hj))

/-- **Where its edge runs is not up to us.** Among all that is not its own there is a largest, and only one. What is left is its own. -/
theorem its_edge_is_not_up_to_us [Finite I] (T : (∀ i, M i) → Y → V) :
    ∃! J, NotItsOwn T J ∧ ∀ J', NotItsOwn T J' → J' ⊆ J := by
  refine ⟨{i | NotItsOwn T {i}}, ⟨(one_mark_at_a_time T _).mpr fun i hi => hi, fun J' h i hi => (one_mark_at_a_time T J').mp h i hi⟩, ?_⟩
  rintro J ⟨h, most⟩
  exact Set.Subset.antisymm (fun i hi => (one_mark_at_a_time T J).mp h i hi) (most _ ((one_mark_at_a_time T _).mpr fun i hi => hi))

/-- **And where nothing makes a difference there is none.** Nothing is its own exactly if it is the same thing whatever its marks are. Then
every cut round it is ours. -/
theorem no_edge_iff_nothing_matters (T : (∀ i, M i) → Y → V) : NotItsOwn T Set.univ ↔ ∀ x y, thing T x = thing T y := by
  have all : ∀ x y : ∀ i, M i, taking Set.univ y x = y := fun x y => funext fun i => taking_in _ _ (Set.mem_univ i)
  constructor
  · intro h x y
    rw [← h y x, all]
  · exact fun h x y => h _ _

/-- **The ship of Theseus.** Replace marks that are not its own, one after the other, by anything and as often as you like. It is still the
same thing. -/
theorem still_the_same_ship [DecidableEq I] {T : (∀ i, M i) → Y → V} {J : Set I} (h : NotItsOwn T J) (x : ∀ i, M i)
    (w : List (Σ i, M i)) (hw : ∀ r ∈ w, r.1 ∈ J) :
    thing T (after (fun x (r : Σ i, M i) => Function.update x r.1 r.2) x w) = thing T x := by
  induction w generalizing x with
  | nil => rfl
  | cons r w ih =>
    change thing T (after _ (Function.update x r.1 r.2) w) = _
    rw [ih _ fun q hq => hw q (List.mem_cons_of_mem _ hq)]
    have e : taking J (Function.update x r.1 r.2) x = Function.update x r.1 r.2 := by
      funext i
      by_cases hi : i ∈ J
      · rw [taking_in _ _ hi]
      · have : i ≠ r.1 := fun e => hi (e ▸ hw r List.mem_cons_self)
        rw [taking_out _ _ hi, Function.update_of_ne this]
    rw [← h x (Function.update x r.1 r.2), e]

end Edge
/-! ## A world of four places -/

section Ring

/-- Four places in a ring, and what there is to eat at each: much, some, nothing, some. -/
def food : Fin 4 → Fin 3 := ![2, 1, 0, 1]

/-- Round the ring, one way or the other. -/
def onward (m : Bool × Fin 3) (x : Fin 4) : Fin 4 := if m.1 then x + 1 else x - 1

/-- Someone with no compass and no ruler. They keep the last helping. All they can go by is whether it was better before, as good, or
worse. And all they can do is turn round or go on: `better`, `same` and `worse` say in which case they turn. -/
def byComparing (better same worse : Bool) (a : Fin 3) (m : Bool × Fin 3) : Bool × Fin 3 :=
  (m.1 ^^ (if a < m.2 then better else if a = m.2 then same else worse), a)

/-- **There is one way to get there: to turn when it was better before, and to go on when it is better now.** *To get there* means: from
any start, with anything kept, from the second step on one is at the best place at one of any two times that follow each other. -/
theorem only_looking_back_gets_there (better same worse : Bool) :
    (∀ p t, (walk food (fun _ => byComparing better same worse) onward (t + 2) p).1 = 0 ∨
      (walk food (fun _ => byComparing better same worse) onward (t + 3) p).1 = 0) ↔ better = true ∧ worse = false := by
  constructor
  · intro h
    have lost : ∀ b s w : Bool, ¬ (b = true ∧ w = false) → ∃ p, (walk food (fun _ => byComparing b s w) onward 2 p).1 ≠ 0 ∧
        (walk food (fun _ => byComparing b s w) onward 3 p).1 ≠ 0 := by decide
    by_contra no
    obtain ⟨p, h2, h3⟩ := lost better same worse no
    exact (h p 0).elim h2 h3
  · rintro ⟨rfl, rfl⟩ p t
    have all : ∀ (s : Bool) (q : Fin 4 × Bool × Fin 3), (goOn food (byComparing true s false) onward q).1 = 0 ∨ q.1 = 0 →
        (goOn food (byComparing true s false) onward (goOn food (byComparing true s false) onward q)).1 = 0 ∨
          (goOn food (byComparing true s false) onward q).1 = 0 := by decide
    have first : ∀ (s : Bool) (q : Fin 4 × Bool × Fin 3), (walk food (fun _ => byComparing true s false) onward 3 q).1 = 0 ∨
        (walk food (fun _ => byComparing true s false) onward 2 q).1 = 0 := by decide
    have key : ∀ t, (goOn food (byComparing true same false) onward (walk food (fun _ => byComparing true same false) onward (t + 2) p)).1 = 0 ∨
        (walk food (fun _ => byComparing true same false) onward (t + 2) p).1 = 0 := fun t => by
      induction t with
      | zero => exact first same p
      | succ t ih => exact all same _ ih
    exact (key t).symm

/-- They look back: if it was better before, they turn round. Otherwise they go on. -/
def lookBack : Fin 3 → Bool × Fin 3 → Bool × Fin 3 := byComparing true false false

/-- Comparing forgets: what was kept before is gone. -/
theorem comparing_forgets (a : Fin 3) : ¬ Function.Injective (lookBack a) := by
  intro h
  have := @h (true, 0) (true, 0) rfl
  revert h
  fin_cases a <;> decide

/-- **Whoever compares gets there.** -/
theorem whoever_compares_gets_there (p : Fin 4 × Bool × Fin 3) (t : ℕ) :
    (walk food (fun _ => lookBack) onward (t + 2) p).1 = 0 ∨ (walk food (fun _ => lookBack) onward (t + 3) p).1 = 0 :=
  (only_looking_back_gets_there true false false).mpr ⟨rfl, rfl⟩ p t

/-- What is left in store. At each step one eats four for each helping and burns five. -/
def store (inner : Fin 3 → Bool × Fin 3 → Bool × Fin 3) (s : ℤ) (p : Fin 4 × Bool × Fin 3) (T : ℕ) : ℤ :=
  s + ∑ t ∈ Finset.range T, (4 * ((food (walk food (fun _ => inner) onward t p).1).val : ℤ) - 5)

/-- The least store with which whoever looks back goes on for ever: place by place, way by way and note by note. -/
def enough (p : Fin 4 × Bool × Fin 3) : ℤ :=
  if p.1 = 0 then 0 else if p.1 = 2 then 6 else
    if p.1 = 1 then (if p.2.1 then (if p.2.2 = 2 then 1 else 7) else (if p.2.2 = 2 then 7 else 1))
    else (if p.2.1 then (if p.2.2 = 2 then 7 else 1) else (if p.2.2 = 2 then 1 else 7))

/-- One step first, and then the rest. -/
theorem walk_first (p : Fin 4 × Bool × Fin 3) (t : ℕ) :
    walk food (fun _ => lookBack) onward (t + 1) p = walk food (fun _ => lookBack) onward t (goOn food lookBack onward p) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    change goOn food lookBack onward (walk food (fun _ => lookBack) onward (t + 1) p) = _
    rw [ih]; rfl

/-- With that much in store one goes on for ever, and with less one does not. -/
theorem goes_on_iff (p : Fin 4 × Bool × Fin 3) (s : ℤ) : (∀ T, 0 ≤ store lookBack s p T) ↔ enough p ≤ s := by
  constructor
  · intro h
    have ends : ∀ q : Fin 4 × Bool × Fin 3, ∃ T ∈ Finset.range 5, store lookBack (enough q) q T ≤ 0 := by decide
    obtain ⟨T, -, hT⟩ := ends p
    have := h T
    unfold store at this hT
    linarith
  · intro h T
    have step : ∀ q : Fin 4 × Bool × Fin 3, enough (goOn food lookBack onward q) ≤ enough q + (4 * ((food q.1).val : ℤ) - 5) := by
      decide
    have pos : ∀ q : Fin 4 × Bool × Fin 3, 0 ≤ enough q := by decide
    induction T generalizing p s with
    | zero => simpa [store] using (pos p).trans h
    | succ T ih =>
      have := ih (goOn food lookBack onward p) (s + (4 * ((food p.1).val : ℤ) - 5)) ((step p).trans (by linarith))
      unfold store at this ⊢
      rw [Finset.sum_range_succ', add_comm (∑ _ ∈ _, _), ← add_assoc]
      have e : walk food (fun _ => lookBack) onward 0 p = p := rfl
      simpa only [walk_first, e] using this

/-- From anywhere, with anything kept, seven in store are enough for ever. -/
theorem whoever_compares_goes_on (p : Fin 4 × Bool × Fin 3) (T : ℕ) : 0 ≤ store lookBack 7 p T :=
  (goes_on_iff p 7).mpr (by revert p; decide) T

/-- But whoever forgets nothing runs out in this world, however much they have in store and whatever they keep. -/
theorem but_not_whoever_forgets_nothing {M A : Type*} [Fintype M] [Nonempty M] {here : Fin 4 → A} {inner : ℕ → A → M → M}
    {way : M → Fin 4 → Fin 4} (hi : ∀ t a, Function.Bijective (inner t a)) (hw : ∀ m, Function.Bijective (way m)) (s : ℝ) :
    ∃ p T, s + ∑ t ∈ Finset.range T, (4 * ((food (walk here inner way t p).1).val : ℝ) - 5) < 0 :=
  whoever_forgets_nothing_runs_out hi hw (fun x => 4 * ((food x).val : ℝ)) (burn := 5)
    (by simp [Fin.sum_univ_four, food]; norm_num) s

/-- **Its own note keeps it going, and the other's ends it.** Two alike stand at the same place with the same store, anything from one
to six. One goes away from the best place and has kept that it was better before. The other goes towards it and has kept that there was
nothing. Each with its own note goes on for ever. Exchange the two notes, and nothing else, and for both there is a day on which the
store is used up. -/
theorem exchange_their_notes {s : ℤ} (one : 1 ≤ s) (six : s ≤ 6) :
    (∀ T, 0 ≤ store lookBack s (1, true, 2) T) ∧ (∀ T, 0 ≤ store lookBack s (1, false, 0) T) ∧
      (∃ T, store lookBack s (1, true, 0) T < 0) ∧ ∃ T, store lookBack s (1, false, 2) T < 0 := by
  have e1 : enough (1, true, 2) = 1 := by decide
  have e2 : enough (1, false, 0) = 1 := by decide
  have e3 : enough (1, true, 0) = 7 := by decide
  have e4 : enough (1, false, 2) = 7 := by decide
  refine ⟨(goes_on_iff _ s).mpr (by omega), (goes_on_iff _ s).mpr (by omega), ?_, ?_⟩
  · by_contra h
    push Not at h
    have := (goes_on_iff _ s).mp h
    omega
  · by_contra h
    push Not at h
    have := (goes_on_iff _ s).mp h
    omega

/-- So in this world way and note do meet: the least store is no sum of one part for where they stand and where they go, and another for what
they have kept. -/
theorem way_and_note_meet : ¬ ∃ (a : Fin 4 × Bool → ℝ) (b : Fin 3 → ℝ), ∀ x m, ((enough (x.1, x.2, m) : ℤ) : ℝ) = a x + b m := fun h => by
  have e := (exchange_shows_where_they_meet fun (x : Fin 4 × Bool) (m : Fin 3) => ((enough (x.1, x.2, m) : ℤ) : ℝ)).mpr h (1, true) (1, false) 2 0
  have e' : enough (1, true, 2) + enough (1, false, 0) = enough (1, true, 0) + enough (1, false, 2) := by exact_mod_cast e
  revert e'
  decide

/-- The marks that someone in this world carries: where they stand and which way they go (`false`), and what they have kept (`true`). -/
abbrev Mark : Bool → Type
  | false => Fin 4 × Bool
  | true => Fin 3

/-- What comes of it: whether the store `s` lasts for ever. -/
def lasts (inner : Fin 3 → Bool × Fin 3 → Bool × Fin 3) (x : ∀ i, Mark i) (s : ℤ) : Prop :=
  ∀ T, 0 ≤ store inner s ((x false).1, (x false).2, x true) T

/-- **Whoever compares has a note of its own.** Take the note from an alike, and it is no longer the same thing. -/
theorem its_note_is_its_own : ¬ NotItsOwn (lasts lookBack) {true} := by
  intro h
  let x : ∀ i, Mark i := fun | false => (1, true) | true => 2
  let y : ∀ i, Mark i := fun | false => (1, false) | true => 0
  have e := iff_of_eq (thing_eq_iff.mp (h x y) 5)
  have a : lasts lookBack x 5 := (exchange_their_notes (s := 5) (by norm_num) (by norm_num)).1
  obtain ⟨T, hT⟩ := (exchange_their_notes (s := 5) (by norm_num) (by norm_num)).2.2.1
  have b := e.mpr a T
  rw [taking_in y x (Set.mem_singleton true), taking_out y x (show false ∉ ({true} : Set Bool) by simp)] at b
  exact absurd b (not_le.mpr hT)

/-- Who turns always, or never, goes the same way whatever they have kept. -/
theorem same_way (b : Bool) (x : Fin 4) (h : Bool) (k k' : Fin 3) (t : ℕ) :
    (walk food (fun _ => byComparing b b b) onward t (x, h, k)).1 = (walk food (fun _ => byComparing b b b) onward t (x, h, k')).1 ∧
      (walk food (fun _ => byComparing b b b) onward t (x, h, k)).2.1 = (walk food (fun _ => byComparing b b b) onward t (x, h, k')).2.1 := by
  have flat : ∀ a m, byComparing b b b a m = (m.1 ^^ b, a) := fun a m => by
    unfold byComparing
    split_ifs <;> rfl
  induction t with
  | zero => exact ⟨rfl, rfl⟩
  | succ t ih =>
    obtain ⟨h1, h2⟩ := ih
    simp only [walk, goOn, flat, onward, h1, h2, and_self]

/-- **And who keeps without looking does not care.** In the same world there is a stone. It keeps the last helping too, but whether it turns does
not hang on that. Take the note from any alike, and it is still the same thing. So it is not the keeping that makes a note one's own. It is the
use. -/
theorem who_does_not_look_does_not_care (b : Bool) : NotItsOwn (lasts (byComparing b b b)) {true} := by
  intro x y
  refine thing_eq_iff.mpr fun s => propext ?_
  unfold lasts store
  rw [taking_in y x (Set.mem_singleton true), taking_out y x (show false ∉ ({true} : Set Bool) by simp)]
  simp only [(same_way b (x false).1 (x false).2 (y true) (x true) _).1]

end Ring

/-! ## What can be shown, and what cannot -/

section Shown

universe u

variable {A : Type u}

/-- A thing that counts to `n + 1` and then stops counting. -/
def countUp (n : ℕ) (c : Fin (n + 2)) : Fin (n + 2) := ⟨min (c + 1) (n + 1), by omega⟩

/-- **No trial shows that something is a stone.** However long one tries, there is a finite thing that gives no sign in any
trial as short as that, and in every longer one tells exactly whether two different answers have come. -/
theorem no_trial_shows_a_stone [Finite A] [DecidableEq A] (n : ℕ) :
    ∃ (S : Type u) (_ : Finite S) (step : S → A → S) (start : S) (V : Set S),
      (∀ w, w.length ≤ n → after step start w ∉ V) ∧ ∀ w, n < w.length → (after step start w ∈ V ↔ Differ w) := by
  let step : Fin (n + 2) × Option (Option A) → A → Fin (n + 2) × Option (Option A) := fun p a => (countUp n p.1, findStep p.2 a)
  have both : ∀ (w : List A) (c : Fin (n + 2)) (s : Option (Option A)),
      ((after step (c, s) w).1 : ℕ) = min (c + w.length) (n + 1) ∧ (after step (c, s) w).2 = after findStep s w := by
    intro w
    induction w with
    | nil => intro c s; exact ⟨by simp only [after, List.foldl_nil, List.length_nil]; omega, rfl⟩
    | cons a w ih =>
      intro c s
      obtain ⟨h1, h2⟩ := ih (countUp n c) (findStep s a)
      refine ⟨?_, h2⟩
      change ((after step (countUp n c, findStep s a) w).1 : ℕ) = _
      rw [h1]
      simp only [countUp, List.length_cons]; omega
  refine ⟨_, inferInstance, step, (⟨0, by omega⟩, none), {p | (p.1 : ℕ) = n + 1 ∧ p.2 = some none}, fun w hw => ?_, fun w hw => ?_⟩
  · rintro ⟨h1, -⟩
    rw [(both w _ _).1] at h1
    simp only at h1; omega
  · rw [← finder_finds, Set.mem_ofPred_eq, (both w _ _).1, (both w _ _).2]
    simp only
    constructor
    · exact fun h => h.2
    · exact fun h => ⟨by omega, h⟩

/-- **Every row fits a closed world.** Whatever row of answers has come, there is a finite world, shut off and with every step
undone by another, in which just this row is seen. So no row, however surprising, shows that something came from outside. -/
theorem every_row_fits_a_closed_world (w : List A) (hw : w ≠ []) :
    ∃ (S : Type) (_ : Finite S) (step : S → S) (start : S) (look : S → A),
      Function.Bijective step ∧ ∀ i (h : i < w.length), look (step^[i] start) = w[i] := by
  have pos : 0 < w.length := List.length_pos_iff.mpr hw
  have : NeZero w.length := ⟨pos.ne'⟩
  refine ⟨Fin w.length, inferInstance, fun x => x + 1, 0, fun x => w[x], (Equiv.addRight (1 : Fin w.length)).bijective, ?_⟩
  intro i hi
  have : ∀ i, (fun x : Fin w.length => x + 1)^[i] 0 = Fin.ofNat w.length i := fun i => by
    induction i with
    | zero => rfl
    | succ i ih =>
      rw [Function.iterate_succ_apply', ih]
      ext
      simp [Fin.val_add]
  simp only [this]
  simp [Nat.mod_eq_of_lt hi]

/-- **It can look settled for as long as you like.** Ask `k` alike the same question. Each says *yes* with a chance `d` of its own. For
every `k` there is a `d` above zero for which nearly always all of them agree. -/
theorem alike_for_long (k : ℕ) {ε : ℝ} (hε : 0 < ε) : ∃ d, 0 < d ∧ d < 1 ∧ 1 - ε ≤ (1 - d) ^ k + d ^ k := by
  refine ⟨min (1 / 2) (ε / (k + 1)), by positivity, (min_le_left _ _).trans_lt (by norm_num), ?_⟩
  set d := min (1 / 2 : ℝ) (ε / (k + 1)) with hd
  have d0 : 0 < d := by positivity
  have d1 : d ≤ 1 / 2 := min_le_left _ _
  have d2 : k * d ≤ ε := by
    have h : d ≤ ε / (k + 1) := min_le_right _ _
    rw [le_div_iff₀ (by positivity)] at h
    nlinarith
  have b := one_add_mul_le_pow (a := -d) (by linarith) k
  have e : (1 + -d) ^ k = (1 - d) ^ k := by ring_nf
  rw [e] at b
  have := pow_pos d0 k
  linarith

/-- **But not for ever.** For every fixed doubt, the chance that all agree goes to zero as more are asked. -/
theorem but_not_for_ever {d : ℝ} (h0 : 0 < d) (h1 : d < 1) :
    Filter.Tendsto (fun k : ℕ => (1 - d) ^ k + d ^ k) Filter.atTop (nhds 0) := by
  have a := tendsto_pow_atTop_nhds_zero_of_lt_one (by linarith : (0 : ℝ) ≤ 1 - d) (by linarith)
  have b := tendsto_pow_atTop_nhds_zero_of_lt_one h0.le h1
  simpa using a.add b

/-- **The chances can be told, even to someone contrary.** They hear how likely they are to do it, and that may change how likely it is.
If that has no jumps, then there is a number that is still true after it has been told. But to someone who always does the other thing,
no plain *yes* or *no* is true after it has been told. (Grunberg and Modigliani, and Simon, 1954.) -/
theorem chances_can_be_told {does : ℝ → ℝ} (smooth : ContinuousOn does (Set.Icc 0 1))
    (chance : Set.MapsTo does (Set.Icc 0 1) (Set.Icc 0 1)) :
    (∃ p ∈ Set.Icc (0 : ℝ) 1, does p = p) ∧ ∀ told : Bool, (!told) ≠ told := by
  obtain ⟨p, hp, h⟩ := exists_mem_Icc_isFixedPt_of_mapsTo smooth zero_le_one chance
  exact ⟨⟨p, hp, h⟩, by decide⟩

end Shown

/-! ## What a note tells -/

section Notes

variable {n : ℕ}

/-- How often a note says `a` now while the world is found at `b`, `t` steps later. `w` says how often each place is visited,
`K` how it jumps. -/
def tellsLater {G H : Type*} [DecidableEq G] [DecidableEq H] (w : Fin n → ℝ) (K : Matrix (Fin n) (Fin n) ℝ) (note : Fin n → G)
    (world : Fin n → H) (t : ℕ) (a : G) (b : H) : ℝ :=
  ∑ x, ∑ y, if note x = a ∧ world y = b then w x * (K ^ t) x y else 0

/-- How often a note says `a` now while the world was found at `b`, `t` steps before. -/
def tellsBefore {G H : Type*} [DecidableEq G] [DecidableEq H] (w : Fin n → ℝ) (K : Matrix (Fin n) (Fin n) ℝ) (note : Fin n → G)
    (world : Fin n → H) (t : ℕ) (a : G) (b : H) : ℝ :=
  ∑ x, ∑ y, if note x = a ∧ world y = b then w y * (K ^ t) y x else 0

/-- What is in balance for one step is in balance for many. -/
theorem balance_many (w : Fin n → ℝ) (K : Matrix (Fin n) (Fin n) ℝ) (balance : ∀ x y, w x * K x y = w y * K y x) (t : ℕ) :
    ∀ x y, w x * (K ^ t) x y = w y * (K ^ t) y x := by
  induction t with
  | zero =>
    intro x y
    by_cases h : x = y
    · rw [h]
    · simp [Matrix.one_apply_ne h, Matrix.one_apply_ne (Ne.symm h)]
  | succ t ih =>
    intro x y
    rw [pow_succ, Matrix.mul_apply, ← pow_succ, pow_succ', Matrix.mul_apply, Finset.mul_sum, Finset.mul_sum]
    refine Finset.sum_congr rfl fun z _ => ?_
    calc w x * ((K ^ t) x z * K z y) = (w x * (K ^ t) x z) * K z y := by ring
      _ = (w z * K z y) * (K ^ t) z x := by rw [ih]; ring
      _ = w y * (K y z * (K ^ t) z x) := by rw [balance]; ring

/-- **In balance, a note tells as much of tomorrow as of yesterday.** And only there. So whoever remembers what was, and does not know as
much of what will be, is out of balance. (Known in other words: Onsager, 1931; Kolmogorov, 1936.) -/
theorem balance_iff_notes_tell_both_ways (w : Fin n → ℝ) (K : Matrix (Fin n) (Fin n) ℝ) :
    (∀ x y, w x * K x y = w y * K y x) ↔
      ∀ (note world : Fin n → Fin n) (t : ℕ) (a b : Fin n), tellsLater w K note world t a b = tellsBefore w K note world t a b := by
  constructor
  · intro h note world t a b
    unfold tellsLater tellsBefore
    exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun y _ => by rw [balance_many w K h t x y]
  · intro h x y
    have := h id id 1 x y
    simpa [tellsLater, tellsBefore, Finset.sum_ite, ite_and] using this

/-- **Memory has a direction exactly where something is left over round a loop.** In a network that jumps by chance, with every jump possible,
there are weights for which every note tells as much of what comes as of what was. That is so exactly if every loop of three is as likely one way
round as the other. -/
theorem notes_tell_both_ways_iff_every_loop [NeZero n] (K : Matrix (Fin n) (Fin n) ℝ) (pos : ∀ x y, 0 < K x y) :
    (∃ w : Fin n → ℝ, (∀ x, 0 < w x) ∧ ∀ (note world : Fin n → Fin n) (t : ℕ) (a b : Fin n),
      tellsLater w K note world t a b = tellsBefore w K note world t a b) ↔ ∀ x y z, K x y * K y z * K z x = K x z * K z y * K y x := by
  simp only [← balance_iff_notes_tell_both_ways]
  exact balance_iff_every_loop K pos

/-- **In balance nothing is ever found out.** Say that a verdict, once given, stands: no step leads out of `V`. Then in balance no step
leads into it either, from any place that is ever visited. -/
theorem in_balance_no_verdict {w : Fin n → ℝ} {K : Matrix (Fin n) (Fin n) ℝ} (balance : ∀ x y, w x * K x y = w y * K y x)
    {V : Set (Fin n)} (stands : ∀ y ∈ V, ∀ x ∉ V, K y x = 0) {x y : Fin n} (hx : x ∉ V) (hy : y ∈ V) (visited : w x ≠ 0) :
    K x y = 0 := by
  have := balance x y
  rw [stands y hy x hx, mul_zero] at this
  exact (mul_eq_zero.mp this).resolve_left visited

end Notes

end InsideKernel.Reconstruction
