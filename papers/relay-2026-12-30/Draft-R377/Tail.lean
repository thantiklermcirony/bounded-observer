import Mathlib

/-! R377. Deterministic estimates for one-record concentration.
The scalar recurrence and the relation to an event mass are inputs.
All steps are stated for a finite horizon. -/
namespace Tail377
noncomputable section

def rate (a : ℝ) : ℝ := 29 + 2*a^2

def budget (t x p y : ℝ) : ℝ := x^2 + p^2/2 + 6*t^2*y^2

theorem rate_lower (a : ℝ) : 29 ≤ rate a := by
  unfold rate
  linarith only [sq_nonneg a]

theorem rate_pos (a : ℝ) : 0 < rate a := by
  linarith only [rate_lower a]

theorem sq_le_budget (t x p y : ℝ) : x^2 ≤ budget t x p y := by
  unfold budget
  linarith only [sq_nonneg p, sq_nonneg (t*y)]

theorem budget_step {a t x y z u v : ℝ}
    (h : z^2 ≤ (1+15*t^2)*x^2-u^2+2*t*a*x*u+2*t*x*v+12*t^2*x*y) :
    budget t z u x ≤ budget t x v y + rate a*t^2*x^2 := by
  unfold budget rate
  linarith only [h, sq_nonneg (u-2*t*a*x), sq_nonneg (v-2*t*x), sq_nonneg (t*(x-y))]

theorem budget_growth {a t x y z u v : ℝ}
    (h : z^2 ≤ (1+15*t^2)*x^2-u^2+2*t*a*x*u+2*t*x*v+12*t^2*x*y) :
    budget t z u x ≤ (1+rate a*t^2)*budget t x v y := by
  have hn := mul_nonneg (rate_pos a).le (sq_nonneg t)
  calc
    _ ≤ budget t x v y + rate a*t^2*x^2 := budget_step h
    _ ≤ budget t x v y + rate a*t^2*budget t x v y :=
      add_le_add_right (mul_le_mul_of_nonneg_left (sq_le_budget t x v y) hn) _
    _ = _ := by ring

theorem exponential_growth {a t : ℝ} {b : ℕ → ℝ} (n : ℕ)
    (hzero : b 0 ≤ 1)
    (hstep : ∀ m < n, b (m+1) ≤ (1+rate a*t^2)*b m) :
    b n ≤ Real.exp (n*rate a*t^2) := by
  induction n with
  | zero => simpa using hzero
  | succ n ih =>
    have hn : 0 ≤ 1+rate a*t^2 :=
      add_nonneg zero_le_one (mul_nonneg (rate_pos a).le (sq_nonneg t))
    have hfactor : 1+rate a*t^2 ≤ Real.exp (rate a*t^2) := by
      rw [add_comm]
      exact Real.add_one_le_exp _
    calc
      _ ≤ (1+rate a*t^2)*b n := hstep n (Nat.lt_succ_self n)
      _ ≤ (1+rate a*t^2)*Real.exp (n*rate a*t^2) :=
        mul_le_mul_of_nonneg_left (ih fun m hm => hstep m (Nat.lt_succ_of_lt hm)) hn
      _ ≤ Real.exp (rate a*t^2)*Real.exp (n*rate a*t^2) :=
        mul_le_mul_of_nonneg_right hfactor (Real.exp_pos _).le
      _ = _ := by rw [← Real.exp_add, Nat.cast_succ]; congr 1; ring

theorem half_exponent {x c : ℝ} (h : x^2 ≤ Real.exp c) :
    x ≤ Real.exp (c/2) := by
  have he : (Real.exp (c/2))^2 = Real.exp c := by
    rw [pow_two, ← Real.exp_add, add_halves]
  exact le_of_sq_le_sq (h.trans_eq he.symm) (Real.exp_pos _).le

theorem tilt_range (a : ℝ) {s : ℝ} (hs : 0 ≤ s) (hs' : s ≤ 1) :
    s / rate a ∈ Set.Icc (0 : ℝ) (1/8) := by
  refine ⟨div_nonneg hs (rate_pos a).le, (div_le_iff₀ (rate_pos a)).mpr ?_⟩
  linarith only [rate_lower a, hs']

theorem tilt_identity (a s : ℝ) (n : ℕ) :
    -(n : ℝ)*(s/rate a)*s + n*rate a*(s/rate a)^2/2 =
      -(n : ℝ)*s^2/(2*rate a) := by
  have hn := (rate_pos a).ne'
  field_simp
  ring

theorem tilt_product (a s : ℝ) (n : ℕ) :
    Real.exp (-(n : ℝ)*(s/rate a)*s) * Real.exp (n*rate a*(s/rate a)^2/2) =
      Real.exp (-(n : ℝ)*s^2/(2*rate a)) := by
  rw [← Real.exp_add, tilt_identity]

theorem scalar_tail {a s event : ℝ} (n : ℕ) (hs : 0 ≤ s) (hs' : s ≤ 1)
    (h : ∀ t ∈ Set.Icc (0 : ℝ) (1/8), ∃ x p y : ℕ → ℝ,
      budget t (x 0) (p 0) (y 0) ≤ 1 ∧
      (∀ m < n, y (m+1) = x m) ∧
      (∀ m < n, (x (m+1))^2 ≤ (1+15*t^2)*(x m)^2 - (p (m+1))^2
        + 2*t*a*x m*p (m+1) + 2*t*x m*p m + 12*t^2*x m*y m) ∧
      event ≤ Real.exp (-(n : ℝ)*t*s)*x n) :
    event ≤ Real.exp (-(n : ℝ)*s^2/(2*rate a)) := by
  let t := s / rate a
  obtain ⟨x, p, y, hzero, hlag, hrec, hevent⟩ := h t (tilt_range a hs hs')
  let b (m : ℕ) := budget t (x m) (p m) (y m)
  have hstep (m : ℕ) (hm : m < n) : b (m+1) ≤ (1+rate a*t^2)*b m := by
    unfold b
    rw [hlag m hm]
    exact budget_growth (hrec m hm)
  have hb := exponential_growth n hzero hstep
  have hx := half_exponent ((sq_le_budget t (x n) (p n) (y n)).trans hb)
  exact hevent.trans ((mul_le_mul_of_nonneg_left hx (Real.exp_pos _).le).trans_eq
    (tilt_product a s n))

#print axioms rate_lower
#print axioms rate_pos
#print axioms sq_le_budget
#print axioms budget_step
#print axioms budget_growth
#print axioms exponential_growth
#print axioms half_exponent
#print axioms tilt_range
#print axioms tilt_identity
#print axioms tilt_product
#print axioms scalar_tail

end
end Tail377
