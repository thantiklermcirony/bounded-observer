import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Nat.Choose.Basic
import Mathlib.Tactic.Ring

/-!
Exact two-coordinate compression of a binomial counter.
The row weights depend only on the step t, output count j and known sign σ.
The amplitudes c and s are arbitrary real numbers, including zero.
-/

namespace Mix349
noncomputable section

def coeff (t j : ℕ) (c s : ℝ) : ℝ :=
  Real.sqrt (t.choose j : ℝ) * c^(t-j) * s^j

def mix (t j : ℕ) (σ x y : ℝ) : ℝ × ℝ :=
  let u := σ * Real.sqrt ((↑(t-j) : ℝ) / t)
  let v := Real.sqrt ((j : ℝ) / t)
  (u*x + v*y, -v*x + u*y)

variable {t j : ℕ} {σ : ℝ}

theorem unit_row (ht : 0 < t) (hj : j ≤ t) (hs : σ^2 = 1) :
    (σ * Real.sqrt ((↑(t-j) : ℝ) / t))^2 + Real.sqrt ((j : ℝ) / t)^2 = 1 := by
  rw [mul_pow, hs, one_mul, Real.sq_sqrt (by positivity), Real.sq_sqrt (by positivity),
      ← add_div, ← Nat.cast_add, Nat.sub_add_cancel hj, div_self (by positivity)]

/-- Preservation of inner products and of oriented area. -/
theorem rotation (ht : 0 < t) (hj : j ≤ t) (hs : σ^2 = 1) (x y a b : ℝ) :
    let p := mix t j σ x y
    let q := mix t j σ a b
    p.1*q.1 + p.2*q.2 = x*a + y*b ∧ p.1*q.2 - p.2*q.1 = x*b - y*a := by
  have h := unit_row ht hj hs
  simp only [mix]
  generalize σ * Real.sqrt ((↑(t-j) : ℝ) / t) = u at h ⊢
  generalize Real.sqrt ((j : ℝ) / t) = v at h ⊢
  constructor
  · calc
      _ = (u^2 + v^2) * (x*a + y*b) := by ring
      _ = _ := by rw [h, one_mul]
  · calc
      _ = (u^2 + v^2) * (x*b - y*a) := by ring
      _ = _ := by rw [h, one_mul]

theorem split_root {A B t k : ℕ} (ht : 0 < t) (h : A*t = B*k) :
    Real.sqrt (A : ℝ) = Real.sqrt ((k : ℝ) / t) * Real.sqrt (B : ℝ) := by
  rw [← Real.sqrt_mul (by positivity), div_mul_eq_mul_div]
  congr 1
  apply (eq_div_iff (by positivity : (t : ℝ) ≠ 0)).mpr
  exact_mod_cast h.trans (Nat.mul_comm B k)

/-- The old j channel, with the absent j=t predecessor handled explicitly. -/
theorem left_input (ht : 0 < t) (hj : j ≤ t) (c s : ℝ) :
    c * coeff (t-1) j c s = Real.sqrt ((↑(t-j) : ℝ) / t) * coeff t j c s := by
  cases t with
  | zero => omega
  | succ n =>
    simp only [Nat.succ_sub_one, coeff]
    rw [split_root ht (Nat.choose_mul_succ_eq n j)]
    rcases lt_or_eq_of_le hj with h|h
    · rw [show n.succ - j = (n-j)+1 by omega, pow_succ]
      ring
    · subst j
      simp

theorem right_input (ht : 0 < t) (hj : 0 < j) (c s : ℝ) :
    s * coeff (t-1) (j-1) c s = Real.sqrt ((j : ℝ) / t) * coeff t j c s := by
  cases t with
  | zero => omega
  | succ n =>
    cases j with
    | zero => omega
    | succ k =>
      simp only [Nat.sub_zero, Nat.succ_sub_succ_eq_sub, coeff]
      rw [split_root ht ((Nat.mul_comm _ _).trans (Nat.add_one_mul_choose_eq n k)), pow_succ s]
      ring

/-- The rotation has no dependence on either amplitude. -/
theorem compress (hp : 0 < j) (hj : j ≤ t) (hs : σ^2 = 1) (c s : ℝ) :
    mix t j σ (σ * c * coeff (t-1) j c s) (s * coeff (t-1) (j-1) c s) =
      (coeff t j c s, 0) := by
  have ht := hp.trans_le hj
  rw [mul_assoc σ c, left_input ht hj, right_input ht hp]
  have h := unit_row ht hj hs
  rw [← mul_assoc σ]
  simp only [mix]
  generalize σ * Real.sqrt ((↑(t-j) : ℝ) / t) = u at h ⊢
  generalize Real.sqrt ((j : ℝ) / t) = v at h ⊢
  apply Prod.ext
  · change u * (u * _) + v * (v * _) = coeff t j c s
    calc
      _ = (u^2 + v^2) * coeff t j c s := by ring
      _ = _ := by rw [h, one_mul]
  · simp only
    ring

end
end Mix349

#print axioms Mix349.unit_row
#print axioms Mix349.rotation
#print axioms Mix349.split_root
#print axioms Mix349.left_input
#print axioms Mix349.right_input
#print axioms Mix349.compress

