import InsideKernel.Shadow
import InsideKernel.Past
import InsideKernel.Diary
import InsideKernel.Tensor

/-!
# Every island is a cut

The library grew as separate pieces: a web of loops, two records side by side, observers in motion, polls, a diary of
checks, runs that follow one another, living networks, shared views. Here each of them is shown to be a table that goes
through a record (`Through`, in `Cut.lean`), and the size of the record is found. So they are one subject, and each of the
six faces of `floating` holds in all of them.

| Cut | Size | Theorem |
| --- | --- | --- |
| one observer / another | product of their sizes | `WebRules.cut` |
| two whole records side by side | 2, and no less: one complex number | `Joint.cut` |
| prepare / read | the square of the size | `record_cut`, `private_secret_cut`, `shared_secret_cut` |
| the run before / this run | what is handed on | `past_cut`, `last_answer_cut` |
| rounds / checks | checks minus regions | `diary_cut` |
| checks / places | places minus room for memory | `memory_cut` |
| a ladder of differences | 2, if every loop closes | `scale_cut` |
| observers in motion / content | 10 | `gravity_cut`, in `InsideKernel.lean` |
| a whole, cut in two | 1 exactly if the parts are definite | `definite_iff_cut_one`, in `InsideKernel.lean` |
-/

namespace InsideKernel.Reconstruction

open Matrix

universe u v

/-! ## Observers of a web -/

section Web

variable {V : Type u} {L : Links.{u, v} V} {n : V → ℕ} {W : ∀ x, L.Hom x x → ℂ}

/-- **What one observer can have of another.** Every way out from `x` to `y` meets every way back. However many there
are, all that crosses goes through a record of size `n x * n y`. -/
theorem WebRules.cut (H : WebRules L n W) (x y : V) :
    Through (n x * n y) fun (out : L.Hom x y) (back : L.Hom y x) => W x (L.comp back out) := by
  obtain ⟨Q, hQ⟩ := H.quantum
  have := Through.of_fintype (ι := Fin (n x) × Fin (n y))
    (T := fun (out : L.Hom x y) (back : L.Hom y x) => W x (L.comp back out))
    (fun out i => Q.act out i.2 i.1) (fun i back => Q.act back i.1 i.2) (fun out back => by
      rw [← hQ, Q.act_comp, Matrix.trace, Fintype.sum_prod_type]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Matrix.diag_apply, Matrix.mul_apply]
      exact Finset.sum_congr rfl fun j _ => mul_comm _ _)
  simpa using this

end Web

/-! ## Two records side by side -/

section SideBySide

variable {C : Type*} [Ring C] [Algebra ℝ C] [StarRing C] [StarModule ℝ C]
variable {S : C →ₗ[ℝ] ℝ} {A B : StarSubalgebra ℝ C}

/-- **Why complex numbers: the cut between two records has size two.** Put two whole records side by side, with nothing
passing between them. To someone who only reads them, nothing is shared: the table has size one (`indep`). To someone who
follows loops through both, one more number crosses, and no more. The cut has size two over the real numbers, and that is
one complex number. -/
theorem Joint.cut [FiniteDimensional ℝ C] (H : Joint S A B) (hA : NonClassical A) (hB : NonClassical B)
    (hUA : Undivided A) (hUB : Undivided B) :
    Through 2 (fun (a : A) (b : B) => S ((a : C) * b)) ∧ ¬ Through 1 fun (a : A) (b : B) => S ((a : C) * b) := by
  obtain ⟨J, JA, JB, JJ, sJ, -, -, rule, -⟩ := H.tensor_rule hA hB hUA hUB
  have one_ne : (1 : C) ≠ 0 := fun h => by
    obtain ⟨a, -, b, -, -, -, hab⟩ := hA
    exact hab (by rw [← one_mul (a * b), ← one_mul (b * a), h, zero_mul, zero_mul])
  have S1 : S 1 ≠ 0 := by
    have := H.pos 1 one_ne
    rw [star_one, one_mul] at this
    exact this.ne'
  constructor
  · refine ⟨fun a => ![S a / S 1, -S (J * a) / S 1], fun i b => ![S b, S (J * b)] i, fun a b => ?_⟩
    have := (rule a a.2 b b.2).1
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one]
    field_simp
    linear_combination this
  · intro h
    have SJ : S J = 0 := by
      have := H.echo J
      rw [sJ, map_neg] at this
      linarith
    have zero := through_iff_windows.mp h ![1, ⟨J, JA⟩] ![1, ⟨J, JB⟩]
    rw [Matrix.det_fin_two] at zero
    simp only [window, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one, OneMemClass.coe_one, one_mul,
      mul_one, JJ, SJ, map_neg] at zero
    have : S 1 * S 1 = 0 := by linarith
    exact S1 (mul_self_eq_zero.mp this)

end SideBySide

/-! ## Prepare and read -/

section PrepareRead

variable {n : ℕ} {P R Λ : Type*} [Fintype Λ]

/-- A record of size `n` carries `n ^ 2` numbers from whoever prepares it to whoever reads it. -/
theorem record_cut (N : P → Matrix (Fin n) (Fin n) ℂ) (M : R → Matrix (Fin n) (Fin n) ℂ) :
    Through (n ^ 2) fun x y => trace (M y * N x) := by
  have := Through.of_fintype (ι := Fin n × Fin n) (T := fun x y => trace (M y * N x))
    (fun x i => N x i.2 i.1) (fun i y => M y i.1 i.2) (fun x y => by
      rw [Matrix.trace, Fintype.sum_prod_type]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Matrix.diag_apply, Matrix.mul_apply]
      exact Finset.sum_congr rfl fun j _ => mul_comm _ _)
  simpa [pow_two] using this

/-- **A private secret never shows.** If only whoever prepares knows the secret, or only whoever reads, the cut is as
small as if there were no secret. This is `secret_of_preparations` and `secret_of_readings`, seen from the third face
to the first. -/
theorem private_secret_cut (w : Λ → ℂ) (N : P → Λ → Matrix (Fin n) (Fin n) ℂ) (M : R → Matrix (Fin n) (Fin n) ℂ)
    (N' : P → Matrix (Fin n) (Fin n) ℂ) (M' : R → Λ → Matrix (Fin n) (Fin n) ℂ) :
    Through (n ^ 2) (fun y x => ∑ l, w l * trace (M y * N x l)) ∧
      Through (n ^ 2) (fun y x => ∑ l, w l * trace (M' y l * N' x)) :=
  ⟨through_of_windows fun r c => secret_of_preparations w (fun i => N (c i)) fun i => M (r i),
    through_of_windows fun r c => secret_of_readings w (fun i => N' (c i)) fun i => M' (r i)⟩

/-- **A shared secret shows in the size.** If both halves know which of the cases it is, the cut can be as many times
larger as there are cases, and a larger cut does occur. -/
theorem shared_secret_cut (w : Λ → ℂ) (N : P → Λ → Matrix (Fin n) (Fin n) ℂ) (M : R → Λ → Matrix (Fin n) (Fin n) ℂ) :
    Through (Fintype.card Λ * n ^ 2) (fun y x => ∑ l, w l * trace (M y l * N x l)) ∧
      ∃ (w : Fin 2 → ℂ) (N M : Fin 2 → Fin 2 → Matrix (Fin 1) (Fin 1) ℂ),
        ¬ Through 1 fun y x => ∑ l, w l * trace (M y l * N x l) := by
  refine ⟨through_of_windows fun r c => secret_size w (fun i => N (c i)) fun i => M (r i), ?_⟩
  obtain ⟨w, N, M, h⟩ := shared_secret_shows
  exact ⟨w, N, M, fun hT => h (through_iff_windows.mp hT (fun i => i) fun i => i)⟩

end PrepareRead

/-! ## One run after another -/

section Runs

variable {S C' Past Now : Type*} [Fintype S] [Fintype Past]

/-- **What is handed on from run to run.** Put the circuits that can come before on one side and the circuits that can
come now on the other. If the run before hands on one of finitely many things, that number is the size of the cut. So
the size of a memory can be counted without knowing what carries it. -/
theorem past_cut (w : S → ℝ) (q : C' → Past → ℝ) (f : Now → S → Past → ℝ) :
    Through (Fintype.card Past) fun (before : C') (now : Now) => seenAfter w (fun c _ x => q c x) (f now) before :=
  Through.of_fintype (fun c x => q c x) (fun x now => chosenPast w (f now) x) fun c now => by
    simp only [seenAfter, chosenPast, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun x _ => Finset.sum_congr rfl fun s _ => by ring

/-- If all that is handed on is the last answer, the size is two. -/
theorem last_answer_cut (w : S → ℝ) (p : C' → ℝ) (f : Now → S → Fin 2 → ℝ) :
    Through 2 fun (before : C') (now : Now) => seenAfter w (endsIn fun c _ => p c) (f now) before := by
  have := past_cut w (fun (c : C') (x : Fin 2) => if x = 1 then p c else 1 - p c) f
  rw [Fintype.card_fin] at this
  exact this

end Runs

/-! ## A ladder of differences -/

section Scale

/-- If every loop of differences closes, only two numbers cross: where you are, and that you are somewhere. -/
theorem scale_cut {Pl : Type*} [Nonempty Pl] (step : Pl → Pl → ℝ)
    (closes : ∀ x y z, step x y + step y z + step z x = 0) : Through 2 step := by
  obtain ⟨place, h⟩ := (closes_iff_scale step).mp closes
  exact ⟨fun x => ![1, -place x], fun i y => ![place y, 1] i, fun x y => by
    rw [h]; simp [Fin.sum_univ_two]; ring⟩

end Scale

/-! ## Living networks, groups and echoes -/

section Networks

/-- **No feeding loop, no edge.** In a network where every part fades by itself and no loop feeds itself, the loop count
is never zero at the edge: nothing can come back as it went, and nothing runs away. -/
theorem no_feeding_loop_no_edge {n : ℕ} (J : Matrix (Fin n) (Fin n) ℝ) (fades : ∀ i, J i i < 0)
    (h : ∀ σ : Equiv.Perm (Fin n), σ.IsCycle → loop J σ ≤ 0) :
    (loopPoly ((1 + J).map Complex.ofReal)).eval (-1) ≠ 0 := by
  have pos := covers_pos J fades h
  have e := count_at ((1 + J).map Complex.ofReal) 1
  rw [one_smul] at e
  rw [e]
  have : (1 - (1 + J).map Complex.ofReal : Matrix (Fin n) (Fin n) ℂ) = (-J).map (Complex.ofRealHom) := by
    ext i j
    by_cases hij : i = j <;> simp [hij]
  rw [this, ← RingHom.mapMatrix_apply, ← RingHom.map_det]
  simpa using pos.ne'

/-- **What a closed group keeps for ever is an edge.** A group that only listens to itself, every voice counting the
same, keeps its average through any number of rounds. That is a loop in which something comes back as it went. -/
theorem agreement_is_an_edge {n : ℕ} [NeZero n] (listen : Matrix (Fin n) (Fin n) ℝ)
    (equal : ∀ j, ∑ i, listen i j = 1) :
    (∀ (view : Fin n → ℝ) (k : ℕ), ∑ i, ((listen.mulVec)^[k] view) i = ∑ i, view i) ∧
      (loopPoly (listen.map Complex.ofReal)).eval (-1) = 0 := by
  refine ⟨agreement_keeps_the_average listen equal, ?_⟩
  have e := count_at (listen.map Complex.ofReal) 1
  rw [one_smul] at e
  rw [e]
  refine Matrix.exists_vecMul_eq_zero_iff.mp ⟨fun _ => 1, fun h => one_ne_zero (congrFun h 0), ?_⟩
  funext j
  have := congrArg Complex.ofReal (equal j)
  rw [Complex.ofReal_sum, Complex.ofReal_one] at this
  simp [Matrix.vecMul, dotProduct, Matrix.one_apply, Finset.sum_sub_distrib, this]

/-- **An echo is an edge.** A view that takes in a share `a` of the world each round sits on the edge exactly when it
takes in nothing. -/
theorem echo_is_an_edge (a : ℝ) :
    (loopPoly !![((1 - a : ℝ) : ℂ)]).eval (-1) = 0 ↔ ∀ world x : ℝ, round a world x = x := by
  have e := count_at !![((1 - a : ℝ) : ℂ)] 1
  rw [one_smul] at e
  rw [e]
  have : (1 - !![((1 - a : ℝ) : ℂ)] : Matrix (Fin 1) (Fin 1) ℂ).det = a := by simp
  rw [this, Complex.ofReal_eq_zero]
  constructor
  · rintro rfl world x; simp [round]
  · intro h
    have := h 1 0
    simpa [round] using this

/-- **One world, from any start.** As soon as something of the world comes in every round, there is one view that stays,
and every start leads to it. -/
theorem world_is_the_one_view {a : ℝ} (h0 : 0 < a) (h1 : a ≤ 1) (world : ℝ) :
    ∃! x : ℝ, round a world x = x ∧
      ∀ start, Filter.Tendsto (fun k => (round a world)^[k] start) Filter.atTop (nhds x) := by
  have ha : (0 : ℝ) ≤ 1 - a := by linarith
  have hK : ContractingWith (Real.toNNReal (1 - a)) (round a world) := by
    refine ⟨?_, LipschitzWith.of_dist_le_mul fun x y => ?_⟩
    · rw [← NNReal.coe_lt_coe, Real.coe_toNNReal _ ha, NNReal.coe_one]; linarith
    · have e : round a world x - round a world y = (1 - a) * (x - y) := by simp [round]; ring
      rw [Real.dist_eq, Real.dist_eq, e, abs_mul, abs_of_nonneg ha, Real.coe_toNNReal _ ha]
  exact one_view hK

end Networks

/-! ## Polls -/

section Polls

variable {n r : ℕ} {P Q : Fin r → Matrix (Fin n) (Fin n) ℂ}

/-- Ask two questions, then two more: what crosses the moment between is no more than the record. -/
theorem poll_cut (P Q : Fin r → Matrix (Fin n) (Fin n) ℂ) :
    Through (n ^ 2) fun (first last : Fin r × Fin r) => trace (P last.1 * Q last.2 * (P first.1 * Q first.2)) :=
  record_cut (fun x : Fin r × Fin r => P x.1 * Q x.2) fun y : Fin r × Fin r => P y.1 * Q y.2

/-- **The balance of two polls**, for any two questions with two answers each: people who give the same answer twice keep
their total, whichever question comes first. -/
theorem poll_balance {P Q : Fin 2 → Matrix (Fin n) (Fin n) ℂ} (hP : Question P) (hQ : Question Q) :
    P 0 * Q 0 * P 0 + P 1 * Q 1 * P 1 = Q 0 * P 0 * Q 0 + Q 1 * P 1 * Q 1 := by
  have p1 : P 1 = 1 - P 0 := by rw [← hP.whole, Fin.sum_univ_two]; abel
  have q1 : Q 1 = 1 - Q 0 := by rw [← hQ.whole, Fin.sum_univ_two]; abel
  rw [p1, q1]
  exact same_answers_balance (hP.own 0) (hQ.own 0)

/-- **Order or memory.** If a second question never undoes the first answer, then the order of the two cannot matter. -/
theorem poll_order_or_memory {P Q : Fin 2 → Matrix (Fin n) (Fin n) ℂ} (hP : Question P) (hQ : Question Q)
    (keeps : P 1 * Q 0 * P 0 = 0) : P 0 * Q 0 = Q 0 * P 0 := by
  have p1 : P 1 = 1 - P 0 := by rw [← hP.whole, Fin.sum_univ_two]; abel
  rw [p1] at keeps
  exact order_or_memory (hP.echo 0) (hQ.echo 0) keeps

end Polls

/-! ## A diary of checks -/

section Diaries

variable {E V : Type*} [DecidableEq V]

/-- The regions into which the hurt parts `B` join the checks. -/
def regions (a b : E → V) (B : Finset E) : Setoid V where
  r := Joined a b B
  iseqv := ⟨fun _ => Relation.ReflTransGen.refl, joined_symm a b, Relation.ReflTransGen.trans⟩

/-- One hurt part lights up its two ends. -/
theorem pattern_one (a b : E → V) (e : E) (v : V) :
    pattern a b {e} v = (if a e = v then 1 else 0) + (if b e = v then 1 else 0) := by
  simp [pattern]

/-- **What a diary can never see is a region.** A way of weighing the checks gives nothing in every possible round exactly
if it weighs all checks of one region the same. -/
theorem diary_illusion [Fintype V] (a b : E → V) (B : Finset E) (x : V → ZMod 2) :
    x ∈ illusions (fun (F : {F : Finset E // F ⊆ B}) v => pattern a b F.1 v) ↔
      ∀ u v, Joined a b B u v → x u = x v := by
  have ends : ∀ e, ∑ v, pattern a b {e} v * x v = x (a e) + x (b e) := fun e => by
    simp only [pattern_one, add_mul, Finset.sum_add_distrib, ite_mul, one_mul, zero_mul]
    simp
  have two : ∀ p q : ZMod 2, p + q = 0 ↔ p = q := by decide
  constructor
  · intro h u v huv
    induction huv with
    | refl => rfl
    | tail _ step ih =>
      obtain ⟨e, he, h1⟩ := step
      have h2 := (two _ _).mp ((ends e).symm.trans (h ⟨{e}, Finset.singleton_subset_iff.mpr he⟩))
      rcases h1 with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
      · exact ih.trans h2
      · exact ih.trans h2.symm
  · intro h F
    have hF : ∀ v, pattern a b F.1 v = ∑ e ∈ F.1, pattern a b {e} v := fun v => by
      simp only [pattern_one]; rfl
    simp only [hF, Finset.sum_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_eq_zero fun e he => ?_
    rw [ends e, two]
    exact h _ _ (Relation.ReflTransGen.single ⟨e, F.2 he, Or.inl ⟨rfl, rfl⟩⟩)

/-- **How much a diary holds.** However many rounds it keeps, a diary holds exactly as many separate facts as there are
checks, less one for every region. So its size alone counts the regions. -/
theorem diary_cut [Fintype V] (a b : E → V) (B : Finset E) (n : ℕ) :
    Through n (fun (F : {F : Finset E // F ⊆ B}) v => pattern a b F.1 v) ↔
      Fintype.card V ≤ n + Nat.card (Quotient (regions a b B)) := by
  classical
  let I := illusions (fun (F : {F : Finset E // F ⊆ B}) v => pattern a b F.1 v)
  let e : I ≃ₗ[ZMod 2] (Quotient (regions a b B) → ZMod 2) :=
    { toFun := fun x => Quotient.lift (s := regions a b B) x.1 ((diary_illusion a b B x.1).mp x.2)
      map_add' := fun x y => by funext q; induction q using Quotient.inductionOn; rfl
      map_smul' := fun c x => by funext q; induction q using Quotient.inductionOn; rfl
      invFun := fun y => ⟨fun v => y (Quotient.mk (regions a b B) v), (diary_illusion a b B _).mpr fun u v h =>
        congrArg y (Quotient.sound (s := regions a b B) h)⟩
      left_inv := fun x => Subtype.ext rfl
      right_inv := fun y => by funext q; induction q using Quotient.inductionOn; rfl }
  rw [seen_and_illusions, e.finrank_eq, Module.finrank_fintype_fun_eq_card, Nat.card_eq_fintype_card]

end Diaries

/-! ## What a memory is made of -/

section Memories

variable {K : Type*} [Field K] [DecidableEq K] {Ch : Type*} {n : ℕ}

/-- **A memory is made of what its checks cannot see.** Take the words that pass every check. They are the illusions of
the table of checks and places. So (1) the room in the memory and the size of the checks add up to the number of places,
and (2) the memory keeps its words `d` places apart exactly if no illusion is smaller than `d` places. What is a blind
spot to a watcher is a safe place to a secret. -/
theorem memory_cut (check : Ch → Fin n → K) (s d : ℕ) :
    (Through s check ↔ n ≤ s + Module.finrank K (illusions check)) ∧
      (Apart d (illusions check : Set (Fin n → K)) ↔ ∀ v ∈ illusions check, v ≠ 0 → d ≤ hammingNorm v) := by
  refine ⟨by simpa using seen_and_illusions s check, fun h v hv h0 => ?_, fun h x hx y hy hxy => ?_⟩
  · have := h v hv 0 (illusions check).zero_mem h0
    rwa [hammingDist_zero_right] at this
  · rw [hammingDist_eq_hammingNorm]
    exact h _ ((illusions check).add_mem ((illusions check).neg_mem hx) hy) fun h0 => hxy (neg_add_eq_zero.mp h0)

omit [Field K] in
/-- **Told where, or not.** If two words of a memory are `d` places apart and none are closer, then repair that is not
told where the damage is works for `t` places exactly if `2 t < d`, and repair that is told works for every `t < d`. -/
theorem half_is_the_edge {memory : Set (Fin n → K)} {d : ℕ} (h : Apart d memory) {x y : Fin n → K} (hx : x ∈ memory)
    (hy : y ∈ memory) (hxy : x ≠ y) (hd : hammingDist x y = d) :
    (∀ t, (∀ z, ∀ u ∈ memory, ∀ v ∈ memory, hammingDist u z ≤ t → hammingDist v z ≤ t → u = v) ↔ 2 * t < d) ∧
      ∀ damaged : Finset (Fin n), damaged.card < d → ∀ u ∈ memory, ∀ v ∈ memory,
        (∀ i ∉ damaged, u i = v i) → u = v := by
  refine ⟨fun t => ⟨fun works => ?_, fun ht z u hu v hv h1 h2 => unknown_places ht h hu hv h1 h2⟩,
    fun damaged hl u hu v hv same => known_places h damaged hl hu hv same⟩
  by_contra hlt
  obtain ⟨z, h1, h2⟩ := unknown_places_fail (t := t) x y (by omega)
  exact hxy (works z x hx y hy h1 h2)

end Memories

/-! ## What is judged from a record -/

section Judged

variable {K : Type*} [Field K] {Qn : Type*}

/-- **Whatever is judged from a record goes through it.** And if the record has fewer states than the world, two
different worlds are judged the same on every question. -/
theorem judged_cut {World Record : Type*} [Fintype Record] [Fintype World]
    (h : Fintype.card Record < Fintype.card World) (see : World → Record) (judge : Record → Qn → K) :
    Through (Fintype.card Record) (fun w q => judge (see w) q) ∧
      ∃ a b, a ≠ b ∧ ∀ q, judge (see a) q = judge (see b) q := by
  classical
  refine ⟨Through.of_fintype (fun w r => if see w = r then 1 else 0) judge fun w q => by simp, ?_⟩
  obtain ⟨a, b, hab, e⟩ := blind_spot h see
  exact ⟨a, b, hab, fun q => by rw [e]⟩

/-- **No full self-portrait.** Whoever judges a whole from a portrait kept in one of its parts goes through that part,
and takes two different wholes for the same. -/
theorem portrait_cut {Self Rest : Type*} [Fintype Self] [Fintype Rest] [Nonempty Self] (h : 1 < Fintype.card Rest)
    (portrait : Self × Rest → Self) (judge : Self → Qn → K) :
    Through (Fintype.card Self) (fun w q => judge (portrait w) q) ∧
      ∃ a b, a ≠ b ∧ ∀ q, judge (portrait a) q = judge (portrait b) q := by
  classical
  refine ⟨Through.of_fintype (fun w r => if portrait w = r then 1 else 0) judge fun w q => by simp, ?_⟩
  have := no_full_self_portrait h portrait
  rw [Function.Injective] at this
  push Not at this
  obtain ⟨a, b, e, hab⟩ := this
  exact ⟨a, b, hab, fun q => by rw [e]⟩

/-- **Two observers miss only what both miss.** -/
theorem two_observers {P P' Q : Type*} [Fintype Q] (T : P → Q → K) (S : P' → Q → K) :
    illusions (Sum.elim T S) = illusions T ⊓ illusions S := by
  ext v
  constructor
  · exact fun h => ⟨fun x => h (Sum.inl x), fun x => h (Sum.inr x)⟩
  · rintro ⟨h1, h2⟩ (x | x)
    · exact h1 x
    · exact h2 x

/-- **An illusion as two lots.** If a table of chances goes through a record of size `n`, then among any `n + 1` things
there are two choices by lot, with nothing in common, that nobody on the other side can tell apart. -/
theorem Through.two_lots {P Q : Type*} {n : ℕ} {T : P → Q → ℝ} (h : Through n T) (always : P)
    (sure : ∀ y, T always y = 1) (c : Fin (n + 1) → Q) :
    ∃ p q : Fin (n + 1) → ℝ, Mix p ∧ Mix q ∧ (∀ j, p j = 0 ∨ q j = 0) ∧
      ∀ x, ∑ j, T x (c j) * p j = ∑ j, T x (c j) * q j := by
  obtain ⟨a, b, h⟩ := h
  obtain ⟨p, q, hp, hq, apart, e⟩ := illusion_exists (Nat.lt_succ_self n)
    (Matrix.of fun i j => b i (c j)) (a always) (fun j => by simpa [h] using sure (c j))
  refine ⟨p, q, hp, hq, apart, fun x => ?_⟩
  have go : ∀ p : Fin (n + 1) → ℝ, ∑ j, T x (c j) * p j
      = ∑ i, a x i * ((Matrix.of fun i j => b i (c j) : Matrix (Fin n) (Fin (n + 1)) ℝ) *ᵥ p) i := fun p => by
    simp only [h, Finset.sum_mul, Matrix.mulVec, dotProduct, Matrix.of_apply, Finset.mul_sum]
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => mul_assoc _ _ _
  rw [go p, go q, e]

end Judged

end InsideKernel.Reconstruction
