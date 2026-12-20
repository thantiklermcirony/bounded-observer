import Mathlib

/-!
# Even return moments and first arrival at a shell

All matrices act on the same finite set of vertices. The core matrix may be
padded with zero rows and columns on the shell. A return is a matrix power,
so its interpretation as a walk count needs the corresponding adjacency data.
-/

namespace ShellEcho
open Matrix

variable {V : Type*} [Fintype V] [DecidableEq V]
variable {H C : Matrix V V ℝ} {p w : V → ℝ} {m : ℕ}

/-- The return observed by the probe p at step j. -/
def echo (H : Matrix V V ℝ) (p : V → ℝ) (j : ℕ) : ℝ :=
  p ⬝ᵥ ((H ^ j) *ᵥ p)

theorem root_echo (H : Matrix V V ℝ) (r : V) (j : ℕ) :
    echo H (Pi.single r 1) j = (H ^ j) r r := by
  rw [echo, single_dotProduct, one_mul, mulVec_single_one]
  rfl

/-- Symmetry allows the returning walk to be split into two equal halves. -/
theorem even_echo (hH : H.IsSymm) (p : V → ℝ) (m : ℕ) :
    echo H p (2 * m) = ((H ^ m) *ᵥ p) ⬝ᵥ ((H ^ m) *ᵥ p) := by
  rw [echo, two_mul, pow_add, ← mulVec_mulVec, dotProduct_mulVec,
    ← mulVec_transpose, (hH.pow m).eq]

/-- The excess is a squared norm if the new amplitude is orthogonal to
the core response. The shell can have arbitrary real weights. -/
theorem shell_excess (hH : H.IsSymm) (hC : C.IsSymm)
    (split : (H ^ m) *ᵥ p = (C ^ m) *ᵥ p + w)
    (orth : ((C ^ m) *ᵥ p) ⬝ᵥ w = 0) :
    echo H p (2 * m) - echo C p (2 * m) = ∑ i, (w i) ^ 2 := by
  rw [even_echo hH, even_echo hC, split, add_dotProduct, dotProduct_add,
    dotProduct_add, dotProduct_comm w ((C ^ m) *ᵥ p), orth]
  simp [dotProduct, sq]

def indicator (S : Finset V) (i : V) : ℝ := if i ∈ S then 1 else 0

theorem shell_count (hH : H.IsSymm) (hC : C.IsSymm) (S : Finset V)
    (split : (H ^ m) *ᵥ p = (C ^ m) *ᵥ p + indicator S)
    (disjoint : ∀ i ∈ S, ((C ^ m) *ᵥ p) i = 0) :
    echo H p (2 * m) - echo C p (2 * m) = S.card := by
  have orth : ((C ^ m) *ᵥ p) ⬝ᵥ indicator S = 0 := by
    apply Finset.sum_eq_zero
    intro i _
    by_cases hi : i ∈ S
    · simp [disjoint i hi]
    · simp [indicator, hi]
  rw [shell_excess hH hC split orth]
  simp [indicator, ite_pow]

/-- Until the added couplings act on the core response, the two walks agree. -/
theorem unchanged_before
    (early : ∀ j < m, (H - C) *ᵥ ((C ^ j) *ᵥ p) = 0) :
    (H ^ m) *ᵥ p = (C ^ m) *ᵥ p := by
  induction m with
  | zero => simp
  | succ j ih =>
    have e := early j (Nat.lt_succ_self j)
    rw [sub_mulVec, sub_eq_zero] at e
    rw [pow_succ', pow_succ' C, ← mulVec_mulVec, ← mulVec_mulVec,
      ih (fun k hk => early k (Nat.lt_succ_of_lt hk)), e]

theorem first_arrival
    (early : ∀ j < m, (H - C) *ᵥ ((C ^ j) *ᵥ p) = 0)
    (hit : (H - C) *ᵥ ((C ^ m) *ᵥ p) = w) :
    (H ^ (m + 1)) *ᵥ p = (C ^ (m + 1)) *ᵥ p + w := by
  rw [pow_succ', pow_succ' C, ← mulVec_mulVec, ← mulVec_mulVec,
    unchanged_before early, ← hit, sub_mulVec, add_sub_cancel]

/-- For a root probe, the diagonal moment difference counts each shell vertex
once when the added coupling first delivers unit amplitude there. -/
theorem root_shell_count (hH : H.IsSymm) (hC : C.IsSymm) (r : V) (S : Finset V)
    (emptyRows : ∀ i ∈ S, ∀ j, C i j = 0)
    (early : ∀ j < m, (H - C) *ᵥ ((C ^ j) *ᵥ Pi.single r 1) = 0)
    (hit : (H - C) *ᵥ ((C ^ m) *ᵥ Pi.single r 1) = indicator S) :
    (H ^ (2 * (m + 1))) r r - (C ^ (2 * (m + 1))) r r = (S.card : ℝ) := by
  rw [← root_echo, ← root_echo]
  refine shell_count hH hC S (first_arrival early hit) ?_
  intro i hi
  rw [pow_succ', ← mulVec_mulVec]
  simp [mulVec, dotProduct, emptyRows i hi]

#print axioms root_echo
#print axioms even_echo
#print axioms shell_excess
#print axioms shell_count
#print axioms unchanged_before
#print axioms first_arrival
#print axioms root_shell_count

end ShellEcho
