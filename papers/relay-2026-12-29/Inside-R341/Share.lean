import Mathlib.Data.Nat.Choose.Central
import Mathlib.Data.Nat.Sqrt
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.Order.Ring.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.GCongr

/-!
R341. One moderately sized object is enough for a lower share bound.

The total is T = M+1 and j means that n = j+1 sites are occupied.
There are choose M j ways of distributing the remaining T-n identical
units among n sites. Z n is any nonnegative weight on size n objects.
The count formula, graph geometry and equilibrium interpretation are
external to this arithmetic. No lower bound at size T is needed.
-/
namespace Share341
open Finset
noncomputable section

variable {M q s : ℕ} {Z : ℕ → ℝ}

def term (Z : ℕ → ℝ) (M j : ℕ) : ℝ := M.choose j * Z (j+1)
def mass (Z : ℕ → ℝ) (M : ℕ) := ∑ j ∈ range (M+1), term Z M j
def small (Z : ℕ → ℝ) (M : ℕ) :=
  ∑ j ∈ range (M+1), if 8*(j+1) ≤ M+1 then term Z M j else 0

/-- Tilt each binomial term by a rational factor. -/
theorem tilt {j : ℕ} (hj : 8*(j+1) ≤ M+1) :
    (10:ℝ)^(j+1) ≤ (1779/1000:ℝ)^(M+1) * (1/10:ℝ)^j := by
  have h : (100:ℝ)^(j+1) ≤ (1779/1000:ℝ)^(M+1) := by
    calc
      _ ≤ ((1779/1000:ℝ)^8)^(j+1) := pow_le_pow_left₀ (by norm_num) (by norm_num) _
      _ ≤ _ := by rw [← pow_mul]; exact pow_le_pow_right₀ (by norm_num) hj
  calc
    _ = (10:ℝ)^(j+1) * (10 * (1/10:ℝ))^j := by norm_num
    _ = ((10:ℝ)^(j+1) * 10^j) * (1/10:ℝ)^j := by rw [mul_pow, mul_assoc]
    _ ≤ (100:ℝ)^(j+1) * (1/10:ℝ)^j := by
      have z : (10:ℝ)^j ≤ 10^(j+1) := pow_le_pow_right₀ (by norm_num) (by omega)
      gcongr
      calc
        _ ≤ (10:ℝ)^(j+1) * 10^(j+1) := by gcongr
        _ = _ := by rw [← mul_pow]; norm_num
    _ ≤ _ := by gcongr

theorem small_bound (M : ℕ) (cap : ∀ n, Z n ≤ 10^n) :
    small Z M ≤ (19569/10000:ℝ)^(M+1) := by
  have bin : (∑ j ∈ range (M+1), (M.choose j:ℝ) * (1/10:ℝ)^j) =
      (11/10:ℝ)^M := by
    rw [show (11/10:ℝ) = 1/10+1 by norm_num, add_pow]
    refine sum_congr rfl fun j _ => ?_
    simp [mul_comm]
  unfold small
  calc
    _ ≤ ∑ j ∈ range (M+1), (1779/1000:ℝ)^(M+1) *
        ((M.choose j:ℝ) * (1/10:ℝ)^j) := by
      refine sum_le_sum fun j _ => ?_
      split
      · rename_i h
        rw [mul_left_comm]
        exact mul_le_mul_of_nonneg_left ((cap (j+1)).trans (tilt h)) (by positivity)
      · positivity
    _ = (1779/1000:ℝ)^(M+1) * (11/10:ℝ)^M := by rw [← mul_sum, bin]
    _ ≤ (1779/1000:ℝ)^(M+1) * (11/10:ℝ)^(M+1) := by
      gcongr <;> norm_num
    _ = _ := by rw [← mul_pow]; norm_num

theorem central (hq : 2*q ≤ M) :
    (2:ℝ)^(2*q) ≤ (2*(q:ℝ)+1) * M.choose q := by
  have h := Nat.four_pow_le_two_mul_add_one_mul_centralBinom q
  rw [Nat.centralBinom_eq_two_mul_choose] at h
  have z := h.trans (Nat.mul_le_mul_left _ (Nat.choose_le_choose q hq))
  rw [pow_mul, show (2:ℝ)^2=4 by norm_num]
  exact_mod_cast z

theorem near_mass (pos : ∀ n, 0 ≤ Z n)
    (hq : 2*q ≤ M) (one : 1/24 ≤ Z (q+1)) :
    (2:ℝ)^(2*q) ≤ 24 * (2*(q:ℝ)+1) * mass Z M := by
  have h : term Z M q ≤ mass Z M := by
    refine single_le_sum (f := term Z M) ?_ (mem_range.mpr (by omega))
    exact fun j _ => mul_nonneg (by positivity) (pos _)
  have z : (M.choose q:ℝ) ≤ 24 * mass Z M := by
    have z' : (M.choose q:ℝ) * (1/24) ≤ mass Z M :=
      (mul_le_mul_of_nonneg_left one (by positivity : (0:ℝ) ≤ M.choose q)).trans h
    linarith
  calc
    _ ≤ (2*(q:ℝ)+1) * M.choose q := central hq
    _ ≤ (2*(q:ℝ)+1) * (24 * mass Z M) := by gcongr
    _ = _ := by ring

/-- These numerical cutoffs are conservative, chosen to use only
Bernoulli's inequality and integer powers. -/
theorem absorb_linear (hq : 2*q ≤ M) (large : 2000000 ≤ q) :
    24 * (2*(q:ℝ)+1) ≤ (201/200:ℝ)^(M+1) := by
  have lb : (2000000:ℝ) ≤ q := by exact_mod_cast large
  have h := one_add_mul_le_pow (show (-2:ℝ) ≤ 1/200 by norm_num) q
  calc
    _ ≤ (1+(q:ℝ)*(1/200))^2 := by
      nlinarith [mul_nonneg (sub_nonneg.mpr lb) (show (0:ℝ) ≤ q by positivity)]
    _ ≤ ((1+(1/200:ℝ))^q)^2 := pow_le_pow_left₀ (by positivity) h _
    _ = (201/200:ℝ)^(q*2) := by rw [← pow_mul]; norm_num
    _ ≤ _ := pow_le_pow_right₀ (by norm_num) (by omega)

theorem absorb_gap (gap : 64*(M+1-2*q) ≤ M+1) :
    (2:ℝ)^(M+1-2*q) ≤ (1011/1000:ℝ)^(M+1) := by
  calc
    _ ≤ ((1011/1000:ℝ)^64)^(M+1-2*q) :=
      pow_le_pow_left₀ (by norm_num) (by norm_num) _
    _ ≤ _ := by rw [← pow_mul]; exact pow_le_pow_right₀ (by norm_num) gap

theorem weighted_bound (pos : ∀ n, 0 ≤ Z n) (cap : ∀ n, Z n ≤ 10^n)
    (hq : 2*q ≤ M) (one : 1/24 ≤ Z (q+1))
    (large : 2000000 ≤ q) (gap : 64*(M+1-2*q) ≤ M+1) :
    small Z M ≤ (199/200:ℝ)^(M+1) * mass Z M := by
  have mp : 0 ≤ mass Z M := by
    refine sum_nonneg fun j _ => ?_
    unfold term
    exact mul_nonneg (by positivity) (pos _)
  have middle := (near_mass pos hq one).trans
      (mul_le_mul_of_nonneg_right (absorb_linear hq large) mp)
  have lower : (2:ℝ)^(M+1) ≤
      ((1011/1000:ℝ)*(201/200))^(M+1) * mass Z M := by
    rw [mul_pow, mul_assoc]
    calc
      _ = (2:ℝ)^(M+1-2*q) * (2:ℝ)^(2*q) := by
        rw [← pow_add, Nat.sub_add_cancel (by omega : 2*q ≤ M+1)]
      _ ≤ _ := mul_le_mul (absorb_gap gap) middle (by positivity) (by positivity)
  calc
    _ ≤ (19569/10000:ℝ)^(M+1) := small_bound M cap
    _ = (19569/20000:ℝ)^(M+1) * 2^(M+1) := by rw [← mul_pow]; norm_num
    _ ≤ (19569/20000:ℝ)^(M+1) * (((1011/1000:ℝ)*(201/200))^(M+1) * mass Z M) :=
      mul_le_mul_of_nonneg_left lower (by positivity)
    _ ≤ _ := by
      rw [← mul_assoc, ← mul_pow]
      exact mul_le_mul_of_nonneg_right (pow_le_pow_left₀ (by norm_num) (by norm_num) _) mp

/-- One eligible object at every size 6s²+2 for s ≥ 600 is sufficient.
Weights can include an inverse symmetry factor of at least 1/24.
In particular, the conclusion concerns all T=M+1 ≥ 4320004. -/
theorem sparse_sizes (pos : ∀ n, 0 ≤ Z n) (cap : ∀ n, Z n ≤ 10^n)
    (family : ∀ u : ℕ, 600 ≤ u → 1/24 ≤ Z (6*u^2+2))
    (large : 4320003 ≤ M) :
    small Z M ≤ (199/200:ℝ)^(M+1) * mass Z M := by
  let s := Nat.sqrt ((M-3)/12)
  have hs : s*s ≤ (M-3)/12 := Nat.sqrt_le _
  have ht : (M-3)/12 < (s+1)*(s+1) := Nat.lt_succ_sqrt _
  have h600 : 600 ≤ s := by
    by_contra! less
    have : (s+1)*(s+1) ≤ 600*600 := Nat.mul_le_mul less less
    omega
  have hs' : 12*s^2+3 ≤ M := by rw [pow_two]; omega
  have ht' : M < 12*(s+1)^2+3 := by rw [pow_two]; omega
  apply weighted_bound (q := 6*s^2+1) pos cap
  · omega
  · exact family s h600
  · nlinarith
  · have hgap : M+1-2*(6*s^2+1) ≤ 24*s+14 := by
      have he : M+1 ≤ 2*(6*s^2+1)+(24*s+14) := by nlinarith
      omega
    nlinarith [Nat.mul_le_mul_left 64 hgap, Nat.mul_le_mul_right s h600]

theorem probability (pos : ∀ n, 0 ≤ Z n) (cap : ∀ n, Z n ≤ 10^n)
    (family : ∀ u : ℕ, 600 ≤ u → 1/24 ≤ Z (6*u^2+2))
    (large : 4320003 ≤ M) :
    0 < mass Z M ∧ small Z M / mass Z M ≤ (199/200:ℝ)^(M+1) := by
  have mp : 0 < mass Z M := by
    have wit := near_mass (q := 6*600^2+1) pos (by omega : 2*(6*600^2+1) ≤ M)
        (family 600 (by omega))
    by_contra! neg
    exact (not_lt_of_ge ((wit.trans (mul_nonpos_of_nonneg_of_nonpos (by positivity) neg))))
      (by positivity)
  exact ⟨mp, (div_le_iff₀ mp).mpr (sparse_sizes pos cap family large)⟩

end

#print axioms tilt
#print axioms small_bound
#print axioms central
#print axioms near_mass
#print axioms absorb_linear
#print axioms absorb_gap
#print axioms weighted_bound
#print axioms sparse_sizes
#print axioms probability

end Share341
