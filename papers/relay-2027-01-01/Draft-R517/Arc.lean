import Inside
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Inside517.Arc

open Finset

/-- Regroup the two contributions of each edge around its interior vertices.
Edges have indices 0 through k-1. Interior vertex i+1 has index i in the right sum. -/
theorem regroup (k : ℕ) (hk : 2 ≤ k) (a b : ℕ → ℝ)
    (last : a (k-1) = 0) (first : b 0 = 0) :
    ∑ i ∈ range k, (a i + b i) = ∑ i ∈ range (k-1), (a i + b (i+1)) := by
  have ha : ∑ i ∈ range k, a i = ∑ i ∈ range (k-1), a i := by
    have h := sum_range_succ a (k-1)
    rw [show k-1+1=k by omega, last, add_zero] at h
    exact h
  have hb : ∑ i ∈ range k, b i = ∑ i ∈ range (k-1), b (i+1) := by
    have h := sum_range_succ' b (k-1)
    rw [show k-1+1=k by omega, first, add_zero] at h
    exact h
  rw [sum_add_distrib, sum_add_distrib, ha, hb]

/-- In the strictly shorter-than-a-semicircle case the coefficient is positive. -/
theorem stepWindow (k : ℕ) (hk : 2 ≤ k) (θ : ℝ)
    (lo : 0 ≤ θ) (hi : (k : ℝ) * θ < Real.pi) :
    0 ≤ Real.cos θ ∧ Real.cos θ ≤ 1 ∧ Real.cos (Real.pi / k) < Real.cos θ := by
  have kn : (2 : ℝ) ≤ k := by exact_mod_cast hk
  have kp : (0 : ℝ) < k := by linarith only [kn]
  have arc : θ < Real.pi / k := (lt_div_iff₀ kp).mpr (by rwa [mul_comm])
  have cap : Real.pi / k ≤ Real.pi / 2 :=
    div_le_div_of_nonneg_left Real.pi_pos.le (by norm_num) kn
  exact ⟨Real.cos_nonneg_of_mem_Icc
    ⟨by linarith only [lo, Real.pi_pos], arc.le.trans cap⟩, Real.cos_le_one _,
    Real.cos_lt_cos_of_nonneg_of_le_pi lo (by linarith only [cap, Real.pi_pos]) arc⟩

variable {V : Type*} [AddCommGroup V] [Module ℝ V]
    (G : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (symm : ∀ x y, G x y = G y x) (pos : ∀ x, 0 ≤ G x x)

include symm pos

/-- The local inequality is just the square of the weighted difference. -/
theorem weightedEdge (x y : V) (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
    2 * G x y ≤ a * (G y y / b) + b * (G x x / a) := by
  have eq : (a*b) * (a * (G y y / b) + b * (G x x / a) - 2 * G x y) =
      G (b • x - a • y) (b • x - a • y) := by
    simp only [map_sub, map_smul, LinearMap.sub_apply, LinearMap.smul_apply, smul_eq_mul,
      symm y x]
    field_simp
    ring
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right (eq.symm ▸ pos _) (mul_pos ha hb))

/-- Weighted discrete Dirichlet bound for a path with zero endpoints.
No ambient norm, strict positivity, or finite dimension is needed. -/
theorem weightedPath (k : ℕ) (hk : 2 ≤ k) (d : ℕ → V)
    (d0 : d 0 = 0) (dk : d k = 0)
    (s : ℝ) (w : ℕ → ℝ) (w0 : w 0 = 0) (wk : w k = 0)
    (positive : ∀ i, 0 < i → i < k → 0 < w i)
    (recurrence : ∀ i, i < k-1 → w i + w (i+2) = 2*s*w (i+1)) :
    ∑ i ∈ range k, G (d i) (d (i+1)) ≤
      s * ∑ i ∈ range (k-1), G (d (i+1)) (d (i+1)) := by
  let a (i : ℕ) := w i * (G (d (i+1)) (d (i+1)) / w (i+1))
  let b (i : ℕ) := w (i+1) * (G (d i) (d i) / w i)
  have edge (i : ℕ) (hi : i < k) : 2 * G (d i) (d (i+1)) ≤ a i + b i := by
    by_cases first : i = 0
    · simp [a, b, first, d0, w0]
    by_cases last : i+1 = k
    · simp [a, b, last, dk, wk]
    exact weightedEdge G symm pos _ _ _ _ (positive i (by omega) hi)
      (positive (i+1) (by omega) (by omega))
  have vertex (i : ℕ) (hi : i < k-1) :
      a i + b (i+1) = 2*s*G (d (i+1)) (d (i+1)) := by
    have hp := positive (i+1) (by omega) (by omega)
    unfold a b
    rw [← add_mul, recurrence i hi, mul_assoc, mul_div_cancel₀ _ hp.ne']
  have reg := regroup k hk a b
    (by simp [a, show k-1+1=k by omega, dk, wk]) (by simp [b, d0, w0])
  have twice : 2 * (∑ i ∈ range k, G (d i) (d (i+1))) ≤
      2*s*(∑ i ∈ range (k-1), G (d (i+1)) (d (i+1))) := by
    rw [mul_sum, mul_sum]
    calc
      _ ≤ ∑ i ∈ range k, (a i + b i) := sum_le_sum fun i hi => edge i (mem_range.mp hi)
      _ = _ := reg.trans (sum_congr rfl fun i hi => vertex i (mem_range.mp hi))
  linarith only [twice]

/-- The first sine mode supplies all weights, including both boundary values. -/
theorem sinePath (k : ℕ) (hk : 2 ≤ k) (d : ℕ → V)
    (d0 : d 0 = 0) (dk : d k = 0) :
    ∑ i ∈ range k, G (d i) (d (i+1)) ≤
      Real.cos (Real.pi / k) * ∑ i ∈ range (k-1), G (d (i+1)) (d (i+1)) := by
  let θ := Real.pi / (k : ℝ)
  let w (i : ℕ) := Real.sin (i * θ)
  have kn : 0 < (k : ℝ) := by exact_mod_cast (show 0 < k by omega)
  have angle : (k : ℝ) * θ = Real.pi := mul_div_cancel₀ _ kn.ne'
  have ht : 0 < θ := div_pos Real.pi_pos kn
  have positive (i : ℕ) (lo : 0 < i) (hi : i < k) : 0 < w i := by
    apply Real.sin_pos_of_pos_of_lt_pi
    · exact mul_pos (by exact_mod_cast lo) ht
    · exact (mul_lt_mul_of_pos_right (by exact_mod_cast hi : (i : ℝ) < k) ht).trans_eq angle
  have recW (i : ℕ) (_ : i < k-1) : w i + w (i+2) = 2*Real.cos θ*w (i+1) := by
    unfold w
    rw [show (i : ℝ)*θ = (↑(i+1 : ℕ) : ℝ)*θ - θ by push_cast; ring,
      show (↑(i+2 : ℕ) : ℝ)*θ = (↑(i+1 : ℕ) : ℝ)*θ + θ by push_cast; ring,
      Real.sin_sub, Real.sin_add]
    ring
  exact weightedPath G symm pos k hk d d0 dk (Real.cos θ) w (by simp [w])
    (by simp [w, angle]) positive recW

/-- The comparison deficit controls the entire squared deviation from an
arc. The center condition and norm bound are used only at interior vertices. -/
theorem arcGap (k : ℕ) (hk : 2 ≤ k) (p q : ℕ → V) (c : V) (r : ℝ)
    (start : p 0 = q 0) (finish : p k = q k) (lo : 0 ≤ r) (hi : r ≤ 1)
    (cap : ∀ i, 0 < i → i < k → G (q i) (q i) ≤ G (p i) (p i))
    (center : ∀ i, 0 < i → i < k → G c (q i - p i) ≤ 0)
    (arc : ∀ i, i < k-1 →
      p i + p (i+2) = (2*r) • p (i+1) + (2*(1-r)) • c) :
    (r - Real.cos (Real.pi / k)) *
      (∑ i ∈ range (k-1), G (q (i+1)-p (i+1)) (q (i+1)-p (i+1))) ≤
      ∑ i ∈ range k, (G (p i) (p (i+1)) - G (q i) (q (i+1))) := by
  let d (i : ℕ) := q i - p i
  have d0 : d 0 = 0 := sub_eq_zero.mpr start.symm
  have dk : d k = 0 := sub_eq_zero.mpr finish.symm
  have radial (j : ℕ) (hj : 0 < j) (hj' : j < k) :
      2 * G (p j) (d j) ≤ -G (d j) (d j) := by
    simp only [d, map_sub, LinearMap.sub_apply, symm (q j) (p j)]
    linarith only [cap j hj hj']
  let a (i : ℕ) := G (p i) (d (i+1))
  let b (i : ℕ) := G (p (i+1)) (d i)
  have node (i : ℕ) (ii : i < k-1) :
      a i + b (i+1) ≤ -r * G (d (i+1)) (d (i+1)) := by
    have step := mul_le_mul_of_nonneg_left (radial (i+1) (by omega) (by omega)) lo
    have cent : (2*(1-r)) * G c (d (i+1)) ≤ 0 :=
      mul_nonpos_of_nonneg_of_nonpos (by linarith only [hi])
        (center (i+1) (by omega) (by omega))
    unfold a b
    rw [← LinearMap.add_apply, ← map_add, arc i ii, map_add, LinearMap.add_apply,
      map_smul, map_smul, LinearMap.smul_apply, LinearMap.smul_apply, smul_eq_mul, smul_eq_mul]
    linarith only [step, cent]
  have cross : ∑ i ∈ range k, (a i + b i) ≤
      -r * ∑ i ∈ range (k-1), G (d (i+1)) (d (i+1)) := by
    rw [regroup k hk a b (by simp [a, show k-1+1=k by omega, dk]) (by simp [b, d0]), mul_sum]
    exact sum_le_sum fun i hi' => node i (mem_range.mp hi')
  have split (i : ℕ) :
      G (p i) (p (i+1)) - G (q i) (q (i+1)) =
        -(a i + b i) - G (d i) (d (i+1)) := by
    simp only [a, b, d, map_sub, LinearMap.sub_apply,
      symm (p (i+1)) (q i), symm (p (i+1)) (p i)]
    ring
  have eig := sinePath G symm pos k hk d d0 dk
  rw [sum_congr rfl (fun i _ => split i), sum_sub_distrib, sum_neg_distrib]
  change (r - Real.cos (Real.pi / k)) *
    (∑ i ∈ range (k-1), G (d (i+1)) (d (i+1))) ≤ _
  linarith only [cross, eig]

/-- No interior point can move if the observed path scores at least as
well as the prescribed short arc and the form separates vectors. -/
theorem arcUnique (k : ℕ) (hk : 2 ≤ k) (p q : ℕ → V) (c : V) (r : ℝ)
    (start : p 0 = q 0) (finish : p k = q k) (lo : 0 ≤ r) (hi : r ≤ 1)
    (cap : ∀ i, 0 < i → i < k → G (q i) (q i) ≤ G (p i) (p i))
    (center : ∀ i, 0 < i → i < k → G c (q i - p i) ≤ 0)
    (arc : ∀ i, i < k-1 →
      p i + p (i+2) = (2*r) • p (i+1) + (2*(1-r)) • c)
    (faithful : ∀ x, x ≠ 0 → 0 < G x x) (short : Real.cos (Real.pi / k) < r)
    (score : (∑ i ∈ range k, G (p i) (p (i+1))) ≤
      ∑ i ∈ range k, G (q i) (q (i+1))) :
    ∀ i, i ≤ k → p i = q i := by
  have gap := arcGap G symm pos k hk p q c r start finish lo hi cap center arc
  rw [sum_sub_distrib] at gap
  intro i bound
  by_cases left : i = 0
  · exact left.symm ▸ start
  by_cases right : i = k
  · exact right.symm ▸ finish
  by_contra ne
  have idx : i-1 ∈ range (k-1) := mem_range.mpr (by omega)
  have item := single_le_sum
    (f := fun j => G (q (j+1)-p (j+1)) (q (j+1)-p (j+1))) (fun _ _ => pos _) idx
  rw [show i-1+1=i by omega] at item
  have hit := (faithful _ (sub_ne_zero.mpr (Ne.symm ne))).trans_le item
  exact (mul_pos (sub_pos.mpr short) hit).not_ge (gap.trans (sub_nonpos.mpr score))

end Inside517.Arc

namespace Inside517.Arc

/-- R514 specialization with no norm identification required. -/
theorem deviceArc {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]
    [FiniteDimensional ℝ V] (D : Inside514.Device V)
    (k : ℕ) (hk : 2 ≤ k) (p q : ℕ → V) (c : V) (r : ℝ)
    (start : p 0 = q 0) (finish : p k = q k) (lo : 0 ≤ r) (hi : r ≤ 1)
    (cap : ∀ i, 0 < i → i < k → D.t (D.j (q i) (q i)) ≤ D.t (D.j (p i) (p i)))
    (center : ∀ i, 0 < i → i < k → D.t (D.j c (q i - p i)) ≤ 0)
    (arc : ∀ i, i < k-1 →
      p i + p (i+2) = (2*r) • p (i+1) + (2*(1-r)) • c) :
    (r - Real.cos (Real.pi / k)) *
      (∑ i ∈ Finset.range (k-1), D.t (D.j (q (i+1)-p (i+1)) (q (i+1)-p (i+1)))) ≤
      ∑ i ∈ Finset.range k, (D.t (D.j (p i) (p (i+1))) - D.t (D.j (q i) (q (i+1)))) := by
  let form : V →ₗ[ℝ] V →ₗ[ℝ] ℝ := ((LinearMap.llcomp ℝ V V ℝ) D.t).comp D.j
  have sym (a b : V) : form a b = form b a := congrArg D.t (D.symm a b)
  have nn (a : V) : 0 ≤ form a a := by
    by_cases h : a = 0
    · simp [h]
    · exact (D.recordLaw.2.1 a h).le
  exact arcGap form sym nn k hk p q c r start finish lo hi cap center arc

end Inside517.Arc

#print axioms Inside517.Arc.regroup
#print axioms Inside517.Arc.stepWindow
#print axioms Inside517.Arc.weightedEdge
#print axioms Inside517.Arc.weightedPath
#print axioms Inside517.Arc.sinePath
#print axioms Inside517.Arc.arcGap
#print axioms Inside517.Arc.arcUnique
#print axioms Inside517.Arc.deviceArc
