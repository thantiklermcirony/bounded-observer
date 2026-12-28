import InsideKernel.Law

/-!
# One whole trace permits every finite display law.

This file uses the project's actual Law. The observation is a prepared matrix
factor in the same algebra. It is not a replacement for the whole trace.
-/
noncomputable section
open InsideKernel.Reconstruction
open scoped ComplexOrder

namespace Kernel333

variable {n : ℕ}

abbrev Room (n : ℕ) := Matrix (Fin n) (Fin n) ℂ

/-- A fixed visible yes/no question. -/
def pointer (i : Fin n) : Room n := Matrix.single i i 1

theorem whole : Law (Matrix.trace : Room n → ℂ) := by
  apply (one_law_iff_quantum _).mpr
  exact ⟨n, ⟨MonoidHom.id _, fun _ => rfl⟩, fun _ => rfl⟩

theorem pointer_self (i : Fin n) : star (pointer i) = pointer i := by
  simp only [pointer, Matrix.star_eq_conjTranspose, Matrix.conjTranspose_single, star_one]

theorem pointer_mul (i : Fin n) : pointer i * pointer i = pointer i := by
  simp only [pointer, Matrix.single_mul_single_same, one_mul]

theorem pointer_other (i j : Fin n) (h : i ≠ j) : pointer i * pointer j = 0 := by
  exact Matrix.single_mul_single_of_ne _ i _ _ h _

theorem pointer_sum : (∑ i : Fin n, pointer i) = 1 :=
  Matrix.sum_single_one

theorem pointer_trace (i : Fin n) : (pointer i).trace = 1 := by
  simp only [pointer, Matrix.trace_single_eq_same]

theorem pointer_positive (i : Fin n) : (pointer i).PosSemidef := by
  have h := Matrix.posSemidef_conjTranspose_mul_self (pointer i)
  rwa [← Matrix.star_eq_conjTranspose, pointer_self, pointer_mul] at h

/-- No whole obeying the Law can assign a strictly fractional weight to a pointer. -/
theorem fractional_not_whole (W : Room n → ℂ) (i : Fin n)
    (lo : 0 < (W (pointer i)).re) (hi : (W (pointer i)).re < 1) : ¬Law W := by
  intro H
  obtain ⟨k,hk⟩ := H.share_whole (e := pointer i) (by rw [pointer_self, pointer_mul])
  rw [hk, Complex.natCast_re] at lo hi
  have a : 0 < k := by exact_mod_cast lo
  have b : k < 1 := by exact_mod_cast hi
  omega

/-- Amplitudes for one display distribution. -/
def amp (p : Fin n → ℝ) (i : Fin n) : ℂ := (Real.sqrt (p i) : ℂ)

theorem amp_star (p : Fin n → ℝ) (i : Fin n) : star (amp p i) = amp p i := by
  simp [amp]

theorem amp_sq (p : Fin n → ℝ) (hp : ∀ i, 0 ≤ p i) (i : Fin n) :
    amp p i * amp p i = (p i : ℂ) := by
  rw [amp, ← Complex.ofReal_mul, Real.mul_self_sqrt (hp i)]

theorem amp_unit (p : Fin n → ℝ) (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1) :
    dotProduct (amp p) (amp p) = 1 := by
  simp only [dotProduct, amp_sq p hp, ← Complex.ofReal_sum, hs, Complex.ofReal_one]

def axis (i j : Fin n) : ℂ := if i = j then 1 else 0
def normal (a : Fin n) (p : Fin n → ℝ) := axis a + amp p
def scale (a : Fin n) (p : Fin n → ℝ) : ℂ := 1 + amp p a

theorem normal_star (a : Fin n) (p : Fin n → ℝ) :
    star (normal a p) = normal a p := by
  funext i
  simp [normal, axis, amp_star]

theorem scale_star (a : Fin n) (p : Fin n → ℝ) : star (scale a p) = scale a p := by
  rw [scale, star_add, star_one, amp_star]

theorem scale_ne (a : Fin n) (p : Fin n → ℝ) : scale a p ≠ 0 := by
  intro h
  have z := congrArg Complex.re h
  simp only [scale, amp, Complex.add_re, Complex.one_re, Complex.ofReal_re, Complex.zero_re] at z
  linarith [Real.sqrt_nonneg (p a)]

theorem normal_axis (a : Fin n) (p : Fin n → ℝ) : normal a p a = scale a p := by
  simp [normal, axis, scale]

theorem normal_sq (a : Fin n) (p : Fin n → ℝ) (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1) :
    dotProduct (normal a p) (normal a p) = 2 * scale a p := by
  have l (u : Fin n → ℂ) : dotProduct (axis a) u = u a := by
    simp [dotProduct, axis]
  have r (u : Fin n → ℂ) : dotProduct u (axis a) = u a := by
    simp [dotProduct, axis]
  rw [normal, add_dotProduct, dotProduct_add, dotProduct_add, amp_unit p hp hs, l, l, r]
  simp [axis, scale]
  ring

def correction (a : Fin n) (p : Fin n → ℝ) : Room n :=
  (scale a p)⁻¹ • Matrix.vecMulVec (normal a p) (normal a p)

/-- One reflection that changes the preparation from a fixed pointer. -/
def toggle (a : Fin n) (p : Fin n → ℝ) : Room n := 1 - correction a p

theorem correction_sq (a : Fin n) (p : Fin n → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1) :
    correction a p * correction a p = correction a p + correction a p := by
  unfold correction
  rw [Matrix.smul_mul, Matrix.mul_smul, Matrix.vecMulVec_mul_vecMulVec,
      Matrix.vecMulVec_smul, normal_sq a p hp hs, smul_smul, smul_smul, ← add_smul]
  congr 1
  field_simp [scale_ne a p]
  ring

theorem toggle_self (a : Fin n) (p : Fin n → ℝ) : star (toggle a p) = toggle a p := by
  rw [toggle, star_sub, star_one, correction, Matrix.star_eq_conjTranspose,
    Matrix.conjTranspose_smul, Matrix.conjTranspose_vecMulVec, star_inv₀, scale_star, normal_star]

theorem toggle_sq (a : Fin n) (p : Fin n → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1) :
    toggle a p * toggle a p = 1 := by
  rw [toggle, sub_mul, one_mul, mul_sub, mul_one, correction_sq a p hp hs]
  abel

theorem toggle_unitary (a : Fin n) (p : Fin n → ℝ)
    (hp : ∀ i, 0 ≤ p i) (hs : ∑ i, p i = 1) :
    star (toggle a p) * toggle a p = 1 ∧ toggle a p * star (toggle a p) = 1 := by
  rw [toggle_self, toggle_sq a p hp hs]
  exact ⟨rfl,rfl⟩

theorem toggle_row (a : Fin n) (p : Fin n → ℝ) (i : Fin n) :
    toggle a p a i = -amp p i := by
  rw [toggle, correction, Matrix.sub_apply, Matrix.one_apply, Matrix.smul_apply,
      smul_eq_mul, Matrix.vecMulVec_apply, normal_axis, ← mul_assoc,
      inv_mul_cancel₀ (scale_ne a p), one_mul]
  change axis a i - (axis a i + amp p i) = -amp p i
  abel

/-- Only a prepared question has the desired noninteger weight. -/
theorem select (a : Fin n) (p : Fin n → ℝ) (hp : ∀ i, 0 ≤ p i) (i : Fin n) :
    (pointer a * (toggle a p * pointer i * star (toggle a p))).trace = (p i : ℂ) := by
  rw [pointer, pointer, Matrix.trace_single_mul, one_smul, Matrix.star_eq_conjTranspose,
      Matrix.mul_apply]
  rw [Finset.sum_eq_single i]
  · rw [Matrix.mul_single_apply_same, mul_one, Matrix.conjTranspose_apply,
        toggle_row, star_neg, amp_star, neg_mul_neg, amp_sq p hp]
  · intro j _ h
    rw [Matrix.mul_single_apply_of_ne _ _ _ _ _ h, zero_mul]
  · exact fun h => (h (Finset.mem_univ _)).elim

/-- The whole Law, same pure launch and same projective readout for every
setting. The display function need not obey any comparison calibration. -/
theorem arbitrary_displays {S : Type*} (a : Fin n) (p : S → Fin n → ℝ)
    (hp : ∀ s i, 0 ≤ p s i) (hs : ∀ s, ∑ i, p s i = 1) :
    Law (Matrix.trace : Room n → ℂ) ∧
    (pointer a).PosSemidef ∧ (pointer a).trace = 1 ∧
    (∑ i : Fin n, pointer i) = 1 ∧
    (∀ i : Fin n, star (pointer i) = pointer i ∧ pointer i * pointer i = pointer i ∧
      (pointer i).trace = 1) ∧
    (∀ i j : Fin n, i ≠ j → pointer i * pointer j = 0) ∧
    ∃ U : S → Room n, ∀ s,
      (star (U s) * U s = 1 ∧ U s * star (U s) = 1) ∧
      ∀ i, (pointer a * (U s * pointer i * star (U s))).trace = (p s i : ℂ) := by
  exact ⟨whole, pointer_positive a, pointer_trace a, pointer_sum,
    fun i => ⟨pointer_self i, pointer_mul i, pointer_trace i⟩, pointer_other,
    fun s => toggle a (p s), fun s =>
    ⟨toggle_unitary a _ (hp s) (hs s), select a _ (hp s)⟩⟩

/-- A strict fractional reading certifies that the conditional functional
cannot replace the weight of the entire room, even though the room obeys Law. -/
theorem selector_not_law (a : Fin n) (p : Fin n → ℝ)
    (hp : ∀ i, 0 ≤ p i) (i : Fin n) (lo : 0 < p i) (hi : p i < 1) :
    ¬Law (fun M : Room n => (pointer a * (toggle a p * M * star (toggle a p))).trace) := by
  refine fractional_not_whole _ i ?_ ?_
  · simpa only [select a p hp i, Complex.ofReal_re] using
      (show (p i : ℂ).re > 0 from lo)
  · simpa only [select a p hp i, Complex.ofReal_re] using
      (show (p i : ℂ).re < 1 from hi)

open Filter Topology



theorem power_entry (V : Room n) (hv : V * star V = 1) (k : ℕ) (i j : Fin n) :
    ‖(V ^ k) i j‖ ≤ 1 := by
  have H : V ^ k * star (V ^ k) = 1 :=
    Matrix.mem_unitaryGroup_iff.mp
      ((Matrix.unitaryGroup (Fin n) ℂ).pow_mem (Matrix.mem_unitaryGroup_iff.mpr hv) k)
  have S := congrArg (fun A : Room n => (A i i).re) H
  simp only [Matrix.star_eq_conjTranspose, Matrix.mul_apply, Matrix.conjTranspose_apply,
    Complex.star_def, Complex.mul_conj, Complex.re_sum, Complex.ofReal_re, Complex.normSq_eq_norm_sq,
    Matrix.one_apply_eq, Complex.one_re] at S
  have t := Finset.single_le_sum (f := fun l => ‖(V ^ k) i l‖ ^ 2)
    (fun l _ => sq_nonneg _) (Finset.mem_univ j)
  rw [S] at t
  nlinarith

set_option maxHeartbeats 600000 in
/-- Uniformly approximating a monotone display indefinitely by powers of one finite
unitary requires error at least half of every target excursion. -/
theorem return_floor (V : Room n) (hv : V * star V = 1)
    (F : Room n → ℝ) (hc : Continuous F)
    (p : ℕ → ℝ) (hp : Monotone p) (ε : ℝ) (he : ∀ k, |F (V ^ k) - p k| ≤ ε)
    (L : ℕ) : p L - ε ≤ F 1 := by
  have c : IsCompact {A : Room n | ∀ i j, A i j ∈ Metric.closedBall (0 : ℂ) 1} :=
    isCompact_pi_infinite (fun _ : Fin n =>
      isCompact_pi_infinite (fun _ : Fin n => isCompact_closedBall (0 : ℂ) 1))
  have b : ∀ k : ℕ, V ^ k ∈ {A : Room n | ∀ i j, A i j ∈ Metric.closedBall (0 : ℂ) 1} := by
    intro k i j
    simpa only [Metric.mem_closedBall, dist_zero_right] using power_entry V hv k i j
  let _ : FirstCountableTopology (Room n) := inferInstanceAs (FirstCountableTopology (Fin n → Fin n → ℂ))
  obtain ⟨A, _, φ, hφ, h⟩ := c.tendsto_subseq (x := fun k : ℕ => V ^ k) b
  change Tendsto (fun j => V ^ (φ j)) atTop (𝓝 A) at h
  have hu : ∀ k : ℕ, V ^ k * star (V ^ k) = 1 := fun k =>
    Matrix.mem_unitaryGroup_iff.mp
      ((Matrix.unitaryGroup (Fin n) ℂ).pow_mem (Matrix.mem_unitaryGroup_iff.mpr hv) k)
  have ha : A * star A = 1 := by
    apply tendsto_nhds_unique (h.mul h.star)
    simpa only [hu] using (show Tendsto (fun _ : ℕ => (1 : Room n)) atTop (𝓝 1) from
      tendsto_const_nhds)
  have shift : Tendsto (fun j : ℕ => L+j) atTop atTop :=
    tendsto_atTop_mono (fun j : ℕ => Nat.le_add_left j L) tendsto_id
  have hm : Tendsto (fun j => V ^ φ (L+j) * star (V ^ φ j)) atTop (𝓝 (A * star A)) :=
    (h.comp shift).mul h.star
  rw [ha] at hm
  have lower : p L - ε ≤ F 1 := by
    apply ge_of_tendsto' ((hc.tendsto _).comp hm)
    intro j
    change p L - ε ≤ F (V ^ φ (L+j) * star (V ^ φ j))
    have hj := hφ.add_le_nat L j
    have E : V ^ φ (L+j) * star (V ^ φ j) = V ^ (φ (L+j) - φ j) := by
      conv_lhs => lhs; rw [← Nat.sub_add_cancel (show φ j ≤ φ (L+j) by omega), pow_add]
      rw [mul_assoc, hu, mul_one]
    rw [E]
    have t := hp (show L ≤ φ (L+j) - φ j by omega)
    linarith [(abs_le.mp (he (φ (L+j) - φ j))).1]
  exact lower

/-- Uniformly approximating a monotone display indefinitely by powers of one finite
unitary requires error at least half of every target excursion. -/
theorem ceiling (V : Room n) (hv : V * star V = 1)
    (F : Room n → ℝ) (hc : Continuous F)
    (p : ℕ → ℝ) (hp : Monotone p) (ε : ℝ) (he : ∀ k, |F (V ^ k) - p k| ≤ ε)
    (L : ℕ) : p L - p 0 ≤ 2 * ε := by
  have lower := return_floor V hv F hc p hp ε he L
  have z := (abs_le.mp (he 0)).2
  rw [pow_zero] at z
  linarith


/-- In particular the obstruction applies to any fixed preparation and question. -/
theorem reading_ceiling (V D E : Room n) (hv : V * star V = 1)
    (p : ℕ → ℝ) (hp : Monotone p) (ε : ℝ)
    (he : ∀ k, |(D * (V ^ k * E * star (V ^ k))).trace.re - p k| ≤ ε)
    (L : ℕ) : p L - p 0 ≤ 2 * ε := by
  exact ceiling V hv (fun A => (D * (A * E * star A)).trace.re) (by fun_prop) p hp ε he L

/-- One common normalized launch. If each of m repeated commands can drive
its own target share monotonically to 1, the uniform error is at least
1 - 1/m for m positive, regardless of the size of the unitary room. -/
theorem many_commands {m : ℕ} (V : Fin m → Room n) (hv : ∀ i, V i * star (V i) = 1)
    (F : Fin m → Room n → ℝ) (hc : ∀ i, Continuous (F i)) (hs : ∑ i, F i 1 = 1)
    (p : Fin m → ℕ → ℝ) (hp : ∀ i, Monotone (p i))
    (ht : ∀ i, Tendsto (p i) atTop (𝓝 1)) (ε : ℝ)
    (he : ∀ i k, |F i (V i ^ k) - p i k| ≤ ε) : (m : ℝ) * (1 - ε) ≤ 1 := by
  have point (i : Fin m) : 1 - ε ≤ F i 1 := by
    apply le_of_tendsto' ((ht i).sub_const ε)
    exact return_floor (V i) (hv i) (F i) (hc i) (p i) (hp i) ε (he i)
  have S := Finset.sum_le_sum (s := Finset.univ) (fun i _ => point i)
  rw [hs] at S
  simpa only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] using S

#print axioms many_commands
#print axioms return_floor
#print axioms whole
#print axioms pointer_self
#print axioms pointer_mul
#print axioms pointer_other
#print axioms pointer_sum
#print axioms pointer_trace
#print axioms pointer_positive
#print axioms fractional_not_whole
#print axioms amp_star
#print axioms amp_sq
#print axioms amp_unit
#print axioms normal_star
#print axioms scale_star
#print axioms scale_ne
#print axioms normal_axis
#print axioms normal_sq
#print axioms correction_sq
#print axioms toggle_self
#print axioms toggle_sq
#print axioms toggle_unitary
#print axioms toggle_row
#print axioms select
#print axioms arbitrary_displays
#print axioms selector_not_law
#print axioms power_entry
#print axioms ceiling
#print axioms reading_ceiling

end Kernel333
end
