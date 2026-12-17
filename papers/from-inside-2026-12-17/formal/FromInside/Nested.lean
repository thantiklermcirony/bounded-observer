import FromInside.Mirrors
/-!
# One edge within another

The thought came from outside this library: an observer is a singularity within a singularity, and what comes of it may be a loop, like the strip of Moebius.

Take the words from inside. An observer has two edges. One is drawn close round them: what they cannot hold of themselves (`no_full_self_portrait`). One lies far out: what they cannot hear of. The first stands within the second. Each edge has its own clock.

1. `a_loop_iff_one_within_the_other`: let both clocks run at once, the outer one forwards and the inner one as it is read from outside, which is backwards. What comes of it is a loop that comes home exactly if one edge stands strictly within the other. If they share an end, one walks on for ever. If they cross, one settles.
2. `once_round_leaves_a_sign`: on that loop, after one round every place is home, but the sheet has become its own negative. Only after two rounds is it what it was. That is the strip of Moebius.
3. `from_the_middle_to_the_far_end`: the loop leads from the middle to what is infinitely far in half a round, and back to the middle from the other side in the other half.
4. `what_the_mirror_of_an_edge_shows`, `home_or_turned_over`, `the_looker_alone_stays`: what a looker meets in the mirror of an edge. There are two kinds of coming back and no third: home, or turned over.

That two such motions make a turn is old (it is the geometry of the circle, and of Moebius himself). That each place of the sky could be one with the place across was thought of by Schroedinger, and worked out by Parikh, Savonije and Verlinde (2002, hep-th/0209120).

**Not shown.** The theorems say which motions two clocks allow, not that anything runs round by itself. That records in three directions go along with the clock of a ball is known for light in what is empty, and not for heavy things. And no finite room has an exact edge (`no_exact_boost`), so there all this holds nearly.
-/
open Matrix Finset
open scoped ComplexConjugate

namespace InsideKernel.Nested

/-! ## Two edges -/

/-- **The clock of an edge with the ends `a` and `b`,** as a small sheet: which way places begin to move, for one unit of `2 π`. -/
noncomputable def dial (a b : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := (1 / (b - a)) • !![(a + b) / 2, -(a * b); 1, -((a + b) / 2)]

/-- The ends are where the clock stands still: there it only makes larger or smaller, at the same rate, and the two go against each other. -/
theorem the_ends_stay {a b : ℝ} (h : a < b) : dial a b *ᵥ ![b, 1] = (1 / 2 : ℝ) • ![b, 1] ∧ dial a b *ᵥ ![a, 1] = (-(1 / 2) : ℝ) • ![a, 1] := by
  have h0 : b - a ≠ 0 := by linarith
  constructor <;> ext i <;> fin_cases i <;> simp [dial, Matrix.mulVec, dotProduct, Fin.sum_univ_two] <;> field_simp <;> ring

/-- **How two edges stand** to each other, in one number. Nobody has to say where anything is: the number is made of the ends only, and it is the same for all who move (it is a ratio of ratios). -/
noncomputable def stand (a b c d : ℝ) : ℝ := (c - a) * (b - d) / ((b - a) * (d - c))

/-- One clock less the other, done twice, only makes larger or smaller. By how much is how they stand. -/
theorem two_clocks_twice {a b c d : ℝ} (h : a < b) (k : c < d) : (dial a b - dial c d) * (dial a b - dial c d) = (-stand a b c d) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  have h0 : b - a ≠ 0 := by linarith
  have k0 : d - c ≠ 0 := by linarith
  ext i j
  fin_cases i <;> fin_cases j <;> simp [dial, stand, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- The number is above nothing exactly if one edge stands strictly within the other. -/
theorem stand_pos_iff {a b c d : ℝ} (h : a < b) (k : c < d) : 0 < stand a b c d ↔ (a < c ∧ d < b) ∨ (c < a ∧ b < d) := by
  have p : 0 < (b - a) * (d - c) := mul_pos (by linarith) (by linarith)
  rw [stand, div_pos_iff_of_pos_right p, mul_pos_iff]
  constructor <;> rintro (⟨x, y⟩ | ⟨x, y⟩)
  · exact Or.inl ⟨by linarith, by linarith⟩
  · exact Or.inr ⟨by linarith, by linarith⟩
  · exact Or.inl ⟨by linarith, by linarith⟩
  · exact Or.inr ⟨by linarith, by linarith⟩

/-- `M` follows `G`: it starts at rest, and at every moment it changes as `G` says. -/
def Follows (G : Matrix (Fin 2) (Fin 2) ℝ) (M : ℝ → Matrix (Fin 2) (Fin 2) ℝ) : Prop := M 0 = 1 ∧ ∀ t i j, HasDerivAt (fun s => M s i j) ((G * M t) i j) t

/-- If `G` done twice only makes larger or smaller, there is one way to follow it and no other. -/
theorem one_way_to_follow {G : Matrix (Fin 2) (Fin 2) ℝ} {D : ℝ} (hG : G * G = D • 1) {M : ℝ → Matrix (Fin 2) (Fin 2) ℝ} (hM : Follows G M) {c s : ℝ → ℝ}
    (c0 : c 0 = 1) (s0 : s 0 = 0) (dc : ∀ t, HasDerivAt c (D * s t) t) (ds : ∀ t, HasDerivAt s (c t) t) (t : ℝ) : M t = c t • 1 + s t • G := by
  obtain ⟨start, goes⟩ := hM
  have still : ∀ i j t, HasDerivAt (fun t => ((c t • 1 - s t • G) * M t) i j) 0 t := fun i j t => by
    have e : ∀ r, ((c r • 1 - s r • G) * M r) i j = c r * M r i j - s r * (G i 0 * M r 0 j + G i 1 * M r 1 j) := fun r => by
      rw [sub_mul, smul_mul_assoc, smul_mul_assoc, one_mul]
      simp [Matrix.mul_apply, Fin.sum_univ_two]
    have d := ((dc t).mul (goes t i j)).sub ((ds t).mul (((goes t 0 j).const_mul (G i 0)).add ((goes t 1 j).const_mul (G i 1))))
    refine (d.congr_of_eventuallyEq (Filter.Eventually.of_forall e)).congr_deriv ?_
    have twice : ∀ k, G i 0 * G 0 k + G i 1 * G 1 k = D * (1 : Matrix (Fin 2) (Fin 2) ℝ) i k := fun k => by
      have := congrFun (congrFun hG i) k
      simpa [Matrix.mul_apply, Fin.sum_univ_two] using this
    have one : ∀ r, M r i j = (1 : Matrix (Fin 2) (Fin 2) ℝ) i 0 * M r 0 j + (1 : Matrix (Fin 2) (Fin 2) ℝ) i 1 * M r 1 j := fun r => by
      have := congrFun (congrFun (one_mul (M r)) i) j
      rw [← this]
      simp [Matrix.mul_apply, Fin.sum_univ_two]
    simp only [Matrix.mul_apply, Fin.sum_univ_two, Pi.add_apply]
    have o := one t
    have t0 := twice 0
    have t1 := twice 1
    linear_combination (D * s t) * o - s t * M t 0 j * t0 - s t * M t 1 j * t1
  have const : ∀ t, (c t • 1 - s t • G) * M t = 1 := fun t => by
    ext i j
    have := is_const_of_deriv_eq_zero (fun t => (still i j t).differentiableAt) (fun t => (still i j t).deriv) t 0
    rw [this, c0, s0, start]
    simp
  have size : ∀ t, c t * c t - D * (s t * s t) = 1 := fun t => by
    have d : ∀ t, HasDerivAt (fun t => c t * c t - D * (s t * s t)) 0 t := fun t => (((dc t).mul (dc t)).sub (((ds t).mul (ds t)).const_mul D)).congr_deriv (by ring)
    have := is_const_of_deriv_eq_zero (fun t => (d t).differentiableAt) (fun t => (d t).deriv) t 0
    simpa [c0, s0] using this
  have back : (c t • 1 + s t • G) * (c t • 1 - s t • G) = 1 := by
    have : (c t • 1 + s t • G) * (c t • 1 - s t • G) = (c t * c t) • (1 : Matrix (Fin 2) (Fin 2) ℝ) - (s t * s t) • (G * G) := by
      simp only [add_mul, mul_sub, smul_mul_assoc, mul_smul_comm, one_mul, mul_one, smul_smul]
      module
    rw [this, hG, smul_smul, ← sub_smul, show c t * c t - s t * s t * D = 1 by linarith [size t], one_smul]
  calc M t = ((c t • 1 + s t • G) * (c t • 1 - s t • G)) * M t := by rw [back, one_mul]
    _ = _ := by rw [mul_assoc, const, mul_one]

/-- Both clocks at once: the one of the edge `a`, `b` forwards, and the one of the edge `c`, `d` as it is read from its other side. -/
noncomputable def both (a b c d : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := (2 * Real.pi) • (dial a b - dial c d)

theorem both_twice {a b c d : ℝ} (h : a < b) (k : c < d) : both a b c d * both a b c d = (-((2 * Real.pi) ^ 2 * stand a b c d)) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
  rw [both, smul_mul_smul_comm, two_clocks_twice h k, smul_smul]
  congr 1
  ring

/-- How long one round takes, if there is one: the closer the edges, the longer. -/
noncomputable def oneRound (a b c d : ℝ) : ℝ := 1 / (2 * √(stand a b c d))

/-- On the loop: how far round one is at the time `t`. -/
theorem on_the_loop {a b c d : ℝ} (h : a < b) (k : c < d) (inside : 0 < stand a b c d) {M : ℝ → Matrix (Fin 2) (Fin 2) ℝ} (hM : Follows (both a b c d) M) (t : ℝ) :
    M t = Real.cos (2 * Real.pi * √(stand a b c d) * t) • 1 + (Real.sin (2 * Real.pi * √(stand a b c d) * t) / (2 * Real.pi * √(stand a b c d))) • both a b c d := by
  have r0 : 0 < √(stand a b c d) := Real.sqrt_pos.mpr inside
  have rr : √(stand a b c d) * √(stand a b c d) = stand a b c d := Real.mul_self_sqrt inside.le
  have pi := Real.pi_pos
  set w := 2 * Real.pi * √(stand a b c d) with hw
  have w0 : w ≠ 0 := by positivity
  have ww : w * w = (2 * Real.pi) ^ 2 * stand a b c d := by rw [hw]; linear_combination (2 * Real.pi) ^ 2 * rr
  have line : ∀ t, HasDerivAt (fun t : ℝ => w * t) w t := fun t => by simpa using (hasDerivAt_id t).const_mul w
  refine one_way_to_follow (both_twice h k) hM (c := fun t => Real.cos (w * t)) (s := fun t => Real.sin (w * t) / w) (by simp) (by simp) (fun t => ?_) (fun t => ?_) t
  · refine ((line t).cos).congr_deriv ?_
    rw [← ww]
    field_simp
  · refine ((line t).sin.div_const w).congr_deriv ?_
    field_simp

/-- **Once round leaves a sign.** One edge stands strictly within the other, and both clocks run. After one round the sheet has become its own negative. So every place is home, since a place does not notice the sign. But whatever feels the sheet itself has been turned over. Only after two rounds is it what it was. -/
theorem once_round_leaves_a_sign {a b c d : ℝ} (h : a < b) (k : c < d) (inside : (a < c ∧ d < b) ∨ (c < a ∧ b < d)) {M : ℝ → Matrix (Fin 2) (Fin 2) ℝ} (hM : Follows (both a b c d) M) :
    0 < oneRound a b c d ∧ M (oneRound a b c d) = -1 ∧ M (2 * oneRound a b c d) = 1 := by
  have pos := (stand_pos_iff h k).mpr inside
  have r0 : 0 < √(stand a b c d) := Real.sqrt_pos.mpr pos
  have one : 2 * Real.pi * √(stand a b c d) * oneRound a b c d = Real.pi := by rw [oneRound]; field_simp
  have two : 2 * Real.pi * √(stand a b c d) * (2 * oneRound a b c d) = 2 * Real.pi := by linarith
  refine ⟨by rw [oneRound]; positivity, ?_, ?_⟩
  · rw [on_the_loop h k pos hM, one]
    simp
  · rw [on_the_loop h k pos hM, two]
    simp

/-- **There is a loop exactly if one edge stands strictly within the other.** Two edges are given, not the same, and both clocks run at once. One comes home, up to size and sign, exactly if one edge lies within the other and they share no end. If they share an end one walks on for ever, and if they cross one settles. -/
theorem a_loop_iff_one_within_the_other {a b c d : ℝ} (h : a < b) (k : c < d) (two : ¬(a = c ∧ b = d)) {M : ℝ → Matrix (Fin 2) (Fin 2) ℝ} (hM : Follows (both a b c d) M) :
    (∃ t, 0 < t ∧ ∃ m : ℝ, M t = m • 1) ↔ (a < c ∧ d < b) ∨ (c < a ∧ b < d) := by
  have pi := Real.pi_pos
  constructor
  · rintro ⟨t, ht, m, e⟩
    rw [← stand_pos_iff h k]
    by_contra no
    have no : 0 ≤ -stand a b c d := by linarith [not_lt.mp no]
    -- what is off the diagonal, or differs on it, is not nothing
    have some : both a b c d ≠ 0 := fun z => by
      have h0 : b - a ≠ 0 := by linarith
      have k0 : d - c ≠ 0 := by linarith
      have q := congrFun (congrFun z 1) 0
      have r := congrFun (congrFun z 0) 0
      simp [both, dial, pi.ne'] at q r
      have q' : b - a = d - c := by rw [← _root_.inv_inj]; linarith
      rw [← q', ← mul_sub, mul_eq_zero] at r
      rcases r with r | r
      · exact h0 (inv_eq_zero.mp r)
      · exact two ⟨by linarith, by linarith⟩
    have trace0 : (both a b c d).trace = 0 := by
      simp [both, dial, Matrix.trace_fin_two]
      ring
    have done : ∀ c' s' : ℝ, M t = c' • 1 + s' • both a b c d → s' = 0 := fun c' s' f => by
      rw [e] at f
      have tr := congrArg Matrix.trace f
      rw [Matrix.trace_add, Matrix.trace_smul, Matrix.trace_smul, Matrix.trace_smul, trace0, Matrix.trace_one] at tr
      have mc : m = c' := by simpa using tr
      rw [mc, left_eq_add, smul_eq_zero] at f
      exact f.resolve_right some
    rcases no.eq_or_lt with z | z
    · have sq := both_twice h k
      have z : stand a b c d = 0 := by linarith
      rw [z] at sq
      have := one_way_to_follow sq hM (c := fun _ => 1) (s := fun t => t) rfl rfl (fun t => by simpa using hasDerivAt_const t (1 : ℝ)) (fun t => hasDerivAt_id t) t
      exact ht.ne' (done _ _ this)
    · have r0 : 0 < √(-stand a b c d) := Real.sqrt_pos.mpr z
      have rr : √(-stand a b c d) * √(-stand a b c d) = -stand a b c d := Real.mul_self_sqrt no
      set w := 2 * Real.pi * √(-stand a b c d) with hw
      have w0 : 0 < w := by positivity
      have ww : w * w = -((2 * Real.pi) ^ 2 * stand a b c d) := by rw [hw]; linear_combination (2 * Real.pi) ^ 2 * rr
      have line : ∀ t, HasDerivAt (fun t : ℝ => w * t) w t := fun t => by simpa using (hasDerivAt_id t).const_mul w
      have := one_way_to_follow (both_twice h k) hM (c := fun t => Real.cosh (w * t)) (s := fun t => Real.sinh (w * t) / w) (by simp) (by simp)
        (fun t => ((line t).cosh).congr_deriv (by rw [← ww]; field_simp)) (fun t => ((line t).sinh.div_const w).congr_deriv (by field_simp)) t
      have s0 := done _ _ this
      have : 0 < Real.sinh (w * t) := Real.sinh_pos_iff.mpr (by positivity)
      exact absurd s0 (by positivity)
  · intro inside
    obtain ⟨pos, one, -⟩ := once_round_leaves_a_sign h k inside hM
    exact ⟨_, pos, -1, by rw [one]; simp⟩

/-- **On the loop nobody stands still.** One edge stands strictly within the other. Then no place stays where it is, not the middle and not the far end either. (With one edge alone, two places stay: `the_ends_stay`.) -/
theorem on_the_loop_nobody_rests {a b c d : ℝ} (h : a < b) (k : c < d) (inside : (a < c ∧ d < b) ∨ (c < a ∧ b < d)) {v : Fin 2 → ℝ} (hv : v ≠ 0) (m : ℝ) : both a b c d *ᵥ v ≠ m • v := by
  intro e
  have pos := (stand_pos_iff h k).mpr inside
  have twice : (both a b c d * both a b c d) *ᵥ v = (m * m) • v := by rw [← mulVec_mulVec, e, mulVec_smul, e, smul_smul]
  rw [both_twice h k, smul_mulVec, one_mulVec, ← sub_eq_zero, ← sub_smul, smul_eq_zero] at twice
  have pi := Real.pi_pos
  have : 0 < (2 * Real.pi) ^ 2 * stand a b c d := by positivity
  rcases twice with q | q
  · nlinarith [mul_self_nonneg m]
  · exact hv q

/-- **It takes one who stands between.** Someone who stands inside both edges reads both clocks forwards. Then the two together never make a loop, if one edge lies within the other: done twice they make everything larger. So the loop belongs to what lies between: inside the far edge, and outside the near one. -/
theorem inside_both_there_is_no_loop {a b c d : ℝ} (h : a < b) (k : c < d) (inside : (a < c ∧ d < b) ∨ (c < a ∧ b < d)) :
    (dial a b + dial c d) * (dial a b + dial c d) = (1 + stand a b c d) • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∧ 1 < 1 + stand a b c d := by
  have h0 : b - a ≠ 0 := by linarith
  have k0 : d - c ≠ 0 := by linarith
  refine ⟨?_, by linarith [(stand_pos_iff h k).mpr inside]⟩
  ext i j
  fin_cases i <;> fin_cases j <;> simp [dial, stand, Matrix.mul_apply, Fin.sum_univ_two] <;> field_simp <;> ring

/-- **From the middle to the far end and back.** The inner edge lies at distance `1` round the middle, and the outer one at distance `R`. Half a round leads from the middle, which is the place `0`, to what is infinitely far. (Places are told as pairs, `![p, q]` for `p / q`. The middle is `![0, 1]`, and `![1, 0]` is infinitely far.) Another half round leads back to the middle, with the sign. -/
theorem from_the_middle_to_the_far_end {R : ℝ} (hR : 1 < R) {M : ℝ → Matrix (Fin 2) (Fin 2) ℝ} (hM : Follows (both (-R) R (-1) 1) M) :
    (∃ m : ℝ, m ≠ 0 ∧ M (oneRound (-R) R (-1) 1 / 2) *ᵥ ![0, 1] = m • ![1, 0]) ∧ M (oneRound (-R) R (-1) 1) *ᵥ ![0, 1] = -![0, 1] := by
  have h : -R < R := by linarith
  have k : (-1 : ℝ) < 1 := by norm_num
  have inside : (-R < -1 ∧ (1 : ℝ) < R) ∨ (-1 < -R ∧ R < 1) := Or.inl ⟨by linarith, hR⟩
  have pos := (stand_pos_iff h k).mpr inside
  have r0 : 0 < √(stand (-R) R (-1) 1) := Real.sqrt_pos.mpr pos
  have pi := Real.pi_pos
  have R0 : R ≠ 0 := by linarith
  refine ⟨⟨1 / (2 * Real.pi * √(stand (-R) R (-1) 1)) * (2 * Real.pi * ((R - 1) / 2)), ?_, ?_⟩, ?_⟩
  · have : 0 < R - 1 := by linarith
    positivity
  · have half : 2 * Real.pi * √(stand (-R) R (-1) 1) * (oneRound (-R) R (-1) 1 / 2) = Real.pi / 2 := by rw [oneRound]; field_simp
    rw [on_the_loop h k pos hM, half, Real.cos_pi_div_two, Real.sin_pi_div_two, zero_smul, zero_add, smul_mulVec]
    ext i
    fin_cases i
    · simp [both, dial, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
      left
      field_simp
      ring
    · simp [both, dial, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  · rw [(once_round_leaves_a_sign h k inside hM).2.1, neg_mulVec, one_mulVec]

/-- **One edge alone:** the sheet of its clock is the road of the ball (`road_of_the_ball`). From the middle one comes as far as `tanh (π t)`, and never to the edge. -/
theorem one_edge_is_the_road_of_the_ball {M : ℝ → Matrix (Fin 2) (Fin 2) ℝ} (hM : Follows ((2 * Real.pi) • dial (-1) 1) M) (t : ℝ) :
    (M t *ᵥ ![0, 1]) 0 / (M t *ᵥ ![0, 1]) 1 = Real.tanh (Real.pi * t) ∧ |Real.tanh (Real.pi * t)| < 1 := by
  have pi := Real.pi_pos
  have sq : ((2 * Real.pi) • dial (-1) 1) * ((2 * Real.pi) • dial (-1) 1) = (Real.pi ^ 2) • (1 : Matrix (Fin 2) (Fin 2) ℝ) := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [dial, Matrix.mul_apply, Fin.sum_univ_two] <;> ring
  have line : ∀ t, HasDerivAt (fun t : ℝ => Real.pi * t) Real.pi t := fun t => by simpa using (hasDerivAt_id t).const_mul Real.pi
  have := one_way_to_follow sq hM (c := fun t => Real.cosh (Real.pi * t)) (s := fun t => Real.sinh (Real.pi * t) / Real.pi) (by simp) (by simp)
    (fun t => ((line t).cosh).congr_deriv (by field_simp)) (fun t => ((line t).sinh.div_const Real.pi).congr_deriv (by field_simp)) t
  refine ⟨?_, (Bets.road_of_the_ball t).2.2⟩
  rw [this, Real.tanh_eq_sinh_div_cosh]
  simp [dial, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
  field_simp
  ring

/-! ## What a looker meets -/

section mirror
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]

/-- **There are only two kinds of mirror.** A mirror reads everything the other way round. Let two looks bring everything back up to one and the same number. Then that number is `1` or `-1`: a plain mirror, or a turned one. -/
theorem only_two_kinds_of_mirror [Nontrivial H] (J : H →ₗᵢ⋆[ℂ] H) {m : ℂ} (twice : ∀ x, J (J x) = m • x) : m = 1 ∨ m = -1 := by
  obtain ⟨x, hx⟩ := exists_ne (0 : H)
  have real : conj m = m := by
    have a := twice (J x)
    rw [twice x, map_smulₛₗ] at a
    have jx : J x ≠ 0 := fun z => hx (norm_eq_zero.mp (by rw [← J.norm_map, z, norm_zero]))
    exact smul_left_injective ℂ jx a
  have size : ‖m‖ = 1 := by
    have := (J.norm_map (J x)).trans (J.norm_map x)
    rw [twice x, norm_smul] at this
    exact mul_right_cancel₀ (norm_ne_zero_iff.mpr hx) (this.trans (one_mul _).symm)
  obtain ⟨r, rfl⟩ := Complex.conj_eq_iff_real.mp real
  rw [Complex.norm_real, Real.norm_eq_abs] at size
  rcases eq_or_eq_neg_of_abs_eq size with q | q
  · exact Or.inl (by rw [q]; simp)
  · exact Or.inr (by rw [q]; simp)

/-- **A plain mirror shows someone themselves.** Something in it is its own mirror image. The mirror of an edge is of this kind (`Mirror.twice`). -/
theorem a_plain_mirror_shows_someone_themselves [Nontrivial H] (J : H →ₗᵢ⋆[ℂ] H) (twice : ∀ x, J (J x) = x) : ∃ x, x ≠ 0 ∧ J x = x := by
  obtain ⟨x, hx⟩ := exists_ne (0 : H)
  by_cases z : x + J x = 0
  · refine ⟨Complex.I • x, smul_ne_zero Complex.I_ne_zero hx, ?_⟩
    have : J x = -x := by rw [← sub_eq_zero, sub_neg_eq_add, add_comm]; exact z
    rw [map_smulₛₗ, this, Complex.conj_I, neg_smul, smul_neg, neg_neg]
  · exact ⟨x + J x, z, by rw [map_add, twice, add_comm]⟩

/-- **In a turned mirror nobody meets themselves.** Whatever looks into it sees something that has nothing in common with it. -/
theorem in_a_turned_mirror_nobody_meets_themselves (J : H →ₗᵢ⋆[ℂ] H) (keeps : ∀ x y, inner ℂ (J x) (J y) = inner ℂ y x) (twice : ∀ x, J (J x) = -x) (x : H) : inner ℂ x (J x) = 0 := by
  have c := keeps (J x) x
  rw [twice, inner_neg_left] at c
  exact self_eq_neg.mp c.symm

/-- **A look in the mirror and half a turn** make the turned mirror out of the plain one, for whatever feels a full turn as a sign (`a_full_turn_leaves_a_sign`). -/
theorem a_look_and_half_a_turn (J : H →ₗᵢ⋆[ℂ] H) (twice : ∀ x, J (J x) = x) (half : H →ₗ[ℂ] H) (along : ∀ x, J (half x) = half (J x)) (sign : ∀ x, half (half x) = -x) (x : H) :
    J (half (J (half x))) = -x := by
  rw [along x, along (half (J x)), along (J x), twice, sign]

/-- **Home, or turned over: there is no third.** Take any way that goes along with the mirror of an edge. Let it come home after two goes, up to a number. Then that number is `1` or `-1`. -/
theorem home_or_turned_over [Nontrivial H] (M : Bets.Mirror H) (way : H →ₗᵢ[ℂ] H) (along : ∀ x, M.flip (way x) = way (M.flip x)) {m : ℂ} (twice : ∀ x, way (way x) = m • x) : m = 1 ∨ m = -1 :=
  only_two_kinds_of_mirror (M.flip.comp way) fun x => by
    change M.flip (way (M.flip (way x))) = m • x
    rw [along x, along (way (M.flip x)), along (M.flip x), M.twice, twice]

/-- **What the mirror of an edge shows.** Looked into straight, it shows someone who is their own image. Looked into after half a turn, by whatever feels a full turn as a sign, it shows nobody themselves: each meets what has nothing in common with them. -/
theorem what_the_mirror_of_an_edge_shows [Nontrivial H] (M : Bets.Mirror H) :
    (∃ x, x ≠ 0 ∧ M.flip x = x) ∧ ∀ half : H →ₗᵢ[ℂ] H, (∀ x, M.flip (half x) = half (M.flip x)) → (∀ x, half (half x) = -x) → ∀ x, inner ℂ x (M.flip (half x)) = 0 :=
  ⟨a_plain_mirror_shows_someone_themselves M.flip M.twice, fun half along sign x =>
    in_a_turned_mirror_nobody_meets_themselves (M.flip.comp half) (fun x y => (M.turned _ _).trans (half.inner_map_map _ _)) (a_look_and_half_a_turn M.flip M.twice half.toLinearMap along sign) x⟩

end mirror

/-- In the plain mirror a whole sheet of places stays where it is. -/
theorem in_the_plain_mirror_a_sheet_stays (t x y z : ℝ) : (event t x y z).map conj = event t x (-y) z := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [event]

/-- How the smallest record looks in the turned mirror: each entry read the other way round, and the two exchanged, one with a sign. -/
noncomputable def turnedMirror (X : Matrix (Fin 2) (Fin 2) ℂ) : Matrix (Fin 2) (Fin 2) ℂ := !![0, -1; 1, 0] * X.map conj * !![0, 1; -1, 0]

/-- **The looker alone stays.** In the turned mirror of the smallest record each way out from the looker becomes the opposite way, and time stays. So of all places only one is where it was: the looker's own. -/
theorem the_looker_alone_stays (t x y z : ℝ) : turnedMirror (event t x y z) = event t (-x) (-y) (-z) ∧ (turnedMirror (event t x y z) = event t x y z ↔ x = 0 ∧ y = 0 ∧ z = 0) := by
  have e : turnedMirror (event t x y z) = event t (-x) (-y) (-z) := by
    rw [turnedMirror, in_the_plain_mirror_a_sheet_stays, event, event, Matrix.mul_fin_two, Matrix.mul_fin_two]
    ext i j
    fin_cases i <;> fin_cases j <;> simp <;> ring
  refine ⟨e, ?_⟩
  rw [e]
  constructor
  · intro h
    have h1 := congrFun (congrFun h 0) 0
    have h2 := congrFun (congrFun h 1) 0
    simp [event] at h1 h2
    have r := congrArg Complex.re h1
    have p := congrArg Complex.re h2
    have q := congrArg Complex.im h2
    simp at r p q
    exact ⟨by linarith, by linarith, by linarith⟩
  · rintro ⟨rfl, rfl, rfl⟩
    simp

end InsideKernel.Nested