import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

/- Stability of approximate histories and elimination of delay slots.
   The frequency bound and choice of trials are established in Clock.md. -/
namespace Wait
variable {E : Type*} [MetricSpace E]

theorem accumulate (V : E → E) (iso : Isometry V) (trial : ℕ → E)
    (a : E) (e : ℕ → ℝ) (H : ℕ)
    (res : ∀ j < H, dist (V (trial j)) (trial (j+1)) ≤ e j) :
    dist (V^[H] a) (trial H) ≤ dist a (trial 0) + ∑ j ∈ Finset.range H, e j := by
  induction H with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply',Finset.sum_range_succ,←add_assoc]
    apply le_trans (dist_triangle _ (V (trial n)) _)
    rw [iso.dist_eq]
    exact add_le_add (ih (fun j hj => res j (by omega))) (res n (by omega))

theorem duplicate_bound (V : E → E) (iso : Isometry V)
    (trial actual : ℕ → E) (a : E) (r dt duration err : ℝ) (H : ℕ)
    (pos : 0 ≤ r) (elapsed : (H:ℝ)*dt ≤ duration)
    (res : ∀ j < H, dist (V (trial j)) (trial (j+1)) ≤ dt*r)
    (initial : dist a (trial 0) ≤ err) (last : dist (trial H) (actual H) ≤ err) :
    dist (V^[H] a) (actual H) ≤ 2*err + duration*r := by
  have h := accumulate V iso trial a (fun _ => dt*r) H res
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul] at h
  have a1 := dist_triangle (V^[H] a) (trial H) (actual H)
  linarith only [h,initial,last,a1,mul_le_mul_of_nonneg_right elapsed pos]

/-- Unrolling the queue recurrence for a forced response. -/
theorem queue (q g : ℕ → ℂ) (z r : ℂ) (N : ℕ)
    (step : ∀ i < N, q i = z*q (i+1) + r*g i) :
    q 0 = z^N * q N + r * ∑ i ∈ Finset.range N, z^i*g i := by
  induction N with
  | zero => simp
  | succ n ih =>
    have h := ih (fun i hi => step i (by omega))
    rw [h,step n (by omega),Finset.sum_range_succ,pow_succ]
    ring

/-- Bound on the sum of squared inverse estimates from the nonzero modes. -/
theorem frequency_sum {ι : Type} (s : Finset ι) (k U X Q : ι → ℝ) (v h c : ℝ)
    (pos : 0 < h) (cv : 0 < c)
    (freq : ∀ i ∈ s, 1 ≤ k i)
    (nonneg : ∀ i ∈ s, 0 ≤ X i)
    (coercive : ∀ i ∈ s, c*h*k i*X i ≤ U i)
    (identity : ∀ i ∈ s, U i = v*h*Q i) :
    ∑ i ∈ s, X i ^ 2 ≤ ∑ i ∈ s, (v/c)^2*(Q i/k i)^2 := by
  apply Finset.sum_le_sum
  intro i hi
  rw [←mul_pow]
  have ki : 0 < k i := lt_of_lt_of_le (by norm_num) (freq i hi)
  have bound := coercive i hi
  rw [identity i hi] at bound
  have cmp : X i ≤ v/c*(Q i/k i) := by
    rw [div_mul_div_comm, le_div_iff₀ (mul_pos cv ki)]
    apply le_of_mul_le_mul_right _ pos
    linarith only [bound]
  exact pow_le_pow_left₀ (nonneg i hi) cmp 2

end Wait
