import Mathlib

/-! Finite survival of a stop. Complex matrices in a clock's inactive subspace. -/
noncomputable section
namespace Capacity463
open Matrix Finset
open scoped MatrixOrder ComplexOrder

variable {ι : Type} [Fintype ι] [DecidableEq ι]
local notation "M" => Matrix ι ι ℂ

theorem detShift (A : M) (h : A.IsHermitian) (z : ℂ) :
    (1 + z • A).det = ∏ i, (1 + z * (h.eigenvalues i : ℂ)) := by
  let u := Unitary.conjStarAlgAut ℂ M h.eigenvectorUnitary
  have hu : A = u (diagonal (RCLike.ofReal ∘ h.eigenvalues)) := h.spectral_theorem
  have hm : 1 + z • A = u (diagonal (fun i => (1:ℂ) + z * (h.eigenvalues i : ℂ))) := by
    conv_lhs => rw [hu, ← map_smul, ← map_one u, ← map_add]
    congr 1
    ext i j
    by_cases e : i=j
    · subst j
      simp
    · simp [e]
  rw [hm]
  dsimp [u]
  rw [Matrix.det_mul_comm, ← Matrix.mul_assoc]
  simp [Matrix.det_diagonal]

theorem onePlus {A : M} (h : A.PosSemidef) : 1 ≤ (1+A).det.re := by
  have u := detShift A h.1 1
  simp only [one_smul, one_mul] at u
  rw [u]
  have p : 1 ≤ ∏ i, (1+h.1.eigenvalues i) :=
    by
      suffices ∀ s : Finset ι, 1 ≤ ∏ i ∈ s, (1+h.1.eigenvalues i) from this _
      intro s
      induction s using Finset.induction_on with
      | empty => simp
      | @insert i s hi ih =>
        rw [Finset.prod_insert hi]
        exact one_le_mul_of_one_le_of_one_le (by simpa using h.eigenvalues_nonneg i) ih
  have e : (∏ i, ((1:ℂ) + (h.1.eigenvalues i : ℂ))) =
      ((∏ i, (1+h.1.eigenvalues i) : ℝ) : ℂ) := by simp
  rw [e]
  exact p

theorem detMono {A D : M} (ha : A.PosSemidef) (hd : D.PosSemidef) :
    A.det.re ≤ (A+D).det.re := by
  by_cases hu : IsUnit A.det
  · let W := CFC.sqrt D
    have hw : W.PosSemidef := (CFC.sqrt_nonneg D).posSemidef
    have ws : Wᴴ = W := hw.1
    have ww : W * W = D := CFC.sqrt_mul_sqrt_self _ hd.nonneg
    have g := ha.inv.conjTranspose_mul_mul_same W
    rw [ws] at g
    have h := onePlus g
    have eq : (A+D).det = A.det * (1+W*A⁻¹*W).det := by
      calc
        _ = (A * (1 + A⁻¹*W*W)).det := by
          rw [mul_add, mul_one, ← mul_assoc, ← mul_assoc, Matrix.mul_nonsing_inv _ hu,
            one_mul,ww]
        _ = _ := by
          rw [Matrix.det_mul, Matrix.det_one_add_mul_comm (A⁻¹*W) W, ← mul_assoc]
    rw [eq, Complex.mul_re, ← (Complex.nonneg_iff.mp ha.det_nonneg).2]
    simp only [zero_mul, sub_zero]
    exact le_mul_of_one_le_right (Complex.nonneg_iff.mp ha.det_nonneg).1 h
  · have e : A.det = 0 := not_not.mp (fun hh => hu (isUnit_iff_ne_zero.mpr hh))
    rw [e, Complex.zero_re]
    exact (Complex.nonneg_iff.mp (ha.add hd).det_nonneg).1

theorem detStep {X B Y : M} (hy : Y.PosSemidef) (hle : Y ≤ 1)
    (hab : X + B * Bᴴ ≤ 1) (hu : IsUnit (1-X).det) :
    (1-X).det.re * (1-Y).det.re ≤ (1-(X+B*Y*Bᴴ)).det.re := by
  let A := 1-X
  have h : B * Bᴴ ≤ A := by rw [show A = 1-X by rfl, le_sub_iff_add_le, add_comm]; exact hab
  have h0 : (B * Bᴴ).PosSemidef := by
    simpa using (Matrix.PosSemidef.one : (1:M).PosSemidef).mul_mul_conjTranspose_same B
  have ha : A.PosSemidef := (le_trans h0.nonneg h).posSemidef
  have hp : A.PosDef := ha.posDef_iff_isUnit.mpr ((Matrix.isUnit_iff_isUnit_det _).mpr hu)
  let _ := hp.isUnit.invertible
  let _ := (isUnit_one : IsUnit (1:M)).invertible
  have hs : (1-Bᴴ*A⁻¹*B).PosSemidef := by
    apply (Matrix.PosDef.fromBlocks₁₁ B (1:M) hp).mp
    apply (Matrix.PosDef.fromBlocks₂₂ A B Matrix.PosDef.one).mpr
    simpa using (Matrix.le_iff.mp h)
  let W := CFC.sqrt Y
  have hw : W.PosSemidef := (CFC.sqrt_nonneg Y).posSemidef
  have ws : Wᴴ = W := hw.1
  have ww : W * W = Y := CFC.sqrt_mul_sqrt_self _ hy.nonneg
  have g := hs.conjTranspose_mul_mul_same W
  rw [ws, mul_sub, mul_one, sub_mul, ww] at g
  have h1 := detMono (Matrix.le_iff.mp hle) g
  rw [← add_sub_assoc, sub_add_cancel] at h1
  have eq : (1-(X+B*Y*Bᴴ)).det = A.det * (1-W*(Bᴴ*A⁻¹*B)*W).det := by
    calc
      _ = (A * (1 - A⁻¹*B*W*(W*Bᴴ))).det := by
        rw [← sub_sub, mul_sub, mul_one, ← mul_assoc, ← mul_assoc, ← mul_assoc,
            ← mul_assoc A, Matrix.mul_nonsing_inv A hu, one_mul, mul_assoc B W, ww]
      _ = _ := by
        rw [Matrix.det_mul, Matrix.det_one_sub_mul_comm (A⁻¹*B*W) (W*Bᴴ)]
        simp only [mul_assoc]
  rw [eq, Complex.mul_re, ← (Complex.nonneg_iff.mp ha.det_nonneg).2, zero_mul, sub_zero]
  exact mul_le_mul_of_nonneg_left h1 (Complex.nonneg_iff.mp ha.det_nonneg).1

theorem traceReal {A : M} (h : A.IsHermitian) :
    A.trace.re = ∑ i, h.eigenvalues i := by
  rw [h.trace_eq_sum_eigenvalues]
  change (∑ i, (h.eigenvalues i : ℂ)).re = _
  rw [← Complex.ofReal_sum]
  rfl

omit [Fintype ι] in
theorem prodReserve (s : Finset ι) (x : ι → ℝ) (h : ∀ i, 0 ≤ x i)
    (h1 : ∑ i ∈ s, x i ≤ 1) : 1 - ∑ i ∈ s, x i ≤ ∏ i ∈ s, (1-x i) := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert i s hi ih =>
    rw [Finset.sum_insert hi] at h1
    rw [Finset.sum_insert hi, Finset.prod_insert hi]
    have hy := Finset.sum_nonneg (s:=s) (f:=x) (fun j _ => h j)
    have hi0 := h i
    apply le_trans _ (mul_le_mul_of_nonneg_left (ih (by linarith))
      (show 0 ≤ 1-x i by linarith))
    nlinarith

theorem detReserve {X : M} (hx : X.PosSemidef) (hp : X.trace.re ≤ 1) :
    1 - X.trace.re ≤ (1-X).det.re := by
  have e := detShift X hx.1 (-1)
  simp only [neg_one_smul, neg_one_mul, ← sub_eq_add_neg] at e
  rw [e, traceReal hx.1]
  have c : (∏ i, ((1:ℂ)-(hx.1.eigenvalues i : ℂ))) =
      ((∏ i, (1-hx.1.eigenvalues i) : ℝ) : ℂ) := by simp
  rw [c]
  exact prodReserve _ _ hx.eigenvalues_nonneg ((traceReal hx.1) ▸ hp)

theorem detMean [Nonempty ι] {A : M} (ha : A.PosSemidef) :
    A.det.re ^ ((Fintype.card ι:ℝ)⁻¹) ≤ A.trace.re / (Fintype.card ι:ℝ) := by
  have h := Real.geom_mean_le_arith_mean univ (fun _ => 1) ha.1.eigenvalues
    (by simp) (by simp [Fintype.card_pos]) (fun i _ => ha.eigenvalues_nonneg i)
  rw [ha.1.det_eq_prod_eigenvalues, traceReal ha.1]
  change (∏ i, (ha.1.eigenvalues i : ℂ)).re ^ _ ≤ _
  rw [← Complex.ofReal_prod, Complex.ofReal_re]
  simpa using h

def occupied (X B : M) : ℕ → M
  | 0 => 0
  | n+1 => X+B*occupied X B n*Bᴴ

theorem occupancy {X B : M} (hx : X.PosSemidef) (hab : X + B * Bᴴ ≤ 1)
    (n : ℕ) : (occupied X B n).PosSemidef ∧ occupied X B n ≤ 1 := by
  induction n with
  | zero => exact ⟨Matrix.PosSemidef.zero,Matrix.PosSemidef.one.nonneg⟩
  | succ n ih =>
    rw [occupied]
    refine ⟨hx.add (ih.1.mul_mul_conjTranspose_same B), le_trans (add_le_add_right ?_ X) hab⟩
    have g := (Matrix.le_iff.mp ih.2).mul_mul_conjTranspose_same B
    rw [mul_sub, mul_one, sub_mul] at g
    exact Matrix.le_iff.mpr g

theorem available {X B : M} (hx : X.PosSemidef) (hab : X + B * Bᴴ ≤ 1)
    (hp : X.trace.re ≤ 1) (n : ℕ) :
    (1-X.trace.re)^n ≤ (1-occupied X B n).det.re := by
  induction n with
  | zero => simp [occupied]
  | succ n ih =>
    rcases hp.eq_or_lt with he|hlt
    · rw [he, sub_self, zero_pow (by omega : n+1 ≠ 0)]
      exact (Complex.nonneg_iff.mp (Matrix.le_iff.mp (occupancy hx hab (n+1)).2).det_nonneg).1
    have h := detReserve hx hlt.le
    have h0 : 0 < 1-X.trace.re := sub_pos.mpr hlt
    have hu : IsUnit (1-X).det := by
      apply isUnit_iff_ne_zero.mpr
      intro hn
      rw [hn,Complex.zero_re] at h
      exact (not_lt.mpr h) h0
    have hy := occupancy hx hab n
    rw [pow_succ', occupied]
    exact (mul_le_mul h ih (pow_nonneg h0.le n) (h0.le.trans h)).trans
      (detStep hy.1 hy.2 hab hu)

theorem capacity [Nonempty ι] {X B : M} (hx : X.PosSemidef)
    (hab : X + B * Bᴴ ≤ 1) (hp : X.trace.re ≤ 1) (n : ℕ) :
    (occupied X B n).trace.re ≤
      (Fintype.card ι:ℝ) * (1-(1-X.trace.re)^((n:ℝ)/(Fintype.card ι:ℝ))) := by
  have hd : 0 < (Fintype.card ι:ℝ) := by exact_mod_cast Fintype.card_pos
  have h0 := sub_nonneg.mpr hp
  have h := (Real.rpow_le_rpow (pow_nonneg h0 n) (available hx hab hp n)
    (inv_nonneg.mpr hd.le)).trans (detMean (Matrix.le_iff.mp (occupancy hx hab n).2))
  rw [← Real.rpow_natCast_mul h0, Matrix.trace_sub, Matrix.trace_one,
      Complex.sub_re, Complex.natCast_re] at h
  rw [div_eq_mul_inv]
  linarith [(le_div_iff₀ hd).mp h]

theorem shiftSum (X B : M) (n : ℕ) :
    occupied X B n = ∑ j ∈ range n, B^j*X*(B^j)ᴴ := by
  induction n with
  | zero => simp [occupied]
  | succ n ih =>
    rw [occupied, ih, Finset.sum_range_succ', Finset.mul_sum, Finset.sum_mul]
    simp only [pow_zero, one_mul, conjTranspose_one, mul_one, pow_succ', conjTranspose_mul,
      mul_assoc]
    exact add_comm _ _

theorem survivalBound [Nonempty ι] {X B : M} (hx : X.PosSemidef)
    (hab : X + B * Bᴴ ≤ 1) (hp : X.trace.re ≤ 1) (n : ℕ) :
    ∑ j ∈ range n, (B^j*X*(B^j)ᴴ).trace.re ≤
      (Fintype.card ι:ℝ) * (1-(1-X.trace.re)^((n:ℝ)/(Fintype.card ι:ℝ))) := by
  have h := capacity hx hab hp n
  rw [shiftSum, Matrix.trace_sum, Complex.re_sum] at h
  exact h

theorem telescopes (B : M) (n : ℕ) :
    occupied (1-B*Bᴴ) B n = 1-B^n*(B^n)ᴴ := by
  induction n with
  | zero => simp [occupied]
  | succ n ih =>
    rw [occupied, ih, mul_sub, mul_one, sub_mul, ← add_sub_assoc, sub_add_cancel,
        pow_succ', conjTranspose_mul]
    simp only [mul_assoc]

theorem saturates {B : M} {n : ℕ} {t : ℝ}
    (hp : B^n = (t : ℂ) • (1:M)) :
    (occupied (1-B*Bᴴ) B n).trace.re = (Fintype.card ι:ℝ) * (1-t^2) := by
  rw [telescopes, hp, conjTranspose_smul, conjTranspose_one, smul_mul_assoc, one_mul,
      Matrix.trace_sub, Matrix.trace_smul, Matrix.trace_smul, Matrix.trace_one]
  simp
  ring

set_option exponentiation.threshold 1200 in
theorem thousand :
    (1000*986-999*499)^986 * 1000^13 < (499:ℕ)^999 * 986^986 := by
  decide

end Capacity463

#print axioms Capacity463.detShift
#print axioms Capacity463.onePlus
#print axioms Capacity463.detMono
#print axioms Capacity463.detStep
#print axioms Capacity463.traceReal
#print axioms Capacity463.prodReserve
#print axioms Capacity463.detReserve
#print axioms Capacity463.detMean
#print axioms Capacity463.occupancy
#print axioms Capacity463.available
#print axioms Capacity463.capacity
#print axioms Capacity463.shiftSum
#print axioms Capacity463.survivalBound
#print axioms Capacity463.telescopes
#print axioms Capacity463.saturates
#print axioms Capacity463.thousand
