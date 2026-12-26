import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Data.Finset.Max
import Mathlib.Tactic.FinCases
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Alignment213
noncomputable section

-- At a fixed direction, d is the drift and b the spatial quadratic value.
def root (d b : ℝ) := d + Real.sqrt (d^2 + b)

def cone (d b r : ℝ) := r^2 - 2*d*r - b

theorem root_pos (d : ℝ) {b : ℝ} (hb : 0 < b) : 0 < root d b := by
  unfold root
  by_cases hd : 0 ≤ -d
  · have hs : -d < Real.sqrt (d^2 + b) := (Real.lt_sqrt hd).2 (by nlinarith)
    linarith
  · linarith [Real.sqrt_nonneg (d^2 + b)]

theorem axis_drift (d b : ℝ) :
    (root d b - root (-d) b) / 2 = d := by
  unfold root
  rw [neg_sq]
  ring

theorem axis_product (d : ℝ) {b : ℝ} (hb : 0 < b) :
    root d b * root (-d) b = b := by
  unfold root
  rw [neg_sq]
  nlinarith only [Real.sq_sqrt (show 0 ≤ d^2 + b by nlinarith)]

theorem factor (d r : ℝ) {b : ℝ} (hb : 0 < b) :
    cone d b r = (r - root d b) * (r + root (-d) b) := by
  unfold cone root
  rw [neg_sq]
  nlinarith only [Real.sq_sqrt (show 0 ≤ d^2 + b by nlinarith)]

theorem root_value (d : ℝ) {b : ℝ} (hb : 0 < b) :
    b = (root d b)^2 - 2*d*root d b := by
  have h := factor d (root d b) hb
  rw [sub_self, zero_mul] at h
  exact (sub_eq_zero.mp h).symm

-- The receiving cone evaluates positively precisely in the faster ordering.
theorem fast_iff (d e : ℝ) {b c : ℝ} (hb : 0 < b) (hc : 0 < c) :
    0 < cone e c (root d b) ↔ root e c < root d b := by
  rw [factor e _ hc, mul_pos_iff_of_pos_right (add_pos (root_pos d hb) (root_pos (-e) hc)),
    sub_pos]

theorem two_way_iff (d e : ℝ) {b c : ℝ} (hb : 0 < b) (hc : 0 < c) :
    (cone e c (root d b) ≤ 0 ∧ cone d b (root e c) ≤ 0) ↔ root d b = root e c := by
  rw [← not_lt, ← not_lt, fast_iff d e hb hc, fast_iff e d hc hb, not_lt, not_lt,
    le_antisymm_iff]

abbrev Label := ℝ × ℝ × ℝ

-- Independent entries of d and B in a chosen basis of covectors.
structure Data where
  d1 : ℝ
  d2 : ℝ
  d3 : ℝ
  b11 : ℝ
  b22 : ℝ
  b33 : ℝ
  b12 : ℝ
  b13 : ℝ
  b23 : ℝ

def drift (s : Data) (k : Label) : ℝ :=
  s.d1*k.1 + s.d2*k.2.1 + s.d3*k.2.2

def spatial (s : Data) (k : Label) : ℝ :=
  s.b11*k.1^2 + s.b22*k.2.1^2 + s.b33*k.2.2^2
  + 2*s.b12*k.1*k.2.1 + 2*s.b13*k.1*k.2.2 + 2*s.b23*k.2.1*k.2.2

def front (s : Data) (k : Label) := root (drift s k) (spatial s k)

def symbol (s : Data) (k : Label) (r : ℝ) := cone (drift s k) (spatial s k) r

def Positive (s : Data) := ∀ k : Label, k ≠ (0, 0, 0) → 0 < spatial s k

def Tested (k : Label) : Prop :=
  k = (1, 0, 0) ∨ k = (-1, 0, 0) ∨ k = (0, 1, 0) ∨ k = (0, -1, 0) ∨
  k = (0, 0, 1) ∨ k = (0, 0, -1) ∨ k = (1, 1, 0) ∨ k = (1, 0, 1) ∨
  k = (0, 1, 1)

theorem tested_nonzero {k : Label} (h : Tested k) : k ≠ (0, 0, 0) := by
  rcases h with rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num

theorem read_axis {d e b c : ℝ}
    (hp : root d b = root e c) (hm : root (-d) b = root (-e) c) : d = e := by
  have h := axis_drift d b
  rw [hp, hm, axis_drift] at h
  exact h.symm

variable {s t : Data}

theorem equal_drifts (he : ∀ k, Tested k → front s k = front t k) :
    s.d1 = t.d1 ∧ s.d2 = t.d2 ∧ s.d3 = t.d3 := by
  constructor
  · apply read_axis (b := s.b11) (c := t.b11)
    · simpa [front, drift, spatial] using he (1, 0, 0) (by simp [Tested])
    · simpa [front, drift, spatial] using he (-1, 0, 0) (by simp [Tested])
  constructor
  · apply read_axis (b := s.b22) (c := t.b22)
    · simpa [front, drift, spatial] using he (0, 1, 0) (by simp [Tested])
    · simpa [front, drift, spatial] using he (0, -1, 0) (by simp [Tested])
  · apply read_axis (b := s.b33) (c := t.b33)
    · simpa [front, drift, spatial] using he (0, 0, 1) (by simp [Tested])
    · simpa [front, drift, spatial] using he (0, 0, -1) (by simp [Tested])

-- The positive root and the now known drift give B(k,k) at each sum.
theorem equal_spatial_readings (hs : Positive s) (ht : Positive t)
    (he : ∀ k, Tested k → front s k = front t k) :
    ∀ k, Tested k → spatial s k = spatial t k := by
  obtain ⟨h1, h2, h3⟩ := equal_drifts he
  intro k hk
  have hd : drift s k = drift t k := by simp [drift, h1, h2, h3]
  have es : spatial s k = (front s k)^2 - 2*drift s k*front s k :=
    root_value _ (hs k (tested_nonzero hk))
  rw [hd, he k hk] at es
  exact es.trans (root_value _ (ht k (tested_nonzero hk))).symm

-- The three sums isolate the off-diagonal entries by polarization.
theorem recover_nine (hs : Positive s) (ht : Positive t)
    (he : ∀ k, Tested k → front s k = front t k) : s = t := by
  obtain ⟨h1, h2, h3⟩ := equal_drifts he
  have hb := equal_spatial_readings hs ht he
  have h11 : s.b11 = t.b11 := by simpa [spatial] using hb (1, 0, 0) (by simp [Tested])
  have h22 : s.b22 = t.b22 := by simpa [spatial] using hb (0, 1, 0) (by simp [Tested])
  have h33 : s.b33 = t.b33 := by simpa [spatial] using hb (0, 0, 1) (by simp [Tested])
  have h12 : s.b12 = t.b12 := by
    have h := hb (1, 1, 0) (by simp [Tested])
    simp [spatial] at h
    linarith only [h11, h22, h]
  have h13 : s.b13 = t.b13 := by
    have h := hb (1, 0, 1) (by simp [Tested])
    simp [spatial] at h
    linarith only [h11, h33, h]
  have h23 : s.b23 = t.b23 := by
    have h := hb (0, 1, 1) (by simp [Tested])
    simp [spatial] at h
    linarith only [h22, h33, h]
  cases s
  cases t
  congr 1

-- The two ordered nonpositive tests at each of nine directions suffice.
-- This is the algebraic implication. Identifying these inequalities with
-- physical absence of the specified band response is an analytical input.
theorem alignment_iff (hs : Positive s) (ht : Positive t) :
    (∀ k, Tested k →
      symbol t k (front s k) ≤ 0 ∧ symbol s k (front t k) ≤ 0) ↔ s = t := by
  constructor
  · intro h
    apply recover_nine hs ht
    intro k hk
    exact (two_way_iff (drift s k) (drift t k)
      (hs k (tested_nonzero hk)) (ht k (tested_nonzero hk))).mp (h k hk)
  · rintro rfl k hk
    exact (two_way_iff (drift s k) (drift s k)
      (hs k (tested_nonzero hk)) (hs k (tested_nonzero hk))).mpr rfl

theorem mismatch_detected (hs : Positive s) (ht : Positive t) (hne : s ≠ t) :
    ∃ k, Tested k ∧
      (0 < symbol t k (front s k) ∨ 0 < symbol s k (front t k)) := by
  by_contra h
  apply hne
  apply (alignment_iff hs ht).mp
  intro k hk
  exact ⟨le_of_not_gt (fun H => h ⟨k, hk, Or.inl H⟩),
         le_of_not_gt (fun H => h ⟨k, hk, Or.inr H⟩)⟩

-- Sharpness: at most eight arbitrary nonzero directions can always
-- be matched by two different symbols, even starting at zero drift and I.
abbrev Parameters := Fin 9 → ℝ

def vary (v : Parameters) : Data :=
  ⟨v 0, v 1, v 2, 1 + v 3, 1 + v 4, 1 + v 5, v 6, v 7, v 8⟩

theorem vary_injective : Function.Injective vary := by
  intro v w h
  simp only [vary, Data.mk.injEq, add_right_inj] at h
  obtain ⟨h0, h1, h2, h3, h4, h5, h6, h7, h8⟩ := h
  funext i
  fin_cases i <;> assumption

theorem cross_lower (x y a : ℝ) (ha : |a| < 1/4) :
    -(x^2 + y^2)/4 ≤ 2*a*x*y := by
  obtain ⟨hl, hu⟩ := abs_lt.mp ha
  have hp := mul_nonneg (show 0 ≤ 1/4 + a by linarith) (sq_nonneg (x + y))
  have hm := mul_nonneg (show 0 ≤ 1/4 - a by linarith) (sq_nonneg (x - y))
  nlinarith only [hp, hm]

theorem diag_lower (x a : ℝ) (ha : |a| < 1/4) :
    3*x^2/4 ≤ (1+a)*x^2 := by
  have h := (abs_lt.mp ha).1
  nlinarith only [mul_nonneg (show 0 ≤ 1/4 + a by linarith) (sq_nonneg x)]

theorem small_positive {v : Parameters} (hv : ∀ i, |v i| < 1/4) : Positive (vary v) := by
  rintro ⟨x,y,z⟩ h
  have hsum : 0 < x^2 + y^2 + z^2 := by
    by_contra! bad
    have hx : x = 0 := by nlinarith [sq_nonneg y, sq_nonneg z]
    have hy : y = 0 := by nlinarith [sq_nonneg x, sq_nonneg z]
    have hz : z = 0 := by nlinarith [sq_nonneg x, sq_nonneg y]
    exact h (by rw [hx, hy, hz])
  simp only [spatial, vary]
  nlinarith only [hsum, diag_lower x _ (hv 3), diag_lower y _ (hv 4), diag_lower z _ (hv 5),
    cross_lower x y _ (hv 6), cross_lower x z _ (hv 7), cross_lower y z _ (hv 8)]

variable {n : ℕ}

-- The change in the measured symbol at the original front is linear.
def samples (k : Fin n → Label) : Parameters →ₗ[ℝ] (Fin n → ℝ) where
  toFun v i := symbol (vary v) (k i) (front (vary 0) (k i)) -
    symbol (vary 0) (k i) (front (vary 0) (k i))
  map_add' v w := by
    funext i
    simp only [symbol, cone, drift, spatial, vary, Pi.add_apply, Pi.zero_apply]
    ring
  map_smul' a v := by
    funext i
    simp only [symbol, cone, drift, spatial, vary, Pi.smul_apply, smul_eq_mul,
      Pi.zero_apply, RingHom.id_apply]
    ring

theorem small_kernel (L : Parameters →ₗ[ℝ] (Fin n → ℝ)) (hn : n < 9) :
    ∃ v : Parameters, v ≠ 0 ∧ L v = 0 ∧ ∀ i, |v i| < 1/4 := by
  have hker : L.ker ≠ ⊥ := by
    intro h
    have hf := LinearMap.finrank_le_finrank_of_injective (LinearMap.ker_eq_bot.mp h)
    rw [Module.finrank_fin_fun, Module.finrank_fin_fun] at hf
    exact (not_le_of_gt hn) hf
  obtain ⟨w, hw, hw0⟩ := (Submodule.ne_bot_iff L.ker).mp hker
  obtain ⟨j, _, hj⟩ := Finset.exists_max_image Finset.univ (fun i => |w i|)
    Finset.univ_nonempty
  have hp : 0 < 1 + 4*|w j| := by linarith [abs_nonneg (w j)]
  let a := 1/(1+4*|w j|)
  have ha : 0 < a := div_pos one_pos hp
  refine ⟨a • w, smul_ne_zero ha.ne' hw0, LinearMap.mem_ker.mp (L.ker.smul_mem a hw), ?_⟩
  intro i
  rw [Pi.smul_apply, smul_eq_mul, abs_mul, abs_of_pos ha]
  unfold a
  rw [div_mul_eq_mul_div, div_lt_iff₀ hp]
  linarith [hj i (Finset.mem_univ i)]

theorem eight_insufficient (k : Fin n → Label) (hn : n < 9)
    (hk : ∀ i, k i ≠ (0,0,0)) :
    ∃ a b : Data, Positive a ∧ Positive b ∧ a ≠ b ∧ ∀ i, front a (k i) = front b (k i) := by
  obtain ⟨v, hv, hz, hsmall⟩ := small_kernel (samples k) hn
  have ha : Positive (vary 0) := small_positive (by intro i; norm_num)
  have hb := small_positive hsmall
  refine ⟨vary 0, vary v, ha, hb, fun h => hv (vary_injective h.symm), ?_⟩
  intro i
  have eq := congrFun hz i
  let r := front (vary 0) (k i)
  change symbol (vary v) (k i) r - symbol (vary 0) (k i) r = 0 at eq
  have hzero : symbol (vary 0) (k i) r = 0 := by
    unfold symbol
    rw [factor _ _ (ha _ (hk i))]
    exact mul_eq_zero_of_left (sub_self r) _
  have h := (sub_eq_zero.mp eq).trans hzero
  unfold symbol at h
  rw [factor _ _ (hb _ (hk i))] at h
  have hr : 0 < r := root_pos _ (ha _ (hk i))
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right
    (add_pos hr (root_pos _ (hb _ (hk i)))).ne')

end
end Alignment213

#print axioms Alignment213.root_pos
#print axioms Alignment213.axis_drift
#print axioms Alignment213.axis_product
#print axioms Alignment213.factor
#print axioms Alignment213.root_value
#print axioms Alignment213.fast_iff
#print axioms Alignment213.two_way_iff
#print axioms Alignment213.tested_nonzero
#print axioms Alignment213.read_axis
#print axioms Alignment213.equal_drifts
#print axioms Alignment213.equal_spatial_readings
#print axioms Alignment213.recover_nine
#print axioms Alignment213.alignment_iff
#print axioms Alignment213.mismatch_detected
#print axioms Alignment213.vary_injective
#print axioms Alignment213.cross_lower
#print axioms Alignment213.diag_lower
#print axioms Alignment213.small_positive
#print axioms Alignment213.small_kernel
#print axioms Alignment213.eight_insufficient
