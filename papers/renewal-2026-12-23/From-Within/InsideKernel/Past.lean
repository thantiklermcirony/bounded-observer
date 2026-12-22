import InsideKernel.Diary

/-!
# The past, from counts alone

A test is a ring of short runs. Each run is asked one of a list of questions, and a fair lot has chosen which
question came before it. Only the counts are kept: how often each question gave each answer.
Something may be hidden, and it may last as long as it likes. Can the counts still tell whether the runs before
take part in what is seen now?

* `trace_means_memory`: yes. If the counts differ between two choices of what came before, then what the runs
  before ended in does act, whatever is hidden.
* `no_memory_no_trace`: and if it does not act, the counts cannot differ.
* `seen_line`: what is seen is a straight line in how often the run before ended in 1, up to one leftover. The
  leftover vanishes when the hidden thing does not change both that chance and the size of the effect.
* `chosen_past_from_counts`: then two choices of what came before are enough to say what would be seen if the
  run before were made to end in 0, or in 1, though no such run was ever done.
* `sorting_misleads`: picking out the runs that happened to follow a 0 has none of this. Here is a hidden thing
  that the past does not touch. And yet all the runs after a 0 show one answer, where after a chosen 0 only half would.

The lot enters in one place: `w`, how often the hidden thing is in each state, does not depend on what the lot
put before. The programs are `patterns/past.py` and `patterns/past_truth.py`.
-/

namespace InsideKernel.Reconstruction

section Past

open Finset

variable {S P C : Type*} [Fintype S] [Fintype P]

/-- What is seen now when the lot put `c` before. `w s`: how often the hidden thing is in state `s`.
`q c s x`: the chance that the runs before ended as `x`. `f s x`: the chance of the answer now. -/
def seenAfter (w : S → ℝ) (q : C → S → P → ℝ) (f : S → P → ℝ) (c : C) : ℝ :=
  ∑ s, w s * ∑ x, q c s x * f s x

/-- What is seen when the runs before are made to end as `x`. -/
def chosenPast (w : S → ℝ) (f : S → P → ℝ) (x : P) : ℝ := ∑ s, w s * f s x

/-- What is seen in the runs that happened to follow `x`. -/
noncomputable def sortedPast (w : S → ℝ) (q : C → S → P → ℝ) (f : S → P → ℝ) (c : C) (x : P) : ℝ :=
  (∑ s, w s * q c s x * f s x) / ∑ s, w s * q c s x

/-- If what the runs before ended in does not act, the counts cannot tell what the lot put before. -/
theorem no_memory_no_trace (w : S → ℝ) (q : C → S → P → ℝ) (f : S → P → ℝ)
    (hq : ∀ c s, ∑ x, q c s x = 1) (h : ∀ s x y, f s x = f s y) (c d : C) :
    seenAfter w q f c = seenAfter w q f d := by
  unfold seenAfter
  refine Finset.sum_congr rfl fun s _ => ?_
  rcases isEmpty_or_nonempty P with hP | ⟨⟨o⟩⟩
  · simp
  · have key : ∀ e, ∑ x, q e s x * f s x = f s o := fun e => by
      rw [Finset.sum_congr rfl fun x _ => by rw [h s x o], ← Finset.sum_mul, hq, one_mul]
    rw [key c, key d]

/-- If the counts differ between two choices of what came before, the past acts, whatever is hidden and
however long it lasts. -/
theorem trace_means_memory (w : S → ℝ) (q : C → S → P → ℝ) (f : S → P → ℝ)
    (hq : ∀ c s, ∑ x, q c s x = 1) {c d : C} (h : seenAfter w q f c ≠ seenAfter w q f d) :
    ∃ s x y, f s x ≠ f s y := by
  by_contra hn
  push Not at hn
  exact h (no_memory_no_trace w q f hq hn c d)

/-- The run before ended in 1 with chance `p`. -/
def endsIn (p : C → S → ℝ) (c : C) (s : S) (x : Fin 2) : ℝ := if x = 1 then p c s else 1 - p c s

/-- What is seen is a straight line in how often the run before ended in 1, plus one leftover: how far the
hidden thing moves that chance and the size of the effect together. -/
theorem seen_line (w : S → ℝ) (p : C → S → ℝ) (f : S → Fin 2 → ℝ) (hw : ∑ s, w s = 1) (c : C) :
    seenAfter w (endsIn p) f c
      = (1 - ∑ s, w s * p c s) * chosenPast w f 0 + (∑ s, w s * p c s) * chosenPast w f 1
        + ∑ s, w s * (p c s - ∑ t, w t * p c t)
            * ((f s 1 - f s 0) - (chosenPast w f 1 - chosenPast w f 0)) := by
  set m := ∑ s, w s * p c s with hm
  set a := chosenPast w f 0 with ha
  set b := chosenPast w f 1 with hb
  have h1 : seenAfter w (endsIn p) f c = ∑ s, (w s * f s 0 + w s * p c s * (f s 1 - f s 0)) := by
    unfold seenAfter endsIn
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [Fin.sum_univ_two]
    simp only [Fin.isValue, zero_ne_one, ite_false, ite_true]
    ring
  have h2 : ∑ s, w s * (p c s - m) * ((f s 1 - f s 0) - (b - a))
      = ∑ s, w s * p c s * (f s 1 - f s 0) - (b - a) * ∑ s, w s * p c s
        - (m * ∑ s, w s * f s 1 - m * ∑ s, w s * f s 0) + m * (b - a) * ∑ s, w s := by
    simp only [Finset.mul_sum, ← Finset.sum_sub_distrib, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl fun s _ => by ring
  have ha' : ∑ s, w s * f s 0 = a := rfl
  have hb' : ∑ s, w s * f s 1 = b := rfl
  rw [h1, h2, Finset.sum_add_distrib, ← hm, hw, ha', hb']
  ring

/-- When the hidden thing does not change how the run before ends, nothing is left over, and two choices of
what came before give what would be seen after a sure 0 and after a sure 1. -/
theorem chosen_past_from_counts (w : S → ℝ) (p : C → ℝ) (f : S → Fin 2 → ℝ) (hw : ∑ s, w s = 1) {c d : C}
    (h : p c ≠ p d) :
    chosenPast w f 0 = (p d * seenAfter w (endsIn fun c _ => p c) f c
        - p c * seenAfter w (endsIn fun c _ => p c) f d) / (p d - p c) ∧
      chosenPast w f 1 = ((1 - p c) * seenAfter w (endsIn fun c _ => p c) f d
        - (1 - p d) * seenAfter w (endsIn fun c _ => p c) f c) / (p d - p c) := by
  have mean : ∀ e, ∑ s, w s * p e = p e := fun e => by rw [← Finset.sum_mul, hw, one_mul]
  have line : ∀ e, seenAfter w (endsIn fun c _ => p c) f e
      = (1 - p e) * chosenPast w f 0 + p e * chosenPast w f 1 := fun e => by
    rw [seen_line w (fun c _ => p c) f hw e]
    simp only [mean, sub_self, mul_zero, zero_mul, Finset.sum_const_zero, add_zero]
  have hd : p d - p c ≠ 0 := sub_ne_zero.mpr (Ne.symm h)
  constructor
  · rw [line c, line d, eq_div_iff hd]; ring
  · rw [line c, line d, eq_div_iff hd]; ring

/-- Sorting misleads. Here the past does nothing at all. Yet every run that happened to follow a 0 shows one
answer, while after a chosen 0 only half of them would. -/
theorem sorting_misleads : ∃ (w : Fin 2 → ℝ) (q : Unit → Fin 2 → Fin 2 → ℝ) (f : Fin 2 → Fin 2 → ℝ),
    (∀ s, 0 ≤ w s) ∧ ∑ s, w s = 1 ∧ (∀ s x, 0 ≤ q () s x) ∧ (∀ s, ∑ x, q () s x = 1) ∧
      (∀ s x y, f s x = f s y) ∧ sortedPast w q f () 0 = 1 ∧ chosenPast w f 0 = 1 / 2 := by
  refine ⟨fun _ => 1 / 2, fun _ s x => if x = s then 1 else 0, fun s _ => if s = 0 then 1 else 0,
    fun _ => by norm_num, by norm_num [Fin.sum_univ_two], fun s x => by dsimp only; split_ifs <;> norm_num,
    fun s => by simp, fun _ _ _ => rfl, ?_, ?_⟩
  · simp [sortedPast]
  · simp [chosenPast]

end Past

end InsideKernel.Reconstruction
