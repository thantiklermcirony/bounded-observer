import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
The nonnegative energy ray. A baseline a can include a distant load.
No regularity of the scalar generator is assumed beyond monotonicity.
-/
namespace EnergyRigidity

open Filter Set
open scoped Topology

noncomputable def gap (F : ℝ → ℝ) (a x : ℝ) := F (a + x) - F a

def Reference (F : ℝ → ℝ) (ε x d : ℝ) : Prop :=
  ∀ a : ℝ, 0 ≤ a → |gap F a x - d| ≤ ε

def Anchored (F : ℝ → ℝ) (ε : ℝ) : Prop :=
  ∀ x : ℝ, 0 ≤ x → Reference F ε x (gap F 0 x)

variable {F : ℝ → ℝ} {ε x y d e : ℝ}

/-- The sum of n successive gaps lies between the two linear bounds. -/
theorem multiples (hx : 0 ≤ x) (h : Reference F ε x d) (n : ℕ) :
    n * (d - ε) ≤ gap F 0 (n * x) ∧ gap F 0 (n * x) ≤ n * (d + ε) := by
  induction n with
  | zero => simp [gap]
  | succ n ih =>
    have ha := abs_le.mp (h (n*x) (mul_nonneg (Nat.cast_nonneg n) hx))
    simp only [gap, zero_add, Nat.cast_succ, add_mul, one_mul] at ha ih ⊢
    constructor <;> linarith

/-- Compare arbitrary real spacings by rounding a large multiple up. -/
theorem compare_slopes (mono : MonotoneOn F (Ici 0)) (hx : 0 < x) (hy : 0 < y)
    (hd : Reference F ε x d) (he : Reference F ε y e) :
    (d - ε) / x ≤ (e + ε) / y := by
  have epos : 0 ≤ e + ε := by
    have base : F 0 ≤ F y := mono (show (0 : ℝ) ≤ 0 from le_rfl) hy.le hy.le
    have h := (abs_le.mp (he 0 le_rfl)).2
    simp only [gap, zero_add] at h
    linarith
  rw [div_le_div_iff₀ hx hy]
  by_contra! bad
  obtain ⟨n, hn⟩ := exists_nat_gt
    (y * (e + ε) / ((d - ε) * y - (e + ε) * x))
  have big := (div_lt_iff₀ (sub_pos.mpr bad)).mp hn
  let k := ⌈(n : ℝ) * x / y⌉₊
  have nx : 0 ≤ (n : ℝ) * x := mul_nonneg (Nat.cast_nonneg n) hx.le
  have hceil : (n : ℝ) * x / y ≤ (k : ℝ) := Nat.le_ceil _
  have lower := (div_le_iff₀ hy).mp hceil
  have upper : (k : ℝ) * y ≤ (n : ℝ) * x + y := by
    have t : (k : ℝ) < (n : ℝ) * x / y + 1 :=
      Nat.ceil_lt_add_one (div_nonneg nx hy.le)
    have u := (lt_div_iff₀ hy).mp (show (k : ℝ) - 1 < (n : ℝ) * x / y by linarith)
    linarith
  have hmono : gap F 0 (n*x) ≤ gap F 0 (k*y) := by
    simp only [gap, zero_add]
    exact sub_le_sub (mono nx (nx.trans lower) lower) le_rfl
  have hle := ((multiples hx.le hd n).1.trans hmono).trans (multiples hy.le he k).2
  linarith only [big, mul_le_mul_of_nonneg_right hle hy.le,
    mul_le_mul_of_nonneg_right upper epos]

def LowerSlopes (F : ℝ → ℝ) (ε : ℝ) : Set ℝ :=
  {r | r = 0 ∨ ∃ x : ℝ, 0 < x ∧ ∃ d, Reference F ε x d ∧ r = (d - ε) / x}

theorem upper (mono : MonotoneOn F (Ici 0)) (hx : 0 < x)
    (h : Reference F ε x d) : (d + ε) / x ∈ upperBounds (LowerSlopes F ε) := by
  intro r hr
  rcases hr with h0 | ⟨y, hy, e, he, rfl⟩
  · rw [h0]
    apply div_nonneg _ hx.le
    have base : F 0 ≤ F x := mono (show (0 : ℝ) ≤ 0 from le_rfl) hx.le hx.le
    have t := (abs_le.mp (h 0 le_rfl)).2
    simp only [gap, zero_add] at t
    linarith
  · exact compare_slopes mono hy hx he h

/-- One slope fits every admissible reference gap at its original tolerance. -/
theorem calibration (mono : MonotoneOn F (Ici 0)) (anchor : Anchored F ε) :
    ∃ c : ℝ, 0 ≤ c ∧ ∀ x : ℝ, 0 < x → ∀ d, Reference F ε x d → |d - c*x| ≤ ε := by
  have bdd : BddAbove (LowerSlopes F ε) :=
    ⟨_, upper mono zero_lt_one (anchor 1 zero_le_one)⟩
  have h0 : 0 ∈ LowerSlopes F ε := Or.inl rfl
  refine ⟨sSup (LowerSlopes F ε), le_csSup bdd h0, ?_⟩
  intro x hx d hd
  have lo := (div_le_iff₀ hx).mp (le_csSup bdd
    (show (d - ε) / x ∈ LowerSlopes F ε from Or.inr ⟨x, hx, d, hd, rfl⟩))
  have hi := (le_div_iff₀ hx).mp (csSup_le ⟨0, h0⟩ (upper mono hx hd))
  exact abs_le.mpr ⟨by linarith, by linarith⟩

theorem near_affine (mono : MonotoneOn F (Ici 0)) (h : Anchored F ε) :
    ∃ c : ℝ, 0 ≤ c ∧ ∀ x : ℝ, 0 ≤ x → |F x - (F 0 + c*x)| ≤ ε := by
  obtain ⟨c, hc, fit⟩ := calibration mono h
  refine ⟨c, hc, ?_⟩
  intro x hx
  rcases hx.eq_or_lt with rfl | pos
  · simpa [gap] using h 0 le_rfl 0 le_rfl
  · simpa only [gap, zero_add, sub_add_eq_sub_sub] using fit x pos _ (h x hx)

theorem all_gaps (mono : MonotoneOn F (Ici 0))
    (h : ∀ x : ℝ, 0 ≤ x → ∀ a : ℝ, 0 ≤ a → Reference F ε x (gap F a x)) :
    ∃ c : ℝ, 0 ≤ c ∧ ∀ a x : ℝ, 0 ≤ a → 0 ≤ x → |gap F a x - c*x| ≤ ε := by
  obtain ⟨c, hc, fit⟩ := calibration mono (ε := ε) (fun x hx => h x hx 0 le_rfl)
  refine ⟨c, hc, ?_⟩
  intro a x ha hx
  rcases hx.eq_or_lt with rfl | pos
  · simpa [gap] using h 0 le_rfl a ha a ha
  · exact fit x pos _ (h x hx a ha)

theorem rigid (mono : MonotoneOn F (Ici 0)) :
    Anchored F 0 ↔ ∃ c : ℝ, 0 ≤ c ∧ ∀ x : ℝ, 0 ≤ x → F x = F 0 + c*x := by
  constructor
  · intro h
    obtain ⟨c, hc, fit⟩ := near_affine mono h
    exact ⟨c, hc, fun x hx => sub_eq_zero.mp (abs_nonpos_iff.mp (fit x hx))⟩
  · rintro ⟨c, _, hc⟩ x hx a ha
    simp only [gap, zero_add]
    rw [hc (a+x) (add_nonneg ha hx), hc a ha, hc x hx]
    ring_nf
    simp

/-- Exact conversion between an arbitrarily short sine-quadrature test
with tolerance linear in time and a bound on the rectangle frequency. -/
theorem short_sine {T : ℝ} (hT : 0 < T) :
    (∀ t : ℝ, 0 < t → t < T → |Real.sin (t*d)| ≤ t*ε) ↔ |d| ≤ ε := by
  constructor
  · intro h
    have hd : HasDerivAt (fun t : ℝ => Real.sin (t*d)) d 0 := by
      simpa using ((hasDerivAt_id' (0 : ℝ)).mul_const d).sin
    apply le_of_tendsto hd.tendsto_slope_zero_right.abs
    filter_upwards [Ioo_mem_nhdsGT hT] with t ht
    simp only [smul_eq_mul, zero_add, zero_mul, Real.sin_zero, sub_zero, abs_mul,
      abs_inv, abs_of_pos ht.1]
    exact (inv_mul_le_iff₀ ht.1).mpr (h t ht.1 ht.2)
  · intro h t ht _
    exact Real.abs_sin_le_abs.trans (by
      rw [abs_mul, abs_of_pos ht]
      exact mul_le_mul_of_nonneg_left h ht.le)

def ShortTest (F : ℝ → ℝ) (ε : ℝ) : Prop :=
  ∀ x : ℝ, 0 ≤ x → ∀ a : ℝ, 0 ≤ a → ∃ T : ℝ, 0 < T ∧
    ∀ t : ℝ, 0 < t → t < T → |Real.sin (t*(gap F a x - gap F 0 x))| ≤ t*ε

theorem short_iff : ShortTest F ε ↔ Anchored F ε := by
  constructor
  · intro h x hx a ha
    obtain ⟨T, hT, test⟩ := h x hx a ha
    exact (short_sine hT).mp test
  · intro h x hx a ha
    exact ⟨1, zero_lt_one, (short_sine zero_lt_one).mpr (h x hx a ha)⟩

theorem phase_rigidity (mono : MonotoneOn F (Ici 0)) :
    ShortTest F 0 ↔ ∃ c : ℝ, 0 ≤ c ∧ ∀ x : ℝ, 0 ≤ x → F x = F 0 + c*x :=
  short_iff.trans (rigid mono)

/-- Uniform approximation on the unbounded ray determines the slope uniquely. -/
theorem unique_slope {c b : ℝ}
    (hc : ∀ x : ℝ, 0 ≤ x → |F x - (F 0 + c*x)| ≤ ε)
    (hb : ∀ x : ℝ, 0 ≤ x → |F x - (F 0 + b*x)| ≤ ε) : c = b := by
  by_contra ne
  have pos : 0 < |c-b| := abs_pos.mpr (sub_ne_zero.mpr ne)
  obtain ⟨n, hn⟩ := exists_nat_gt (2*ε / |c-b|)
  have big := (div_lt_iff₀ pos).mp hn
  have bounded : |(c-b)*n| ≤ 2*ε := by
    have u := abs_le.mp (hc n (Nat.cast_nonneg n))
    have v := abs_le.mp (hb n (Nat.cast_nonneg n))
    apply abs_le.mpr
    constructor <;> linarith
  rw [abs_mul, abs_of_nonneg (show (0 : ℝ) ≤ (n : ℝ) from Nat.cast_nonneg n),
    mul_comm] at bounded
  exact (not_lt_of_ge bounded) big

/-- Even one four-level rectangle detects a strictly decreasing square-root gap. -/
theorem sqrt_increment {u v t : ℝ} (hu : 0 ≤ u) (huv : u < v) (ht : 0 < t) :
    Real.sqrt (v+t) - Real.sqrt v < Real.sqrt (u+t) - Real.sqrt u := by
  have hv := hu.trans huv.le
  have ha := Real.sqrt_lt_sqrt hu huv
  have hb := Real.sqrt_lt_sqrt (add_nonneg hu ht.le) (add_lt_add_left huv t)
  have hc := Real.sqrt_lt_sqrt hv (show v < v+t by linarith)
  have step := mul_lt_mul_of_pos_left (add_lt_add hb ha) (sub_pos.mpr hc)
  apply lt_of_mul_lt_mul_right _ (add_nonneg (Real.sqrt_nonneg (u+t)) (Real.sqrt_nonneg u))
  nlinarith only [step, Real.sq_sqrt hu, Real.sq_sqrt hv,
    Real.sq_sqrt (add_nonneg hu ht.le), Real.sq_sqrt (add_nonneg hv ht.le)]

theorem root_rectangle {a x q r C : ℝ} (ha : 0 < a) (hx : 0 < x)
    (hq : 0 ≤ q) (hr : 0 < r) (hC : 0 < C) :
    let G := fun z : ℝ => C * Real.sqrt (q + r*z)
    gap G a x - gap G 0 x < 0 := by
  have strict := sqrt_increment hq (lt_add_of_pos_right q (mul_pos hr ha)) (mul_pos hr hx)
  simp only [gap, mul_zero, zero_add, add_zero, mul_add, ← add_assoc]
  exact sub_neg.mpr (by simpa only [mul_sub] using mul_lt_mul_of_pos_left strict hC)

#print axioms multiples
#print axioms compare_slopes
#print axioms upper
#print axioms calibration
#print axioms near_affine
#print axioms all_gaps
#print axioms rigid
#print axioms short_sine
#print axioms short_iff
#print axioms phase_rigidity
#print axioms unique_slope
#print axioms sqrt_increment
#print axioms root_rectangle

end EnergyRigidity
