import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Polynomial.Degree.Domain
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- Finite-duration obstruction. The spatial Laurent recurrence has been
   cleared by a single common power of X. A is the non-monomial part of
   its forward coefficient. See Pulse.md for the reduction. -/
namespace Pulse

def form {R : Type*} [CommRing R] (a b c u v : R) : R :=
  a*v^2 + b*u*v + c*u^2

theorem transfer {R : Type*} [CommRing R] {a b c u v w : R}
    (h : a*w + b*v + c*u = 0) :
    a * form a b c v w = c * form a b c u v := by
  unfold form
  linear_combination (a*w - c*u) * h

theorem iterate {R : Type*} [CommRing R] (a b c : R) (f : ℕ → R)
    (n : ℕ) (h : ∀ j < n, a*f (j+2) + b*f (j+1) + c*f j = 0) :
    a^n * form a b c (f n) (f (n+1)) = c^n * form a b c (f 0) (f 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have step := transfer (h n (Nat.lt_succ_self n))
    have past := ih (fun j hj => h j (Nat.lt_succ_of_lt hj))
    calc
      _ = a^n * (a * form a b c (f (n+1)) (f (n+2))) := by rw [pow_succ, mul_assoc]
      _ = c * (a^n * form a b c (f n) (f (n+1))) := by rw [step]; ring
      _ = _ := by rw [past, pow_succ]; ring

theorem definite {a b c u v : ℝ} (h : b^2 < 4*a*c) (hn : u ≠ 0 ∨ v ≠ 0) :
    form a b c u v ≠ 0 := by
  intro eq
  unfold form at eq
  by_cases hu : u = 0
  · have hv := hn.resolve_left (not_not.mpr hu)
    have ha : a ≠ 0 := by intro e; rw [e] at h; nlinarith [sq_nonneg b]
    simp [hu, ha, hv] at eq
  · have pos := mul_pos (sub_pos.mpr h) (sq_pos_of_ne_zero hu)
    have s := sq_nonneg (2*a*v+b*u)
    have e : (2*a*v+b*u)^2 + (4*a*c-b^2)*u^2 = 0 := by
      linear_combination 4*a*eq
    linarith

open Polynomial

theorem width {a b c u v : ℝ[X]} {s : ℕ}
    (ha : a.natDegree ≤ 4) (hb : b.natDegree ≤ 4) (hc : c.natDegree ≤ 4)
    (hu : u.natDegree ≤ s) (hv : v.natDegree ≤ s) :
    (form a b c u v).natDegree ≤ 4 + 2*s := by
  unfold form
  apply natDegree_add_le_of_degree_le
  · apply natDegree_add_le_of_degree_le
    · exact natDegree_mul_le.trans (Nat.add_le_add ha (natDegree_pow_le_of_le 2 hv))
    · have t := natDegree_mul_le.trans (Nat.add_le_add
        (natDegree_mul_le.trans (Nat.add_le_add hb hu)) hv)
      exact t.trans (by omega)
  · exact natDegree_mul_le.trans (Nat.add_le_add hc (natDegree_pow_le_of_le 2 hu))

theorem finite_duration (A b c u v : ℝ[X]) (f : ℕ → ℝ[X]) (m s n : ℕ)
    (degree : A.natDegree = 2) (hb : b.natDegree ≤ 4) (hc : c.natDegree ≤ 4)
    (hu : u.natDegree ≤ s) (hv : v.natDegree ≤ s)
    (first : f 0 = X^m * u) (second : f 1 = X^m * v)
    (hne : form (X^2*A) b c u v ≠ 0)
    (hX : IsCoprime A X) (hC : IsCoprime A c)
    (rec : ∀ j < n, (X^2*A)*f (j+2) + b*f (j+1) + c*f j = 0) :
    n ≤ s+2 := by
  have hcq : IsCoprime (A^n) (c^n * (X:ℝ[X])^(2*m)) :=
    hC.pow.mul_right hX.pow
  have hscale : form (X^2*A) b c (f 0) (f 1) = X^(2*m)*form (X^2*A) b c u v := by
    rw [first, second, mul_comm 2 m, pow_mul]
    unfold form
    ring
  have it := iterate (X^2*A) b c f n rec
  rw [hscale, ← mul_assoc (c^n), mul_pow] at it
  have hdiv : A^n ∣ form (X^2*A) b c u v := by
    apply hcq.dvd_of_dvd_mul_left
    rw [← it]
    exact dvd_mul_of_dvd_left (dvd_mul_left _ _) _
  have da : ((X:ℝ[X])^2*A).natDegree ≤ 4 := by
    apply natDegree_mul_le.trans
    rw [natDegree_X_pow, degree]
  have bound := (natDegree_le_of_dvd hdiv hne).trans (width da hb hc hu hv)
  rw [natDegree_pow, degree] at bound
  omega

/- The axial projection of a pulse. Operators act on translated profiles. -/
theorem eliminate_shift {R : Type*} [CommRing R] {p g r x e f j : R}
    (hf : x*f = r * (x-1)^2 * e) (hj : -p*e + g*x*f = j) :
    (p-g*r*(x-1)^2)*e = -j := by
  linear_combination g * hf - hj

theorem reciprocal_pair {R : Type*} [CommRing R] (g D h x : R) :
    (1-g*h*x*D) - (h^2*x^2 - g*h*x*D) = 1 - (h*x)^2 := by
  ring

theorem forcing {R : Type*} [CommRing R] {a x u d q h : R}
    (defa : a = 1-q*d) (response : a*x*u = -h*d) :
    a * (h - q*x*u) = h := by
  linear_combination h * defa - q * response

theorem projected_count {N initial fan depth : ℕ}
    (large : 2 * (initial*fan^depth+1) < N)
    {v e : ℕ} (cover : N ≤ 2*v) (link : v ≤ e+1) :
    initial*fan^depth < e := by omega

theorem consecutive_zero {a b c : ℝ} (ha : a ≠ 0) (hc : c ≠ 0)
    {v : ℕ → ℝ} {n i : ℕ} (hi : i+1 ≤ n)
    (h : ∀ j, j+2 ≤ n → a * v (j+2) + b * v (j+1) + c * v j = 0)
    (h0 : v i = 0) (h1 : v (i+1) = 0) :
    ∀ k, k ≤ n → v k = 0 := by
  have back : ∀ j, j ≤ i → v (i-j) = 0 ∧ v (i-j+1) = 0 := by
    intro j
    induction j with
    | zero => intro _; exact ⟨h0,h1⟩
    | succ j ih =>
      intro le
      obtain ⟨p,q⟩ := ih (by omega)
      have eq := h (i-(j+1)) (by omega)
      rw [show i-(j+1)+2 = i-j+1 by omega, show i-(j+1)+1 = i-j by omega, p,q] at eq
      simp [hc] at eq
      exact ⟨eq,by rw [show i-(j+1)+1 = i-j by omega]; exact p⟩
  have start := back i (le_refl i)
  rw [Nat.sub_self] at start
  have ahead : ∀ j, j+1 ≤ n → v j = 0 ∧ v (j+1) = 0 := by
    intro j
    induction j with
    | zero => intro _; exact start
    | succ j ih =>
      intro le
      obtain ⟨p,q⟩ := ih (by omega)
      have eq := h j le
      simp [p,q,ha] at eq
      exact ⟨q,eq⟩
  intro k hk
  cases k with
  | zero => exact start.1
  | succ k => exact (ahead k hk).2

end Pulse
