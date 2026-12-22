import AtlasLaw

noncomputable section
namespace LapPrice
open Real

/-- Relative entropy benchmark in nats for K readings separated by t. -/
def price (K : ℕ) (t : ℝ) : ℝ :=
  Real.log (Real.sinh (Real.pi/t) / Real.sinh (Real.pi/((K:ℝ)*t)))

variable {K h R : ℕ} {t : ℝ}

/-- The centered exponential sum telescopes after multiplication by sinh x. -/
theorem ladder (N : ℕ) (x : ℝ) :
    (∑ j ∈ Finset.range N, exp (-((2*(j:ℝ)+1-N)*x))) * sinh x = sinh (N*x) := by
  let f : ℕ → ℝ := fun j => exp (-((2*(j:ℝ)-N)*x)) / 2
  calc
    _ = ∑ j ∈ Finset.range N, (f j - f (j+1)) := by
      rw [Finset.sum_mul]
      refine Finset.sum_congr rfl fun j _ => ?_
      dsimp [f]
      push_cast
      rw [sinh_eq, ← mul_div_assoc, mul_sub, ← exp_add, ← exp_add]
      ring_nf
    _ = f 0 - f N := Finset.sum_range_sub' f N
    _ = _ := by
      dsimp [f]
      rw [sinh_eq]
      push_cast
      ring_nf

/-- Evaluation of the finite centered ladder for a positive tick interval. -/
theorem centeredSum (hk : 0 < K) (ht : 0 < t) :
    (∑ j ∈ Finset.range K, exp (-(((2:ℝ)*j+1-K)*π/((K:ℝ)*t)))) =
      sinh (π/t) / sinh (π/((K:ℝ)*t)) := by
  have xpos : 0 < π/((K:ℝ)*t) := by positivity
  have cancel : (K:ℝ) * (π/((K:ℝ)*t)) = π/t := by field_simp
  apply (eq_div_iff (sinh_pos_iff.mpr xpos).ne').mpr
  have w := ladder K (π/((K:ℝ)*t))
  rw [cancel] at w
  simpa only [← mul_div_assoc] using w

theorem priceByLadder (hk : 0 < K) (ht : 0 < t) :
    price K t = log (∑ j ∈ Finset.range K, exp (-(((2:ℝ)*j+1-K)*π/((K:ℝ)*t)))) := by
  rw [centeredSum hk ht]
  rfl

/-- Recording R different laps of h phases uses a coarser time interval h*t. -/
theorem telescope (hh : 0 < h) (hr : 0 < R) (ht : 0 < t) :
    price (h*R) t = price h t + price R ((h:ℝ)*t) := by
  have a := (sinh_pos_iff.mpr (by positivity : 0 < π/t)).ne'
  have b := (sinh_pos_iff.mpr (by positivity : 0 < π/((h:ℝ)*t))).ne'
  have c := (sinh_pos_iff.mpr (by positivity : 0 < π/((R:ℝ)*(h*t)))).ne'
  have order : ((h:ℝ)*R)*t = (R:ℝ)*(h*t) := by ring
  unfold price
  rw [Nat.cast_mul, order, log_div a c, log_div a b, log_div b c]
  ring

/-- Strict superadditivity of sinh gives a premium for distinct readings. -/
theorem sinhScale {x : ℝ} (hx : 0 < x) (hk : 1 < K) :
    (K:ℝ) * sinh x < sinh (K*x) := by
  have step (n : ℕ) (hn : 0 < n) :
      sinh (n*x) + sinh x < sinh (((n:ℝ)+1)*x) := by
    rw [add_mul, one_mul, sinh_add]
    have p := sinh_pos_iff.mpr (show 0 < (n:ℝ)*x by positivity)
    have l := mul_lt_mul_of_pos_left (one_lt_cosh.mpr hx.ne') p
    have r := mul_le_mul_of_nonneg_right (one_le_cosh (n*x)) (sinh_pos_iff.mpr hx).le
    rw [mul_one] at l
    rw [one_mul] at r
    exact add_lt_add_of_lt_of_le l r
  induction K, hk using Nat.le_induction with
  | base =>
    have z := step 1 (by decide)
    norm_num at z ⊢
    linarith
  | succ n hn ih =>
    rw [Nat.cast_add, Nat.cast_one, add_mul, one_mul]
    exact lt_trans (add_lt_add_left ih _) (step n (by omega))

theorem strictLower (hk : 1 < K) (ht : 0 < t) : log (K:ℝ) < price K t := by
  have hp : 0 < K := by omega
  have xpos : 0 < π/((K:ℝ)*t) := by positivity
  have cancel : (K:ℝ) * (π/((K:ℝ)*t)) = π/t := by field_simp
  apply log_lt_log (by positivity)
  apply (lt_div_iff₀ (sinh_pos_iff.mpr xpos)).mpr
  have bound := sinhScale xpos hk
  rw [cancel] at bound
  exact bound

/-- Given the full reading bound, a bare log R extra budget cannot pay for R laps. -/
theorem lapBudget (hh : 0 < h) (hr : 1 < R) (ht : 0 < t) {D : ℝ}
    (cost : price (h*R) t ≤ D) : price h t + log (R:ℝ) < D := by
  rw [telescope hh (by omega) ht] at cost
  exact lt_of_lt_of_le (by linarith [strictLower hr (by positivity : 0 < (h:ℝ)*t)]) cost

end LapPrice

#print axioms LapPrice.ladder
#print axioms LapPrice.centeredSum
#print axioms LapPrice.priceByLadder
#print axioms LapPrice.telescope
#print axioms LapPrice.sinhScale
#print axioms LapPrice.strictLower
#print axioms LapPrice.lapBudget

