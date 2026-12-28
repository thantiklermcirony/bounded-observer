import InsideKernel.Law
import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Data.Matrix.Mul
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith

/-!
R341. A bound on the earliest nonzero moment using only observed blocks.

A directed edge i → j means that the block P i * A * P j is nonzero
(the indices are in multiplication order). The projectors may have
arbitrary ranks. We use resolution and cross-orthogonality explicitly.
No graph metric, tensor factorization, or summands of A are required.
-/

namespace Reach341
noncomputable section

variable {I : Type*} {n : ℕ}

def Walk (edge : I → I → Prop) : ℕ → I → I → Prop
  | 0, i, j => i = j
  | r+1, i, j => ∃ k, edge i k ∧ Walk edge r k j

/-- A real score that changes by at most b along each allowed edge.
One-sided bounds suffice in the directed case. -/
theorem walk_bound {edge : I → I → Prop} {i j : I} (c : I → ℝ) {b : ℝ}
    (step : ∀ s t, edge s t → c s - c t ≤ b)
    (path : Walk edge n i j) :
    c i - c j ≤ (n:ℝ)*b := by
  induction n generalizing i with
  | zero =>
    change i = j at path
    simp [path]
  | succ n ih =>
    obtain ⟨k,hik,hkj⟩ := path
    rw [Nat.cast_succ, add_mul, one_mul]
    linarith [step i k hik, ih hkj]

section Blocks
variable [Fintype I] {R : Type*} [Semiring R] {P : I → R} {A : R} {i j : I}

def active (P : I → R) (A : R) (s t : I) : Prop := P s * A * P t ≠ 0

/-- Any nonzero moment has a path. Different paths can cancel. -/
theorem block_walk
    (total : ∑ k, P k = 1) (disjoint : ∀ s t, s ≠ t → P s * P t = 0)
    (nz : P i * A^n * P j ≠ 0) :
    Walk (active P A) n i j := by
  induction n generalizing i with
  | zero =>
    change i = j
    by_contra h
    exact nz (by rw [pow_zero, mul_one, disjoint i j h])
  | succ n ih =>
    by_contra no
    apply nz
    calc
      P i * A^(n+1) * P j = (P i * A) * (∑ k, P k) * (A^n * P j) := by
        rw [total, pow_succ', mul_one]
        simp only [mul_assoc]
      _ = 0 := by
        rw [Finset.mul_sum, Finset.sum_mul]
        refine Finset.sum_eq_zero fun k _ => ?_
        by_cases h : P i * A * P k = 0
        · rw [h, zero_mul]
        have z : P k * A^n * P j = 0 := by
          by_contra nz'
          exact no ⟨k, h, ih nz'⟩
        calc
          _ = P i * A * (P k * A^n * P j) := by simp only [mul_assoc]
          _ = 0 := by rw [z, mul_zero]

theorem forbidden_block
    (total : ∑ k, P k = 1) (disjoint : ∀ s t, s ≠ t → P s * P t = 0)
    (c : I → ℝ) {b : ℝ}
    (step : ∀ s t, active P A s t → c s - c t ≤ b)
    (early : (n:ℝ)*b < c i - c j) :
    P i * A^n * P j = 0 := by
  by_contra nz
  exact early.not_ge (walk_bound c step (block_walk total disjoint nz))

end Blocks

section Founding
open InsideKernel.Reconstruction
open scoped ComplexOrder
variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ} [Fintype I]

/-- A resolution can be checked by traces and mutually exclusive sharp readings. -/
theorem complete_readings {d : ℕ} (P : I → Matrix (Fin d) (Fin d) ℂ)
    (sa : ∀ i, (P i).conjTranspose = P i)
    (idem : ∀ i, P i * P i = P i)
    (sep : ∀ i j, i ≠ j → P i * P j = 0)
    (mass : ∑ i, (P i).trace = (1 : Matrix (Fin d) (Fin d) ℂ).trace) :
    ∑ i, P i = 1 := by
  classical
  let S := ∑ i, P i
  have hs : S.conjTranspose = S := by
    simp only [S, Matrix.conjTranspose_sum, sa]
  have h2 : S*S = S := by
    unfold S
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, Finset.sum_eq_single i, idem]
    · exact fun j _ h => sep i j (Ne.symm h)
    · simp
  have hc : (1-S).conjTranspose * (1-S) = (1-S) := by
    rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_one, hs,
        sub_mul, one_mul, mul_sub, mul_one, h2, sub_self, sub_zero]
  have ht : (1-S).trace = 0 := by
    rw [Matrix.trace_sub, show S.trace = _ from Matrix.trace_sum _ _, mass, sub_self]
  have he : 1-S = 0 := Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp (by rw [hc, ht])
  exact (sub_eq_zero.mp he).symm

/-- Equality seen in the returns, without addition inside the monoid. -/
def same (W : M → ℂ) (x y : M) : Prop :=
  W (star x * x) - W (star y * x) - (W (star x * y) - W (star y * y)) = 0

theorem same_iff {d : ℕ} (Q : QuantumWeb M d) (table : ∀ g, (Q.act g).trace = W g)
    (x y : M) : same W x y ↔ Q.act x = Q.act y := by
  rw [← sub_eq_zero, ← Matrix.trace_conjTranspose_mul_self_eq_zero_iff]
  unfold same
  simp only [← table, map_mul, Q.echo, Matrix.conjTranspose_sub, sub_mul, mul_sub,
    Matrix.trace_sub]

/-- The conclusion and all weight hypotheses refer only to original monoid words.
No matrix dimension, faithfulness, distance or timestamp is supplied. -/
theorem law_path (law : Law W) (p : I → M) (a : M) {i j : I}
    (sa : ∀ s, same W (star (p s)) (p s))
    (idem : ∀ s, same W (p s * p s) (p s))
    (sep : ∀ s t, s ≠ t → W (star (p s * p t) * (p s * p t)) = 0)
    (mass : ∑ s, W (p s) = W 1)
    (nz : W (star (p i * a^n * p j) * (p i * a^n * p j)) ≠ 0) :
    Walk (fun s t => W (star (p s * a * p t) * (p s * a * p t)) ≠ 0) n i j := by
  obtain ⟨d,Q,table⟩ := (one_law_iff_quantum W).mp law
  have faithful (x : M) : W (star x * x) = 0 ↔ Q.act x = 0 := by
    rw [← table, map_mul, Q.echo, Matrix.trace_conjTranspose_mul_self_eq_zero_iff]
  let P := fun s => Q.act (p s)
  have disj : ∀ s t, s ≠ t → P s * P t = 0 := by
    intro s t h
    simpa only [P, map_mul] using (faithful _).mp (sep s t h)
  have total : ∑ s, P s = 1 := by
    apply complete_readings P _ _ disj
    · simpa only [P, table, map_one] using
        (show ∑ s, (Q.act (p s)).trace = (Q.act 1).trace by simpa only [table] using mass)
    · intro s
      change (Q.act (p s)).conjTranspose = Q.act (p s)
      rw [← Q.echo, (same_iff Q table _ _).mp (sa s)]
    · intro s
      change Q.act (p s) * Q.act (p s) = Q.act (p s)
      rw [← map_mul, (same_iff Q table _ _).mp (idem s)]
  have step : (fun s t => W (star (p s * a * p t) * (p s * a * p t)) ≠ 0) =
      active P (Q.act a) := by
    funext s t
    simp only [Ne, faithful, map_mul, active, P]
  rw [step]
  apply block_walk total disj
  simpa only [P, map_mul, map_pow] using mt (faithful _).mpr nz

theorem law_forbidden (law : Law W) (p : I → M) (a : M) {i j : I}
    (sa : ∀ s, same W (star (p s)) (p s))
    (idem : ∀ s, same W (p s * p s) (p s))
    (sep : ∀ s t, s ≠ t → W (star (p s * p t) * (p s * p t)) = 0)
    (mass : ∑ s, W (p s) = W 1)
    (score : I → ℝ) {b : ℝ}
    (step : ∀ s t, W (star (p s * a * p t) * (p s * a * p t)) ≠ 0 →
        score s - score t ≤ b)
    (early : (n:ℝ) * b < score i - score j) :
    W (star (p i * a^n * p j) * (p i * a^n * p j)) = 0 := by
  by_contra nz
  exact early.not_ge (walk_bound score step (law_path law p a sa idem sep mass nz))

end Founding

section Weights
variable [Fintype I]

/-- Total unnormalised weight above a proposed one-sided bandwidth.
Apply to both directions, or use a symmetric weight, for absolute reach. -/
def tail (c : I → ℝ) (w : I → I → ℝ) (b : ℝ) : ℝ :=
  ∑ s, ∑ t, if b < c s - c t then w s t else 0

theorem tail_iff (c : I → ℝ) (w : I → I → ℝ) (b : ℝ)
    (pos : ∀ s t, 0 ≤ w s t) :
    tail c w b = 0 ↔ ∀ s t, 0 < w s t → c s - c t ≤ b := by
  have hw (s t : I) : 0 ≤ if b < c s - c t then w s t else 0 :=
    by split <;> simp [pos]
  unfold tail
  constructor
  · intro hz s t ht
    have col := (Finset.sum_eq_zero_iff_of_nonneg
      (fun r _ => Finset.sum_nonneg (fun u _ => hw r u))).mp hz s (Finset.mem_univ s)
    have value := (Finset.sum_eq_zero_iff_of_nonneg
      (fun u _ => hw s u)).mp col t (Finset.mem_univ t)
    by_contra! h
    rw [ite_eq_left h] at value
    exact ht.ne' value
  · intro step
    refine Finset.sum_eq_zero fun s _ => Finset.sum_eq_zero fun t _ => ?_
    split
    · rename_i h
      exact le_antisymm (le_of_not_gt (fun h' => h.not_ge (step s t h'))) (pos s t)
    · rfl

end Weights

section Entries
variable [Fintype I] [DecidableEq I] {R : Type*} [Semiring R]
  {M : Matrix I I R} {i j : I}

theorem entry_walk (nz : (M^n) i j ≠ 0) :
    Walk (fun s t => M s t ≠ 0) n i j := by
  induction n generalizing i with
  | zero =>
    change i = j
    by_contra h
    exact nz (by rw [pow_zero, Matrix.one_apply, ite_eq_right h])
  | succ n ih =>
    by_contra no
    apply nz
    rw [pow_succ', Matrix.mul_apply]
    refine Finset.sum_eq_zero fun k _ => ?_
    by_cases h : M i k = 0
    · rw [h, zero_mul]
    have z : (M^n) k j = 0 := by
      by_contra nz'
      exact no ⟨k, h, ih nz'⟩
    rw [z, mul_zero]

theorem forbidden_entry (c : I → ℝ) {b : ℝ}
    (step : ∀ s t, M s t ≠ 0 → c s - c t ≤ b)
    (early : (n:ℝ)*b < c i - c j) :
    (M^n) i j = 0 := by
  by_contra nz
  exact early.not_ge (walk_bound c step (entry_walk nz))

/-- Direct link from a sum of squared matrix entries to the moment test. -/
theorem from_sq_tail {H : Matrix I I ℂ} (c : I → ℝ) {m b : ℝ}
    (zero : tail c (fun s t => ‖H s t‖^2) b = 0)
    (top : c i = m) (bot : c j = 0) (early : (n:ℝ)*b < m) :
    (H^n) i j = 0 := by
  have step := (tail_iff c (fun s t => ‖H s t‖^2) b (fun _ _ => sq_nonneg _)).mp zero
  exact forbidden_entry c (b := b)
    (fun s t nz => step s t (pow_pos (norm_pos_iff.mpr nz) 2))
    (by simpa only [top, bot, sub_zero] using early)

end Entries

section Hilbert
open scoped InnerProductSpace
variable [Fintype I] {K : Type*} [NormedAddCommGroup K] [InnerProductSpace ℂ K]
  {P : I → K →ₗ[ℂ] K} {H : K →ₗ[ℂ] K} {i j : I}

/-- The initial and final moments agree under the same isometry.
The hypothesis is satisfied by evolution under a static generator. -/
theorem transport (U : K →ₗᵢ[ℂ] K) (x y : K)
    (fixes : ∀ z, H (U z) = U (H z)) (n : ℕ) :
    ⟪U x, (H^n) (U y)⟫_ℂ = ⟪x, (H^n) y⟫_ℂ := by
  have h : (H^n) (U y) = U ((H^n) y) := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [pow_succ']
      change H ((H^n) (U y)) = U (H ((H^n) y))
      rw [ih, fixes]
  rw [h, U.inner_map_map]

/-- No path of the required length rules out the moment even when
the scalar bound happens to permit one. -/
theorem launch_walk
    (total : ∑ k, P k = 1) (disjoint : ∀ s t, s ≠ t → P s * P t = 0)
    (symm : ∀ s a d, ⟪a, P s d⟫_ℂ = ⟪P s a, d⟫_ℂ)
    (U : K →ₗᵢ[ℂ] K) (x y : K)
    (fixes : ∀ z, H (U z) = U (H z))
    (yes : P i (U x) = U x) (no : P j (U y) = U y)
    (nz : ⟪x, (H^n) y⟫_ℂ ≠ 0) :
    Walk (active P H) n i j := by
  apply block_walk total disjoint
  intro z
  apply nz
  rw [← transport U x y fixes]
  calc
    _ = ⟪U x, (P i * H^n * P j) (U y)⟫_ℂ := by
      change _ = ⟪U x, P i ((H^n) (P j (U y)))⟫_ℂ
      rw [symm, yes, no]
    _ = 0 := by rw [z]; simp

/-- A faithful block weight and an empty tail force a forbidden
initial moment, for arbitrary ranks of the output projections. -/
theorem launch
    (total : ∑ k, P k = 1) (disjoint : ∀ s t, s ≠ t → P s * P t = 0)
    (symm : ∀ s a d, ⟪a, P s d⟫_ℂ = ⟪P s a, d⟫_ℂ)
    (U : K →ₗᵢ[ℂ] K) (x y : K)
    (fixes : ∀ z, H (U z) = U (H z))
    (yes : P i (U x) = U x) (no : P j (U y) = U y)
    (c : I → ℝ) (w : I → I → ℝ) {b m : ℝ}
    (pos : ∀ s t, 0 ≤ w s t)
    (detect : ∀ s t, active P H s t → 0 < w s t)
    (zero : tail c w b = 0) (top : c i = m) (bot : c j = 0)
    (early : (n:ℝ)*b < m) :
    ⟪x, (H^n) y⟫_ℂ = 0 := by
  by_contra nz
  have path := launch_walk total disjoint symm U x y fixes yes no nz
  have step := (tail_iff c w b pos).mp zero
  have bound := walk_bound c (b := b) (fun s t h => step s t (detect s t h)) path
  rw [top, bot, sub_zero] at bound
  exact early.not_ge bound

end Hilbert

end

#print axioms walk_bound
#print axioms block_walk
#print axioms forbidden_block
#print axioms complete_readings
#print axioms same_iff
#print axioms law_path
#print axioms law_forbidden
#print axioms tail_iff
#print axioms entry_walk
#print axioms forbidden_entry
#print axioms from_sq_tail
#print axioms transport
#print axioms launch_walk
#print axioms launch

end Reach341
