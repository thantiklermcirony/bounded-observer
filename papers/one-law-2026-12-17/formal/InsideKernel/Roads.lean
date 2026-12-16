import InsideKernel.Twist

/-!
# Every road, and the traps

What can happen if the same step is taken again and again? This file answers for every finite record.

**The map.** A step that mixes two things has one number, `N = tr² / det`, that nobody's ruler can change. `same_road_iff`:
it tells everything about the road but the direction in which it is read. `every_road`: it decides what kind of road follows,
up to size and for all times. Above 4 the road settles. At 4 it walks on at a steady pace, or stands still. Between 4 and 0 it turns. At 0 it is there and back
in two. Below 0 it hops from side to side. There is no other road. `closes_after_iff`: a turning road comes home after `m`
steps exactly if `N` is one of the numbers `4 cos² (π k / m)`.

**Larger records.** `every_trajectory`: every road of every finite record is a sum of pieces, and a piece has an arrow, a turn
and steps, and nothing else. `order_free_is_a_list`: where order never matters, the whole is a list of plain worlds, and the
one law is nothing but counting.

**Whole numbers on a flat sheet.** In a world where exchanging two travellers twice is nothing, shares are whole numbers
(`Law.share_whole`). On a flat sheet it need not be nothing. `flat_sheet`: then the allowed numbers are 4 and more, or
`4 cos² (π / n)`. These are Jones' numbers (1983), and they are among the numbers of the roads that come home.

**The traps.**
`whole_comes_back`: a finite whole returns, as closely as you like, as late as you like.
`nothing_stretches`: nothing in it can be stretched for good.
`no_exact_boost`: if steps could be stretched exactly by moving, as in relativity, no step would do anything. So a finite
whole and exact relativity do not go together.
`no_full_portrait`: whatever things can say about things like themselves, one yes-or-no question is always left out.
`portrait_iff_no_news`: someone inside can know the whole exactly if nothing outside can ever surprise them.

**A door.** `two_clocks_leave_a_step`: stretch here and shrink there, and what is left is a step. Two clocks of the same kind,
at two places, make a distance.
-/

namespace InsideKernel.Reconstruction

open Matrix

open scoped ComplexOrder

/-! ## The map -/

section Map

/-- **The number tells everything but the direction.** A road multiplies by `l` each time. The number of the road is
`l + 2 + 1 / l`. Two such numbers are the same exactly if the two roads multiply alike, read forwards or backwards. At 4 the
factor is 1, and it does not tell whether the road rests or walks on at a steady pace. -/
theorem same_road_iff {K : Type*} [Field K] {l m : K} (hl : l ≠ 0) (hm : m ≠ 0) :
    l + 2 + l⁻¹ = m + 2 + m⁻¹ ↔ m = l ∨ m = l⁻¹ := by
  constructor
  · intro h
    have h1 : (m - l) * (m * l - 1) = 0 := by
      field_simp at h
      linear_combination -h
    rcases mul_eq_zero.mp h1 with h2 | h2
    · exact Or.inl (sub_eq_zero.mp h2)
    · exact Or.inr (eq_inv_of_mul_eq_one_left (sub_eq_zero.mp h2))
  · rintro (rfl | rfl)
    · rfl
    · rw [inv_inv]; ring

variable {M : Matrix (Fin 2) (Fin 2) ℝ}

/-- Twice the same step is a mixture of the step and of staying put. -/
theorem twice_a_step (M : Matrix (Fin 2) (Fin 2) ℝ) : M * M = M.trace • M - M.det • 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two, Matrix.trace_fin_two, Matrix.det_fin_two] <;> ring

/-- The whole trajectory, if the step multiplies by two different numbers. -/
theorem road_of_two {a b : ℝ} (ht : M.trace = a + b) (hd : M.det = a * b) (k : ℕ) :
    (a - b) • M ^ k = a ^ k • (M - b • 1) - b ^ k • (M - a • 1) := by
  induction k with
  | zero => simp only [pow_zero, one_smul]; module
  | succ k ih =>
    have e : ∀ c d : ℝ, M.trace = c + d → M.det = c * d → (M - d • 1) * M = c • (M - d • 1) := fun c d h1 h2 => by
      rw [sub_mul, twice_a_step, smul_mul_assoc, one_mul, h1, h2]; module
    rw [pow_succ M, ← smul_mul_assoc, ih, sub_mul, smul_mul_assoc, smul_mul_assoc, e a b ht hd,
      e b a (by rw [ht, add_comm]) (by rw [hd, mul_comm]), smul_smul, smul_smul, ← pow_succ, ← pow_succ]

/-- The whole trajectory at the edge: at a steady pace. -/
theorem road_of_edge {a : ℝ} (ht : M.trace = 2 * a) (hd : M.det = a ^ 2) (k : ℕ) :
    M ^ (k + 1) = a ^ k • (((k : ℝ) + 1) • M - (k * a) • 1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ, ih, smul_mul_assoc, sub_mul, smul_mul_assoc, twice_a_step, smul_mul_assoc, one_mul, ht, hd]
    push_cast
    module

/-- The whole trajectory of a turn. -/
theorem road_of_turn {r θ : ℝ} (ht : M.trace = 2 * r * Real.cos θ) (hd : M.det = r ^ 2) (k : ℕ) :
    Real.sin θ • M ^ (k + 1) = r ^ k • (Real.sin ((k + 1) * θ) • M - (r * Real.sin (k * θ)) • 1) := by
  induction k with
  | zero => simp
  | succ k ih =>
    have s : Real.sin (((k : ℝ) + 1 + 1) * θ) = 2 * Real.cos θ * Real.sin ((k + 1) * θ) - Real.sin (k * θ) := by
      have e1 : ((k : ℝ) + 1 + 1) * θ = (k + 1) * θ + θ := by ring
      have e2 : (k : ℝ) * θ = (k + 1) * θ - θ := by ring
      rw [e1, e2, Real.sin_add, Real.sin_sub]; ring
    rw [pow_succ M, ← smul_mul_assoc, ih, smul_mul_assoc, sub_mul, smul_mul_assoc, twice_a_step, smul_mul_assoc, one_mul,
      ht, hd]
    push_cast
    rw [s]
    module

/-- **Every road.** Take any step that mixes two things and loses nothing. Its number `N = tr² / det` decides what kind
of road follows, up to size and for all times.

Above 4 the road settles: it multiplies by two different numbers of the same sign, and the larger one wins. At 4 it walks on at
a steady pace, or stands still. Between 0 and 4 it turns by an angle `θ` with `N = 4 cos² θ`. At 0 it is back after two steps, up to size and
sign. Below 0 it hops: the two numbers have opposite signs. Every number is in one of the five cases, so there is no other
road. -/
theorem every_road (M : Matrix (Fin 2) (Fin 2) ℝ) (h0 : M.det ≠ 0) :
    (4 < M.trace ^ 2 / M.det → ∃ a b : ℝ, a ≠ b ∧ 0 < a * b ∧
        ∀ k : ℕ, (a - b) • M ^ k = a ^ k • (M - b • 1) - b ^ k • (M - a • 1)) ∧
      (M.trace ^ 2 / M.det = 4 → ∃ a : ℝ, a ≠ 0 ∧
        ∀ k : ℕ, M ^ (k + 1) = a ^ k • (((k : ℝ) + 1) • M - (k * a) • 1)) ∧
      (0 < M.trace ^ 2 / M.det → M.trace ^ 2 / M.det < 4 → ∃ r θ : ℝ, 0 < r ∧ 0 < θ ∧ θ < Real.pi ∧
        M.trace ^ 2 / M.det = 4 * Real.cos θ ^ 2 ∧
        ∀ k : ℕ, Real.sin θ • M ^ (k + 1) = r ^ k • (Real.sin ((k + 1) * θ) • M - (r * Real.sin (k * θ)) • 1)) ∧
      (M.trace ^ 2 / M.det = 0 → M * M = (-M.det) • 1) ∧
      (M.trace ^ 2 / M.det < 0 → ∃ a b : ℝ, a * b < 0 ∧ a + b ≠ 0 ∧
        ∀ k : ℕ, (a - b) • M ^ k = a ^ k • (M - b • 1) - b ^ k • (M - a • 1)) := by
  have two : 0 < M.trace ^ 2 - 4 * M.det → ∃ a b : ℝ, a ≠ b ∧ M.trace = a + b ∧ M.det = a * b := fun h => by
    have s := Real.sqrt_pos.mpr h
    have q := Real.sq_sqrt h.le
    refine ⟨(M.trace + √(M.trace ^ 2 - 4 * M.det)) / 2, (M.trace - √(M.trace ^ 2 - 4 * M.det)) / 2, ?_, by ring, ?_⟩
    · intro e; linarith
    · linear_combination (1 / 4) * q
  refine ⟨fun h => ?_, fun h => ?_, fun h h' => ?_, fun h => ?_, fun h => ?_⟩
  · have dpos : 0 < M.det := by
      by_contra hn
      exact absurd (div_nonpos_of_nonneg_of_nonpos (sq_nonneg M.trace) (not_lt.mp hn)) (by linarith)
    rw [lt_div_iff₀ dpos] at h
    obtain ⟨a, b, hab, ht, hd⟩ := two (by linarith)
    exact ⟨a, b, hab, hd ▸ dpos, road_of_two ht hd⟩
  · rw [div_eq_iff h0] at h
    refine ⟨M.trace / 2, fun e => h0 ?_, road_of_edge (by ring) (by linear_combination -(1 / 4) * h)⟩
    have : M.trace = 0 := by linarith
    rw [this] at h; linarith
  · have dpos : 0 < M.det := by
      by_contra hn
      exact absurd (div_nonpos_of_nonneg_of_nonpos (sq_nonneg M.trace) (not_lt.mp hn)) (by linarith)
    have r0 := Real.sqrt_pos.mpr dpos
    have r2 := Real.sq_sqrt dpos.le
    rw [div_lt_iff₀ dpos] at h'
    have small : (M.trace / (2 * √M.det)) ^ 2 < 1 := by
      rw [div_pow, mul_pow, r2, div_lt_one (by positivity)]; linarith
    have b := abs_lt.mp ((sq_lt_one_iff_abs_lt_one _).mp small)
    have c := Real.cos_arccos b.1.le b.2.le
    have ht : M.trace = 2 * √M.det * Real.cos (Real.arccos (M.trace / (2 * √M.det))) := by
      rw [c]; field_simp
    refine ⟨√M.det, Real.arccos (M.trace / (2 * √M.det)), r0, Real.arccos_pos.mpr b.2, ?_, ?_, road_of_turn ht r2.symm⟩
    · refine lt_of_le_of_ne (Real.arccos_le_pi _) fun e => ?_
      rw [Real.arccos_eq_pi] at e; linarith
    · rw [c, div_pow, mul_pow, r2]; field_simp; ring
  · have t0 : M.trace = 0 := by
      rcases div_eq_zero_iff.mp h with h | h
      · exact pow_eq_zero_iff two_ne_zero |>.mp h
      · exact absurd h h0
    rw [twice_a_step, t0]; module
  · have dneg : M.det < 0 := by
      by_contra hn
      exact absurd (div_nonneg (sq_nonneg M.trace) (not_lt.mp hn)) (by linarith)
    obtain ⟨a, b, hab, ht, hd⟩ := two (by nlinarith [sq_nonneg M.trace])
    refine ⟨a, b, hd ▸ dneg, fun e => ?_, road_of_two ht hd⟩
    rw [ht, e] at h
    simp at h

/-- **Which roads come home.** A road that turns is back where it was after `m` steps, up to size and sign, exactly if its
number is `4 cos² (π k / m)` for a whole number `k`. These numbers lie as close together as you like. So no measurement can
ever show that a road comes home exactly, or that it does not. -/
theorem closes_after_iff (M : Matrix (Fin 2) (Fin 2) ℝ) (h : 0 < M.trace ^ 2 / M.det) (h' : M.trace ^ 2 / M.det < 4)
    (m : ℕ) :
    (∃ c : ℝ, M ^ (m + 1) = c • 1) ↔ ∃ k : ℤ, M.trace ^ 2 / M.det = 4 * Real.cos (Real.pi * k / ((m : ℝ) + 1)) ^ 2 := by
  have h0 : M.det ≠ 0 := fun e => by rw [e, div_zero] at h; exact lt_irrefl _ h
  obtain ⟨r, θ, hr, h1, h2, hN, road⟩ := (every_road M h0).2.2.1 h h'
  have s0 := (Real.sin_pos_of_pos_of_lt_pi h1 h2).ne'
  have m0 : ((m : ℝ) + 1) ≠ 0 := by positivity
  have key : (∃ c : ℝ, M ^ (m + 1) = c • 1) ↔ Real.sin ((m + 1) * θ) = 0 := by
    constructor
    · rintro ⟨c, hc⟩
      by_contra hs
      have e := road m
      rw [hc] at e
      have e1 : (r ^ m * Real.sin ((m + 1) * θ)) • M = (Real.sin θ * c + r ^ m * (r * Real.sin (m * θ))) • 1 := by
        rw [add_smul, ← smul_smul (Real.sin θ) c, e]; module
      have u : r ^ m * Real.sin ((m + 1) * θ) ≠ 0 := mul_ne_zero (pow_ne_zero _ hr.ne') hs
      obtain ⟨d, hd⟩ : ∃ d : ℝ, M = d • 1 :=
        ⟨(r ^ m * Real.sin ((m + 1) * θ))⁻¹ * (Real.sin θ * c + r ^ m * (r * Real.sin (m * θ))), by
          rw [← smul_smul, ← e1, smul_smul, inv_mul_cancel₀ u, one_smul]⟩
      have t : M.trace = 2 * d := by rw [hd, Matrix.trace_smul, Matrix.trace_one]; simp [mul_comm]
      have dd : M.det = d ^ 2 := by rw [hd, Matrix.det_smul, Matrix.det_one]; simp
      rw [t, dd] at h'
      have d0 : d ^ 2 ≠ 0 := dd ▸ h0
      rw [show (2 * d) ^ 2 / d ^ 2 = 4 by rw [div_eq_iff d0]; ring] at h'
      exact lt_irrefl _ h'
    · intro hs
      refine ⟨-((Real.sin θ)⁻¹ * (r ^ m * (r * Real.sin (m * θ)))), ?_⟩
      have e := road m
      rw [hs] at e
      calc M ^ (m + 1) = (Real.sin θ)⁻¹ • (Real.sin θ • M ^ (m + 1)) := by rw [smul_smul, inv_mul_cancel₀ s0, one_smul]
        _ = _ := by rw [e]; module
  rw [key, hN]
  constructor
  · intro hs
    obtain ⟨k, hk⟩ := Real.sin_eq_zero_iff.mp hs
    refine ⟨k, ?_⟩
    rw [show Real.pi * k / ((m : ℝ) + 1) = θ by rw [div_eq_iff m0]; linarith]
  · rintro ⟨k, hk⟩
    have e : Real.cos (2 * θ) = Real.cos (2 * (Real.pi * k / ((m : ℝ) + 1))) := by
      rw [Real.cos_two_mul, Real.cos_two_mul]; linarith
    rw [Real.sin_eq_zero_iff]
    obtain ⟨j, hj | hj⟩ := Real.cos_eq_cos_iff.mp e
    · refine ⟨k - (m + 1) * j, ?_⟩
      have : Real.pi * k / ((m : ℝ) + 1) = j * Real.pi + θ := by linarith
      rw [div_eq_iff m0] at this
      push_cast
      linarith
    · refine ⟨(m + 1) * j - k, ?_⟩
      have : Real.pi * k / ((m : ℝ) + 1) = j * Real.pi - θ := by linarith
      rw [div_eq_iff m0] at this
      push_cast
      linarith

end Map

/-! ## Whole numbers on a flat sheet -/

section Flat

/-- How much is left for a crowd of `k` alike travellers on a flat sheet, if one exchange costs `1 / N`. This is Jones's rule:
with each further traveller it is the last count, less the one before it divided by `N`. That a flat sheet is counted in this
way is his mathematics. It is not checked here. -/
noncomputable def crowd (N : ℝ) : ℕ → ℝ
  | 0 => 1
  | 1 => 1
  | k + 2 => crowd N (k + 1) - crowd N k / N

/-- **Whole numbers on a flat sheet.** Suppose that the share of a crowd is never less than nothing as long as all smaller
crowds have a share. Then the number `N` is 4 or more, or it is `4 cos² (π / n)` for a whole number `n` from 3 on. -/
theorem flat_sheet {N : ℝ} (hN : 0 < N) (never : ∀ k, (∀ j ≤ k, 0 < crowd N j) → 0 ≤ crowd N (k + 1)) :
    4 ≤ N ∨ ∃ n : ℕ, 3 ≤ n ∧ N = 4 * Real.cos (Real.pi / n) ^ 2 := by
  by_cases h4 : 4 ≤ N
  · exact Or.inl h4
  right
  push Not at h4
  have r0 := Real.sqrt_pos.mpr hN
  have r2 := Real.sq_sqrt hN.le
  have r1 : √N / 2 < 1 := by nlinarith
  obtain ⟨θ, hθ⟩ : ∃ θ, θ = Real.arccos (√N / 2) := ⟨_, rfl⟩
  have c : Real.cos θ = √N / 2 := by rw [hθ]; exact Real.cos_arccos (by linarith) r1.le
  have c0 : 0 < Real.cos θ := by rw [c]; linarith
  have t0 : 0 < θ := by rw [hθ]; exact Real.arccos_pos.mpr r1
  have t1 : θ < Real.pi / 2 := by rw [hθ]; exact Real.arccos_lt_pi_div_two.mpr (by linarith)
  have hN' : N = (2 * Real.cos θ) ^ 2 := by rw [c, mul_div_cancel₀ _ two_ne_zero, r2]
  have s0 : 0 < Real.sin θ := Real.sin_pos_of_pos_of_lt_pi t0 (by linarith [Real.pi_pos])
  have u0 : 0 < 2 * Real.cos θ := by linarith
  have form : ∀ k : ℕ, (2 * Real.cos θ) ^ k * Real.sin θ * crowd N k = Real.sin ((k + 1) * θ) ∧
      (2 * Real.cos θ) ^ (k + 1) * Real.sin θ * crowd N (k + 1) = Real.sin ((k + 1 + 1) * θ) := by
    intro k
    induction k with
    | zero =>
      refine ⟨by simp [crowd], ?_⟩
      rw [show ((0 : ℕ) : ℝ) + 1 + 1 = 2 by norm_num, Real.sin_two_mul]
      simp only [crowd]; ring
    | succ k ih =>
      refine ⟨by push_cast; exact ih.2, ?_⟩
      have s : Real.sin (((k + 1 : ℕ) + 1 + 1 : ℝ) * θ)
          = 2 * Real.cos θ * Real.sin ((k + 1 + 1) * θ) - Real.sin ((k + 1) * θ) := by
        have e1 : ((k + 1 : ℕ) + 1 + 1 : ℝ) * θ = (k + 1 + 1) * θ + θ := by push_cast; ring
        have e2 : ((k : ℝ) + 1) * θ = (k + 1 + 1) * θ - θ := by ring
        rw [e1, e2, Real.sin_add, Real.sin_sub]; ring
      rw [s, ← ih.1, ← ih.2, show crowd N (k + 1 + 1) = crowd N (k + 1) - crowd N k / N from rfl]
      have : crowd N k / N * (2 * Real.cos θ) ^ 2 = crowd N k := by rw [hN']; field_simp
      linear_combination -(2 * Real.cos θ) ^ k * Real.sin θ * this
  have sign : ∀ k : ℕ, 0 < (2 * Real.cos θ) ^ k * Real.sin θ := fun k => by positivity
  obtain ⟨n, hn⟩ : ∃ n : ℕ, n = ⌈Real.pi / θ⌉₊ := ⟨_, rfl⟩
  have up : Real.pi ≤ n * θ := by
    have := Nat.le_ceil (Real.pi / θ)
    rw [← hn, div_le_iff₀ t0] at this
    exact this
  have low : (n : ℝ) * θ < Real.pi + θ := by
    have := Nat.ceil_lt_add_one (div_nonneg Real.pi_pos.le t0.le)
    rw [← hn] at this
    have e := mul_lt_mul_of_pos_right this t0
    rwa [add_mul, div_mul_cancel₀ _ t0.ne', one_mul] at e
  have n3 : 3 ≤ n := by
    by_contra hlt
    have : (n : ℝ) ≤ 2 := by exact_mod_cast (by omega : n ≤ 2)
    nlinarith
  refine ⟨n, n3, ?_⟩
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 2 := ⟨n - 2, by omega⟩
  have before : ∀ j ≤ k, 0 < crowd N j := fun j hj => by
    have f := (form j).1
    have j1 : ((j : ℝ) + 1) * θ < Real.pi := by
      have : (j : ℝ) ≤ k := by exact_mod_cast hj
      push_cast at low
      nlinarith
    have : 0 < Real.sin (((j : ℝ) + 1) * θ) := Real.sin_pos_of_pos_of_lt_pi (by positivity) j1
    rw [← f] at this
    exact (pos_iff_pos_of_mul_pos this).mp (sign j)
  have last := never k before
  have f := (form k).2
  have nonneg : 0 ≤ Real.sin (((k : ℝ) + 1 + 1) * θ) := by
    rw [← f]; exact mul_nonneg (sign (k + 1)).le last
  have exact_fit : ((k + 2 : ℕ) : ℝ) * θ = Real.pi := by
    by_contra hne
    have gt : Real.pi < ((k + 2 : ℕ) : ℝ) * θ := lt_of_le_of_ne up (Ne.symm hne)
    have neg : Real.sin (((k + 2 : ℕ) : ℝ) * θ - 2 * Real.pi) < 0 :=
      Real.sin_neg_of_neg_of_neg_pi_lt (by linarith) (by linarith)
    rw [Real.sin_sub_two_pi] at neg
    push_cast at neg
    rw [show (k : ℝ) + 2 = k + 1 + 1 by ring] at neg
    linarith
  have k0 : ((k + 2 : ℕ) : ℝ) ≠ 0 := by positivity
  rw [show Real.pi / ((k + 2 : ℕ) : ℝ) = θ by rw [div_eq_iff k0]; linarith, hN']; ring

end Flat

/-! ## Larger records -/

section Larger

variable {n : ℕ}

/-- **Every trajectory of every finite record, for all times.** Let the step `g` lose nothing. Where is `v` after `k` steps? The
answer is a finite sum. Each
piece has one number `w = E + i T`. Its size follows `exp (k E)`: that is an arrow. It turns by `T` each time: that is a turn.
And it can walk, which is the count `k.choose j` for `j` below `n`: those are steps. Arrow, turn and step: a finite record has
no fourth way to go. -/
theorem every_trajectory (g : Matrix (Fin n) (Fin n) ℂ) (h : g.det ≠ 0) (v : Fin n → ℂ) :
    ∃ (S : Finset ℂ) (step : ℂ → ℕ → Fin n → ℂ), ∀ k : ℕ,
      g ^ k *ᵥ v = ∑ w ∈ S, Complex.exp (k * w) • ∑ j ∈ Finset.range n, (k.choose j : ℂ) • step w j := by
  have top : v ∈ ⨆ μ, Module.End.maxGenEigenspace (Matrix.mulVecLin g) μ := by
    rw [Module.End.iSup_maxGenEigenspace_eq_top]; trivial
  obtain ⟨φ, hφ, hv⟩ := (Submodule.mem_iSup_iff_exists_finsupp _ v).mp top
  have u : IsUnit g.det := isUnit_iff_ne_zero.mpr h
  have lin : ∀ (μ : ℂ) (k : ℕ) (x : Fin n → ℂ),
      ((Matrix.mulVecLin g - μ • (1 : Module.End ℂ (Fin n → ℂ))) ^ k) x = (g - μ • 1) ^ k *ᵥ x := fun μ k x => by
    have : Matrix.mulVecLin g - μ • (1 : Module.End ℂ (Fin n → ℂ)) = Matrix.mulVecLin (g - μ • 1) := by
      refine LinearMap.ext fun y => ?_
      rw [LinearMap.sub_apply, LinearMap.smul_apply, one_apply_eq_self, Matrix.mulVecLin_apply, Matrix.mulVecLin_apply,
        Matrix.sub_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec]
    rw [this, ← Matrix.mulVecLin_pow, Matrix.mulVecLin_apply]
  have dies : ∀ μ, (g - μ • 1) ^ n *ᵥ φ μ = 0 := fun μ => by
    have := hφ μ
    rw [Module.End.maxGenEigenspace_eq_genEigenspace_finrank, Module.End.mem_genEigenspace_nat, LinearMap.mem_ker, lin,
      Module.finrank_fin_fun] at this
    exact this
  have zero : φ 0 = 0 := by
    have := dies 0
    rw [zero_smul, sub_zero] at this
    have e : (g ^ n)⁻¹ *ᵥ (g ^ n *ᵥ φ 0) = φ 0 := by
      rw [Matrix.mulVec_mulVec, Matrix.nonsing_inv_mul _ (by rw [Matrix.det_pow]; exact u.pow n), Matrix.one_mulVec]
    rw [← e, this, Matrix.mulVec_zero]
  have ne0 : ∀ μ ∈ φ.support, μ ≠ 0 := fun μ hμ e => by
    rw [Finsupp.mem_support_iff, e] at hμ; exact hμ zero
  have piece : ∀ μ, μ ≠ 0 → ∀ k : ℕ, g ^ k *ᵥ φ μ = Complex.exp (k * Complex.log μ) •
      ∑ j ∈ Finset.range n, (k.choose j : ℂ) • (μ⁻¹ ^ j • ((g - μ • 1) ^ j *ᵥ φ μ)) := by
    intro μ hμ k
    have gone : ∀ j, n ≤ j → (g - μ • 1) ^ j *ᵥ φ μ = 0 := fun j hj => by
      obtain ⟨d, rfl⟩ := Nat.exists_eq_add_of_le' hj
      rw [pow_add, ← Matrix.mulVec_mulVec, dies, Matrix.mulVec_zero]
    have split : g ^ k = ∑ j ∈ Finset.range (k + 1), (μ ^ (k - j) * (k.choose j : ℂ)) • (g - μ • 1) ^ j := by
      have c : Commute (g - μ • 1) (μ • (1 : Matrix (Fin n) (Fin n) ℂ)) := (Commute.one_right _).smul_right μ
      conv_lhs => rw [show g = (g - μ • 1) + μ • 1 by abel, c.add_pow]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [smul_pow, one_pow, mul_smul_comm, mul_one, ← nsmul_eq_mul', ← Nat.cast_smul_eq_nsmul ℂ, smul_smul, mul_comm]
    have power : Complex.exp (k * Complex.log μ) = μ ^ k := by
      rw [Complex.exp_natCast_mul, Complex.exp_log hμ]
    rw [split, Matrix.sum_mulVec, power, Finset.smul_sum]
    have small : ∀ j ∈ Finset.range (k + 1), (((μ ^ (k - j) * (k.choose j : ℂ)) • (g - μ • 1) ^ j) *ᵥ φ μ)
        = μ ^ k • (k.choose j : ℂ) • (μ⁻¹ ^ j • ((g - μ • 1) ^ j *ᵥ φ μ)) := fun j hj => by
      have hj' : j ≤ k := Nat.lt_succ_iff.mp (Finset.mem_range.mp hj)
      rw [Matrix.smul_mulVec, smul_smul, smul_smul]
      congr 1
      rw [inv_pow, mul_assoc, mul_comm (k.choose j : ℂ), ← mul_assoc, pow_sub₀ _ hμ hj']
    rw [Finset.sum_congr rfl small]
    rcases le_total (k + 1) n with hkn | hkn
    · refine Finset.sum_subset (Finset.range_mono hkn) fun j _ hj => ?_
      rw [Nat.choose_eq_zero_of_lt (by simpa using hj), Nat.cast_zero, zero_smul, smul_zero]
    · refine (Finset.sum_subset (Finset.range_mono hkn) fun j _ hj => ?_).symm
      rw [gone j (by simpa using hj), smul_zero, smul_zero, smul_zero]
  classical
  refine ⟨φ.support.image Complex.log, fun w j => Complex.exp (-w) ^ j • ((g - Complex.exp w • 1) ^ j *ᵥ φ (Complex.exp w)),
    fun k => ?_⟩
  rw [Finset.sum_image fun a ha b hb e => by
    rw [← Complex.exp_log (ne0 a ha), e, Complex.exp_log (ne0 b hb)]]
  conv_lhs => rw [← hv, Finsupp.sum, Matrix.mulVec_sum]
  refine Finset.sum_congr rfl fun μ hμ => ?_
  rw [piece μ (ne0 μ hμ) k]
  simp only [Complex.exp_neg, Complex.exp_log (ne0 μ hμ)]

end Larger

/-! ## Where order never matters -/

section Plain

/-- **If order never matters, the whole is a list of plain worlds.** Let the law hold, and suppose that it never matters which
of two things is done first. Then there is a list of worlds. In each of them every loop has a number of its own, and numbers
join by multiplying. What a loop leaves is the sum of its numbers over the list. So where order does not matter, the one law
is nothing but counting. -/
theorem order_free_is_a_list {M : Type*} [CommMonoid M] [StarMul M] (W : M → ℂ) (law : Law W) :
    ∃ (worlds : Finset (M → ℂ)) (times : (M → ℂ) → ℕ),
      (∀ χ ∈ worlds, χ 1 = 1 ∧ (∀ g h, χ (g * h) = χ g * χ h) ∧ ∀ g, χ (star g) = star (χ g)) ∧
        ∀ g, W g = ∑ χ ∈ worlds, (times χ : ℂ) * χ g := by
  classical
  obtain ⟨n, H⟩ := law.rules
  obtain ⟨Q, hQ⟩ := (rules_iff_quantum W n).mp H
  have com : ∀ g h, Q.act g * Q.act h = Q.act h * Q.act g := fun g h => by rw [← map_mul, ← map_mul, mul_comm]
  let P : M × Bool → Matrix (Fin n) (Fin n) ℂ := fun i =>
    if i.2 then Q.act i.1 + Q.act (star i.1) else Complex.I • (Q.act i.1 - Q.act (star i.1))
  have herm : ∀ i, (P i).IsHermitian := by
    rintro ⟨g, b⟩
    cases b
    · simp only [P, Bool.false_eq_true, ite_false, Matrix.IsHermitian, Matrix.conjTranspose_smul, Matrix.conjTranspose_sub,
        ← Q.echo, star_star, Complex.star_def, Complex.conj_I]
      module
    · simp only [P, ite_true, Matrix.IsHermitian, Matrix.conjTranspose_add, ← Q.echo, star_star]
      abel
  have comP : ∀ i j, P i * P j = P j * P i := by
    rintro ⟨g, b⟩ ⟨h, c⟩
    cases b <;> cases c <;>
      simp only [P, Bool.false_eq_true, ite_false, ite_true, add_mul, mul_add, sub_mul, mul_sub, smul_mul_assoc,
        mul_smul_comm, com h g, com h (star g), com (star h) g, com (star h) (star g)] <;> module
  let T : M × Bool → EuclideanSpace ℂ (Fin n) →ₗ[ℂ] EuclideanSpace ℂ (Fin n) := fun i => (P i).toEuclideanLin
  have sym : ∀ i, (T i).IsSymmetric := fun i => Matrix.isSymmetric_toEuclideanLin_iff.mpr (herm i)
  have mulT : ∀ A B : Matrix (Fin n) (Fin n) ℂ, ∀ v, (A * B).toEuclideanLin v = A.toEuclideanLin (B.toEuclideanLin v) :=
    fun A B v => by
      apply (WithLp.ofLp_injective 2)
      simp [Matrix.mulVec_mulVec]
  have comT : Pairwise (Function.onFun Commute T) := fun i j _ => LinearMap.ext fun v => by
    change (P i).toEuclideanLin ((P j).toEuclideanLin v) = (P j).toEuclideanLin ((P i).toEuclideanLin v)
    rw [← mulT, ← mulT, comP]
  let V : (M × Bool → ℂ) → Submodule ℂ (EuclideanSpace ℂ (Fin n)) := fun c => ⨅ i, Module.End.eigenspace (T i) (c i)
  have int : DirectSum.IsInternal V := LinearMap.IsSymmetric.directSum_isInternal_of_pairwise_commute sym comT
  let num : (M × Bool → ℂ) → M → ℂ := fun c g => (c (g, true) - Complex.I * c (g, false)) / 2
  have eig : ∀ c v, v ∈ V c → ∀ i, (P i).toEuclideanLin v = c i • v := fun c v hv i =>
    Module.End.mem_eigenspace_iff.mp ((Submodule.mem_iInf _).mp hv i)
  have actE : ∀ c v, v ∈ V c → ∀ g, (Q.act g).toEuclideanLin v = num c g • v := fun c v hv g => by
    have e : Q.act g = (1 / 2 : ℂ) • (P (g, true) - Complex.I • P (g, false)) := by
      simp only [P, ite_true, Bool.false_eq_true, ite_false, smul_smul, Complex.I_mul_I]
      module
    rw [e, map_smul, map_sub, map_smul, LinearMap.smul_apply, LinearMap.sub_apply, LinearMap.smul_apply, eig c v hv,
      eig c v hv]
    simp only [num]
    module
  have fin : {c | V c ≠ ⊥}.Finite := WellFoundedGT.finite_ne_bot_of_iSupIndep int.submodule_iSupIndep
  have keeps : ∀ g c, Set.MapsTo (Q.act g).toEuclideanLin (V c) (V c) := fun g c v hv => by
    rw [actE c v hv]; exact (V c).smul_mem _ hv
  have total : ∀ g, W g = ∑ c ∈ fin.toFinset, (Module.finrank ℂ (V c) : ℂ) * num c g := fun g => by
    have t1 : W g = LinearMap.trace ℂ _ (Q.act g).toEuclideanLin := by
      rw [← hQ, Matrix.toEuclideanLin_eq_toLin_orthonormal, Matrix.trace_toLin_eq]
    rw [t1, LinearMap.trace_eq_sum_trace_restrict' int fin (keeps g)]
    refine Finset.sum_congr rfl fun c _ => ?_
    have : (Q.act g).toEuclideanLin.restrict (keeps g c) = num c g • LinearMap.id :=
      LinearMap.ext fun v => Subtype.ext (actE c v v.2 g)
    rw [this, map_smul, LinearMap.trace_id, smul_eq_mul, mul_comm]
  refine ⟨fin.toFinset.image num, fun χ => ∑ c ∈ fin.toFinset with num c = χ, Module.finrank ℂ (V c), fun χ hχ => ?_,
    fun g => ?_⟩
  · obtain ⟨c, hc, rfl⟩ := Finset.mem_image.mp hχ
    have hc' : V c ≠ ⊥ := by simpa using hc
    obtain ⟨v, hv, v0⟩ := (Submodule.ne_bot_iff _).mp hc'
    have one : ∀ a b : ℂ, a • v = b • v → a = b := fun a b h => smul_left_injective ℂ v0 h
    have real : ∀ i, (starRingEnd ℂ) (c i) = c i := fun i =>
      (sym i).conj_eigenvalue_eq_self
        (Module.End.hasEigenvalue_of_hasEigenvector ⟨Module.End.mem_eigenspace_iff.mpr (eig c v hv i), v0⟩)
    refine ⟨one _ _ ?_, fun g h => one _ _ ?_, fun g => ?_⟩
    · rw [← actE c v hv, map_one, one_smul]
      apply (WithLp.ofLp_injective 2); simp
    · rw [← actE c v hv, map_mul, mulT, actE c v hv, map_smul, actE c v hv, smul_smul, mul_comm]
    · have s1 : c (star g, true) = c (g, true) := one _ _ (by
        rw [← eig c v hv, ← eig c v hv]; simp only [P, ite_true, star_star, add_comm])
      have s2 : c (star g, false) = -c (g, false) := one _ _ (by
        rw [neg_smul, ← eig c v hv, ← eig c v hv, ← LinearMap.neg_apply, ← map_neg]
        simp only [P, Bool.false_eq_true, ite_false, star_star, ← smul_neg, neg_sub])
      simp only [num, s1, s2, Complex.star_def, map_div₀, map_sub, map_mul, Complex.conj_I, real]
      rw [show (starRingEnd ℂ) 2 = 2 from Complex.conj_ofNat 2]
      ring
  · rw [total, ← Finset.sum_fiberwise_of_maps_to (t := fin.toFinset.image num) (g := num)
      fun c hc => Finset.mem_image_of_mem _ hc]
    refine Finset.sum_congr rfl fun χ _ => ?_
    push_cast
    rw [Finset.sum_mul]
    exact Finset.sum_congr rfl fun c hc => by rw [(Finset.mem_filter.mp hc).2]

end Plain

/-! ## The traps -/

section Traps

variable {n : ℕ}

open scoped Matrix.Norms.L2Operator in
/-- **A finite whole comes back.** Let a whole take the same step again and again. Then it returns to where it was, as closely
as you like, and after any waiting time once more. So a finite whole has no beginning, no end and no arrow. -/
theorem whole_comes_back (U : Matrix (Fin n) (Fin n) ℂ) (hU : U ∈ Matrix.unitaryGroup (Fin n) ℂ) {ε : ℝ} (hε : 0 < ε)
    (T : ℕ) : ∃ t > T, ‖U ^ t - 1‖ < ε := by
  have hV : ∀ k, (U ^ (T + 1)) ^ k ∈ unitary (Matrix (Fin n) (Fin n) ℂ) := fun k => pow_mem (pow_mem hU _) k
  have size : ∀ k, (U ^ (T + 1)) ^ k ∈ Metric.closedBall (0 : Matrix (Fin n) (Fin n) ℂ) ‖(1 : Matrix (Fin n) (Fin n) ℂ)‖ :=
    fun k => by
      rw [mem_closedBall_zero_iff]
      have := CStarRing.norm_mem_unitary_mul (1 : Matrix (Fin n) (Fin n) ℂ) (hV k)
      rw [mul_one] at this
      exact this.le
  have : ProperSpace (Matrix (Fin n) (Fin n) ℂ) := FiniteDimensional.proper ℂ _
  obtain ⟨_, _, φ, mono, lim⟩ := tendsto_subseq_of_bounded Metric.isBounded_closedBall size
  obtain ⟨N, hN⟩ := Metric.cauchySeq_iff'.mp lim.cauchySeq ε hε
  have close := hN (N + 1) (Nat.le_succ N)
  have lt : φ N < φ (N + 1) := mono (Nat.lt_succ_self N)
  obtain ⟨d, hd⟩ := Nat.exists_eq_add_of_lt lt
  refine ⟨(T + 1) * (d + 1), by nlinarith, ?_⟩
  rw [dist_eq_norm] at close
  simp only [Function.comp] at close
  rw [hd, show φ N + d + 1 = φ N + (d + 1) by ring, pow_add, show (U ^ (T + 1)) ^ φ N * (U ^ (T + 1)) ^ (d + 1)
    - (U ^ (T + 1)) ^ φ N = (U ^ (T + 1)) ^ φ N * ((U ^ (T + 1)) ^ (d + 1) - 1) by rw [mul_sub, mul_one],
    CStarRing.norm_mem_unitary_mul _ (hV _), ← pow_mul] at close
  exact close

open scoped Matrix.Norms.L2Operator in
/-- And so does everything that a loop leaves: after any waiting time it is once more as good as if nothing had been done. -/
theorem value_comes_back (U : Matrix (Fin n) (Fin n) ℂ) (hU : U ∈ Matrix.unitaryGroup (Fin n) ℂ) {ε : ℝ} (hε : 0 < ε)
    (T : ℕ) : ∃ t > T, ‖trace (U ^ t) - n‖ < ε := by
  have c : Continuous fun X : Matrix (Fin n) (Fin n) ℂ => trace X := Continuous.matrix_trace continuous_id
  obtain ⟨δ, hδ, near⟩ := Metric.continuousAt_iff.mp (c.continuousAt (x := 1)) ε hε
  obtain ⟨t, ht, back⟩ := whole_comes_back U hU hδ T
  refine ⟨t, ht, ?_⟩
  have := near (x := U ^ t) (by rw [dist_eq_norm]; exact back)
  rwa [dist_eq_norm, Matrix.trace_one, Fintype.card_fin] at this

open scoped Matrix.Norms.L2Operator in
/-- **Nothing in a finite whole can be stretched.** If a step changes something by nothing but a factor, the factor is a pure
turn. -/
theorem nothing_stretches (U A : Matrix (Fin n) (Fin n) ℂ) (hU : U ∈ Matrix.unitaryGroup (Fin n) ℂ) (hA : A ≠ 0) {c : ℂ}
    (h : U * A * star U = c • A) : ‖c‖ = 1 := by
  have e : ‖U * A * star U‖ = ‖c • A‖ := by rw [h]
  rw [CStarRing.norm_mul_mem_unitary _ (Unitary.star_mem hU), CStarRing.norm_mem_unitary_mul _ hU, norm_smul] at e
  exact (mul_eq_right₀ (norm_ne_zero_iff.mpr hA)).mp e.symm

/-- **Nothing in a whole drifts apart.** Two histories stay exactly as alike as they were. There is no chaos in a whole. -/
theorem nothing_drifts_apart (U : Matrix (Fin n) (Fin n) ℂ) (hU : U ∈ Matrix.unitaryGroup (Fin n) ℂ) (x y : Fin n → ℂ)
    (t : ℕ) : star (U ^ t *ᵥ x) ⬝ᵥ (U ^ t *ᵥ y) = star x ⬝ᵥ y := by
  have : (U ^ t)ᴴ * U ^ t = 1 := Matrix.mem_unitaryGroup_iff'.mp (pow_mem hU t)
  rw [Matrix.star_mulVec, ← Matrix.dotProduct_mulVec, Matrix.mulVec_mulVec, this, Matrix.one_mulVec]

/-- A turn that leaves as much behind as staying put is staying put. -/
theorem still_of_trace {A : Matrix (Fin n) (Fin n) ℂ} (hA : A ∈ Matrix.unitaryGroup (Fin n) ℂ) (h : trace A = n) : A = 1 := by
  have u : Aᴴ * A = 1 := Matrix.mem_unitaryGroup_iff'.mp hA
  have z : trace ((A - 1)ᴴ * (A - 1)) = 0 := by
    rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_one, sub_mul, mul_sub, mul_sub, u, mul_one, one_mul, mul_one,
      Matrix.trace_sub, Matrix.trace_sub, Matrix.trace_sub, Matrix.trace_conjTranspose, h, Matrix.trace_one]
    simp
  exact sub_eq_zero.mp (Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp z)

/-- **Exact relativity and a finite whole do not go together.** In relativity, who moves sees steps along a ray of light
stretched by a factor `exp s`. Suppose that a finite whole could do that exactly, for all amounts `s`. Then no step along the
ray does anything at all. -/
theorem no_exact_boost (boost : ℝ → Matrix (Fin n) (Fin n) ℂ) (step : ℝ → Matrix (Fin n) (Fin n) ℂ)
    (hb : ∀ s, boost s ∈ Matrix.unitaryGroup (Fin n) ℂ) (hs : ∀ a, step a ∈ Matrix.unitaryGroup (Fin n) ℂ)
    (start : step 0 = 1) (smooth : ContinuousAt step 0)
    (stretch : ∀ s a, boost s * step a * star (boost s) = step (Real.exp s * a)) (a : ℝ) : step a = 1 := by
  refine still_of_trace (hs a) ?_
  have same : ∀ s, trace (step (Real.exp s * a)) = trace (step a) := fun s => by
    rw [← stretch, Matrix.trace_mul_comm, ← Matrix.mul_assoc, Matrix.mem_unitaryGroup_iff'.mp (hb s), Matrix.one_mul]
  have shrink : Filter.Tendsto (fun s : ℝ => Real.exp s * a) Filter.atBot (nhds 0) := by
    simpa using Real.tendsto_exp_atBot.mul_const a
  have c : ContinuousAt (fun x => trace (step x)) 0 :=
    (Continuous.matrix_trace continuous_id).continuousAt.comp smooth
  have lim := c.tendsto.comp shrink
  rw [start, Matrix.trace_one, Fintype.card_fin] at lim
  exact tendsto_nhds_unique (l := (Filter.atBot : Filter ℝ)) (f := fun _ : ℝ => trace (step a)) tendsto_const_nhds
    (lim.congr fun s => same s)

/-- **Even doubling makes a clock with finitely many ticks.** Suppose that something in a finite whole turns one step into
two. Then after finitely many steps you are back exactly. You can double on the face of a clock, but not on a line. -/
theorem no_doubling (U V : Matrix (Fin n) (Fin n) ℂ) (hU : U ∈ Matrix.unitaryGroup (Fin n) ℂ)
    (hV : V ∈ Matrix.unitaryGroup (Fin n) ℂ) (h : U * V * star U = V ^ 2) : ∃ m, 0 < m ∧ V ^ m = 1 := by
  have uU : star U * U = 1 := Matrix.mem_unitaryGroup_iff'.mp hU
  have same : (V ^ 2).charpoly = V.charpoly := by
    rw [← h, Matrix.charpoly_mul_comm, ← Matrix.mul_assoc, uU, Matrix.one_mul]
  have sq : ∀ z ∈ V.charpoly.roots, z ^ 2 ∈ V.charpoly.roots := fun z hz => by
    have nz := V.charpoly_monic.ne_zero
    rw [Polynomial.mem_roots nz, ← Matrix.mem_spectrum_iff_isRoot_charpoly] at hz ⊢
    have h1 : z ^ 2 ∈ spectrum ℂ (V ^ 2) := spectrum.pow_mem_pow V 2 hz
    rw [Matrix.mem_spectrum_iff_isRoot_charpoly, same] at h1
    rwa [Matrix.mem_spectrum_iff_isRoot_charpoly]
  have home : ∀ z ∈ V.charpoly.roots, ∃ m, 0 < m ∧ z ^ m = 1 := fun z hz => by
    have z0 : z ≠ 0 := by
      rintro rfl
      have nz := V.charpoly_monic.ne_zero
      rw [Polynomial.mem_roots nz, Polynomial.IsRoot, ← Polynomial.coeff_zero_eq_eval_zero] at hz
      have dv : V.det = 0 := by rw [Matrix.det_eq_sign_charpoly_coeff, hz, mul_zero]
      have := congrArg Matrix.det (Matrix.mem_unitaryGroup_iff.mp hV)
      rw [Matrix.det_mul, dv, zero_mul, Matrix.det_one] at this
      exact zero_ne_one this
    have all : ∀ k : ℕ, z ^ 2 ^ k ∈ V.charpoly.roots.toFinset := fun k => by
      rw [Multiset.mem_toFinset]
      induction k with
      | zero => simpa using hz
      | succ k ih => rw [pow_succ, pow_mul]; exact sq _ ih
    obtain ⟨i, -, j, -, hij, e⟩ := Set.infinite_univ.exists_ne_map_eq_of_mapsTo (s := (Set.univ : Set ℕ))
      (t := (V.charpoly.roots.toFinset : Set ℂ)) (f := fun k : ℕ => z ^ 2 ^ k) (fun k _ => all k) (Finset.finite_toSet _)
    have main : ∀ i j : ℕ, i < j → z ^ 2 ^ i = z ^ 2 ^ j → ∃ m, 0 < m ∧ z ^ m = 1 := fun i j lt e => by
      have l2 : 2 ^ i < 2 ^ j := Nat.pow_lt_pow_right (by norm_num) lt
      refine ⟨2 ^ j - 2 ^ i, Nat.sub_pos_of_lt l2, ?_⟩
      rw [pow_sub₀ _ z0 l2.le, ← e, mul_inv_cancel₀ (pow_ne_zero _ z0)]
    rcases lt_or_gt_of_ne hij with lt | lt
    · exact main i j lt e
    · exact main j i lt e.symm
  choose! m hm using home
  refine ⟨∏ z ∈ V.charpoly.roots.toFinset, m z, Finset.prod_pos fun z hz => (hm z (Multiset.mem_toFinset.mp hz)).1, ?_⟩
  refine still_of_trace (pow_mem hV _) ?_
  rw [Matrix.trace_eq_sum_roots_charpoly]
  have one : ∀ z ∈ (V ^ ∏ z ∈ V.charpoly.roots.toFinset, m z).charpoly.roots, z = 1 := fun z hz => by
    have nz := (V ^ ∏ z ∈ V.charpoly.roots.toFinset, m z).charpoly_monic.ne_zero
    rw [Polynomial.mem_roots nz, ← Matrix.mem_spectrum_iff_isRoot_charpoly, spectrum.map_pow_of_pos V
      (Finset.prod_pos fun z hz => (hm z (Multiset.mem_toFinset.mp hz)).1)] at hz
    obtain ⟨y, hy, rfl⟩ := hz
    have hy' : y ∈ V.charpoly.roots := by
      rw [Polynomial.mem_roots V.charpoly_monic.ne_zero, ← Matrix.mem_spectrum_iff_isRoot_charpoly]; exact hy
    obtain ⟨q, hq⟩ := Finset.dvd_prod_of_mem m (Multiset.mem_toFinset.mpr hy')
    change y ^ _ = 1
    rw [hq, pow_mul, (hm y hy').2, one_pow]
  rw [Multiset.eq_replicate_card.mpr one, Multiset.sum_replicate, nsmul_one]
  congr 1
  rw [← (IsAlgClosed.splits _).natDegree_eq_card_roots, Matrix.charpoly_natDegree_eq_dim, Fintype.card_fin]

/-- **No full self-portrait.** Let every thing of some kind say something about things of its own kind, yes or no. Whatever
they say, there is one question about them that none of them answers. (Cantor, 1891.) -/
theorem no_full_portrait {X : Type*} (tells : X → X → Prop) : ∃ question : X → Prop, ∀ x, tells x ≠ question :=
  ⟨fun x => ¬ tells x x, fun x h => iff_not_self (congrFun h x).to_iff⟩

/-- **To know the whole is never to be surprised.** Someone is a part of the whole: what is possible is a set of pairs, of
them and of the rest. They can know the whole from themselves exactly if the rest is settled by them. Then nothing outside
can ever bring them news. -/
theorem portrait_iff_no_news {Me Rest : Type*} [Nonempty Rest] (possible : Set (Me × Rest)) :
    (∀ w ∈ possible, ∀ w' ∈ possible, w.1 = w'.1 → w = w') ↔ ∃ rest : Me → Rest, ∀ w ∈ possible, w.2 = rest w.1 := by
  classical
  constructor
  · intro h
    refine ⟨fun me => if hm : ∃ w ∈ possible, w.1 = me then hm.choose.2 else Classical.arbitrary _, fun w hw => ?_⟩
    have hm : ∃ w' ∈ possible, w'.1 = w.1 := ⟨w, hw, rfl⟩
    simp only [dite_eq_left hm]
    exact congrArg Prod.snd (h w hw _ hm.choose_spec.1 hm.choose_spec.2.symm)
  · rintro ⟨rest, h⟩ w hw w' hw' e
    exact Prod.ext e (by rw [h w hw, h w' hw', e])

/-- **Two clocks leave a step.** Stretch everything about one place, then shrink it back about another. Nothing is stretched
any more, but everything has moved, and by the same amount. So two clocks of the same kind that stand at different places
already make a distance. -/
theorem two_clocks_leave_a_step {E : Type*} [AddCommGroup E] (stretch : E ≃+ E) (p q x : E) :
    q + stretch.symm (p + stretch (x - p) - q) = x + (stretch.symm (p - q) - (p - q)) := by
  rw [show p + stretch (x - p) - q = (p - q) + stretch (x - p) by abel, map_add, AddEquiv.symm_apply_apply]
  abel

end Traps

end InsideKernel.Reconstruction
