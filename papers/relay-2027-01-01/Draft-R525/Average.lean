import Chance

namespace Inside525.Average

/-- A midpoint calculation from six normalizations. -/
theorem node (a b c x y u v w e : ℝ)
    (left : |a + u - 1| ≤ e) (lhalf : |x + x + u - 1| ≤ e)
    (right : |b + v - 1| ≤ e) (rhalf : |y + y + v - 1| ≤ e)
    (join : |x + y + w - 1| ≤ e) (result : |c + w - 1| ≤ e) :
    |c - (a + b)/2| ≤ 4*e := by
  simp only [abs_le] at *
  constructor <;> linarith

theorem track (r : ℕ → ℝ) (h : ℕ) (e : ℝ)
    (step : ∀ i < h, |r (i+1) - r i| ≤ 4*e) :
    |r h - r 0| ≤ 4 * h * e := by
  induction h with
  | zero => simp
  | succ n ih =>
    have h₁ := ih (fun i lt => step i (by omega))
    have h₂ := step n (by omega)
    rw [Nat.cast_succ]
    rw [abs_le] at h₁ h₂ ⊢
    constructor <;> linarith only [h₁,h₂]

theorem padded (r : ℕ → ℝ) (h : ℕ) (e a b t δ s : ℝ)
    (step : ∀ i < h, |r (i+1) - r i| ≤ 4*e)
    (top : r h = a)
    (leaves : r 0 = s*b+(1-s)*a)
    (fraction : (1:ℝ)/2 ≤ s) (target : |a-t| ≤ δ) :
    |b-t| ≤ 8 * h * e + δ := by
  have n := track r h e step
  rw [top,leaves,show a-(s*b+(1-s)*a) = s*(a-b) by ring,abs_mul,
    abs_of_nonneg (by linarith : 0 ≤ s)] at n
  have sub := mul_le_mul_of_nonneg_right fraction (abs_nonneg (a-b))
  have close : |a-b| ≤ 8 * h * e := by linarith only [sub,n]
  rw [abs_le] at close target ⊢
  constructor <;> linarith only [close,target]

theorem born (r d : ℕ → ℝ) (h m : ℕ) (e a b t s : ℝ)
    (pos : 0 ≤ e)
    (step : ∀ i < h, |r (i+1) - r i| ≤ 4*e)
    (top : r h = a)
    (leaves : r 0 = s*b+(1-s)*a)
    (fraction : (1:ℝ)/2 ≤ s)
    (init : d 0 = a - t)
    (digits : ∀ i < m, |2 * d i - d (i+1)| ≤ 3 * e)
    (tail : |d m| ≤ 1) :
    |b-t| ≤ (8 * h + 3) * e + 1/2^m := by
  have target := Chance.finite d m (3*e) (by positivity) digits tail
  rw [init] at target
  have t' := padded r h e a b t _ s step top leaves fraction target
  convert t' using 1
  ring

theorem condition (p q a t e : ℝ) (den : 0 < q) (signal : e < a)
    (size : |q-a| ≤ e) (joint : |p-a*t| ≤ e)
    (prob : 0 ≤ t) (atMost : t ≤ 1) :
    |p/q-t| ≤ 2*e/(a-e) := by
  have ne : 0 ≤ e := (abs_nonneg _).trans size
  rw [abs_le] at size joint
  rw [show p/q-t=(p-q*t)/q by field_simp,abs_div,abs_of_pos den]
  apply div_le_div₀ (by positivity) _ (by linarith) (by linarith)
  rw [abs_le]
  constructor <;> nlinarith

end Inside525.Average

#print axioms Inside525.Average.node
#print axioms Inside525.Average.track
#print axioms Inside525.Average.padded
#print axioms Inside525.Average.born
#print axioms Inside525.Average.condition
