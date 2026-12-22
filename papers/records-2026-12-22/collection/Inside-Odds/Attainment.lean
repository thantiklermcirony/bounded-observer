import Envelope

noncomputable section
open scoped InnerProductSpace
open Real ClockFrame FiniteBill LapPrice NodeAverage

namespace Attainment

/-- Centred ladder with normalized Gibbs probabilities. -/
def p (k : ℕ) (t : ℝ) (j : Fin k) : ℝ :=
  exp (-(1/t) * node k j - price k t)

/-- One pure preparation, with the same amplitude at every level. -/
def X (k : ℕ) (_ : Unit) : Space k :=
  WithLp.toLp 2 (fun _ => ((√(1 / (k : ℝ)) : ℝ) : ℂ))

def q (_ : Unit) : ℝ := 1

variable {k h R : ℕ} {t : ℝ}

theorem normalized (hk : 0 < k) (ht : 0 < t) : ∑ j, p k t j = 1 := by
  have level : (∑ j : Fin k, exp (-(1/t) * node k j)) = exp (price k t) := by
    calc
      _ = ∑ i ∈ Finset.range k,
          exp (-(((2 : ℝ) * i + 1 - k) * π / ((k : ℝ) * t))) := by
        rw [← Fin.sum_univ_eq_sum_range]
        refine Finset.sum_congr rfl fun j _ => ?_
        unfold node
        congr 1
        ring
      _ = _ := by
        rw [centeredSum hk ht]
        unfold price
        exact (exp_log (div_pos (sinh_pos_iff.mpr (by positivity))
          (sinh_pos_iff.mpr (by positivity)))).symm
  simp only [p, exp_sub, ← Finset.sum_div, level, div_self (exp_pos _).ne']

private lemma uniform (i : Unit) (j : Fin k) : weight (X k) i j = 1 / (k : ℝ) := by
  change ‖((√(1 / (k : ℝ)) : ℝ) : ℂ)‖ ^ 2 = _
  rw [Complex.norm_real, Real.norm_of_nonneg (sqrt_nonneg _), Real.sq_sqrt (by positivity)]

private lemma start (hk : 0 < k) : Orthonormal ℂ (X k) := by
  constructor
  · intro i
    have e : ‖X k i‖ ^ 2 = 1 := by
      rw [EuclideanSpace.norm_sq_eq]
      change (∑ j, weight (X k) i j) = 1
      simp only [uniform, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      field_simp
    exact (sq_eq_one_iff.mp e).resolve_right (by linarith [norm_nonneg (X k i)])
  · intro i j d
    exact (d (Subsingleton.elim i j)).elim

private lemma level (k : ℕ) (t : ℝ) (j : Fin k) :
    cost (p k t) j = (1/t) * node k j + price k t := by
  unfold cost p
  rw [log_exp]
  ring

/-- All lags except full revolutions have zero overlap, even after many laps. -/
theorem separation (hk : 0 < k) (ht : 0 < t) {m : ℕ} (diff : ¬ k ∣ m) (i : Unit) :
    ⟪roll (cost (p k t)) t (X k) 0 i, roll (cost (p k t)) t (X k) m i⟫_ℂ = 0 := by
  let w : ℂ := 2 * (π : ℂ) * Complex.I * (m : ℂ) / (k : ℂ)
  let b : ℂ := -Complex.I * (m : ℂ) *
    ((1 - (k : ℂ)) * (π : ℂ) / (k : ℂ) + (t : ℂ) * (price k t : ℂ))
  have nz : (k : ℂ) ≠ 0 := by exact_mod_cast hk.ne'
  have root : Complex.exp (-w) ^ k = 1 := by
    rw [← Complex.exp_natCast_mul,
      show (k : ℂ) * (-w) = -((m : ℂ) * (2 * (π : ℂ) * Complex.I)) by
        unfold w; field_simp,
      Complex.exp_neg, Complex.exp_natCast_mul, Complex.exp_two_pi_mul_I, one_pow, inv_one]
  have ne : Complex.exp (-w) ≠ 1 := by
    rw [Complex.exp_neg, ne_eq, inv_eq_one]
    exact fun h => diff ((Complex.exp_two_pi_mul_I_mul_div_eq_one_iff hk.ne').mp h)
  have geom : (∑ j : Fin k, Complex.exp (-w) ^ j.val) = 0 := by
    rw [Fin.sum_univ_eq_sum_range (fun j => Complex.exp (-w) ^ j) k,
      geom_sum_eq ne, root, sub_self, zero_div]
  have arg (j : Fin k) : (t : ℝ) * cost (p k t) j = node k j + t * price k t := by
    rw [level, mul_add, ← mul_assoc, mul_one_div_cancel ht.ne', one_mul]
  rw [ClockFrame.spectrum]
  calc
    _ = ∑ j : Fin k, ((↑(1 / (k : ℝ)) : ℂ) * Complex.exp b) * Complex.exp (-w) ^ j.val := by
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [uniform, mul_assoc (↑(1 / (k : ℝ)) : ℂ), ← Complex.exp_natCast_mul, ← Complex.exp_add,
        mul_assoc (-Complex.I * (m : ℂ)), ← Complex.ofReal_mul, arg]
      unfold node b w
      push_cast
      ring_nf
    _ = 0 := by rw [← Finset.mul_sum, geom, mul_zero]

private lemma different (hk : 0 < k) (ht : 0 < t) {a b : ℕ}
    (diff : a % k ≠ b % k) (i j : Unit) :
    ⟪roll (cost (p k t)) t (X k) a i, roll (cost (p k t)) t (X k) b j⟫_ℂ = 0 := by
  have aux (u v : ℕ) (le : u ≤ v) (d : u % k ≠ v % k) :
      ⟪roll (cost (p k t)) t (X k) u i, roll (cost (p k t)) t (X k) v i⟫_ℂ = 0 := by
    have nd : ¬ k ∣ v - u := fun h => d ((Nat.modEq_iff_dvd' le).mpr h)
    have step := invariant (cost (p k t)) t (X k) 0 (v - u) u i i
    rw [zero_add, Nat.sub_add_cancel le] at step
    exact step.trans (separation hk ht nd i)
  rw [Subsingleton.elim j i]
  rcases le_total a b with ab | ba
  · exact aux a b ab diff
  · rw [← inner_conj_symm, aux b a ba diff.symm, map_zero]

/-- The same clock realizes every factorization into phases and recorded turns. -/
theorem device (hh : 0 < h) (hr : 0 < R) (ht : 0 < t) :
    ReadingTime.Device (p (h*R) t) (X (h*R)) q h R t := by
  have hk := Nat.mul_pos hh hr
  refine ⟨fun _ => exp_pos _, normalized hk ht, fun _ => one_pos, by simp [q], ht,
    hh, hr, by rw [ClockFrame.start]; exact start hk, invariant _ _ _, ?_, ?_⟩
  · intro a b d i j
    exact different hk ht (fun e => d (Nat.ModEq.of_dvd (dvd_mul_right h R) e)) i j
  · intro a b d i j
    apply different hk ht _ i j
    rw [Nat.mod_eq_of_lt (Nat.mul_lt_mul_of_pos_left a.isLt hh),
      Nat.mod_eq_of_lt (Nat.mul_lt_mul_of_pos_left b.isLt hh)]
    exact fun e => d (Fin.ext (Nat.mul_left_cancel hh e))

private lemma balanced (k : ℕ) : (∑ j : Fin k, node k j) = 0 := by
  have rev (j : Fin k) : node k (Fin.revPerm j) = -node k j := by
    change node k j.rev = _
    unfold node
    rw [Fin.val_rev, Nat.cast_sub (show j.val + 1 ≤ k from j.isLt)]
    push_cast
    ring
  have e := Equiv.sum_comp (Fin.revPerm (n := k)) (node k)
  simp only [rev, Finset.sum_neg_distrib] at e
  linarith

theorem exactBill (hk : 0 < k) (t : ℝ) :
    bill q (average (p k t) (X k)) = price k t := by
  simp only [bill, q, log_one, zero_add, one_mul, Fintype.card_unit, Nat.cast_one, average, mean,
    uniform, level, ← Finset.mul_sum, Finset.sum_add_distrib, balanced, mul_zero,
    Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  field_simp

theorem attains (hh : 0 < h) (hr : 0 < R) (ht : 0 < t) :
    ReadingTime.Device (p (h*R) t) (X (h*R)) q h R t ∧
    bill q (average (p (h*R) t) (X (h*R))) = price (h*R) t :=
  ⟨device hh hr ht, exactBill (Nat.mul_pos hh hr) t⟩

theorem single (hk : 0 < k) (ht : 0 < t) :
    ReadingTime.Device (p k t) (X k) q 1 k t ∧
    bill q (average (p k t) (X k)) = price k t := by
  have cast (n : ℕ) (e : 1 * k = n) :
      ReadingTime.Device (p n t) (X n) q 1 k t ∧
      bill q (average (p n t) (X n)) = price n t := by
    subst n
    exact attains Nat.one_pos hk ht
  exact cast k (one_mul k)

/-- A minimum across all finite dimensions and preparation ranks.
    The explicit ladder meets the universal lower bound. -/
theorem minimum (hh : 0 < h) (hr : 0 < R) (ht : 0 < t) :
    ReadingTime.Device (p (h*R) t) (X (h*R)) q h R t ∧
    bill q (average (p (h*R) t) (X (h*R))) = price (h*R) t ∧
    ∀ {n : ℕ} {ι : Type*} [Fintype ι] {r : Fin n → ℝ} {Y : ι → Space n} {s : ι → ℝ},
      ReadingTime.Device r Y s h R t →
      bill q (average (p (h*R) t) (X (h*R))) ≤ bill s (average r Y) := by
  obtain ⟨dev, eq⟩ := attains hh hr ht
  refine ⟨dev, eq, ?_⟩
  intro n ι _ r Y s d
  exact eq.le.trans (Envelope.priceOfRecords d)

end Attainment

#print axioms Attainment.normalized
#print axioms Attainment.separation
#print axioms Attainment.device
#print axioms Attainment.exactBill
#print axioms Attainment.attains
#print axioms Attainment.single
#print axioms Attainment.minimum


