import InsideKernel.Law

/-!
A bound on the number of simultaneous travellers in the one-observer trace theorem.
Adapted from Law.lean (107–124, 149–167, 171–208, 218–225) and
Patterns.lean (205–217) in the 21 December public edition of The Bounded Observer.
This file adds no postulates. A mixture can still have arbitrarily many alternatives.
-/
namespace InsideKernel.Reconstruction
open scoped ComplexOrder

namespace FiniteCrowd

variable {M : Type*} [Monoid M] [StarMul M]

/-- Only k travellers. All finite mixtures are still allowed. -/
def AtSize (W : M → ℂ) (k : ℕ) : Prop :=
  ∀ (m : ℕ) (σ : Fin m → Equiv.Perm (Fin k)) (a : Fin m → Fin k → M) (c : Fin m → ℂ),
    0 ≤ ∑ i, ∑ j, star (c i) * c j *
      side W (σ j * (σ i)⁻¹) fun t => star (a i ((σ i)⁻¹ t)) * a j ((σ i)⁻¹ t)

variable {W : M → ℂ}

theorem listed {k : ℕ} (H : AtSize W k) {ι : Type} [Fintype ι] (σ : ι → Equiv.Perm (Fin k)) (a : ι → Fin k → M) (c : ι → ℂ) :
    0 ≤ ∑ i, ∑ j, star (c i) * c j *
      side W (σ j * (σ i)⁻¹) fun t => star (a i ((σ i)⁻¹ t)) * a j ((σ i)⁻¹ t) := by
  let e := Fintype.equivFin ι
  have h := H (Fintype.card ι) (fun i => σ (e.symm i)) (fun i => a (e.symm i)) fun i => c (e.symm i)
  convert h using 1
  rw [← e.symm.sum_comp]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← e.symm.sum_comp]

theorem alternating {k : ℕ} (H : AtSize W k) :
    0 ≤ (k.factorial : ℂ) * ∏ i ∈ Finset.range k, (W 1 - i) := by
  have h := listed H (fun s : Equiv.Perm (Fin k) => s) (fun _ _ => (1 : M))
    (fun s => ((Equiv.Perm.sign s : ℤ) : ℂ))
  rw [← joined_const W 1 (one_mul 1), ← sign_twice k W 1]
  simpa only [star_one, one_mul] using h

/-- On nonnegative reals, this is the ceiling plus one. -/
noncomputable def checkSize (r : ℝ) : ℕ :=
  if r = (⌊r⌋₊ : ℝ) then ⌊r⌋₊ + 1 else ⌊r⌋₊ + 2

theorem checkSize_nat (n : ℕ) : checkSize (n : ℝ) = n+1 := by
  simp [checkSize]

theorem whole_at (r : ℝ) (h0 : 0 ≤ r)
    (h : 0 ≤ ∏ i ∈ Finset.range (checkSize r), (r - (i : ℝ))) : ∃ m : ℕ, r = m := by
  by_contra hc
  push Not at hc
  have h1 : (⌊r⌋₊ : ℝ) < r := lt_of_le_of_ne (Nat.floor_le h0) (hc _).symm
  have h2 : r < ⌊r⌋₊ + 1 := Nat.lt_floor_add_one r
  have h3 := h
  rw [checkSize, ite_eq_right (hc _)] at h3
  rw [Finset.prod_range_succ] at h3
  have h4 : 0 < ∏ i ∈ Finset.range (⌊r⌋₊ + 1), (r - (i : ℝ)) := Finset.prod_pos fun i hi => by
    have : (i : ℝ) ≤ ⌊r⌋₊ := by exact_mod_cast Nat.lt_succ_iff.mp (Finset.mem_range.mp hi)
    linarith
  have h5 : r - ((⌊r⌋₊ + 1 : ℕ) : ℝ) < 0 := by push_cast; linarith
  nlinarith [mul_neg_of_pos_of_neg h4 h5]

theorem integer (one : AtSize W 1) (peak : AtSize W (checkSize (W 1).re)) :
    ∃ n : ℕ, W 1 = n := by
  have h1 := alternating one
  simp only [Nat.factorial_one, Nat.cast_one, one_mul, Finset.prod_range_one, Nat.cast_zero, sub_zero] at h1
  have hr : W 1 = ((W 1).re : ℂ) := Complex.ext (by simp) (by simpa using (Complex.nonneg_iff.mp h1).2.symm)
  let k := checkSize (W 1).re
  have h : 0 ≤ (k.factorial : ℂ) * ∏ i ∈ Finset.range k, (W 1 - i) := alternating peak
  have aux (j : ℕ) (a : 0 ≤ (j.factorial : ℂ) * ∏ i ∈ Finset.range j, (W 1 - i)) :
      0 ≤ ∏ i ∈ Finset.range j, ((W 1).re - (i : ℝ)) := by
    rw [hr] at a
    have e1 : (j.factorial : ℂ) * ∏ i ∈ Finset.range j, (((W 1).re : ℂ) - i)
        = (((j.factorial : ℝ) * ∏ i ∈ Finset.range j, ((W 1).re - (i : ℝ))) : ℂ) := by
      push_cast; rfl
    rw [e1] at a
    have h' : (0 : ℝ) ≤ (j.factorial : ℝ) * ∏ i ∈ Finset.range j, ((W 1).re - (i : ℝ)) := by exact_mod_cast a
    exact (mul_nonneg_iff_of_pos_left (by positivity)).mp h'
  obtain ⟨n, hn⟩ := whole_at (W 1).re (Complex.nonneg_iff.mp h1).1 (aux k h)
  exact ⟨n, by rw [hr, hn]; norm_cast⟩

theorem saturated {m : ℕ} (H : AtSize W (m + 1)) (hm : W 1 = m) (a : Fin (m + 1) → M) : joined W (m + 1) a = 0 := by
  have zero : ∑ s : Equiv.Perm (Fin (m + 1)), ∑ j : Equiv.Perm (Fin (m + 1)), star ((Equiv.Perm.sign s : ℤ) : ℂ) *
      ((Equiv.Perm.sign j : ℤ) : ℂ) * side W (j * s⁻¹) (fun _ => (1 : M)) = 0 := by
    rw [sign_twice, joined_const W 1 (one_mul 1), hm,
      Finset.prod_eq_zero (Finset.mem_range.mpr (Nat.lt_succ_self m)) (sub_self _), mul_zero]
  rw [joined_eq_signedSum]
  refine slope_zero (side W 1 fun t => star (star (a t)) * star (a t)) (signedSum W (m + 1) a)
    (∑ s : Equiv.Perm (Fin (m + 1)), ((Equiv.Perm.sign s : ℤ) : ℂ) * side W s⁻¹ fun t => star (a (s⁻¹ t))) fun z => ?_
  have h := listed H (ι := Option (Equiv.Perm (Fin (m + 1)))) (fun o => o.elim 1 id)
    (fun o => o.elim (fun t => star (a t)) fun _ _ => 1) fun o => o.elim 1 fun s => z * ((Equiv.Perm.sign s : ℤ) : ℂ)
  convert h using 1
  simp only [Fintype.sum_option, Option.elim_none, Option.elim_some, id_eq, star_one, one_mul, inv_one, mul_one, star_star,
    Equiv.Perm.one_apply, Finset.sum_add_distrib]
  have e1 : ∑ s : Equiv.Perm (Fin (m + 1)), z * ((Equiv.Perm.sign s : ℤ) : ℂ) * side W s (fun t => a t)
      = z * signedSum W (m + 1) a := by
    rw [signedSum_side, Finset.mul_sum]
    exact Finset.sum_congr rfl fun s _ => mul_assoc _ _ _
  have e2 : ∑ s : Equiv.Perm (Fin (m + 1)), star (z * ((Equiv.Perm.sign s : ℤ) : ℂ)) *
      side W s⁻¹ (fun t => star (a (s⁻¹ t)))
      = star z * ∑ s : Equiv.Perm (Fin (m + 1)), ((Equiv.Perm.sign s : ℤ) : ℂ) *
        side W s⁻¹ fun t => star (a (s⁻¹ t)) := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun s _ => ?_
    rw [star_mul', star_intCast, mul_assoc]
  have e3 : ∑ s : Equiv.Perm (Fin (m + 1)), ∑ j : Equiv.Perm (Fin (m + 1)),
      star (z * ((Equiv.Perm.sign s : ℤ) : ℂ)) * (z * ((Equiv.Perm.sign j : ℤ) : ℂ)) *
        side W (j * s⁻¹) (fun _ => (1 : M)) = 0 := by
    have : ∀ s j : Equiv.Perm (Fin (m + 1)),
        star (z * ((Equiv.Perm.sign s : ℤ) : ℂ)) * (z * ((Equiv.Perm.sign j : ℤ) : ℂ)) *
          side W (j * s⁻¹) (fun _ => (1 : M))
        = star z * z * (star ((Equiv.Perm.sign s : ℤ) : ℂ) * ((Equiv.Perm.sign j : ℤ) : ℂ) *
          side W (j * s⁻¹) (fun _ => (1 : M))) := fun s j => by
      rw [star_mul']; ring
    simp only [this, ← Finset.mul_sum]
    rw [zero, mul_zero]
  rw [e1, e2, e3]
  ring

theorem toRules {n : ℕ} (one : AtSize W 1) (peak : AtSize W (n + 1)) (hn : W 1 = n) :
    Rules W n := by
  classical
  have full := saturated peak hn
  refine ⟨⟨start_is_free W n full, fun s c => ?_⟩, full, hn⟩
  have h := one s.card (fun _ => 1) (fun i _ => (s.equivFin.symm i : M)) fun i => c (s.equivFin.symm i)
  convert h using 1
  rw [← Finset.sum_coe_sort s, ← s.equivFin.symm.sum_comp]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Finset.sum_coe_sort s, ← s.equivFin.symm.sum_comp]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [inv_one, mul_one, side_one, Fin.prod_univ_one]

theorem two_sizes (W : M → ℂ) :
    Law W ↔ AtSize W 1 ∧ AtSize W (checkSize (W 1).re) := by
  constructor
  · exact fun h => ⟨h 1, h _⟩
  rintro ⟨one, peak⟩
  obtain ⟨n, hn⟩ := integer one peak
  rw [hn, Complex.natCast_re, checkSize_nat] at peak
  obtain ⟨Q, hQ⟩ := (rules_iff_quantum W n).mp (toRules one peak hn)
  exact (one_law_iff_quantum W).mpr ⟨n, Q, hQ⟩

theorem from_two_sizes (W : M → ℂ) :
    (AtSize W 1 ∧ AtSize W (checkSize (W 1).re)) ↔
      ∃ (n : ℕ) (Q : QuantumWeb M n), ∀ g, (Q.act g).trace = W g :=
  (two_sizes W).symm.trans (one_law_iff_quantum W)

/-- With positive real identity weight, use idle travellers to recover size one. -/
theorem idle {r : ℝ} (hr : 0 < r) (home : W 1 = (r : ℂ))
    {n : ℕ} (H : AtSize W (n+1)) : AtSize W 1 := by
  intro m σ a c
  have h := H m (fun _ => 1) (fun i => Fin.cons (a i 0) (fun _ => (1 : M))) c
  have perm : ∀ i, σ i = 1 := fun i => Subsingleton.elim _ _
  simp only [perm, inv_one, mul_one, side_one, Fin.prod_univ_one, Equiv.Perm.one_apply]
  simp only [inv_one, mul_one, side_one, Fin.prod_univ_succ, Equiv.Perm.one_apply, Fin.cons_zero,
    Fin.cons_succ, star_one, Finset.prod_const, Finset.card_univ, Fintype.card_fin,
    home, ← mul_assoc, ← Finset.sum_mul] at h
  have aux (z : ℂ) (hz : 0 ≤ z * (r : ℂ)^n) : 0 ≤ z := by
    rw [← Complex.ofReal_pow, Complex.nonneg_iff, Complex.mul_re, Complex.mul_im,
      Complex.ofReal_re, Complex.ofReal_im, mul_zero, sub_zero, mul_zero, zero_add] at hz
    have pos : 0 < r^n := pow_pos hr n
    exact Complex.nonneg_iff.mpr ⟨(mul_nonneg_iff_of_pos_right pos).mp hz.1,
      ((mul_eq_zero.mp hz.2.symm).resolve_right pos.ne').symm⟩
  exact aux _ h

/-- One simultaneous crowd size suffices for a calibrated nonempty record. -/
theorem one_size {r : ℝ} (hr : 0 < r) (home : W 1 = (r : ℂ)) :
    Law W ↔ AtSize W (checkSize r) := by
  refine ⟨fun h => h _, fun h => (two_sizes W).mpr ?_⟩
  rw [home, Complex.ofReal_re]
  refine ⟨?_, h⟩
  unfold checkSize at h
  split at h
  · exact idle hr home h
  · exact idle hr home h

#print axioms one_size

#print axioms two_sizes
#print axioms from_two_sizes

end FiniteCrowd
end InsideKernel.Reconstruction
