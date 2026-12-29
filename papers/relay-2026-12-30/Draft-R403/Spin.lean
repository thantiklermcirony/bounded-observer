import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Pigeonhole
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

/-! R403. A bound in terms of the projected maxima of a finite polygon.
The complex Fourier series and the instrument interpretation are in Spin.md. -/
namespace Spin403

theorem samePoint (x y a b c d r u : ℝ)
    (point : x^2+y^2 ≤ r^2) (sum : (a+c)^2+(b+d)^2 ≤ 4*u^2)
    (hr : 0 ≤ r) (hu : 0 ≤ u) :
    (x*a+y*b)+(x*c+y*d) ≤ 2*r*u := by
  have h : (x*(a+c)+y*(b+d))^2 ≤ (2*r*u)^2 := by
    calc
      _ ≤ (x^2+y^2)*((a+c)^2+(b+d)^2) := by
        nlinarith [sq_nonneg (x*(b+d)-y*(a+c))]
      _ ≤ r^2*(4*u^2) := mul_le_mul point sum
        (by positivity) (sq_nonneg _)
      _ = _ := by ring
  have g : x*(a+c)+y*(b+d) ≤ 2*r*u := by
    by_contra! v
    nlinarith [mul_nonneg hr hu]
  linarith

theorem polygon (k : ℕ) (h : ℕ → ℝ) (who : ℕ → Fin k) (r y g : ℝ)
    (hr : r ≤ 1) (hr0 : 0 ≤ r) (hy : 1 ≤ y) (hg : g ≤ 1)
    (start : h 0=r)
    (step : ∀ i, i<k → 1-max 0 (h (i+1)) ≤ y*(1-h i))
    (collision : ∀ i j, i≤k → j≤k → i≠j → who i=who j →
      h i+h j ≤ 2*r*(1-g)) :
    r*(y^k-1+g) ≤ y^k-1 := by
  by_contra! bad
  have positive : 0 ≤ r*(1-g) := mul_nonneg hr0 (sub_nonneg.mpr hg)
  have short (j : ℕ) (hj : j≤k) : y^j*(1-r) < 1-r*(1-g) := by
    have t := mul_le_mul_of_nonneg_right (pow_le_pow_right₀ hy hj) (sub_nonneg.mpr hr)
    linarith
  have est (j : ℕ) (hj : j≤k) : 1-h j ≤ y^j*(1-r) := by
    induction j with
    | zero => simp [start]
    | succ j ih =>
      have hl : j<k := hj
      have v := mul_le_mul_of_nonneg_left (ih hl.le) (show 0≤y by linarith)
      have w : 1-max 0 (h (j+1)) ≤ y^(j+1)*(1-r) :=
        (step j hl).trans (v.trans_eq (by ring))
      have hpos : 0 ≤ h (j+1) := by
        by_contra! hn
        rw [max_eq_left hn.le] at w
        linarith [short (j+1) hj]
      rwa [max_eq_right hpos] at w
  have v : Fintype.card (Fin (k+1)) > Fintype.card (Fin k) := by simp
  obtain ⟨a,b,d,e⟩ := Fintype.exists_ne_map_eq_of_card_lt
    (fun i : Fin (k+1) => who i.val) v
  have hne : a.val ≠ b.val := fun t => d (Fin.ext t)
  have p := collision a.val b.val (Nat.le_of_lt_succ a.isLt) (Nat.le_of_lt_succ b.isLt) hne e
  linarith [short a.val (Nat.le_of_lt_succ a.isLt), est a.val (Nat.le_of_lt_succ a.isLt), short b.val (Nat.le_of_lt_succ b.isLt), est b.val (Nat.le_of_lt_succ b.isLt)]

theorem loss (r : ℝ) (hr : r*((6000/5999:ℝ)^16-1+2/243) ≤ (6000/5999:ℝ)^16-1) :
    r+1/20000 < 246/1000 := by
  norm_num at hr
  linarith

theorem halfGap (a b : ℝ) (hb : b ≤ 57113/59049)
    (h : a^2=(1+b)/2) : a ≤ 241/243 := by
  nlinarith

theorem nonreturn (v : ℕ → ℤ) (a : v 1= -1)
    (step : ∀ n, v (n+2)= -2*v (n+1)-9*v n) :
    ∀ n, v (n+1) ≠ 3^(n+1) := by
  have h (n : ℕ) : v (n+1) % 3=2 := by
    induction n with
    | zero => rw [a]; decide
    | succ n ih =>
      rw [step]
      omega
  intro n e
  have t := h n
  rw [e, pow_succ, Int.mul_emod] at t
  norm_num at t

end Spin403

#print axioms Spin403.samePoint
#print axioms Spin403.polygon
#print axioms Spin403.loss
#print axioms Spin403.halfGap
#print axioms Spin403.nonreturn
