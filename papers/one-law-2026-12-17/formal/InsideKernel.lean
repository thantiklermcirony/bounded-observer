import Mathlib
import InsideKernel.Many
import InsideKernel.Patterns
import InsideKernel.Leaps
import InsideKernel.OneLoop
import InsideKernel.Diary
import InsideKernel.Past
import InsideKernel.Cut
import InsideKernel.Shadow
import InsideKernel.Islands
import InsideKernel.Leftover
import InsideKernel.Currency
import InsideKernel.Skeleton
import InsideKernel.Outside
import InsideKernel.Water
import InsideKernel.Balls
import InsideKernel.Stage
import InsideKernel.Empty
import InsideKernel.Everyday
import InsideKernel.Asking

/-!
# The Closed Kernel: machine-checked statements

Companion to `THE_CLOSED_KERNEL.md`. Each section names the claim it checks.

These are the elementary steps of the kernel. The reconstruction theorem (that the loop rules give
exactly the webs of quantum records) is in `InsideKernel/Reconstruction.lean` for one observer and in
`InsideKernel/Web.lean` for any number of observers. `InsideKernel/Capacity.lean` removes the assumed
capacity, `InsideKernel/Patterns.lean` removes rule 3, `InsideKernel/WhyComplex.lean` derives the complex
numbers and `InsideKernel/Many.lean` the tensor rule. `InsideKernel/Leaps.lean` holds short statements about
minds, machines and living things. `InsideKernel/OneLoop.lean` says why they all hold: one loop, counted from
outside or from inside. `InsideKernel/Diary.lean` says what a memory can learn from its own checks, told
nothing else. `InsideKernel/Past.lean` is about what one run hands on to the next. `InsideKernel/Cut.lean` proves the
theorem that the whole library turns on: what crosses a cut, in six equivalent ways. `InsideKernel/Islands.lean`,
with sections 15 to 18 below, shows that every part of the library is such a cut, and section 17 closes the circle: a
world is what its loops say. `InsideKernel/Shadow.lean` says
what every shadow of a record keeps, and `InsideKernel/Leftover.lean` what a loop can leave over: nothing, a turn or
an arrow. `InsideKernel/Currency.lean` asks when one number crosses a cut, with no ruler brought along.
`InsideKernel/Law.lean` reduces the rules to one law, `InsideKernel/Twist.lean` says what a cut does to it,
`InsideKernel/Roads.lean` lists every road and the traps, and `InsideKernel/Skeleton.lean` states the result in five
theorems: the whole, the cut, the part, the clock and the way back. Read that file first. `InsideKernel/Outside.lean` turns each
assumption of a view from outside round and asks what loops would have to be like for it to hold. `InsideKernel/Water.lean` has what can be
said of a crowd in water that is pumped, from what comes out alone. `InsideKernel/Balls.lean` settles which balls the statements
about gravity compare, `InsideKernel/Bets.lean` what its bets come down to, and `InsideKernel/Empty.lean` that most of them are one sentence:
what is empty gives nothing. `InsideKernel/Everyday.lean` says why the view from outside looks so natural, and what speed, own time and light
are for the smallest record. InsideKernel/Asking.lean says what tells a mind from a stone, as far as the law can, and what it takes to find
anything out. The cone route to complex records is NOT formalised.
`README.md` in this folder lists what is and is not covered.
-/

namespace InsideKernel

open Matrix

/-! ## 1. Where the theory ends -/

section Ending

variable {World Value Data : Type*}

/-- A set of rules, given by the worlds it admits, fixes a quantity when the quantity has one value
in every admitted world. -/
def Fixes (Admits : Set World) (X : World → Value) : Prop :=
  ∃ v, ∀ w ∈ Admits, X w = v

/-- Two admitted worlds that disagree show that the rules do not fix the quantity. -/
theorem not_fixes_of_two {Admits : Set World} {X : World → Value} {w w' : World}
    (hw : w ∈ Admits) (hw' : w' ∈ Admits) (h : X w ≠ X w') : ¬ Fixes Admits X := by
  rintro ⟨v, hv⟩
  exact h ((hv w hw).trans (hv w' hw').symm)

/-- The statements true in every admitted world. -/
def Form (Admits : Set World) : Set (World → Prop) :=
  {p | ∀ w ∈ Admits, p w}

/-- The ending is unique. Any body of statements that claims nothing false of an admitted world
(sound) and leaves out nothing the rules settle (complete) is exactly the form. -/
theorem ending_unique (Admits : Set World) (T : Set (World → Prop))
    (sound : ∀ p ∈ T, ∀ w ∈ Admits, p w)
    (complete : ∀ p : World → Prop, (∀ w ∈ Admits, p w) → p ∈ T) : T = Form Admits :=
  Set.Subset.antisymm (fun p hp => sound p hp) (fun p hp => complete p hp)

/-- Adding any statement that fails in some admitted world is a new premise: it removes a world. -/
theorem extra_premise_removes_world {Admits : Set World} {p : World → Prop}
    (h : p ∉ Form Admits) : {w ∈ Admits | p w} ⊂ Admits := by
  have h' : ∃ w ∈ Admits, ¬ p w := by
    by_contra hc
    exact h fun w hw => by_contra fun hn => hc ⟨w, hw, hn⟩
  obtain ⟨w, hw, hn⟩ := h'
  exact ⟨fun x hx => hx.1, fun hs => hn (hs hw).2⟩

/-- Every statement has exactly one of three fates under the rules: true in all admitted worlds
(form), false in all of them (excluded), or true in some and false in others (to be found by
looking). -/
theorem three_fates (Admits : Set World) (p : World → Prop) :
    (∀ w ∈ Admits, p w) ∨ (∀ w ∈ Admits, ¬ p w) ∨
      ((∃ w ∈ Admits, p w) ∧ ∃ w ∈ Admits, ¬ p w) := by
  by_cases h1 : ∀ w ∈ Admits, p w
  · exact Or.inl h1
  · by_cases h2 : ∀ w ∈ Admits, ¬ p w
    · exact Or.inr (Or.inl h2)
    · push Not at h1 h2
      exact Or.inr (Or.inr ⟨h2, h1⟩)

/-- The fates do not overlap, as long as the rules permit at least one world. -/
theorem fates_exclusive {Admits : Set World} (hne : Admits.Nonempty) (p : World → Prop) :
    ¬ ((∀ w ∈ Admits, p w) ∧ ∀ w ∈ Admits, ¬ p w) := by
  rintro ⟨h1, h2⟩
  obtain ⟨w, hw⟩ := hne
  exact h2 w hw (h1 w hw)

end Ending

/-! ## 2. Rule 1: no starting point -/

/-- Reading a loop from any entry gives the same value. -/
theorem no_starting_point {n : Type*} [Fintype n] (A B : Matrix n n ℂ) :
    trace (A * B) = trace (B * A) :=
  trace_mul_comm A B

/-- Weigh the observers of a finite web by `p`. The weighted loop value has no starting point, for
all moves between observers, exactly when all observers count equally. -/
theorem no_special_viewpoint {n : Type*} [Fintype n] [DecidableEq n] (p : n → ℂ) :
    (∀ A B : Matrix n n ℂ, ∑ x, p x * (A * B) x x = ∑ x, p x * (B * A) x x) ↔
      ∀ x y, p x = p y := by
  constructor
  · intro h x y
    have := h (Matrix.single x y 1) (Matrix.single y x 1)
    simpa [Matrix.single_mul_single_same, Matrix.single_apply, Finset.sum_ite_eq] using this
  · intro h A B
    rcases isEmpty_or_nonempty n with he | ⟨⟨x₀⟩⟩
    · simp
    · have hp : ∀ x, p x = p x₀ := fun x => h x x₀
      simp only [hp, ← Finset.mul_sum]
      exact congrArg _ (trace_mul_comm A B)

/-! ## 3. Rule 2: no negative chances, with echoes -/

/-- The echo of a trip after the trip never has a negative value. -/
theorem echo_nonneg {n : Type*} [Fintype n] (g : Matrix n n ℂ) : 0 ≤ (trace (gᴴ * g)).re := by
  simp only [trace, diag_apply, Matrix.mul_apply, conjTranspose_apply, Complex.re_sum]
  refine Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ => ?_
  have : (star (g j i) * g j i).re = Complex.normSq (g j i) := by
    simp [Complex.normSq_apply]
  rw [this]
  exact Complex.normSq_nonneg _

/-- Rule 2 in full: no combination of trips through a web of matrix records has a negative chance. -/
theorem no_negative_chances {n ι : Type*} [Fintype n] [Fintype ι] (g : ι → Matrix n n ℂ)
    (c : ι → ℂ) : 0 ≤ (∑ i, ∑ j, star (c i) * c j * trace ((g i)ᴴ * g j)).re := by
  have h : ∑ i, ∑ j, star (c i) * c j * trace ((g i)ᴴ * g j)
      = trace ((∑ i, c i • g i)ᴴ * ∑ j, c j • g j) := by
    simp only [conjTranspose_sum, conjTranspose_smul, Finset.sum_mul, Finset.mul_sum, trace_sum,
      smul_mul_assoc, mul_smul_comm, trace_smul, smul_eq_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    ring
  rw [h]
  exact echo_nonneg _

/-! ## 4. Rule 3: whole-number records -/

/-- A projection of weight `t` that obeys the capacity rule has whole-number weight at most `n`. -/
theorem whole_number_weight (n : ℕ) (t : ℝ) (h : ∏ k ∈ Finset.range (n + 1), (t - k) = 0) :
    ∃ k : ℕ, k ≤ n ∧ t = k := by
  obtain ⟨k, hk, h0⟩ := Finset.prod_eq_zero_iff.mp h
  exact ⟨k, Nat.lt_succ_iff.mp (Finset.mem_range.mp hk), sub_eq_zero.mp h0⟩

/-- The capacity rule for every `n`: the signed sum over all ways of joining `n + 1` trips vanishes.
The inner sum over `f` is the product, over the cycles of `σ`, of the traces of the joined trips. -/
theorem capacity_rule (n : ℕ) (A : Fin (n + 1) → Matrix (Fin n) (Fin n) ℂ) :
    ∑ σ : Equiv.Perm (Fin (n + 1)), ((Equiv.Perm.sign σ : ℤ) : ℂ) *
      ∑ f : Fin (n + 1) → Fin n, ∏ i, A i (f (σ i)) (f i) = 0 := by
  simp_rw [Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_eq_zero fun f _ => ?_
  obtain ⟨i, j, hij, hf⟩ := Fintype.exists_ne_map_eq_of_card_lt f (by simp)
  have h := Matrix.det_zero_of_row_eq (M := Matrix.of fun a b => A b (f a) (f b)) hij
    (by funext b; simp only [Matrix.of_apply, hf])
  rw [Matrix.det_apply'] at h
  simpa only [Matrix.of_apply] using h

/-- The capacity rule for the smallest record (n = 2) holds for all two-by-two matrices. -/
theorem capacity_rule_two (A B C : Matrix (Fin 2) (Fin 2) ℂ) :
    trace A * trace B * trace C - trace (A * B) * trace C - trace (B * C) * trace A
      - trace (A * C) * trace B + trace (A * B * C) + trace (A * C * B) = 0 := by
  simp [trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two]
  ring

/-! ## 5. Rule 4: why a classical world is excluded -/

/-- A classical pair in one definite joint state has definite parts: no uncertainty can come from
being a part. -/
theorem classical_parts_definite {α β : Type*} [Fintype β] [DecidableEq α] [DecidableEq β]
    (a₀ : α) (b₀ : β) (a : α) :
    ∑ b, (if (a, b) = (a₀, b₀) then (1 : ℝ) else 0) = if a = a₀ then 1 else 0 := by
  by_cases h : a = a₀ <;> simp [h]

/-- The share each twin has in the pair (|00⟩ + |11⟩)/√2, as a matrix. -/
noncomputable def twinShare : Matrix (Fin 2) (Fin 2) ℝ :=
  fun i j => ∑ k : Fin 2, (if i = k then 1 / √2 else 0) * (if j = k then 1 / √2 else 0)

/-- A definite quantum pair can have completely uncertain parts. -/
theorem twin_share_uncertain : twinShare = (1 / 2 : ℝ) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  have h : (√2)⁻¹ * (√2)⁻¹ = (1 / 2 : ℝ) := by
    rw [← mul_inv, Real.mul_self_sqrt (by norm_num)]; norm_num
  ext i j
  fin_cases i <;> fin_cases j <;> simp [twinShare, Fin.sum_univ_two] <;> simpa using h

/-! ## 6. No master table -/

/-- If one table held all four answers, the Bell combination could not exceed 2. -/
theorem master_table_bound {a a' b b' : ℝ} (ha : a = 1 ∨ a = -1) (ha' : a' = 1 ∨ a' = -1)
    (hb : b = 1 ∨ b = -1) (hb' : b' = 1 ∨ b' = -1) :
    |a * b + a * b' + a' * b - a' * b'| ≤ 2 := by
  rcases ha with rfl | rfl <;> rcases ha' with rfl | rfl <;> rcases hb with rfl | rfl <;>
    rcases hb' with rfl | rfl <;> norm_num

/-- The quantum value is larger. -/
theorem quantum_exceeds_table : (2 : ℝ) < 2 * √2 := by
  have : (1 : ℝ) < √2 := by
    rw [Real.lt_sqrt (by norm_num)]; norm_num
  linarith

/-! ## 7. Why complex numbers: the count -/

/-- Joining a real record of capacity `n ≥ 3` to a qubit never gives a record of the right size. -/
theorem real_count (n : ℤ) (hn : 3 ≤ n) :
    2 * n ^ 2 + 2 * n ≠ n * (2 * n + 1) ∧ 2 * n ^ 2 + 2 * n ≠ 4 * n ^ 2 ∧
      2 * n ^ 2 + 2 * n ≠ 2 * n * (4 * n - 1) := by
  refine ⟨?_, ?_, ?_⟩ <;> intro h <;> nlinarith

/-- The same for a quaternionic record. -/
theorem quaternionic_count (n : ℤ) (hn : 3 ≤ n) :
    8 * n ^ 2 - 4 * n ≠ n * (2 * n + 1) ∧ 8 * n ^ 2 - 4 * n ≠ 4 * n ^ 2 ∧
      8 * n ^ 2 - 4 * n ≠ 2 * n * (4 * n - 1) := by
  refine ⟨?_, ?_, ?_⟩ <;> intro h <;> nlinarith

/-- A complex record always fits. -/
theorem complex_count (n : ℤ) : 4 * n ^ 2 = (2 * n) ^ 2 := by ring

/-! ## 8. The Möbius loop -/

/-- Relabelling `i ↔ -i` at any observers does not change the product of signs round a closed ring:
a twist is a fact about the web. -/
theorem twist_invariant {m : ℕ} [NeZero m] (s e : Fin m → ℤ) (he : ∀ i, e i * e i = 1) :
    ∏ i, (e i * s i * e (i + 1)) = ∏ i, s i := by
  have shift : ∏ i, e (i + 1) = ∏ i, e i := Equiv.prod_comp (Equiv.addRight (1 : Fin m)) e
  have sq : (∏ i, e i) * ∏ i, e i = 1 := by
    rw [← Finset.prod_mul_distrib]; exact Finset.prod_eq_one fun i _ => he i
  calc ∏ i, (e i * s i * e (i + 1)) = ((∏ i, e i) * ∏ i, e i) * ∏ i, s i := by
        rw [Finset.prod_mul_distrib, Finset.prod_mul_distrib, shift]; ring
    _ = ∏ i, s i := by rw [sq, one_mul]

/-- So a ring whose signs multiply to -1 has no shared convention for `i`. -/
theorem twist_obstructs {m : ℕ} [NeZero m] (s : Fin m → ℤ) (hs : ∏ i, s i = -1) :
    ¬ ∃ e : Fin m → ℤ, (∀ i, e i * e i = 1) ∧ ∀ i, e i * s i * e (i + 1) = 1 := by
  rintro ⟨e, he, h1⟩
  have h := twist_invariant s e he
  rw [hs, Finset.prod_eq_one fun i _ => h1 i] at h
  norm_num at h

/-! ## 9. The smallest record is a light cone

The table of a step (`event`), its interval (`det_event`) and that every change of observer keeps it (`interval_invariant`) are in
`InsideKernel/Everyday.lean`, with what they say about speed, own time and light. -/


/-- Swapping `i` and `-i` is a mirror: it reverses one direction and keeps the rest. -/
theorem mobius_is_mirror (t x y z : ℝ) : (event t x y z)ᵀ = event t x (-y) z := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [event] <;> ring

/-! ## 10. Boosts and echoes -/

/-- A record carried from observer `u` to observer `v` and described by each against its own unit is
only turned. Here `p` is a square root of `u`, `q` one of the inverse of `v`, and `B` the boost. -/
theorem carried_step_is_turn {n : Type*} [Fintype n] [DecidableEq n] (B p q u v : Matrix n n ℂ)
    (hp : pᴴ = p) (hq : qᴴ = q) (hu : p * p = u) (hB : B * u * Bᴴ = v) (hv : q * v * q = 1) :
    (q * B * p) * (q * B * p)ᴴ = 1 := by
  rw [conjTranspose_mul, conjTranspose_mul, hp, hq]
  calc q * B * p * (p * (Bᴴ * q)) = q * (B * (p * p) * Bᴴ) * q := by
        simp only [Matrix.mul_assoc]
    _ = 1 := by rw [hu, hB, hv]

theorem echo_formula (g : Matrix (Fin 2) (Fin 2) ℂ) (hg : g.det = 1) :
    (trace (gᴴ * g)).re = 2 + Complex.normSq (g 0 0 - star (g 1 1))
      + Complex.normSq (g 0 1 + star (g 1 0)) := by
  have h : (g 0 0 * g 1 1 - g 0 1 * g 1 0).re = 1 := by
    rw [← det_fin_two, hg]; simp
  simp [trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two, Complex.normSq_apply] at h ⊢
  nlinarith [h]

/-- For the smallest record, an echo is never less than 2. -/
theorem echo_ge_two (g : Matrix (Fin 2) (Fin 2) ℂ) (hg : g.det = 1) :
    2 ≤ (trace (gᴴ * g)).re := by
  rw [echo_formula g hg]
  nlinarith [Complex.normSq_nonneg (g 0 0 - star (g 1 1)),
    Complex.normSq_nonneg (g 0 1 + star (g 1 0))]

/-- It is exactly 2 only when the link is a pure turn: no relative motion. -/
theorem echo_eq_two_iff (g : Matrix (Fin 2) (Fin 2) ℂ) (hg : g.det = 1) :
    (trace (gᴴ * g)).re = 2 ↔ gᴴ * g = 1 := by
  constructor
  · intro h
    rw [echo_formula g hg] at h
    have h1 := Complex.normSq_nonneg (g 0 0 - star (g 1 1))
    have h2 := Complex.normSq_nonneg (g 0 1 + star (g 1 0))
    have e1 : g 0 0 = star (g 1 1) := sub_eq_zero.mp (Complex.normSq_eq_zero.mp (by linarith))
    have e2 : g 0 1 = -star (g 1 0) :=
      eq_neg_of_add_eq_zero_left (Complex.normSq_eq_zero.mp (by linarith))
    have hd : g 0 0 * g 1 1 - g 0 1 * g 1 0 = 1 := by rw [← det_fin_two, hg]
    have hd : g 0 0 * g 1 1 - g 0 1 * g 1 0 = 1 := by rw [← det_fin_two, hg]
    rw [e1, e2] at hd
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, Fin.sum_univ_two, e1, e2] at hd ⊢ <;>
      first | linear_combination hd | ring
  · intro h
    rw [h]; simp

/-! ## 11. Content costs capacity, and the shared account -/

/-- Capacity left after holding a record of weight `w` is the full capacity less the information
held. -/
theorem content_costs (n w : ℝ) (hn : 0 < n) (hw : 0 < w) :
    Real.log w = Real.log n - -Real.log (w / n) := by
  rw [Real.log_div hw.ne' hn.ne']; ring

/-- With no record, the cost of a content plus the room it leaves is the same for every content. -/
theorem one_account {ι : Type*} (n : ℝ) (hn : 0 < n) (R : ι → ℝ) (hR : ∀ i, 0 < R i) (i j : ι) :
    -Real.log (R i / n) + Real.log (R i) = -Real.log (R j / n) + Real.log (R j) := by
  rw [Real.log_div (hR i).ne' hn.ne', Real.log_div (hR j).ne' hn.ne']; ring

/-- The twin rule has no largest record: the pair is always larger. -/
theorem no_largest_record (n : ℕ) (hn : 2 ≤ n) : n < n * n := by nlinarith

/-! ## 12. The rules leave values free -/

/-- A link that turns a smallest record by any angle has echo 2, and different angles give different
loop values. So the rules admit worlds that disagree about a value. -/
noncomputable def turnLink (θ : ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![(Real.cos θ : ℂ), -(Real.sin θ : ℂ); (Real.sin θ : ℂ), (Real.cos θ : ℂ)]

theorem turnLink_unitary (θ : ℝ) : (turnLink θ)ᴴ * turnLink θ = 1 := by
  have h : (Real.cos θ : ℂ) * Real.cos θ + (Real.sin θ : ℂ) * Real.sin θ = 1 := by
    norm_cast; nlinarith [Real.sin_sq_add_cos_sq θ]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp only [turnLink, Matrix.mul_apply, Fin.sum_univ_two, conjTranspose_apply] <;>
    simp [← Complex.ofReal_cos, ← Complex.ofReal_sin, Complex.conj_ofReal] <;>
    simp only [Complex.ofReal_cos, Complex.ofReal_sin] at h ⊢ <;>
    first | linear_combination h | ring

theorem turnLink_value (θ : ℝ) : trace (turnLink θ) = ((2 * Real.cos θ : ℝ) : ℂ) := by
  simp [turnLink, trace_fin_two]; ring

/-- No rule that admits every pure turn can fix the value of a loop. -/
theorem values_not_fixed :
    ¬ Fixes {g : Matrix (Fin 2) (Fin 2) ℂ | gᴴ * g = 1} (fun g => trace g) := by
  refine not_fixes_of_two (w := turnLink 0) (w' := turnLink Real.pi)
    (turnLink_unitary 0) (turnLink_unitary Real.pi) ?_
  simp only [turnLink_value, Real.cos_zero, Real.cos_pi]
  norm_num

/-- Nor do the rules fix the capacity of a record. A world here is one record of some capacity with
one closed loop that turns it. -/
theorem capacity_not_fixed :
    ¬ Fixes (Set.univ : Set (Σ n : ℕ, Matrix.unitaryGroup (Fin n) ℂ)) (fun w => w.1) :=
  not_fixes_of_two (w := ⟨2, 1⟩) (w' := ⟨3, 1⟩) trivial trivial (by norm_num)

/-! ## 13. Gravity, as a conditional

The premises are hypotheses here and nothing in this file supports them: smooth spacetime, the cost
of content in a small ball, the change of a ball's area with curvature, and one shared account of
content and edge for every small ball and every motion. -/

/-- The amount of a two-index quantity seen by an observer moving along `u`. -/
def seen (S : Matrix (Fin 4) (Fin 4) ℝ) (u : Fin 4 → ℝ) : ℝ := ∑ i, ∑ j, S i j * u i * u j

/-- `u` is a possible motion: inside the light cone. -/
def Timelike (u : Fin 4 → ℝ) : Prop := u 1 ^ 2 + u 2 ^ 2 + u 3 ^ 2 < u 0 ^ 2

/-- What every observer sees as zero is zero. -/
theorem zero_of_seen_zero (S : Matrix (Fin 4) (Fin 4) ℝ) (hS : ∀ i j, S i j = S j i)
    (h : ∀ u, Timelike u → seen S u = 0) : S = 0 := by
  have a := h ![1, 0, 0, 0] (by norm_num [Timelike])
  have b1 := h ![2, 1, 0, 0] (by norm_num [Timelike])
  have b1' := h ![2, -1, 0, 0] (by norm_num [Timelike])
  have b2 := h ![2, 0, 1, 0] (by norm_num [Timelike])
  have b2' := h ![2, 0, -1, 0] (by norm_num [Timelike])
  have b3 := h ![2, 0, 0, 1] (by norm_num [Timelike])
  have b3' := h ![2, 0, 0, -1] (by norm_num [Timelike])
  have c12 := h ![2, 1, 1, 0] (by norm_num [Timelike])
  have c13 := h ![2, 1, 0, 1] (by norm_num [Timelike])
  have c23 := h ![2, 0, 1, 1] (by norm_num [Timelike])
  simp [seen, Fin.sum_univ_four] at a b1 b1' b2 b2' b3 b3' c12 c13 c23
  have s01 := hS 0 1
  have s02 := hS 0 2
  have s03 := hS 0 3
  have s12 := hS 1 2
  have s13 := hS 1 3
  have s23 := hS 2 3
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> linarith

/-- If every observer finds that content is paid for in edge, curvature and content obey Einstein's
equation. `E` is the curvature beyond that of empty space (`G_ab + Λ g_ab`), `T` the content, `η` the
edge capacity per unit area, `r` the size of the ball. The strength of gravity is `1 / (4 η)`. -/
theorem einstein_of_one_account (E T : Matrix (Fin 4) (Fin 4) ℝ) (hE : ∀ i j, E i j = E j i)
    (hT : ∀ i j, T i j = T j i) (η r : ℝ) (hη : 0 < η) (hr : 0 < r)
    (account : ∀ u, Timelike u →
      η * (-(4 * Real.pi * r ^ 4 / 15) * seen E u)
        = -(2 * Real.pi * (4 * Real.pi * r ^ 4 / 15) * seen T u)) :
    E = (8 * Real.pi * (1 / (4 * η))) • T := by
  have key : ∀ u, Timelike u → seen (E - (8 * Real.pi * (1 / (4 * η))) • T) u = 0 := by
    intro u hu
    have lin : seen (E - (8 * Real.pi * (1 / (4 * η))) • T) u
        = seen E u - (8 * Real.pi * (1 / (4 * η))) * seen T u := by
      simp only [seen, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, Finset.mul_sum,
        ← Finset.sum_sub_distrib]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    have hc : (4 * Real.pi * r ^ 4 / 15) ≠ 0 := by positivity
    have h1 : η * seen E u = 2 * Real.pi * seen T u := by
      apply mul_left_cancel₀ hc
      linear_combination -(account u hu)
    rw [lin]
    field_simp
    linear_combination 4 * h1
  have := zero_of_seen_zero _ (fun i j => by simp [hE i j, hT i j]) key
  exact sub_eq_zero.mp this

/-- **Gravity from the cut.** A small ball is a part, so it has a clock. Whoever moves through it as `u` weighs its things by
`p u`, and a little content changes these weights in the direction `d u`. Four premises about nature go in, and each of them
is about the cut:

* `clock`: in smooth space the clock of a small ball reads `2 π` times the energy inside, as that observer weighs it,
* `area`: what is not content sits on the edge, `η` for each unit of its area, and curvature `E` takes area away at equal volume,
* `account`: to first order, what content adds to one side of the account it takes from the other,
* and this holds for everyone, however they move.

Then curvature and content obey Einstein's equation, and the strength of gravity is `1 / (4 η)`. The step from the clock to
uncertainty is no premise. It is `Reconstruction.first_law_of_the_cut`. -/
theorem gravity_from_the_cut (E T : Matrix (Fin 4) (Fin 4) ℝ) (hE : ∀ i j, E i j = E j i) (hT : ∀ i j, T i j = T j i)
    (η r : ℝ) (hη : 0 < η) (hr : 0 < r) {k : ℕ} (p d : (Fin 4 → ℝ) → Fin k → ℝ) (edge : (Fin 4 → ℝ) → ℝ → ℝ)
    (hp : ∀ u i, 0 < p u i) (same : ∀ u, ∑ i, d u i = 0)
    (clock : ∀ u, Timelike u → ∑ i, d u i * -Real.log (p u i) = 2 * Real.pi * (4 * Real.pi * r ^ 4 / 15) * seen T u)
    (area : ∀ u, Timelike u → HasDerivAt (edge u) (η * (-(4 * Real.pi * r ^ 4 / 15) * seen E u)) 0)
    (account : ∀ u, Timelike u →
      HasDerivAt (fun t : ℝ => edge u t + ∑ i, Real.negMulLog (p u i + t * d u i)) 0 0) :
    E = (8 * Real.pi * (1 / (4 * η))) • T := by
  refine einstein_of_one_account E T hE hT η r hη hr fun u hu => ?_
  have both := (area u hu).add (Reconstruction.first_law_of_the_cut (p u) (d u) (hp u) (same u))
  rw [clock u hu] at both
  have := both.unique (account u hu)
  linarith

/-- **Gravity is two rulers agreeing.** No space goes in here and no unit. Nobody inside has an area or a volume at hand. They have two
rulers. One counts: how unsure is a part about what lies behind its edge? That is `cut`. The other listens: how large is the edge by the
time that echoes take, among balls with the same room inside? That is `echo`. A small ball may have any `size`, another one for every
motion if you like. It cancels. The premises are bets about nature:

* `echoes`: what echoes tell of small balls with the same room inside, however one moves, fits one table `E`. (Among balls with the same
  echo time it would be one number, the same for everyone: `Balls.same_echo_time`.)
* `clock`: what the clocks of small balls tell fits one table `T`,
* `agree`: the two rulers agree, `η` to one,
* `account`: to first order, what content adds to one side of the account it takes from the other,
* and all this holds for everyone.

Then the two tables are one, up to a number. The proof does not ask what `E` is made of. `gravity_from_small_loops` works that out. -/
theorem gravity_from_two_rulers (E T : Matrix (Fin 4) (Fin 4) ℝ) (hE : ∀ i j, E i j = E j i) (hT : ∀ i j, T i j = T j i)
    (η : ℝ) (hη : 0 < η) (size : (Fin 4 → ℝ) → ℝ) (hs : ∀ u, 0 < size u) {k : ℕ} (p d : (Fin 4 → ℝ) → Fin k → ℝ)
    (cut echo : (Fin 4 → ℝ) → ℝ → ℝ) (hp : ∀ u i, 0 < p u i) (same : ∀ u, ∑ i, d u i = 0)
    (echoes : ∀ u, Timelike u → HasDerivAt (echo u) (-(size u * seen E u)) 0)
    (agree : ∀ u, Timelike u → ∀ t, cut u t = η * echo u t)
    (clock : ∀ u, Timelike u → ∑ i, d u i * -Real.log (p u i) = 2 * Real.pi * (size u * seen T u))
    (account : ∀ u, Timelike u →
      HasDerivAt (fun t : ℝ => cut u t + ∑ i, Real.negMulLog (p u i + t * d u i)) 0 0) :
    E = (8 * Real.pi * (1 / (4 * η))) • T := by
  refine einstein_of_one_account E T hE hT η 1 hη one_pos fun u hu => ?_
  have both := ((echoes u hu).const_mul η).add (Reconstruction.first_law_of_the_cut (p u) (d u) (hp u) (same u))
  rw [clock u hu] at both
  have whole := account u hu
  rw [show cut u = fun t => η * echo u t from funext (agree u hu)] at whole
  have h := both.unique whole
  have h1 : size u * (η * seen E u - 2 * Real.pi * seen T u) = 0 := by linear_combination -h
  have h2 := (mul_eq_zero.mp h1).resolve_left (hs u).ne'
  linear_combination (-(4 * Real.pi * 1 ^ 4 / 15)) * h2

/-- **Gravity from small loops.** As `gravity_from_two_rulers`, and now the table that echoes fit is worked out. `K` tells what small loops
leave beyond what they leave in the world at rest. A mover has the own directions `L`, and draws small balls by any rule `δ` at all.

* `echoes`: the edge by echoes, among balls with the same room inside, changes as ladders of small loops make it (`Balls.edge`,
  `Balls.room`). No formula for a ball goes in,
* `agree`: the two rulers agree, `η` to one,
* `clock`: the clock of a small ball reads what is inside, each part by its weight, and this fits one table `T`. There is only one such clock
  (`Balls.only_one_clock_for_a_ball`), and what it reads of one unit everywhere is `4 π / 15` (`Balls.weight_of_a_ball`),
* `account`: to first order, what content adds to one side of the account it takes from the other,
* and all this holds for everyone.

Then what small loops leave and what is inside obey Einstein's equation. Why the same room? Because only then it does not matter how the ball
was drawn. And whoever has only echoes can keep an account only then. Two reasons, one price (`Balls.one_price`). The two premises about `K` hold for whatever is
made of steps. `gravity_from_steps` says so for every place at once. -/
theorem gravity_from_small_loops {K : Balls.Loops} (hK : Balls.Leaves K) (pair : ∀ a b c d, K c d a b = K a b c d)
    (T : Matrix (Fin 4) (Fin 4) ℝ) (hT : ∀ i j, T i j = T j i) (η : ℝ) (hη : 0 < η)
    (size : Matrix (Fin 4) (Fin 4) ℝ → ℝ) (hs : ∀ L, 0 < size L)
    (δ : Matrix (Fin 4) (Fin 4) ℝ → (Fin 3 → ℝ) → ℝ) (hδ : ∀ L, Continuous (δ L)) {k : ℕ}
    (p d : Matrix (Fin 4) (Fin 4) ℝ → Fin k → ℝ) (cut echo : Matrix (Fin 4) (Fin 4) ℝ → ℝ → ℝ)
    (hp : ∀ L i, 0 < p L i) (same : ∀ L, ∑ i, d L i = 0)
    (echoes : ∀ L, Balls.Own L → HasDerivAt (echo L)
      (size L * (Balls.edge (δ L) (Balls.seenBy L K) - 2 * Balls.room (δ L) (Balls.seenBy L K))) 0)
    (agree : ∀ L, Balls.Own L → ∀ t, cut L t = η * echo L t)
    (clock : ∀ L, Balls.Own L →
      ∑ i, d L i * -Real.log (p L i) = 2 * Real.pi * (size L * (4 * Real.pi / 15 * seen T fun a => L a 0)))
    (account : ∀ L, Balls.Own L →
      HasDerivAt (fun t : ℝ => cut L t + ∑ i, Real.negMulLog (p L i + t * d L i)) 0 0) :
    Matrix.of (Balls.ein K) = (8 * Real.pi * (1 / (4 * η))) • T := by
  have sym : ∀ i j, Balls.ein K i j = Balls.ein K j i := fun i j => by
    have r : Balls.ric K i j = Balls.ric K j i := Finset.sum_congr rfl fun a _ => by rw [pair a j a i]
    have g : Balls.g i j = Balls.g j i := by
      unfold Balls.g
      by_cases h : i = j
      · simp [h]
      · simp [h, Ne.symm h]
    simp only [Balls.ein, r, g]
  have each : ∀ L, Balls.Own L → seen (Matrix.of (Balls.ein K)) (fun a => L a 0)
      = 8 * Real.pi * (1 / (4 * η)) * seen T fun a => L a 0 := by
    intro L hL
    have both := ((echoes L hL).const_mul η).add (Reconstruction.first_law_of_the_cut (p L) (d L) (hp L) (same L))
    rw [clock L hL, Balls.same_room hK hL (hδ L)] at both
    have whole := account L hL
    rw [show cut L = fun t => η * echo L t from funext (agree L hL)] at whole
    have h := both.unique whole
    have e : seen (Matrix.of (Balls.ein K)) (fun a => L a 0) = Balls.own (Balls.ein K) fun a => L a 0 := rfl
    rw [← e] at h
    have hc : size L * (4 * Real.pi / 15) ≠ 0 := (mul_pos (hs L) (by positivity)).ne'
    have h1 : η * seen (Matrix.of (Balls.ein K)) (fun a => L a 0) = 2 * Real.pi * seen T fun a => L a 0 := by
      apply mul_left_cancel₀ hc
      linear_combination -h
    field_simp
    linear_combination 4 * h1
  have scale : ∀ (S : Matrix (Fin 4) (Fin 4) ℝ) (s : ℝ) (u : Fin 4 → ℝ), seen S (fun a => s * u a) = s ^ 2 * seen S u := by
    intro S s u
    simp only [seen, Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  refine sub_eq_zero.mp (zero_of_seen_zero _ (fun i j => by simp [sym i j, hT i j]) fun u hu => ?_)
  obtain ⟨L, s, hL, s0, e⟩ := Balls.exists_own hu
  have h := each L hL
  rw [show (fun a => L a 0) = fun a => s * u a from funext e, scale, scale] at h
  have lin : seen (Matrix.of (Balls.ein K) - (8 * Real.pi * (1 / (4 * η))) • T) u
      = seen (Matrix.of (Balls.ein K)) u - 8 * Real.pi * (1 / (4 * η)) * seen T u := by
    simp only [seen, Matrix.sub_apply, Matrix.smul_apply, smul_eq_mul, Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  rw [lin]
  have : s ^ 2 * (seen (Matrix.of (Balls.ein K)) u - 8 * Real.pi * (1 / (4 * η)) * seen T u) = 0 := by linear_combination h
  exact (mul_eq_zero.mp this).resolve_left (pow_ne_zero 2 s0)

/-- **Two rulers agree** at a place where small loops leave `K` and `T` tells what is inside. There are parts that have a clock, hear echoes and
are counted, one for each mover `L`, and for all of them the premises of `gravity_from_small_loops` hold. -/
def RulersAgree (K : Balls.Loops) (T : Matrix (Fin 4) (Fin 4) ℝ) (η : ℝ) : Prop :=
  ∃ (k : ℕ) (size : Matrix (Fin 4) (Fin 4) ℝ → ℝ) (δ : Matrix (Fin 4) (Fin 4) ℝ → (Fin 3 → ℝ) → ℝ)
    (p d : Matrix (Fin 4) (Fin 4) ℝ → Fin k → ℝ) (cut echo : Matrix (Fin 4) (Fin 4) ℝ → ℝ → ℝ),
    (∀ L, 0 < size L) ∧ (∀ L, Continuous (δ L)) ∧ (∀ L i, 0 < p L i) ∧ (∀ L, ∑ i, d L i = 0) ∧
    (∀ L, Balls.Own L → HasDerivAt (echo L)
      (size L * (Balls.edge (δ L) (Balls.seenBy L K) - 2 * Balls.room (δ L) (Balls.seenBy L K))) 0) ∧
    (∀ L, Balls.Own L → ∀ t, cut L t = η * echo L t) ∧
    (∀ L, Balls.Own L →
      ∑ i, d L i * -Real.log (p L i) = 2 * Real.pi * (size L * (4 * Real.pi / 15 * seen T fun a => L a 0))) ∧
    (∀ L, Balls.Own L → HasDerivAt (fun t : ℝ => cut L t + ∑ i, Real.negMulLog (p L i + t * d L i)) 0 0)

/-- **The premises can be met.** Take any table of what small loops leave, and let what is inside be what Einstein's equation asks for. Then
the two rulers can agree for everyone. So `gravity_from_small_loops` is not empty. -/
theorem rulers_can_agree {K : Balls.Loops} (hK : Balls.Leaves K) {η : ℝ} (hη : 0 < η) :
    RulersAgree K ((1 / (8 * Real.pi * (1 / (4 * η)))) • Matrix.of (Balls.ein K)) η := by
  let a : Matrix (Fin 4) (Fin 4) ℝ → ℝ := fun L =>
    Balls.edge (fun _ => 0) (Balls.seenBy L K) - 2 * Balls.room (fun _ => 0) (Balls.seenBy L K)
  have l3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
  have pos : ∀ i : Fin 2, 0 < (![1 / 4, 3 / 4] : Fin 2 → ℝ) i := fun i => by fin_cases i <;> norm_num
  have none : ∀ L : Matrix (Fin 4) (Fin 4) ℝ,
      ∑ i, (![-(η * a L) / Real.log 3, η * a L / Real.log 3] : Fin 2 → ℝ) i = 0 := fun L => by
    rw [Fin.sum_univ_two]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
    ring
  have reads : ∀ L : Matrix (Fin 4) (Fin 4) ℝ, ∑ i, (![-(η * a L) / Real.log 3, η * a L / Real.log 3] : Fin 2 → ℝ) i *
      -Real.log ((![1 / 4, 3 / 4] : Fin 2 → ℝ) i) = -(η * a L) := fun L => by
    have q : Real.log (3 / 4) = Real.log 3 + Real.log (1 / 4) := by
      rw [← Real.log_mul (by norm_num) (by norm_num)]
      norm_num
    rw [Fin.sum_univ_two]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
    rw [q]
    field_simp
    ring
  refine ⟨2, fun _ => 1, fun _ _ => 0, fun _ => ![1 / 4, 3 / 4], fun L => ![-(η * a L) / Real.log 3, η * a L / Real.log 3],
    fun L t => η * (t * a L), fun L t => t * a L, fun _ => one_pos, fun _ => continuous_const, fun _ => pos, none, fun L _ => ?_,
    fun _ _ _ => rfl, fun L hL => ?_, fun L _ => ?_⟩
  · simpa [a] using (hasDerivAt_id (0 : ℝ)).mul_const (a L)
  · rw [reads L]
    have e : a L = -(4 * Real.pi / 15) * Balls.own (Balls.ein K) fun x => L x 0 := Balls.same_room hK hL continuous_const
    have s : seen ((1 / (8 * Real.pi * (1 / (4 * η)))) • Matrix.of (Balls.ein K)) (fun x => L x 0)
        = 1 / (8 * Real.pi * (1 / (4 * η))) * Balls.own (Balls.ein K) fun x => L x 0 := by
      simp only [seen, Balls.own, Matrix.smul_apply, Matrix.of_apply, smul_eq_mul, Finset.mul_sum]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    rw [s, e]
    field_simp
    ring
  · have one := ((hasDerivAt_id (0 : ℝ)).mul_const (a L)).const_mul η
    have both := one.add (Reconstruction.first_law_of_the_cut ![1 / 4, 3 / 4]
      ![-(η * a L) / Real.log 3, η * a L / Real.log 3] pos (none L))
    rw [reads L] at both
    refine both.congr_deriv ?_
    ring

/-- **Both ways.** At a place where small loops leave `K` and `T` tells what is inside, two rulers can agree for everyone exactly if Einstein's
equation holds there. -/
theorem rulers_agree_iff {K : Balls.Loops} (hK : Balls.Leaves K) (pair : ∀ a b c d, K c d a b = K a b c d)
    {T : Matrix (Fin 4) (Fin 4) ℝ} (hT : ∀ i j, T i j = T j i) {η : ℝ} (hη : 0 < η) :
    RulersAgree K T η ↔ Matrix.of (Balls.ein K) = (8 * Real.pi * (1 / (4 * η))) • T := by
  constructor
  · rintro ⟨k, size, δ, p, d, cut, echo, hs, hδ, hp, same, echoes, agree, clock, account⟩
    exact gravity_from_small_loops hK pair T hT η hη size hs δ hδ p d cut echo hp same echoes agree clock account
  · intro e
    have h := rulers_can_agree hK hη
    have c : (8 * Real.pi * (1 / (4 * η))) ≠ 0 := by positivity
    rwa [e, smul_smul, one_div_mul_cancel c, one_smul] at h

/-- **Two rulers agree, and empty is empty.** As `RulersAgree`, but nothing is said of an account. In its place stands what *empty* means from
inside: in an empty ball one is as unsure as its room allows. Bring in a little content, and the doubt inside and at the edge, taken together, does
not grow. -/
def RulersAgreeAtRest (K : Balls.Loops) (T : Matrix (Fin 4) (Fin 4) ℝ) (η : ℝ) : Prop :=
  ∃ (k : ℕ) (size : Matrix (Fin 4) (Fin 4) ℝ → ℝ) (δ : Matrix (Fin 4) (Fin 4) ℝ → (Fin 3 → ℝ) → ℝ)
    (p d : Matrix (Fin 4) (Fin 4) ℝ → Fin k → ℝ) (cut echo : Matrix (Fin 4) (Fin 4) ℝ → ℝ → ℝ),
    (∀ L, 0 < size L) ∧ (∀ L, Continuous (δ L)) ∧ (∀ L i, 0 < p L i) ∧ (∀ L, ∑ i, d L i = 0) ∧
    (∀ L, Balls.Own L → HasDerivAt (echo L)
      (size L * (Balls.edge (δ L) (Balls.seenBy L K) - 2 * Balls.room (δ L) (Balls.seenBy L K))) 0) ∧
    (∀ L, Balls.Own L → ∀ t, cut L t = η * echo L t) ∧
    (∀ L, Balls.Own L →
      ∑ i, d L i * -Real.log (p L i) = 2 * Real.pi * (size L * (4 * Real.pi / 15 * seen T fun a => L a 0))) ∧
    (∀ L, Balls.Own L → IsLocalMax (fun t : ℝ => cut L t + ∑ i, Real.negMulLog (p L i + t * d L i)) 0)

/-- **Both ways, with no account put in.** At a place where small loops leave `K` and `T` tells what is inside, two rulers can agree and empty balls
can be as unsure as their room allows, for everyone, exactly if Einstein's equation holds there. -/
theorem at_rest_iff {K : Balls.Loops} (hK : Balls.Leaves K) (pair : ∀ a b c d, K c d a b = K a b c d)
    {T : Matrix (Fin 4) (Fin 4) ℝ} (hT : ∀ i j, T i j = T j i) {η : ℝ} (hη : 0 < η) :
    RulersAgreeAtRest K T η ↔ Matrix.of (Balls.ein K) = (8 * Real.pi * (1 / (4 * η))) • T := by
  constructor
  · rintro ⟨k, size, δ, p, d, cut, echo, hs, hδ, hp, same, echoes, agree, clock, rest⟩
    refine (rulers_agree_iff hK pair hT hη).mp ⟨k, size, δ, p, d, cut, echo, hs, hδ, hp, same, echoes, agree, clock, fun L hL => ?_⟩
    have both := ((echoes L hL).const_mul η).add (Reconstruction.first_law_of_the_cut (p L) (d L) (hp L) (same L))
    have e : (fun t : ℝ => cut L t + ∑ i, Real.negMulLog (p L i + t * d L i))
        = (fun t => η * echo L t) + fun t : ℝ => ∑ i, Real.negMulLog (p L i + t * d L i) := funext fun t => by
      simp only [Pi.add_apply, agree L hL t]
    have top := rest L hL
    rw [e] at top ⊢
    exact both.congr_deriv (top.hasDerivAt_eq_zero both)
  · intro e
    let a : Matrix (Fin 4) (Fin 4) ℝ → ℝ := fun L =>
      Balls.edge (fun _ => 0) (Balls.seenBy L K) - 2 * Balls.room (fun _ => 0) (Balls.seenBy L K)
    have l3 : 0 < Real.log 3 := Real.log_pos (by norm_num)
    have pos : ∀ i : Fin 2, 0 < (![1 / 4, 3 / 4] : Fin 2 → ℝ) i := fun i => by fin_cases i <;> norm_num
    have none : ∀ L : Matrix (Fin 4) (Fin 4) ℝ,
        ∑ i, (![-(η * a L) / Real.log 3, η * a L / Real.log 3] : Fin 2 → ℝ) i = 0 := fun L => by
      rw [Fin.sum_univ_two]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
      ring
    have reads : ∀ L : Matrix (Fin 4) (Fin 4) ℝ, ∑ i, (![-(η * a L) / Real.log 3, η * a L / Real.log 3] : Fin 2 → ℝ) i *
        -Real.log ((![1 / 4, 3 / 4] : Fin 2 → ℝ) i) = -(η * a L) := fun L => by
      have q : Real.log (3 / 4) = Real.log 3 + Real.log (1 / 4) := by
        rw [← Real.log_mul (by norm_num) (by norm_num)]
        norm_num
      rw [Fin.sum_univ_two]
      simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
      rw [q]
      field_simp
      ring
    refine ⟨2, fun _ => 1, fun _ _ => 0, fun _ => ![1 / 4, 3 / 4], fun L => ![-(η * a L) / Real.log 3, η * a L / Real.log 3],
      fun L t => η * (t * a L), fun L t => t * a L, fun _ => one_pos, fun _ => continuous_const, fun _ => pos, none, fun L _ => ?_,
      fun _ _ _ => rfl, fun L hL => ?_, fun L _ => ?_⟩
    · simpa [a] using (hasDerivAt_id (0 : ℝ)).mul_const (a L)
    · rw [reads L]
      have r : a L = -(4 * Real.pi / 15) * Balls.own (Balls.ein K) fun x => L x 0 := Balls.same_room hK hL continuous_const
      have s : Balls.own (Balls.ein K) (fun x => L x 0) = 8 * Real.pi * (1 / (4 * η)) * seen T fun x => L x 0 := by
        have o : Balls.own (Balls.ein K) (fun x => L x 0) = seen (Matrix.of (Balls.ein K)) fun x => L x 0 := rfl
        rw [o, e]
        simp only [seen, Matrix.smul_apply, smul_eq_mul, Finset.mul_sum]
        exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
      rw [r, s]
      field_simp
      ring
    · have top := (Bets.empty_iff_balance ![1 / 4, 3 / 4] ![-(η * a L) / Real.log 3, η * a L / Real.log 3] pos (none L) (η * a L)).mpr
        (by rw [reads L]; ring)
      refine top.congr (Filter.Eventually.of_forall fun t => ?_)
      simp only
      ring

/-- **What the clocks read is one table.** In the last theorems `T` was put in as a table. It need not be. Let `cost a N` be what a step `a` costs,
counted through a small face `N`: steps add, costs grow in proportion to the face, small changes change little, and no small box makes more than its room is
worth. The clock of a small ball reads the cost of the steps that it makes, `2 π (1 - r ^ 2) / 2` of them at the distance `r`, along the mover
`u` and counted through the mover's own room. Then there is one table `T` for everyone, and what is read is `2 π` times `4 π / 15` times what the
mover sees of it. -/
theorem clocks_read_one_table (cost : (Fin 4 → ℝ) → (Fin 4 → ℝ) → ℝ) (steps_add : ∀ a b N, cost (a + b) N = cost a N + cost b N)
    (steps_steady : ∀ N, Continuous fun a => cost a N) (faces_steady : ∀ a, Continuous (cost a))
    (more_face : ∀ a N (s : ℝ), 0 ≤ s → cost a (s • N) = s * cost a N)
    (small_box : ∀ a N M, ∃ C, ∀ l : ℝ, 0 < l → l < 1 →
      |cost a (l ^ 3 • N) + cost a (l ^ 3 • M) + cost a (l ^ 3 • -(N + M))| ≤ C * l ^ 4) :
    ∃! T : Matrix (Fin 4) (Fin 4) ℝ, (∀ i j, T i j = T j i) ∧
      ∀ u, ∫ r in (0 : ℝ)..1, 4 * Real.pi * r ^ 2 * (2 * Real.pi * ((1 - r ^ 2) / 2) * cost u u) = 2 * Real.pi * (4 * Real.pi / 15 * seen T u) := by
  obtain ⟨S, hS, -⟩ := Bets.one_table cost steps_add steps_steady faces_steady more_face small_box
  have reads : ∀ u, ∫ r in (0 : ℝ)..1, 4 * Real.pi * r ^ 2 * (2 * Real.pi * ((1 - r ^ 2) / 2) * cost u u)
      = 2 * Real.pi * (4 * Real.pi / 15 * cost u u) := fun u => by
    have e : ∀ r : ℝ, 4 * Real.pi * r ^ 2 * (2 * Real.pi * ((1 - r ^ 2) / 2) * cost u u)
        = 2 * Real.pi * cost u u * (4 * Real.pi * r ^ 2 * ((1 - r ^ 2) / 2)) := fun r => by ring
    simp_rw [e]
    rw [intervalIntegral.integral_const_mul, Balls.weight_of_a_ball]
    ring
  have half : ∀ u, seen (Matrix.of fun i j => (S i j + S j i) / 2) u = cost u u := fun u => by
    have flip : ∑ i, ∑ j, S j i * u i * u j = ∑ i, ∑ j, S i j * u i * u j := by
      rw [Finset.sum_comm]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    have e : ∑ i, ∑ j, (S i j + S j i) / 2 * u i * u j = (∑ i, ∑ j, S i j * u i * u j + ∑ i, ∑ j, S j i * u i * u j) / 2 := by
      simp only [← Finset.sum_add_distrib, Finset.sum_div]
      exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
    simp only [seen, Matrix.of_apply]
    rw [e, flip, ← hS u u]
    ring
  refine ⟨Matrix.of fun i j => (S i j + S j i) / 2, ⟨fun i j => by simp [add_comm], fun u => by rw [reads, half]⟩, fun T hT => ?_⟩
  refine sub_eq_zero.mp (zero_of_seen_zero _ (fun i j => by simp [hT.1 i j, add_comm]) fun u _ => ?_)
  have a : seen T u = cost u u := by
    have := (reads u).symm.trans (hT.2 u)
    have c : 2 * Real.pi * (4 * Real.pi / 15) ≠ 0 := by positivity
    exact (mul_left_cancel₀ c (by linarith)).symm
  have lin : ∀ A B : Matrix (Fin 4) (Fin 4) ℝ, seen (A - B) u = seen A u - seen B u := fun A B => by
    simp only [seen, Matrix.sub_apply, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
  rw [lin, a, half, sub_self]

/-- **From steps to gravity.** Say how steps differ from place to place. Besides names for places nearby, nothing goes in that tells of space: the turns follow from the
steps, because whoever is back is back (`Balls.steps_tell_turns`). At every place and for everyone let two rulers agree, and let an empty ball
be as unsure as its room allows. Then Einstein's equation holds at every place, and what goes in comes out. Places, steps and turns are told
to first order, beside the world at rest. -/
theorem gravity_from_steps (h : (Fin 4 → ℤ) → Fin 4 → Fin 4 → ℝ) {η : ℝ} (hη : 0 < η) {T : (Fin 4 → ℤ) → Matrix (Fin 4) (Fin 4) ℝ}
    (hT : ∀ x i j, T x i j = T x j i) :
    ∃! u : (Fin 4 → ℤ) → Balls.Turns, ((∀ x a c d, u x a d c = -u x a c d) ∧ ∀ x a b c, Balls.gap u h x a b c = 0) ∧
      ((∀ x, RulersAgreeAtRest (Balls.face u x) (T x) η) →
        (∀ x, Matrix.of (Balls.ein (Balls.face u x)) = (8 * Real.pi * (1 / (4 * η))) • T x) ∧
        ∀ x d, ∑ a, Balls.sg a * T (x + Pi.single a 1) a d = ∑ a, Balls.sg a * T x a d) := by
  obtain ⟨u, ⟨turn, closed⟩, only⟩ := Balls.steps_tell_turns h
  refine ⟨u, ⟨⟨turn, closed⟩, fun agree => ?_⟩, fun v hv => only v hv.1⟩
  have each : ∀ x, Matrix.of (Balls.ein (Balls.face u x)) = (8 * Real.pi * (1 / (4 * η))) • T x := fun x =>
    (at_rest_iff (Balls.leaves_of_links turn x)
      (Balls.pairs_alike (Balls.leaves_of_links turn x) (Balls.round_of_no_gap closed x)) (hT x) hη).mp (agree x)
  exact ⟨each, Balls.what_goes_in_comes_out turn closed (κ := 8 * Real.pi * (1 / (4 * η))) (by positivity) fun x b d => by
    simpa using congr_fun (congr_fun (each x) b) d⟩

/-! ## 14. There and back

Start from observers holding the smallest record. Each has a unit `u x`. Links are changes of
observer. The theorem says what physics such observers find on the way out, and that what comes back
to any of them obeys the rules they started from. -/

/-- A web of observers of the smallest record. `p x` is a square root of the unit `u x`, `q x` a
square root of its inverse, `link x y` the change of observer from `x` to `y`. -/
structure ObserverWeb (Obs : Type*) where
  u : Obs → Matrix (Fin 2) (Fin 2) ℂ
  p : Obs → Matrix (Fin 2) (Fin 2) ℂ
  q : Obs → Matrix (Fin 2) (Fin 2) ℂ
  link : Obs → Obs → Matrix (Fin 2) (Fin 2) ℂ
  hp : ∀ x, (p x)ᴴ = p x
  hq : ∀ x, (q x)ᴴ = q x
  root : ∀ x, p x * p x = u x
  invRoot : ∀ x, q x * u x * q x = 1
  det_link : ∀ x y, (link x y).det = 1
  carries : ∀ x y, link x y * u x * (link x y)ᴴ = u y

namespace ObserverWeb

variable {Obs : Type*} (w : ObserverWeb Obs)

/-- A record carried along one link, described by each end against its own unit. -/
def carried (x y : Obs) : Matrix (Fin 2) (Fin 2) ℂ := w.q y * w.link x y * w.p x

/-- A record carried from `x` through a list of observers, in order. -/
def trip : Obs → List Obs → Matrix (Fin 2) (Fin 2) ℂ
  | _, [] => 1
  | x, y :: l => trip y l * w.carried x y

theorem trip_is_turn (x : Obs) (l : List Obs) : w.trip x l * (w.trip x l)ᴴ = 1 := by
  induction l generalizing x with
  | nil => simp [trip]
  | cons y l ih =>
    have h : w.carried x y * (w.carried x y)ᴴ = 1 :=
      carried_step_is_turn _ _ _ _ _ (w.hp x) (w.hq y) (w.root x) (w.carries x y) (w.invRoot y)
    calc w.trip x (y :: l) * (w.trip x (y :: l))ᴴ
        = w.trip y l * (w.carried x y * (w.carried x y)ᴴ) * (w.trip y l)ᴴ := by
          simp only [trip, conjTranspose_mul, Matrix.mul_assoc]
      _ = 1 := by rw [h, Matrix.mul_one, ih]

/-- **There and back.**
Out: (1) every change of observer keeps the 3+1 interval, (2) an echo is never below 2, and is 2
exactly when there is no relative motion.
Back: (3) every carried record comes home as a pure turn, and the values of round trips obey
(4) rule 1, (5) rule 2 and (6) rule 3. -/
theorem there_and_back :
    (∀ x y (t a b c : ℝ), (w.link x y * event t a b c * (w.link x y)ᴴ).det
        = ((t ^ 2 - a ^ 2 - b ^ 2 - c ^ 2 : ℝ) : ℂ)) ∧
    (∀ x y, 2 ≤ (trace ((w.link x y)ᴴ * w.link x y)).re ∧
        ((trace ((w.link x y)ᴴ * w.link x y)).re = 2 ↔ (w.link x y)ᴴ * w.link x y = 1)) ∧
    (∀ x l, w.trip x l * (w.trip x l)ᴴ = 1) ∧
    (∀ x l m, trace (w.trip x l * w.trip x m) = trace (w.trip x m * w.trip x l)) ∧
    (∀ x (N : ℕ) (l : Fin N → List Obs) (c : Fin N → ℂ),
        0 ≤ (∑ i, ∑ j, star (c i) * c j * trace ((w.trip x (l i))ᴴ * w.trip x (l j))).re) ∧
    (∀ x l m k, trace (w.trip x l) * trace (w.trip x m) * trace (w.trip x k)
        - trace (w.trip x l * w.trip x m) * trace (w.trip x k)
        - trace (w.trip x m * w.trip x k) * trace (w.trip x l)
        - trace (w.trip x l * w.trip x k) * trace (w.trip x m)
        + trace (w.trip x l * w.trip x m * w.trip x k)
        + trace (w.trip x l * w.trip x k * w.trip x m) = 0) :=
  ⟨fun x y t a b c => by rw [interval_invariant _ _ (w.det_link x y), det_event],
    fun x y => ⟨echo_ge_two _ (w.det_link x y), echo_eq_two_iff _ (w.det_link x y)⟩,
    w.trip_is_turn, fun _ _ _ => no_starting_point _ _,
    fun _ _ _ _ => no_negative_chances _ _, fun _ _ _ _ => capacity_rule_two _ _ _⟩

/-- The theorem is not empty: observers with any positive pitches `s x` along one direction form such
a web. -/
noncomputable def line (s : Obs → ℝ) (hs : ∀ x, 0 < s x) : ObserverWeb Obs where
  u x := !![((s x ^ 2 : ℝ) : ℂ), 0; 0, (((s x)⁻¹ ^ 2 : ℝ) : ℂ)]
  p x := !![((s x : ℝ) : ℂ), 0; 0, (((s x)⁻¹ : ℝ) : ℂ)]
  q x := !![(((s x)⁻¹ : ℝ) : ℂ), 0; 0, ((s x : ℝ) : ℂ)]
  link x y := !![((s y * (s x)⁻¹ : ℝ) : ℂ), 0; 0, ((s x * (s y)⁻¹ : ℝ) : ℂ)]
  hp x := by ext i j; fin_cases i <;> fin_cases j <;> simp
  hq x := by ext i j; fin_cases i <;> fin_cases j <;> simp
  root x := by
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two, pow_two]
  invRoot x := by
    have h : (s x : ℂ) ≠ 0 := by exact_mod_cast (hs x).ne'
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp
  det_link x y := by
    have h : (s x : ℂ) ≠ 0 := by exact_mod_cast (hs x).ne'
    have h' : (s y : ℂ) ≠ 0 := by exact_mod_cast (hs y).ne'
    simp [det_fin_two]; field_simp
  carries x y := by
    have h : (s x : ℂ) ≠ 0 := by exact_mod_cast (hs x).ne'
    have h' : (s y : ℂ) ≠ 0 := by exact_mod_cast (hs y).ne'
    ext i j; fin_cases i <;> fin_cases j <;> simp [Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp

/-- Two of them with different pitches are in relative motion: their echo is above 2. -/
theorem line_moves (s : Obs → ℝ) (hs : ∀ x, 0 < s x) (x y : Obs) (h : s x ≠ s y) :
    2 < (trace (((line s hs).link x y)ᴴ * (line s hs).link x y)).re := by
  refine lt_of_le_of_ne (echo_ge_two _ ((line s hs).det_link x y)) fun h2 => h ?_
  have e := (echo_eq_two_iff _ ((line s hs).det_link x y)).mp h2.symm
  have e0 := congrFun (congrFun e 0) 0
  simp [line, Matrix.mul_apply, Fin.sum_univ_two] at e0
  norm_cast at e0
  have hx := hs x
  have hy := hs y
  have hpos : 0 < s y * (s x)⁻¹ := by positivity
  have h1 : s y * (s x)⁻¹ = 1 := by nlinarith [e0]
  field_simp at h1
  exact h1.symm

end ObserverWeb

open Reconstruction

/-! ## 15. Observers in motion, and gravity, as a cut -/

section Gravity

/-- **Why gravity has ten equations.** An observer in motion sees one number of the content at a place. Put all motions
on one side and the sixteen entries of a content on the other. What crosses has size ten, no more and no less, and the
other six entries are illusions: no observer in any motion can notice them. -/
theorem gravity_cut (n : ℕ) :
    Through n (fun (u : {u : Fin 4 → ℝ // Timelike u}) (p : Fin 4 × Fin 4) => u.1 p.1 * u.1 p.2) ↔ 10 ≤ n := by
  let T := fun (u : {u : Fin 4 → ℝ // Timelike u}) (p : Fin 4 × Fin 4) => u.1 p.1 * u.1 p.2
  have see : ∀ (v : Fin 4 × Fin 4 → ℝ) (u : {u : Fin 4 → ℝ // Timelike u}),
      ∑ p, T u p * v p = seen (Matrix.of fun i j => v (i, j)) u.1 := fun v u => by
    rw [Fintype.sum_prod_type, seen]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by simp [T]; ring
  have flip : ∀ v ∈ illusions T, ∀ i j, v (j, i) = -v (i, j) := fun v hv i j => by
    have h0 : (Matrix.of fun i j => v (i, j) + v (j, i) : Matrix (Fin 4) (Fin 4) ℝ) = 0 := by
      refine zero_of_seen_zero _ (fun i j => by simp [add_comm]) fun u hu => ?_
      have h1 : seen (Matrix.of fun i j => v (i, j)) u = 0 := (see v ⟨u, hu⟩).symm.trans (hv ⟨u, hu⟩)
      have h2 : seen (Matrix.of fun i j => v (i, j) + v (j, i)) u
          = 2 * seen (Matrix.of fun i j => v (i, j)) u := by
        simp only [seen, Matrix.of_apply, add_mul, Finset.sum_add_distrib, two_mul]
        congr 1
        rw [Finset.sum_comm]
        exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => by ring
      rw [h2, h1, mul_zero]
    have := congrFun (congrFun h0 i) j
    simp only [Matrix.of_apply, Matrix.zero_apply] at this
    linarith
  have back : ∀ v : Fin 4 × Fin 4 → ℝ, (∀ i j, v (j, i) = -v (i, j)) → v ∈ illusions T := fun v hv u => by
    rw [see, seen]
    have h1 : ∑ i, ∑ j, (Matrix.of fun i j => v (i, j)) i j * u.1 i * u.1 j
        = -∑ i, ∑ j, (Matrix.of fun i j => v (i, j)) i j * u.1 i * u.1 j := by
      conv_lhs => rw [Finset.sum_comm]
      rw [← Finset.sum_neg_distrib]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [← Finset.sum_neg_distrib]
      exact Finset.sum_congr rfl fun j _ => by simp only [Matrix.of_apply]; rw [hv i j]; ring
    linarith
  let e : illusions T ≃ₗ[ℝ] (Fin 6 → ℝ) :=
    { toFun := fun v => ![v.1 (0, 1), v.1 (0, 2), v.1 (0, 3), v.1 (1, 2), v.1 (1, 3), v.1 (2, 3)]
      map_add' := fun v w => by funext i; fin_cases i <;> rfl
      map_smul' := fun c v => by funext i; fin_cases i <;> rfl
      invFun := fun y => ⟨fun p => (!![0, y 0, y 1, y 2; -y 0, 0, y 3, y 4; -y 1, -y 3, 0, y 5; -y 2, -y 4, -y 5, 0] :
          Matrix (Fin 4) (Fin 4) ℝ) p.1 p.2, back _ fun i j => by fin_cases i <;> fin_cases j <;> simp⟩
      left_inv := fun v => by
        refine Subtype.ext (funext fun ⟨i, j⟩ => ?_)
        have hf := flip v.1 v.2
        have h00 := hf 0 0
        have h11 := hf 1 1
        have h22 := hf 2 2
        have h33 := hf 3 3
        have h01 := hf 0 1
        have h02 := hf 0 2
        have h03 := hf 0 3
        have h12 := hf 1 2
        have h13 := hf 1 3
        have h23 := hf 2 3
        fin_cases i <;> fin_cases j <;> simp <;> linarith
      right_inv := fun y => by funext i; fin_cases i <;> simp }
  have hc : Fintype.card (Fin 4 × Fin 4) = 16 := by simp
  have hi : Module.finrank ℝ (illusions T) = 6 := by rw [e.finrank_eq]; simp
  rw [seen_and_illusions]
  change Fintype.card (Fin 4 × Fin 4) ≤ n + Module.finrank ℝ (illusions T) ↔ _
  rw [hc, hi]
  omega

/-- All pure turns between observers, as links of a web. -/
def turns (Obs : Type*) : Links Obs where
  Hom _ _ := {U : Matrix (Fin 2) (Fin 2) ℂ // U * Uᴴ = 1}
  id _ := ⟨1, by simp⟩
  comp g h := ⟨g.1 * h.1, by
    rw [conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc h.1, h.2, Matrix.one_mul, g.2]⟩
  echo g := ⟨g.1ᴴ, by rw [conjTranspose_conjTranspose]; exact mul_eq_one_comm.mp g.2⟩
  id_comp g := Subtype.ext (Matrix.one_mul _)
  comp_id g := Subtype.ext (Matrix.mul_one _)
  assoc f g h := Subtype.ext (Matrix.mul_assoc _ _ _)
  echo_echo g := Subtype.ext (conjTranspose_conjTranspose _)
  echo_comp g h := Subtype.ext (conjTranspose_mul _ _)

/-- **Observers in motion are a web of records.** Everything that a web of moving observers carries home is a trip in a
web that obeys all the rules, with the smallest record at every place. So boosts need no rules of their own. -/
theorem moving_observers_obey_the_rules {Obs : Type*} (w : ObserverWeb Obs) :
    ∃ Q : RecordWeb (turns Obs) (fun _ => 2), WebRules (turns Obs) (fun _ => 2) (fun _ g => (Q.act g).trace) ∧
      ∀ (x y : Obs) (l : List Obs), ∃ g : (turns Obs).Hom x y, Q.act g = w.trip x l := by
  let Q : RecordWeb (turns Obs) (fun _ => 2) :=
    { act := fun g => g.1, act_id := fun _ => rfl, act_comp := fun _ _ => rfl, act_echo := fun _ => rfl }
  exact ⟨Q, Q.rules, fun x y l => ⟨⟨w.trip x l, w.trip_is_turn x l⟩, rfl⟩⟩

end Gravity

/-! ## 16. The roof: what the rules leave open -/

section Roof

/-- **Settled or open.** The rules settle a statement exactly if it, or its denial, is part of the form. Never both. All
other statements are open, and have to be asked of the world. -/
theorem settled_iff {World : Type*} (Admits : Set World) (hne : Admits.Nonempty) (p : World → Prop) :
    (Fixes Admits p ↔ p ∈ Form Admits ∨ (fun w => ¬ p w) ∈ Form Admits) ∧
      ¬ (p ∈ Form Admits ∧ (fun w => ¬ p w) ∈ Form Admits) := by
  refine ⟨⟨?_, ?_⟩, fates_exclusive hne p⟩
  · rintro ⟨v, hv⟩
    rcases three_fates Admits p with h | h | ⟨⟨w, hw, h⟩, w', hw', h'⟩
    · exact Or.inl h
    · exact Or.inr h
    · exact absurd (by rw [hv w' hw', ← hv w hw]; exact h) h'
  · rintro (h | h)
    · exact ⟨True, fun w hw => eq_true (h w hw)⟩
    · exact ⟨False, fun w hw => eq_false (h w hw)⟩

/-- One observer with one loop that can be gone round any number of times, forwards or back. -/
def clockLinks : Links Unit where
  Hom _ _ := ℤ
  id _ := 0
  comp g h := g + h
  echo g := -g
  id_comp g := zero_add g
  comp_id g := add_zero g
  assoc f g h := add_assoc f g h
  echo_echo g := neg_neg g
  echo_comp g h := neg_add_rev g h

theorem turnLink_mul (s t : ℝ) : turnLink s * turnLink t = turnLink (s + t) := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [turnLink, Matrix.mul_apply, Fin.sum_univ_two, Complex.cos_add, Complex.sin_add] <;> ring

/-- A clock that turns by `θ` each time round. -/
noncomputable def clockWeb (θ : ℝ) : RecordWeb clockLinks fun _ => 2 where
  act {_ _} (g : ℤ) := turnLink (g * θ)
  act_id _ := by
    change turnLink (((0 : ℤ) : ℝ) * θ) = 1
    ext i j; fin_cases i <;> fin_cases j <;> simp [turnLink]
  act_comp {_ _ _} (g h : ℤ) := by
    change turnLink (((g + h : ℤ) : ℝ) * θ) = _
    rw [turnLink_mul]; congr 1; push_cast; ring
  act_echo {_ _} (g : ℤ) := by
    change turnLink (((-g : ℤ) : ℝ) * θ) = _
    ext i j
    fin_cases i <;> fin_cases j <;> simp [turnLink, -Complex.ofReal_cos, -Complex.ofReal_sin, -Complex.ofReal_mul,
      -Complex.ofReal_intCast, Complex.conj_ofReal]


/-- **The roof.** All the rules together do not fix the value of a loop. Here is one observer with one loop and the
smallest record. Every clock obeys the rules, and they disagree. What a loop gives has to be asked of the world. -/
theorem rules_leave_the_values_open :
    ¬ Fixes {W : ∀ x, clockLinks.Hom x x → ℂ | WebRules clockLinks (fun _ => 2) W}
      fun W => W () (1 : ℤ) := by
  refine not_fixes_of_two (w := fun _ g => ((clockWeb 0).act g).trace) (w' := fun _ g => ((clockWeb Real.pi).act g).trace)
    (clockWeb 0).rules (clockWeb Real.pi).rules ?_
  change trace (turnLink (((1 : ℤ) : ℝ) * 0)) ≠ trace (turnLink (((1 : ℤ) : ℝ) * Real.pi))
  rw [turnLink_value, turnLink_value]
  simp only [Int.cast_one, one_mul, Real.cos_zero, Real.cos_pi]
  norm_num

end Roof

/-! ## 17. The circle: the roof is the basement -/

section Circle

variable {V : Type*} {L : Links V} {n : V → ℕ}

/-- Two webs of records are **the same world** if they differ only by a private frame for each observer. -/
def SameWorld (P Q : RecordWeb L n) : Prop :=
  ∃ U : ∀ x, Matrix (Fin (n x)) (Fin (n x)) ℂ, (∀ x, (U x)ᴴ * U x = 1 ∧ U x * (U x)ᴴ = 1) ∧
    ∀ {x y} (g : L.Hom x y), Q.act g = (U y)ᴴ * P.act g * U x

/-- What the loops of a web of records say. They always obey the rules. -/
def loopsOf (P : RecordWeb L n) : {W : ∀ x, L.Hom x x → ℂ // WebRules L n W} :=
  ⟨fun _ g => (P.act g).trace, P.rules⟩

/-- **A world is its loops.** Two webs of records are the same world exactly if every loop says the same in both. Nothing
else is there to be known. -/
theorem same_world_iff_same_loops (P Q : RecordWeb L n) : SameWorld P Q ↔ loopsOf P = loopsOf Q := by
  constructor
  · rintro ⟨U, hU, h⟩
    refine Subtype.ext (funext fun x => funext fun g => ?_)
    change (P.act g).trace = (Q.act g).trace
    rw [h g, Matrix.trace_mul_cycle, (hU x).2, Matrix.one_mul]
  · intro h
    exact P.unique Q fun x g => congrFun (congrFun (congrArg Subtype.val h) x) g

/-- **The circle.** Start with nothing but places, links and echoes, and walk the loops.

1. What the loops say fixes the world, up to what nobody inside can notice.
2. Whatever the rules allow loops to say is a world.
3. In every one of these worlds a loop, set against its echo, leaves over a turn and nothing else.

So the rules give the list of all worlds, and a world is one lawful way for loops to come home. Which of them is ours has
to be asked by walking the loops, and that is where one started. -/
theorem the_circle (L : Links V) (n : V → ℕ) :
    (∀ P Q : RecordWeb L n, SameWorld P Q ↔ loopsOf P = loopsOf Q) ∧
      Function.Surjective (loopsOf : RecordWeb L n → _) ∧
        ∀ (P : RecordWeb L n) {x : V} (g : L.Hom x x), (loopsOf P).1 x g ≠ 0 →
          reading ((loopsOf P).1 x g / (loopsOf P).1 x (L.echo g))
            = (Real.tan (Complex.arg ((loopsOf P).1 x g)) : ℂ) * Complex.I := by
  refine ⟨same_world_iff_same_loops, fun ⟨W, H⟩ => ?_, fun P x g h => whole_leaves_a_turn (loopsOf P).2 g h⟩
  obtain ⟨Q, hQ⟩ := H.quantum
  exact ⟨Q, Subtype.ext (funext fun x => funext fun g => hQ x g)⟩

/-- **The roof is the basement.** One observer, one loop that can be walked again and again, the smallest record. Every
clock obeys all the rules, and two clocks are the same world exactly if they turn by the same amount, one way or the
other. So already here there are as many worlds as amounts of turning, and no rule says which one it is. What the rules
leave open is what an observer starts with: to go round, come back and see what is left over. -/
theorem clock_worlds (s t : ℝ) : SameWorld (clockWeb s) (clockWeb t) ↔ Real.cos s = Real.cos t := by
  have value : ∀ (θ : ℝ) (g : ℤ), ((clockWeb θ).act (x := ()) (y := ()) g).trace = ((2 * Real.cos (g * θ) : ℝ) : ℂ) :=
    fun θ g => turnLink_value _
  rw [same_world_iff_same_loops]
  constructor
  · intro h
    have := congrFun (congrFun (congrArg Subtype.val h) ()) (1 : ℤ)
    change ((clockWeb s).act (x := ()) (y := ()) (1 : ℤ)).trace = ((clockWeb t).act (x := ()) (y := ()) (1 : ℤ)).trace at this
    rw [value, value, Complex.ofReal_inj, Int.cast_one, one_mul, one_mul] at this
    linarith
  · intro h
    have same : ∀ g : ℤ, Real.cos (g * s) = Real.cos (g * t) := by
      intro g
      obtain ⟨k, e | e⟩ := Real.cos_eq_cos_iff.mp h
      · rw [e, show (g : ℝ) * (2 * k * Real.pi + s) = g * s + ((g * k : ℤ) : ℝ) * (2 * Real.pi) by push_cast; ring,
          Real.cos_add_int_mul_two_pi]
      · rw [e, show (g : ℝ) * (2 * k * Real.pi - s) = -(g * s) + ((g * k : ℤ) : ℝ) * (2 * Real.pi) by push_cast; ring,
          Real.cos_add_int_mul_two_pi, Real.cos_neg]
    refine Subtype.ext (funext fun x => funext fun (g : ℤ) => (value s g).trans (Eq.trans ?_ (value t g).symm))
    exact congrArg (fun c : ℝ => ((2 * c : ℝ) : ℂ)) (same g)

/-- **The Möbius loop leaves half a turn.** Go round a ring whose links are signs, and let the signs multiply to `-1`. Then no
labels make all links agree, so nobody has a view of the ring from outside. What is left over has size one, so it is no
arrow, and its angle is half a turn. Go round twice, and nothing is left over. -/
theorem mobius_leaves_half_a_turn {m : ℕ} [NeZero m] (s : Fin m → ℤˣ) (hs : ∏ i, s i = -1) :
    let z : ℂˣ := ∏ i, Units.map (Int.castRingHom ℂ).toMonoidHom (s i)
    (¬ ∃ e : Fin m → ℤ, (∀ i, e i * e i = 1) ∧ ∀ i, e i * s i * e (i + 1) = 1) ∧
      size z = 1 ∧ Complex.arg z = Real.pi ∧ z * z = 1 := by
  intro z
  have hz : z = -1 := by
    have h : z = Units.map (Int.castRingHom ℂ).toMonoidHom (∏ i, s i) := (map_prod _ _ _).symm
    rw [h, hs]
    ext
    simp
  refine ⟨twist_obstructs (fun i => (s i : ℤ)) ?_, ?_, ?_, ?_⟩
  · have := congrArg (fun u : ℤˣ => (u : ℤ)) hs
    simpa using this
  · rw [hz]; ext; simp [size]
  · rw [hz]; simp [Complex.arg_neg_one]
  · rw [hz]; simp

end Circle

/-! ## 18. A whole, cut in two -/

section WholeCut

open scoped ComplexOrder

/-- **Definite parts.** Cut a whole that is fully known into an inside and an outside, and write it as one table `ψ`. The
inside is as definite as the whole exactly if the cut has size one. Any larger cut leaves each side unsure, although
nothing about the whole is unknown. -/
theorem definite_iff_cut_one {inside outside : ℕ} (ψ : Matrix (Fin inside) (Fin outside) ℂ)
    (one : trace (ψ * ψᴴ) = 1) :
    Through 1 (fun i o => ψ i o) ↔ (ψ * ψᴴ) * (ψ * ψᴴ) = ψ * ψᴴ := by
  constructor
  · rintro ⟨a, b, h⟩
    have e : ψ = Matrix.of a * Matrix.of b := by ext i o; simp [Matrix.mul_apply, h]
    set s := (Matrix.of b * (Matrix.of b)ᴴ) 0 0 with hs
    have hb : Matrix.of b * (Matrix.of b)ᴴ = s • (1 : Matrix (Fin 1) (Fin 1) ℂ) := by
      ext i j; fin_cases i; fin_cases j; simp [hs]
    have e2 : ψ * ψᴴ = s • (Matrix.of a * (Matrix.of a)ᴴ) := by
      rw [e, conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc (Matrix.of b), hb, Matrix.smul_mul, Matrix.one_mul,
        Matrix.mul_smul]
    set t := ((Matrix.of a)ᴴ * Matrix.of a) 0 0 with ht
    have ha : (Matrix.of a)ᴴ * Matrix.of a = t • (1 : Matrix (Fin 1) (Fin 1) ℂ) := by
      ext i j; fin_cases i; fin_cases j; simp [ht]
    have st : s * t = 1 := by
      rw [← one, e2, Matrix.trace_smul, Matrix.trace_mul_comm, ha, Matrix.trace_smul]; simp
    rw [e2, Matrix.smul_mul, Matrix.mul_smul, Matrix.mul_assoc, ← Matrix.mul_assoc (Matrix.of a)ᴴ, ha, Matrix.smul_mul,
      Matrix.one_mul, Matrix.mul_smul, smul_smul, smul_smul, mul_assoc, st, mul_one]
  · intro h
    obtain ⟨w, -, hw⟩ := frame_full (k := 1) (ψ * ψᴴ) (by rw [conjTranspose_mul, conjTranspose_conjTranspose]) h
      (by rw [one]; simp)
    have rest : ψ - w * wᴴ * ψ = 0 := by
      rw [← Matrix.self_mul_conjTranspose_eq_zero, hw]
      have : (ψ - ψ * ψᴴ * ψ) * (ψ - ψ * ψᴴ * ψ)ᴴ
          = ψ * ψᴴ - (ψ * ψᴴ) * (ψ * ψᴴ) - ((ψ * ψᴴ) * (ψ * ψᴴ) - (ψ * ψᴴ) * (ψ * ψᴴ) * (ψ * ψᴴ)) := by
        simp only [conjTranspose_sub, conjTranspose_mul, conjTranspose_conjTranspose, Matrix.sub_mul, Matrix.mul_sub,
          Matrix.mul_assoc]
      rw [this, h, h]; simp
    refine ⟨fun i k => w i k, fun k o => (wᴴ * ψ) k o, fun i o => ?_⟩
    have := congrFun (congrFun (sub_eq_zero.mp rest) i) o
    rw [Matrix.mul_assoc, Matrix.mul_apply] at this
    exact this

/-- The smallest whole whose parts are not definite. Its two halves together are fully known, each half alone is
`twinShare`, an even toss, and the cut between them has size two. -/
theorem twin_cut : ∃ ψ : Matrix (Fin 2) (Fin 2) ℂ, trace (ψ * ψᴴ) = 1 ∧ ψ * ψᴴ = twinShare.map Complex.ofReal ∧
    Through 2 (fun i o => ψ i o) ∧ ¬ Through 1 fun i o => ψ i o := by
  have hs : ((1 / √2 : ℝ) : ℂ) * ((1 / √2 : ℝ) : ℂ) = 1 / 2 := by
    rw [← Complex.ofReal_mul, div_mul_div_comm, one_mul, Real.mul_self_sqrt (by norm_num)]; norm_num
  set ψ : Matrix (Fin 2) (Fin 2) ℂ := ((1 / √2 : ℝ) : ℂ) • 1 with hψ
  have e : ψ * ψᴴ = (1 / 2 : ℂ) • 1 := by
    rw [hψ, conjTranspose_smul, conjTranspose_one, Matrix.smul_mul, Matrix.one_mul, smul_smul, Complex.star_def,
      Complex.conj_ofReal, hs]
  have one : trace (ψ * ψᴴ) = 1 := by rw [e]; simp
  refine ⟨ψ, one, ?_, ⟨fun i k => ψ i k, fun k o => if k = o then 1 else 0, fun i o => by simp⟩, fun h => ?_⟩
  · rw [e, twin_share_uncertain]
    ext i j; by_cases hij : i = j <;> simp [hij]
  · have h1 := (definite_iff_cut_one ψ one).mp h
    rw [e] at h1
    have := congrFun (congrFun h1 0) 0
    norm_num [Matrix.mul_apply, Matrix.one_apply] at this

/-- Where there is one definite whole and nothing but a list of facts, both parts are definite and the cut has size
one. -/
theorem classical_cut {α β : Type*} [Fintype β] [DecidableEq α] [DecidableEq β] (a₀ : α) (b₀ : β) :
    Through 1 (fun a b => if (a, b) = (a₀, b₀) then (1 : ℝ) else 0) ∧
      ∀ a, ∑ b, (if (a, b) = (a₀, b₀) then (1 : ℝ) else 0) = if a = a₀ then 1 else 0 :=
  ⟨⟨fun a _ => if a = a₀ then 1 else 0, fun _ b => if b = b₀ then 1 else 0, fun a b => by
    by_cases h1 : a = a₀ <;> by_cases h2 : b = b₀ <;> simp [h1, h2]⟩, classical_parts_definite a₀ b₀⟩

/-- **A small cut that no list can make.** Two observers each choose a direction, and how often they agree depends on the
angle between. Only two numbers cross, for all directions at once. Yet no list of answers written down beforehand, however
long and however mixed, gives that table. So what crosses is small, and it is not a list. -/
theorem small_cut_without_a_list :
    Through 2 (fun x y : ℝ => Real.cos (x - y)) ∧
      ∀ (Λ : Type) [Fintype Λ] (w : Λ → ℝ) (A B : ℝ → Λ → ℝ), (∀ l, 0 ≤ w l) → ∑ l, w l = 1 →
        (∀ x l, A x l = 1 ∨ A x l = -1) → (∀ y l, B y l = 1 ∨ B y l = -1) →
          ¬ ∀ x y, Real.cos (x - y) = ∑ l, w l * (A x l * B y l) := by
  refine ⟨⟨fun x => ![Real.cos x, Real.sin x], fun i y => ![Real.cos y, Real.sin y] i, fun x y => by
    simp [Fin.sum_univ_two, Real.cos_sub]⟩, fun Λ _ w A B hw one hA hB h => ?_⟩
  have e1 : Real.cos (0 - Real.pi / 4) = √2 / 2 := by rw [zero_sub, Real.cos_neg, Real.cos_pi_div_four]
  have e2 : Real.cos (0 - -(Real.pi / 4)) = √2 / 2 := by rw [zero_sub, neg_neg, Real.cos_pi_div_four]
  have e3 : Real.cos (Real.pi / 2 - Real.pi / 4) = √2 / 2 := by
    rw [show Real.pi / 2 - Real.pi / 4 = Real.pi / 4 by ring, Real.cos_pi_div_four]
  have e4 : Real.cos (Real.pi / 2 - -(Real.pi / 4)) = -(√2 / 2) := by
    rw [show Real.pi / 2 - -(Real.pi / 4) = Real.pi / 4 + Real.pi / 2 by ring, Real.cos_add_pi_div_two,
      Real.sin_pi_div_four]
  have total : 2 * √2 = ∑ l, w l * (A 0 l * B (Real.pi / 4) l + A 0 l * B (-(Real.pi / 4)) l
      + A (Real.pi / 2) l * B (Real.pi / 4) l - A (Real.pi / 2) l * B (-(Real.pi / 4)) l) := by
    have s : 2 * √2 = √2 / 2 + √2 / 2 + √2 / 2 - -(√2 / 2) := by ring
    rw [s]
    nth_rewrite 1 [← e1]
    nth_rewrite 1 [← e2]
    nth_rewrite 1 [← e3]
    rw [← e4, h, h, h, h, ← Finset.sum_add_distrib, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun l _ => by ring
  have bound : ∑ l, w l * (A 0 l * B (Real.pi / 4) l + A 0 l * B (-(Real.pi / 4)) l
      + A (Real.pi / 2) l * B (Real.pi / 4) l - A (Real.pi / 2) l * B (-(Real.pi / 4)) l) ≤ ∑ l, w l * 2 :=
    Finset.sum_le_sum fun l _ => mul_le_mul_of_nonneg_left
      ((le_abs_self _).trans (master_table_bound (hA _ l) (hA _ l) (hB _ l) (hB _ l))) (hw l)
  rw [← Finset.sum_mul, one, one_mul, ← total] at bound
  exact absurd quantum_exceeds_table (not_lt.mpr bound)

/-- Rule 3 spelled out in entries is the signed sum over trips, for any number of trips. -/
theorem signed_sum_spelled_out {n k : ℕ} (A : Fin k → Matrix (Fin n) (Fin n) ℂ) :
    signedSum trace k A
      = ∑ σ : Equiv.Perm (Fin k), ((Equiv.Perm.sign σ : ℤ) : ℂ) * ∑ f : Fin k → Fin n, ∏ i, A i (f (σ i)) (f i) := by
  rw [signedSum_side, ← Equiv.sum_comp (Equiv.inv (Equiv.Perm (Fin k)))]
  refine Finset.sum_congr rfl fun σ _ => ?_
  rw [side_trace, Equiv.inv_apply, Equiv.Perm.sign_inv]
  congr 1
  rw [← (Equiv.arrowCongr σ⁻¹ (Equiv.refl (Fin n))).sum_comp]
  refine Finset.sum_congr rfl fun f _ => Finset.prod_congr rfl fun i _ => ?_
  simp [Equiv.arrowCongr, Equiv.Perm.inv_def]

/-- So `capacity_rule` is rule 3 of the web. -/
theorem capacity_rule_is_rule_three (n : ℕ) (A : Fin (n + 1) → Matrix (Fin n) (Fin n) ℂ) :
    signedSum trace (n + 1) A = 0 := by
  rw [signed_sum_spelled_out]; exact capacity_rule n A

/-- **Joining adds nothing and loses nothing.** Put the smallest record beside one of size `n`, prepare and read each by
itself. What crosses has exactly the size of one record of size `2 n`. This is where complex records differ from real and
quaternionic ones (`real_count`, `quaternionic_count`). -/
theorem joining_is_exact {P P' R R' : Type*} (n : ℕ) (N : P → Matrix (Fin 2) (Fin 2) ℂ)
    (M : R → Matrix (Fin 2) (Fin 2) ℂ) (N' : P' → Matrix (Fin n) (Fin n) ℂ) (M' : R' → Matrix (Fin n) (Fin n) ℂ) :
    Through ((2 * n) ^ 2) fun (x : P × P') (y : R × R') => trace (M y.1 * N x.1) * trace (M' y.2 * N' x.2) := by
  have e : 2 ^ 2 * n ^ 2 = (2 * n) ^ 2 := by
    have := complex_count n
    push_cast [← Nat.cast_inj (R := ℤ)] at this ⊢
    linarith
  rw [← e]
  exact (record_cut N M).join (record_cut N' M')

end WholeCut

end InsideKernel
