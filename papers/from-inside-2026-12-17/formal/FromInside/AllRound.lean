import FromInside.SeeingAlike

/-!
# A body with three ways across

In an even web with one law at every place, the parts of a body go half a door along each way, turn round a little, and go the other half in the opposite order. Does the body's own wave keep its own time, whichever way it goes? And does light go alike in all directions, though the web has corners?
-/

open Matrix
open scoped ComplexOrder

namespace InsideKernel.AllRound

open SeeingAlike

/-! ## How a wave turns, for any number of ways across -/

section Turning

variable {A : Type*} [Ring A] [Algebra ℂ A]

/-- One half of the parts turns forward by `a`, the other half backward. `G` says which is which. To go along a way is of this kind, and so is to turn round at rest. -/
noncomputable def goes (G : A) (a : ℝ) : A := (Real.cos a : ℂ) • 1 + ((Real.sin a : ℂ) * Complex.I) • G

theorem goes_twice {G : A} (hG : G * G = 1) (a b : ℝ) : goes G a * goes G b = goes G (a + b) := by
  simp only [goes, add_mul, mul_add, smul_mul_assoc, mul_smul_comm, one_mul, mul_one, smul_smul, hG, Real.cos_add, Real.sin_add]
  push_cast
  have i2 : Complex.I * Complex.I = -1 := Complex.I_mul_I
  match_scalars
  · linear_combination (Complex.sin a * Complex.sin b) * i2
  · ring

theorem goes_nowhere (G : A) : goes G 0 = 1 := by simp [goes]

theorem goes_past {G V : A} (h : G * V = -(V * G)) (a : ℝ) : goes G a * V = V * goes G (-a) := by
  simp only [goes, add_mul, mul_add, smul_mul_assoc, mul_smul_comm, one_mul, mul_one, h, Real.cos_neg, Real.sin_neg]
  push_cast; match_scalars <;> ring

/-- A tick: half of each turn in order, and the other half in the opposite order. -/
noncomputable def tick : List (ℝ × A) → A
  | [] => 1
  | g :: l => goes g.2 (g.1 / 2) * tick l * goes g.2 (g.1 / 2)

/-- The product of all the cosines. -/
noncomputable def cosines : List (ℝ × A) → ℝ
  | [] => 1
  | g :: l => Real.cos g.1 * cosines l

/-- Each of them, done twice, does nothing. And any two of them do not go together: the order turns the sign. -/
structure Apart (l : List (ℝ × A)) : Prop where
  twice : ∀ g ∈ l, g.2 * g.2 = 1
  order : l.Pairwise fun g h => g.2 * h.2 = -(h.2 * g.2)

/-- **A tick is a turn by one amount,** however many ways there are. -/
theorem a_tick_is_one_turn (l : List (ℝ × A)) (h : Apart l) : ∃ V : A, tick l = (cosines l : ℂ) • 1 + Complex.I • V ∧ V * V = ((1 - cosines l ^ 2 : ℝ) : ℂ) • 1 ∧ ∀ G : A, (∀ g ∈ l, G * g.2 = -(g.2 * G)) → G * V = -(V * G) := by
  induction l with
  | nil => exact ⟨0, by simp [tick, cosines], by simp [cosines], fun G _ => by simp⟩
  | cons g l ih =>
    have pair := List.pairwise_cons.mp h.order
    obtain ⟨V, t, sq, anti⟩ := ih ⟨fun x hx => h.twice x (List.mem_cons_of_mem _ hx), pair.2⟩
    have gg := h.twice g List.mem_cons_self
    have gV := anti g.2 pair.1
    have past : goes g.2 (g.1 / 2) * V * goes g.2 (g.1 / 2) = V := by rw [goes_past gV, mul_assoc, goes_twice gg, neg_add_cancel, goes_nowhere, mul_one]
    have whole : goes g.2 (g.1 / 2) * goes g.2 (g.1 / 2) = goes g.2 g.1 := by rw [goes_twice gg, add_halves]
    refine ⟨((cosines l : ℂ) * Real.sin g.1) • g.2 + V, ?_, ?_, fun G hG => ?_⟩
    · rw [tick, t, mul_add, add_mul, mul_smul_comm, mul_one, smul_mul_assoc, whole, mul_smul_comm, smul_mul_assoc, past, goes, cosines]
      push_cast; match_scalars <;> ring
    · rw [add_mul, mul_add, mul_add, smul_mul_smul_comm, gg, sq, smul_mul_assoc, mul_smul_comm, gV, cosines]
      have e := Real.sin_sq_add_cos_sq g.1
      have e' : ((Real.sin g.1 : ℂ)) ^ 2 + (Real.cos g.1 : ℂ) ^ 2 = 1 := by exact_mod_cast e
      push_cast at e' ⊢
      match_scalars
      · linear_combination (cosines l : ℂ) ^ 2 * e'
      · ring
    · rw [mul_add, add_mul, mul_smul_comm, smul_mul_assoc, hG g List.mem_cons_self, anti G fun x hx => hG x (List.mem_cons_of_mem _ hx), smul_neg, neg_add]

end Turning

section Waves

variable {n : Type*} [Fintype n] [DecidableEq n]

/-- **How its wave turns.** If a wave comes back as itself after a tick, turned by `w`, then `cos w` is the product of all the cosines. Nobody sees in it which of them belong to a way across, and which to the turn at rest. -/
theorem how_a_wave_turns {l : List (ℝ × Matrix n n ℂ)} (h : Apart l) {ψ : n → ℂ} (nz : ψ ≠ 0) {w : ℝ} (hw : tick l *ᵥ ψ = Complex.exp (w * Complex.I) • ψ) : Real.cos w = cosines l := by
  obtain ⟨V, t, sq, -⟩ := a_tick_is_one_turn l h
  set z := Complex.exp (w * Complex.I) with hz
  set c : ℂ := (cosines l : ℂ) with hc
  have one : Complex.I • (V *ᵥ ψ) = (z - c) • ψ := by
    rw [t, add_mulVec, smul_mulVec, smul_mulVec, one_mulVec] at hw
    rw [sub_smul, ← hw, add_sub_cancel_left]
  have two : (z - c) • (z - c) • ψ = -((1 - c ^ 2) • ψ) := by
    have sq' : V *ᵥ (V *ᵥ ψ) = (1 - c ^ 2) • ψ := by rw [mulVec_mulVec, sq, smul_mulVec, one_mulVec]; push_cast; rfl
    rw [← one, smul_comm (z - c) Complex.I, ← mulVec_smul, ← one, mulVec_smul, smul_smul, Complex.I_mul_I, sq', neg_one_smul]
  obtain ⟨i, hi⟩ := Function.ne_iff.mp nz
  have three : (z - c) * ((z - c) * ψ i) = -((1 - c ^ 2) * ψ i) := by simpa using congrFun two i
  have four : z ^ 2 - 2 * c * z + 1 = 0 := by
    have : (z ^ 2 - 2 * c * z + 1) * ψ i = 0 := by linear_combination three
    exact (mul_eq_zero.mp this).resolve_right hi
  have inv : z * Complex.exp (-(w * Complex.I)) = 1 := by rw [hz, ← Complex.exp_add, add_neg_cancel, Complex.exp_zero]
  have cosw : z + Complex.exp (-(w * Complex.I)) = 2 * Complex.cos w := by rw [Complex.two_cos, neg_mul]
  have five : Complex.cos w = c := by
    have : z * (2 * (Complex.cos w - c)) = 0 := by linear_combination four - z * cosw + inv
    have z0 : z ≠ 0 := Complex.exp_ne_zero _
    have := (mul_eq_zero.mp this).resolve_left z0
    linear_combination this / 2
  rw [← Complex.ofReal_cos, hc] at five
  exact Complex.ofReal_inj.mp five

/-- And there is such a wave, turning the one way or the other. -/
theorem there_is_such_a_wave [Nonempty n] {l : List (ℝ × Matrix n n ℂ)} (h : Apart l) {w : ℝ} (hw : Real.cos w = cosines l) :
    ∃ ψ : n → ℂ, ψ ≠ 0 ∧ (tick l *ᵥ ψ = Complex.exp (w * Complex.I) • ψ ∨ tick l *ᵥ ψ = Complex.exp (-(w * Complex.I)) • ψ) := by
  obtain ⟨V, t, sq, -⟩ := a_tick_is_one_turn l h
  have ez : Complex.exp (w * Complex.I) = cosines l + Complex.sin w * Complex.I := by rw [Complex.exp_mul_I, ← hw, Complex.ofReal_cos]
  have ey : Complex.exp (-(w * Complex.I)) = cosines l - Complex.sin w * Complex.I := by rw [← neg_mul, Complex.exp_mul_I, Complex.cos_neg, Complex.sin_neg, ← hw, Complex.ofReal_cos]; ring
  have s2 : Complex.sin w ^ 2 = 1 - (cosines l : ℂ) ^ 2 := by rw [← hw, Complex.ofReal_cos]; linear_combination Complex.sin_sq_add_cos_sq (w : ℂ)
  have product : (tick l - Complex.exp (w * Complex.I) • 1) * (tick l - Complex.exp (-(w * Complex.I)) • 1) = 0 := by
    have a1 : tick l - Complex.exp (w * Complex.I) • 1 = Complex.I • (V - Complex.sin w • 1) := by rw [t, ez]; match_scalars <;> ring
    have a2 : tick l - Complex.exp (-(w * Complex.I)) • 1 = Complex.I • (V + Complex.sin w • 1) := by rw [t, ey]; match_scalars <;> ring
    have e : (V - Complex.sin w • 1) * (V + Complex.sin w • 1) = 0 := by
      rw [sub_mul, mul_add, mul_add, sq, mul_smul_comm, mul_one, smul_mul_assoc, one_mul, smul_mul_smul_comm, mul_one]
      push_cast; match_scalars <;> first | linear_combination -s2 | ring
    rw [a1, a2, smul_mul_smul_comm, e, smul_zero]
  by_cases z : (tick l - Complex.exp (-(w * Complex.I)) • 1) *ᵥ (fun _ => 1) = 0
  · refine ⟨fun _ => 1, fun e => by simpa using congrFun e (Classical.arbitrary n), Or.inr ?_⟩
    rwa [sub_mulVec, smul_mulVec, one_mulVec, sub_eq_zero] at z
  · refine ⟨_, z, Or.inl ?_⟩
    have : (tick l - Complex.exp (w * Complex.I) • 1) *ᵥ ((tick l - Complex.exp (-(w * Complex.I)) • 1) *ᵥ (fun _ => 1)) = 0 := by rw [mulVec_mulVec, product, zero_mulVec]
    rwa [sub_mulVec, smul_mulVec, one_mulVec, sub_eq_zero] at this

end Waves

/-! ## Three ways, and a turn at rest -/

section Four

/-- The three ways of a smallest record. -/
def ways : Fin 3 → Matrix (Fin 2) (Fin 2) ℂ := ![!![0, 1; 1, 0], !![0, -Complex.I; Complex.I, 0], !![1, 0; 0, -1]]

theorem ways_twice (i : Fin 3) : ways i * ways i = 1 := by
  fin_cases i <;> (ext a b; fin_cases a <;> fin_cases b <;> simp [ways, Matrix.mul_apply, Fin.sum_univ_two])

theorem ways_apart {i j : Fin 3} (h : i ≠ j) : ways i * ways j = -(ways j * ways i) := by
  fin_cases i <;> fin_cases j <;> first | exact absurd rfl h | (ext a b; fin_cases a <;> fin_cases b <;> simp [ways, Matrix.mul_apply, Fin.sum_univ_two])

/-- **A smallest record has no room for a turn at rest.** Its three ways use up all it has: nothing but nothing goes apart from all three. So what is a smallest record and no more is always on its way, like light. -/
theorem no_room_for_rest {G : Matrix (Fin 2) (Fin 2) ℂ} (h : ∀ i, G * ways i = -(ways i * G)) : G = 0 := by
  have x := h 0; have z := h 2
  have x00 := congrFun (congrFun x 0) 0; have x01 := congrFun (congrFun x 0) 1; have x10 := congrFun (congrFun x 1) 0
  have z00 := congrFun (congrFun z 0) 0; have z11 := congrFun (congrFun z 1) 1
  have y := h 1
  have y00 := congrFun (congrFun y 0) 0
  simp [ways, Matrix.mul_apply, Matrix.vecMul, dotProduct, Fin.sum_univ_two] at x00 x01 x10 z00 z11 y00
  have g00 : G 0 0 = 0 := by linear_combination z00 / 2
  have g11 : G 1 1 = 0 := by linear_combination -z11 / 2
  have y' : G 0 1 = G 1 0 := by
    have : Complex.I * (G 0 1 - G 1 0) = 0 := by linear_combination y00
    exact sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_left Complex.I_ne_zero)
  have g01 : G 0 1 = 0 := by linear_combination (x00 + y') / 2
  ext a b; fin_cases a <;> fin_cases b
  exacts [g00, g01, y' ▸ g01, g11]

/-- A body has two halves. Where the one goes forward, its mirror half goes backward. -/
def way (i : Fin 3) : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℂ := fromBlocks (ways i) 0 0 (-ways i)

/-- At rest the two halves turn into each other. -/
def rest : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℂ := fromBlocks 0 1 1 0

/-- What a body does in a tick. -/
def body (m : ℝ) (k : Fin 3 → ℝ) : List (ℝ × Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℂ) := [(k 0, way 0), (k 1, way 1), (k 2, way 2), (m, rest)]

/-- **Two halves have room for it.** -/
theorem two_halves_have_room (m : ℝ) (k : Fin 3 → ℝ) : Apart (body m k) := by
  have w2 : ∀ i, way i * way i = 1 := fun i => by rw [way, fromBlocks_multiply]; simp [ways_twice]
  have r2 : rest * rest = 1 := by rw [rest, fromBlocks_multiply]; simp
  have ww : ∀ {i j}, i ≠ j → way i * way j = -(way j * way i) := fun h => by
    rw [way, way, fromBlocks_multiply, fromBlocks_multiply, fromBlocks_neg]; simp [ways_apart h]
  have wr : ∀ i, way i * rest = -(rest * way i) := fun i => by rw [way, rest, fromBlocks_multiply, fromBlocks_multiply, fromBlocks_neg]; simp
  constructor
  · intro g hg
    simp only [body, List.mem_cons, List.not_mem_nil, or_false] at hg
    rcases hg with rfl | rfl | rfl | rfl
    exacts [w2 0, w2 1, w2 2, r2]
  · simp only [body, List.pairwise_cons, List.mem_cons, List.not_mem_nil, or_false, forall_eq_or_imp, forall_eq, false_imp_iff, implies_true, List.Pairwise.nil, and_true]
    exact ⟨⟨ww (by decide), ww (by decide), wr 0⟩, ⟨ww (by decide), wr 1⟩, wr 2⟩

end Four

/-! ## The clock of a body, and the speed of light -/

section Clock

theorem one_add_tan_sq {x : ℝ} (hx : Real.cos x ≠ 0) : 1 + Real.tan x ^ 2 = (Real.cos x ^ 2)⁻¹ := by
  rw [← Real.inv_one_add_tan_sq hx, inv_inv]

/-- A product of such factors is more than the sum, and not by much. -/
theorem cross_is_small {ι : Type*} (s : Finset ι) (t : ι → ℝ) (h : ∀ i, 0 ≤ t i) : 0 ≤ ∏ i ∈ s, (1 + t i) - 1 - ∑ i ∈ s, t i ∧ ∏ i ∈ s, (1 + t i) - 1 - ∑ i ∈ s, t i ≤ (∑ i ∈ s, t i) * (∏ i ∈ s, (1 + t i) - 1) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp
  | insert a s ha ih =>
    rw [Finset.prod_insert ha, Finset.sum_insert ha]
    have p0 : 0 ≤ ∑ i ∈ s, t i := Finset.sum_nonneg fun i _ => h i
    obtain ⟨h1, h2⟩ := ih
    generalize ∏ i ∈ s, (1 + t i) = P at *
    generalize ∑ i ∈ s, t i = p at *
    have t0 := h a
    generalize t a = x at *
    have P1 : 0 ≤ P - 1 := by linarith
    have a1 := mul_nonneg t0 P1
    have a2 := mul_nonneg p0 P1
    have a3 := mul_nonneg (add_nonneg t0 p0) (mul_nonneg t0 (by linarith : 0 ≤ P))
    constructor <;> nlinarith

theorem near_tan {x : ℝ} (h1 : -(Real.pi / 2) < x) (h2 : x < Real.pi / 2) : 0 ≤ Real.tan x ^ 2 - x * Real.tan x ∧ Real.tan x ^ 2 - x * Real.tan x ≤ (Real.tan x ^ 2) ^ 2 := by
  wlog x0 : 0 ≤ x generalizing x
  · have := this (x := -x) (by linarith) (by linarith) (by linarith)
    simpa [Real.tan_neg] using this
  have c0 : 0 < Real.cos x := Real.cos_pos_of_mem_Ioo ⟨h1, h2⟩
  have tx : x ≤ Real.tan x := Real.le_tan x0 h2
  have sx : Real.tan x * Real.cos x ≤ x := by rw [Real.tan_mul_cos c0.ne']; exact Real.sin_le x0
  have one := one_add_tan_sq c0.ne'
  have c1 := Real.cos_le_one x
  have less : 1 - Real.cos x ≤ Real.tan x ^ 2 := by
    have e : (1 + Real.tan x ^ 2) * Real.cos x ^ 2 = 1 := by rw [one, inv_mul_cancel₀ (pow_pos c0 2).ne']
    have c2 : Real.cos x ^ 2 ≤ 1 := by nlinarith
    nlinarith [mul_nonneg (sq_nonneg (Real.tan x)) (by linarith : 0 ≤ 1 - Real.cos x ^ 2)]
  have t0 : 0 ≤ Real.tan x := x0.trans tx
  have gap : Real.tan x - x ≤ Real.tan x * Real.tan x ^ 2 := by nlinarith [mul_le_mul_of_nonneg_left less t0]
  constructor
  · nlinarith
  · nlinarith [mul_le_mul_of_nonneg_left gap t0]

variable {ι : Type*} [Fintype ι]

/-- The turn in a tick, for a body that turns by `m` at rest and by `k i` from door to door along the way `i`. -/
noncomputable def turnOf (m : ℝ) (k : ι → ℝ) : ℝ := Real.arccos (Real.cos m * ∏ i, Real.cos (k i))

/-- Its speed along each way. -/
noncomputable def speedOf (m : ℝ) (k : ι → ℝ) (i : ι) : ℝ := Real.tan (k i) / Real.tan (turnOf m k)

/-- No single turn is as much as a quarter, and something does turn. -/
structure Gentle (m : ℝ) (k : ι → ℝ) : Prop where
  low : 0 ≤ m
  high : m < Real.pi / 2
  ways : ∀ i, -(Real.pi / 2) < k i ∧ k i < Real.pi / 2
  some : 0 < m ∨ ∃ i, k i ≠ 0

variable {m : ℝ} {k : ι → ℝ}

theorem Gentle.cos_pos (h : Gentle m k) : 0 < Real.cos m ∧ ∀ i, 0 < Real.cos (k i) :=
  ⟨Real.cos_pos_of_mem_Ioo ⟨by linarith [h.low, Real.pi_pos], h.high⟩, fun i => Real.cos_pos_of_mem_Ioo (h.ways i)⟩

theorem Gentle.cos_turn (h : Gentle m k) : Real.cos (turnOf m k) = Real.cos m * ∏ i, Real.cos (k i) := by
  obtain ⟨c0, ck⟩ := h.cos_pos
  have P0 : 0 < ∏ i, Real.cos (k i) := Finset.prod_pos fun i _ => ck i
  have P1 : ∏ i, Real.cos (k i) ≤ 1 :=
    (Finset.prod_induction (fun i => Real.cos (k i)) (fun x => 0 ≤ x ∧ x ≤ 1) (fun a b ha hb => ⟨mul_nonneg ha.1 hb.1, by nlinarith [ha.1, ha.2, hb.1, hb.2]⟩) ⟨zero_le_one, le_rfl⟩ fun i _ => ⟨(ck i).le, Real.cos_le_one _⟩).2
  exact Real.cos_arccos (by nlinarith [mul_pos c0 P0]) ((mul_le_mul (Real.cos_le_one m) P1 P0.le zero_le_one).trans_eq (one_mul 1))

theorem Gentle.tan_turn (h : Gentle m k) : 1 + Real.tan (turnOf m k) ^ 2 = (1 + Real.tan m ^ 2) * ∏ i, (1 + Real.tan (k i) ^ 2) := by
  obtain ⟨c0, ck⟩ := h.cos_pos
  have P0 : 0 < ∏ i, Real.cos (k i) := Finset.prod_pos fun i _ => ck i
  rw [one_add_tan_sq (by rw [h.cos_turn]; positivity), h.cos_turn, one_add_tan_sq c0.ne', Finset.prod_congr rfl fun i _ => one_add_tan_sq (ck i).ne', mul_pow, mul_inv, Finset.prod_inv_distrib, Finset.prod_pow]

/-- What is left over when all the single turns are taken away. -/
theorem Gentle.left_over (h : Gentle m k) : 0 ≤ Real.tan (turnOf m k) ^ 2 - Real.tan m ^ 2 - ∑ i, Real.tan (k i) ^ 2 ∧ Real.tan (turnOf m k) ^ 2 - Real.tan m ^ 2 - ∑ i, Real.tan (k i) ^ 2 ≤ (Real.tan (turnOf m k) ^ 2) ^ 2 := by
  obtain ⟨a, b⟩ := cross_is_small Finset.univ (fun i => Real.tan (k i) ^ 2) fun i => sq_nonneg _
  have p0 : 0 ≤ ∑ i, Real.tan (k i) ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have e := h.tan_turn
  have u0 := sq_nonneg (Real.tan m)
  generalize ∏ i, (1 + Real.tan (k i) ^ 2) = P at *
  generalize ∑ i, Real.tan (k i) ^ 2 = p at *
  generalize Real.tan m ^ 2 = u at *
  generalize Real.tan (turnOf m k) ^ 2 = t at *
  have P1 : 0 ≤ P - 1 := by linarith
  have te : t = (P - 1) + u * P := by linarith
  have t1 : P - 1 ≤ t := by nlinarith [mul_nonneg u0 (by linarith : 0 ≤ P)]
  have c0 : 0 ≤ t - u - p := by nlinarith [mul_nonneg u0 P1]
  refine ⟨c0, ?_⟩
  have s1 : t - u - p ≤ (p + u) * t := by nlinarith [mul_le_mul_of_nonneg_left t1 p0, mul_le_mul_of_nonneg_left t1 u0]
  have t0 : 0 ≤ t := P1.trans t1
  nlinarith [mul_le_mul_of_nonneg_right (by linarith : p + u ≤ t) t0]

theorem Gentle.turn_is (h : Gentle m k) : 0 ≤ turnOf m k ∧ turnOf m k < Real.pi / 2 ∧ 0 < Real.tan (turnOf m k) := by
  obtain ⟨c0, ck⟩ := h.cos_pos
  have P0 : 0 < ∏ i, Real.cos (k i) := Finset.prod_pos fun i _ => ck i
  have w0 : 0 ≤ turnOf m k := Real.arccos_nonneg _
  have w1 : turnOf m k < Real.pi / 2 := Real.arccos_lt_pi_div_two.mpr (by positivity)
  refine ⟨w0, w1, lt_of_le_of_ne (Real.tan_nonneg_of_nonneg_of_le_pi_div_two w0 w1.le) fun e => ?_⟩
  have l := h.left_over.1
  rw [← e] at l
  have p0 : 0 ≤ ∑ i, Real.tan (k i) ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  rcases h.some with m0 | ⟨i, hi⟩
  · nlinarith [pow_pos (Real.tan_pos_of_pos_of_lt_pi_div_two m0 h.high) 2]
  · have one : Real.tan (k i) ^ 2 ≤ ∑ i, Real.tan (k i) ^ 2 := Finset.single_le_sum (f := fun i => Real.tan (k i) ^ 2) (fun i _ => sq_nonneg _) (Finset.mem_univ i)
    have ne : Real.tan (k i) ≠ 0 := by
      rcases lt_or_gt_of_ne hi with lt | gt
      · exact (Real.tan_neg_of_neg_of_pi_div_two_lt lt (h.ways i).1).ne
      · exact (Real.tan_pos_of_pos_of_lt_pi_div_two gt (h.ways i).2).ne'
    nlinarith [sq_nonneg (Real.tan m), pow_pos (abs_pos.mpr ne) 2, sq_abs (Real.tan (k i))]

theorem one_turn_more {C x w : ℝ} (whole : Real.cos w = C * Real.cos x) (cx : 0 < Real.cos x) (cw : 0 < Real.cos w) (sw : 0 < Real.sin w) : HasDerivAt (fun y => Real.arccos (C * Real.cos y)) (Real.tan x / Real.tan w) x := by
  have root : √(1 - (C * Real.cos x) ^ 2) = Real.sin w := by
    rw [← whole, show 1 - Real.cos w ^ 2 = Real.sin w ^ 2 by linarith [Real.sin_sq_add_cos_sq w], Real.sqrt_sq sw.le]
  have lt : C * Real.cos x < 1 := by
    rw [← whole]
    have e := Real.sin_sq_add_cos_sq w
    have s := pow_pos sw 2
    by_contra hh; push Not at hh
    nlinarith
  have n1 : C * Real.cos x ≠ -1 := by rw [← whole]; linarith
  have d := HasDerivAt.comp (h := fun y => C * Real.cos y) (h₂ := Real.arccos) x (Real.hasDerivAt_arccos n1 lt.ne) ((Real.hasDerivAt_cos x).const_mul C)
  refine d.congr_deriv ?_
  have e : Real.tan x / Real.tan w = C * Real.sin x / Real.sin w := by
    rw [Real.tan_eq_sin_div_cos, Real.tan_eq_sin_div_cos, whole]
    have C0 : C ≠ 0 := fun h => by rw [h, zero_mul] at whole; exact cw.ne' whole
    have := cx.ne'
    field_simp
  rw [root, e]; ring

/-- The speed along a way is how the turn in a tick changes with the turn from door to door along it. -/
theorem speed_along_a_way [DecidableEq ι] (h : Gentle m k) (i : ι) : HasDerivAt (fun x => turnOf m (Function.update k i x)) (speedOf m k i) (k i) := by
  obtain ⟨w0, w1, t0⟩ := h.turn_is
  have form : ∀ x, Real.cos m * ∏ j, Real.cos (Function.update k i x j) = (Real.cos m * ∏ j ∈ Finset.univ.erase i, Real.cos (k j)) * Real.cos x := fun x => by
    rw [← Finset.mul_prod_erase _ _ (Finset.mem_univ i), Function.update_self, Finset.prod_congr rfl fun j hj => by rw [Function.update_of_ne (Finset.ne_of_mem_erase hj)]]; ring
  have whole : Real.cos (turnOf m k) = (Real.cos m * ∏ j ∈ Finset.univ.erase i, Real.cos (k j)) * Real.cos (k i) := by rw [h.cos_turn, ← form (k i), Function.update_eq_self]
  have cw : 0 < Real.cos (turnOf m k) := Real.cos_pos_of_mem_Ioo ⟨by linarith [Real.pi_pos], w1⟩
  have sw : 0 < Real.sin (turnOf m k) := by rw [← Real.tan_mul_cos cw.ne']; exact mul_pos t0 cw
  rw [show (fun x => turnOf m (Function.update k i x)) = fun x => Real.arccos ((Real.cos m * ∏ j ∈ Finset.univ.erase i, Real.cos (k j)) * Real.cos x) from funext fun x => congrArg Real.arccos (form x)]
  exact one_turn_more whole (h.cos_pos.2 i) cw sw
theorem Gentle.speeds (h : Gentle m k) : ∑ i, speedOf m k i ^ 2 = (∑ i, Real.tan (k i) ^ 2) / Real.tan (turnOf m k) ^ 2 := by
  rw [Finset.sum_div]; exact Finset.sum_congr rfl fun i _ => by rw [speedOf, div_pow]

/-- **No body goes as fast as light,** whichever way it goes. -/
theorem never_as_fast_as_light (h : Gentle m k) (hm : 0 < m) : ∑ i, speedOf m k i ^ 2 < 1 := by
  have t0 := pow_pos h.turn_is.2.2 2
  rw [h.speeds, div_lt_one t0]
  linarith [h.left_over.1, pow_pos (Real.tan_pos_of_pos_of_lt_pi_div_two hm h.high) 2]

/-- **Light goes nearly alike in all directions,** though the web has corners. What turns not at all at rest goes never faster than one door in a tick, and slower only by the square of what it turns in a tick. -/
theorem light_goes_nearly_alike (h : Gentle 0 k) : 1 - Real.tan (turnOf 0 k) ^ 2 ≤ ∑ i, speedOf 0 k i ^ 2 ∧ ∑ i, speedOf 0 k i ^ 2 ≤ 1 := by
  have t0 := pow_pos h.turn_is.2.2 2
  obtain ⟨a, b⟩ := h.left_over
  rw [Real.tan_zero] at a b
  rw [h.speeds]
  constructor
  · rw [le_div_iff₀ t0]; nlinarith
  · rw [div_le_one t0]; linarith

/-- **Its own clock goes slow as Einstein says, whichever way it goes.** Along its way its wave turns by `w` less all that it turns from door to door. At rest it turns by `m`. The two differ by the factor `√(1 - v ^ 2)`, up to twice the third power of `tan w`. It holds for any number of ways across. -/
theorem its_own_clock_goes_slow_all_round (h : Gentle m k) (hm : 0 < m) :
    |(turnOf m k - ∑ i, k i * speedOf m k i) - m * √(1 - ∑ i, speedOf m k i ^ 2)| ≤ 2 * Real.tan (turnOf m k) ^ 3 := by
  obtain ⟨w0, w1, t0⟩ := h.turn_is
  obtain ⟨c0, c1⟩ := h.left_over
  have less := never_as_fast_as_light h hm
  obtain ⟨a1, a2⟩ := near_tan (by linarith [Real.pi_pos] : -(Real.pi / 2) < turnOf m k) w1
  obtain ⟨b1, b2⟩ := near_tan (by linarith [Real.pi_pos] : -(Real.pi / 2) < m) h.high
  have tm : m ≤ Real.tan m := Real.le_tan hm.le h.high
  have s1 : ∑ i, k i * Real.tan (k i) ≤ ∑ i, Real.tan (k i) ^ 2 := Finset.sum_le_sum fun i _ => by linarith [(near_tan (h.ways i).1 (h.ways i).2).1]
  have s2 : ∑ i, Real.tan (k i) ^ 2 - ∑ i, k i * Real.tan (k i) ≤ (∑ i, Real.tan (k i) ^ 2) ^ 2 := by
    rw [← Finset.sum_sub_distrib]
    exact (Finset.sum_le_sum fun i _ => (near_tan (h.ways i).1 (h.ways i).2).2).trans (Finset.sum_sq_le_sq_sum_of_nonneg fun i _ => sq_nonneg _)
  have p0 : 0 ≤ ∑ i, Real.tan (k i) ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
  have sumv : (∑ i, k i * speedOf m k i) * Real.tan (turnOf m k) = ∑ i, k i * Real.tan (k i) := by
    rw [Finset.sum_mul]; exact Finset.sum_congr rfl fun i _ => by rw [speedOf]; field_simp
  have root : √(1 - ∑ i, speedOf m k i ^ 2) * Real.tan (turnOf m k) = √(Real.tan (turnOf m k) ^ 2 - ∑ i, Real.tan (k i) ^ 2) := by
    rw [show Real.tan (turnOf m k) ^ 2 - ∑ i, Real.tan (k i) ^ 2 = (1 - ∑ i, speedOf m k i ^ 2) * Real.tan (turnOf m k) ^ 2 by rw [h.speeds]; field_simp, Real.sqrt_mul (by linarith), Real.sqrt_sq t0.le]
  set T := Real.tan (turnOf m k)
  set w := turnOf m k
  set p := ∑ i, Real.tan (k i) ^ 2
  set q := ∑ i, k i * Real.tan (k i)
  set R := √(T ^ 2 - p) with hR
  have R2 : R ^ 2 = T ^ 2 - p := Real.sq_sqrt (by nlinarith [sq_nonneg (Real.tan m)])
  have Rm : Real.tan m ≤ R := Real.le_sqrt_of_sq_le (by linarith)
  have d0 : 0 ≤ m * R - m * Real.tan m := by nlinarith
  have d1 : m * R - m * Real.tan m ≤ T ^ 2 - Real.tan m ^ 2 - p := by
    have : (R - Real.tan m) * m ≤ (R - Real.tan m) * (R + Real.tan m) := mul_le_mul_of_nonneg_left (by linarith) (by linarith)
    nlinarith
  have sq : (Real.tan m ^ 2) ^ 2 + p ^ 2 ≤ (T ^ 2) ^ 2 := by
    have u0 := sq_nonneg (Real.tan m)
    have : (Real.tan m ^ 2 + p) ^ 2 ≤ (T ^ 2) ^ 2 := pow_le_pow_left₀ (by linarith) (by linarith) 2
    nlinarith [mul_nonneg u0 p0]
  have all : ((w - ∑ i, k i * speedOf m k i) - m * √(1 - ∑ i, speedOf m k i ^ 2)) * T = w * T - q - m * R := by rw [← sumv, ← root]; ring
  have top : |w * T - q - m * R| ≤ 2 * (T ^ 2) ^ 2 := by rw [abs_le]; constructor <;> linarith
  rw [← all, abs_mul, abs_of_pos t0] at top
  refine le_of_mul_le_mul_right (top.trans_eq ?_) t0
  ring

end Clock

/-! ## Two bodies, and the twins -/

section Two

open Meetings Larger

theorem one_way_across (m k : ℝ) : turnOf m (fun _ : Unit => k) = turn m k := by simp [turnOf, turn]

/-- What a body does in a tick turns its wave by just this much. -/
theorem the_turn_of_a_body {m : ℝ} {k : Fin 3 → ℝ} (h : Gentle m k) : Real.cos (turnOf m k) = cosines (body m k) := by
  rw [h.cos_turn, Fin.prod_univ_three]; simp only [body, cosines]; ring

/-- The moment that a body reaches in `T` ticks, parting from here. -/
noncomputable def moment (m : ℝ) (k : Fin 3 → ℝ) (T : ℝ) : Matrix (Fin 2) (Fin 2) ℂ := event T (T * speedOf m k 0) (T * speedOf m k 1) (T * speedOf m k 2)

/-- How much its wave turns along its own way in `T` ticks. That is its own count. -/
noncomputable def count (m : ℝ) (k : Fin 3 → ℝ) (T : ℝ) : ℝ := T * (turnOf m k - ∑ i, k i * speedOf m k i)

theorem moment_size (m : ℝ) (k : Fin 3 → ℝ) (T : ℝ) : (moment m k T).det.re = T ^ 2 * (1 - ∑ i, speedOf m k i ^ 2) := by
  rw [moment, det_event, Complex.ofReal_re, Fin.sum_univ_three]; ring

theorem a_moment_is_a_step {m : ℝ} {k : Fin 3 → ℝ} (h : Gentle m k) (hm : 0 < m) {T : ℝ} (hT : 0 < T) : (moment m k T).PosDef := by
  have less := never_as_fast_as_light h hm
  rw [Fin.sum_univ_three] at less
  generalize hx : speedOf m k 0 = x at less
  generalize hy : speedOf m k 1 = y at less
  generalize hz : speedOf m k 2 = z at less
  have z1 := abs_lt.mp ((sq_lt_one_iff_abs_lt_one z).mp (by nlinarith [sq_nonneg x, sq_nonneg y]))
  have n : ‖((T * x : ℝ) : ℂ) - ((T * y : ℝ) : ℂ) * Complex.I‖ ^ 2 = (T * x) ^ 2 + (T * y) ^ 2 := by
    rw [← Complex.normSq_eq_norm_sq, show ((T * x : ℝ) : ℂ) - ((T * y : ℝ) : ℂ) * Complex.I = ((T * x : ℝ) : ℂ) + ((-(T * y) : ℝ) : ℂ) * Complex.I by push_cast; ring, Complex.normSq_add_mul_I]; ring
  have form : moment m k T = !![((T + T * z : ℝ) : ℂ), ((T * x : ℝ) : ℂ) - ((T * y : ℝ) : ℂ) * Complex.I; star (((T * x : ℝ) : ℂ) - ((T * y : ℝ) : ℂ) * Complex.I), ((T - T * z : ℝ) : ℂ)] := by
    rw [moment, hx, hy, hz, event]; ext i j; fin_cases i <;> fin_cases j <;> simp
  have semi : (moment m k T).PosSemidef := by
    rw [form, never_below_iff, n]
    refine ⟨by nlinarith, by nlinarith, ?_⟩
    have : 0 ≤ T ^ 2 * (1 - (x ^ 2 + y ^ 2 + z ^ 2)) := mul_nonneg (sq_nonneg T) (by linarith)
    nlinarith
  refine semi.posDef_iff_det_ne_zero.mpr fun e => ?_
  have := moment_size m k T
  rw [e, Complex.zero_re, Fin.sum_univ_three, hx, hy, hz] at this
  have : 0 < T ^ 2 * (1 - (x ^ 2 + y ^ 2 + z ^ 2)) := mul_pos (pow_pos hT 2) (by linarith)
  linarith

/-- **A body with three ways across keeps its own time.** Its wave is there. What it counts along its way is `m` times its own time, the root of the size of its moment, up to `2 * T * tan w ^ 3`. And how much light lets happen between the parting and that moment goes by the fourth power of the same own time. -/
theorem a_body_keeps_its_own_time {m : ℝ} {k : Fin 3 → ℝ} (h : Gentle m k) (hm : 0 < m) {T : ℝ} (hT : 0 < T) :
    (∃ ψ, ψ ≠ 0 ∧ (tick (body m k) *ᵥ ψ = Complex.exp (turnOf m k * Complex.I) • ψ ∨ tick (body m k) *ᵥ ψ = Complex.exp (-(turnOf m k * Complex.I)) • ψ)) ∧
    |count m k T - m * √(moment m k T).det.re| ≤ 2 * T * Real.tan (turnOf m k) ^ 3 ∧
    MeasureTheory.volume (lies (moment m k T)) = ENNReal.ofReal ((moment m k T).det.re ^ 2) * MeasureTheory.volume (lies 1) := by
  refine ⟨there_is_such_a_wave (two_halves_have_room m k) (the_turn_of_a_body h), ?_, how_much_happens_three_ways (a_moment_is_a_step h hm hT)⟩
  rw [moment_size, Real.sqrt_mul (sq_nonneg T), Real.sqrt_sq hT.le, count,
    show T * (turnOf m k - ∑ i, k i * speedOf m k i) - m * (T * √(1 - ∑ i, speedOf m k i ^ 2)) = T * ((turnOf m k - ∑ i, k i * speedOf m k i) - m * √(1 - ∑ i, speedOf m k i ^ 2)) by ring, abs_mul, abs_of_pos hT]
  exact (mul_le_mul_of_nonneg_left (its_own_clock_goes_slow_all_round h hm) hT.le).trans_eq (by ring)

/-- **How unlike two see each other.** Let the units of two bodies be any moments at all. Then what is the `c`th moment for the one is the `c * r`th for the other, where `r` is how much larger the one unit is than the other, in squares of own time. -/
theorem how_unlike {X Y : Matrix (Fin 2) (Fin 2) ℂ} (hX : X.PosDef) (hY : Y.PosDef) {c : ℝ} (hc : 0 < c) : ((c : ℂ) • Y - X).PosSemidef ↔ (((c * (Y.det.re / X.det.re) : ℝ) : ℂ) • X - Y).PosSemidef := by
  obtain ⟨a, u, w, ha, hu, hw, dX, dY, all⟩ := in_weights hX hY
  have r0 : 0 < Y.det.re / X.det.re := by rw [dX, dY, Complex.ofReal_re, Complex.ofReal_re]; positivity
  rw [(all c hc).1, (all _ (mul_pos hc r0)).2, dX, dY, Complex.ofReal_re, Complex.ofReal_re, show c * (u * w / a ^ 2) * a = c * u * w / a by field_simp, le_div_iff₀ ha, mul_comm w a]
  exact ⟨fun h => mul_le_mul_of_nonneg_right h hw.le, fun h => le_of_mul_le_mul_right h hw⟩

/-- **Two bodies of one kind see each other alike, nearly.** They go anyhow, with three ways across. Each takes as its unit the moment when its own wave has turned by as much as the other's has in the other's unit. Then news takes `c` units the one way exactly if it takes `c * (b / a) ^ 2` the other way, and the own times `a` and `b` of the two units hardly differ. -/
theorem two_bodies_nearly_alike {m : ℝ} {k l : Fin 3 → ℝ} (hk : Gentle m k) (hl : Gentle m l) (hm : 0 < m) {T U : ℝ} (hT : 0 < T) (hU : 0 < U) (same : count m k T = count m l U) :
    ∃ a b, 0 < a ∧ 0 < b ∧ m * |a - b| ≤ 2 * T * Real.tan (turnOf m k) ^ 3 + 2 * U * Real.tan (turnOf m l) ^ 3 ∧
      ∀ c : ℝ, 0 < c → (((c : ℂ) • moment m l U - moment m k T).PosSemidef ↔ (((c * (b / a) ^ 2 : ℝ) : ℂ) • moment m k T - moment m l U).PosSemidef) := by
  have pX := a_moment_is_a_step hk hm hT
  have pY := a_moment_is_a_step hl hm hU
  have dX := (Complex.pos_iff.mp pX.det_pos).1
  have dY := (Complex.pos_iff.mp pY.det_pos).1
  refine ⟨√(moment m k T).det.re, √(moment m l U).det.re, Real.sqrt_pos.mpr dX, Real.sqrt_pos.mpr dY, ?_, fun c hc => ?_⟩
  · have e1 := abs_le.mp (a_body_keeps_its_own_time hk hm hT).2.1
    have e2 := abs_le.mp (a_body_keeps_its_own_time hl hm hU).2.1
    rw [← abs_of_pos hm, ← abs_mul, abs_of_pos hm, mul_sub, abs_le]
    constructor <;> linarith [e1.1, e1.2, e2.1, e2.2]
  · rw [div_pow, Real.sq_sqrt dY.le, Real.sq_sqrt dX.le]; exact how_unlike pX pY hc

/-- **Whoever goes comes home younger by their wave, though one tick is shared by all.** Here the web is an even row, and everybody meets as many records as the wall clock shows. Along its way the wave of whoever goes turns by less in each tick than the wave of whoever stays. So if own time is what a wave counts, then twins do not tell that there is no shared tick. -/
theorem twins_do_not_refute_a_tick {m k : ℝ} (hm : 0 < m) (hm1 : m < Real.pi / 2) (hk : 0 < k) (hk1 : k ≤ Real.pi / 2) : turn m k - k * speed m k < m := by
  have sm : 0 < Real.sin m := Real.sin_pos_of_pos_of_lt_pi hm (by linarith)
  have cm : 0 < Real.cos m := Real.cos_pos_of_mem_Ioo ⟨by linarith, hm1⟩
  have ds : ∀ x, HasDerivAt (speed m) (Real.cos m * Real.cos x * Real.sin m ^ 2 / Real.sin (turn m x) ^ 3) x := fun x => by
    have pos := sin_turn_pos sm x
    have top := (Real.hasDerivAt_sin x).const_mul (Real.cos m)
    have low := (speed_is_its_speed sm x).sin
    have d := top.div low pos.ne'
    refine HasDerivAt.congr_deriv (f := speed m) d ?_
    rw [cos_turn, speed]
    have e := sin_turn_sq m x
    field_simp
    linear_combination Real.cos x * e
  have df : ∀ x, HasDerivAt (fun x => turn m x - x * speed m x) (-(x * (Real.cos m * Real.cos x * Real.sin m ^ 2 / Real.sin (turn m x) ^ 3))) x := fun x =>
    ((speed_is_its_speed sm x).sub ((hasDerivAt_id x).mul (ds x))).congr_deriv (by simp only [id]; ring)
  have anti : StrictAntiOn (fun x => turn m x - x * speed m x) (Set.Icc 0 (Real.pi / 2)) := by
    refine strictAntiOn_of_deriv_neg (convex_Icc _ _) (fun x _ => (df x).continuousAt.continuousWithinAt) fun x hx => ?_
    rw [interior_Icc] at hx
    have cx : 0 < Real.cos x := Real.cos_pos_of_mem_Ioo ⟨by linarith [hx.1], hx.2⟩
    have x0 := hx.1
    have pos := sin_turn_pos sm x
    rw [(df x).deriv, neg_lt_zero]; positivity
  have start : turn m 0 = m := by rw [turn, Real.cos_zero, mul_one, Real.arccos_cos hm.le (by linarith)]
  have := anti ⟨le_rfl, by linarith⟩ ⟨hk.le, hk1⟩ hk
  simpa [start] using this
end Two

end InsideKernel.AllRound
