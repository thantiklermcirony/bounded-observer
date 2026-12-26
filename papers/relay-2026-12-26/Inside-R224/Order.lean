import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.LinearAlgebra.Span.Basic
import Mathlib.Tactic.NormNum

namespace Order224

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

-- x lies in the mixed wedge of normals a and b. The line stays outside both cones.
theorem missed_line (a b : V →ₗ[ℝ] ℝ) (x v : V)
    (av : a v = 0) (bv : b v = 0) (ax : 0 < a x) (bx : b x < 0)
    (t : ℝ) :
    ¬ ((0 ≤ a (x + t • v) ∧ 0 ≤ b (x + t • v)) ∨
        (a (x + t • v) ≤ 0 ∧ b (x + t • v) ≤ 0)) := by
  simp only [map_add,map_smul, av,bv,smul_zero,add_zero]
  rintro (⟨_,h⟩|⟨h,_⟩) <;> linarith

-- The geometric part of Relay 3 after spectral localization.
theorem line_passes_origin (t : V →ₗ[ℝ] ℝ) (x v : V)
    (hv : 0 < t v) (line : ∀ r : ℝ, t (x + r • v) = 0 → x + r • v = 0) :
    ∃ s : ℝ, x = s • v := by
  have h := line (-(t x/t v)) (by
    rw [map_add,map_smul,smul_eq_mul]
    field_simp
    ring)
  rw [neg_smul,← sub_eq_add_neg] at h
  exact ⟨_, sub_eq_zero.mp h⟩

-- Finite speed forces coincidence at zero lab time.
theorem simultaneous (distance speed t : ℝ)
    (hd : 0 ≤ distance) (cap : distance ≤ speed * |t|) (same : t = 0) :
    distance = 0 := by
  rw [same,abs_zero,mul_zero] at cap
  exact le_antisymm cap hd

-- Any two supported sign tests of opposite sign have a convex mixture with zero time.
theorem mixed_zero (a b : ℝ) (ha : 0 < a) (hb : b < 0) :
    ∃ r : ℝ, 0 < r ∧ r < 1 ∧ (1-r)*a + r*b = 0 := by
  have e : 0 < a-b := by linarith
  refine ⟨a/(a-b),div_pos ha e, (div_lt_one e).mpr (by linarith), ?_⟩
  field_simp
  ring

-- In a pair of shifted mass bands the lower member violates moving positivity.
theorem shifted_branch (m b energy p : ℝ)
    (h : energy^2 = m^2 + p^2) (pos : 0 < energy)
    (cap : m^2 < b*energy) :
    energy-b-(p/energy)*p < 0 := by
  field_simp
  nlinarith

-- Conversely the unshifted graph has positive packet frequencies.
theorem unshifted (m e f p q : ℝ)
    (h : e^2 = m^2 + p^2) (g : f^2 = m^2 + q^2)
    (hm : 0 < m) (he : 0 < e) (hf : 0 < f) : 0 < f-p/e*q := by
  have h1 : p < e := by nlinarith
  have h2 : -p < e := by nlinarith
  have h3 : q < f := by nlinarith
  have h4 : -q < f := by nlinarith
  field_simp
  nlinarith [mul_pos (sub_pos.mpr h1) (sub_pos.mpr h4),
    mul_pos (sub_pos.mpr h2) (sub_pos.mpr h3)]

-- The elementary constant inequality in the residue bound in Leak.
theorem residue_positive (u pi s : ℝ)
    (p : 31/10 < pi) (hs : s ≤ 1/5) :
    0 < pi/2*u^2+pi^3/6-8*pi*s := by
  have h : 0 < pi := by linarith
  have d : 0 < pi^2/6-8*s := by nlinarith
  nlinarith [mul_pos h d, mul_nonneg h.le (sq_nonneg u)]

-- A whole interval of the simultaneous family lies on the forbidden side.
theorem separated (a : ℝ) (h : 0 < a) (ha : a ≤ 1/3) :
    a+a+a+(-3*a)=0 ∧ 0 < a*a*a*(3*a) ∧ a*a*a*(3*a) ≤ 1/25 := by
  have s : a*a ≤ 1/9 := by nlinarith
  refine ⟨by ring, by positivity, ?_⟩
  nlinarith [mul_nonneg (show 0 ≤ 1/9-a*a by linarith)
    (show 0 ≤ 1/9+a*a by nlinarith)]


-- A transverse functional separates a translated line from BOTH thickened cones.
-- y vanishes on the plane, f reads the transverse coordinate, and |f| ≤ |y|
-- throughout the two cones. R bounds the changes in either reading.
theorem thick_silence (y f : V →ₗ[ℝ] ℝ) (w v b : V) (R L t : ℝ)
    (yw : y w = 0) (yv : y v = 0) (fw : f w = 1) (fv : f v = 0)
    (yb : |y b| ≤ R) (fb : |f b| ≤ R) (large : 2*R < L) :
    ¬ (|f (L • w + t • v + b)| ≤ |y (L • w + t • v + b)|) := by
  simp only [map_add,map_smul, yw,yv,fw,fv,mul_zero,zero_add,add_zero,
    smul_eq_mul,mul_one]
  intro e
  linarith [(abs_le.mp fb).1, le_abs_self (L + f b)]

-- The projected frequency wedge excludes a whole open box around (0,1).
theorem wedge_gap (C u v : ℝ) (hc : 0 < C) (hu : |u| < 1/(2*C))
    (hv : 1/2 < v) : ¬ (|v| ≤ C*|u|) := by
  have h := (lt_div_iff₀ (by linarith : 0 < 2*C)).mp hu
  intro h1
  linarith [le_abs_self v]

-- Cone equality along a cycle of any finite length, with a different test per link.
theorem cycle_equal {α : Type*} (D : ℕ → Set α) (n : ℕ)
    (links : ∀ i, i < n → D i ⊆ D (i+1)) (loop : D n ⊆ D 0)
    (k : ℕ) (hk : k ≤ n) : D k = D 0 := by
  have chain : ∀ a b : ℕ, a ≤ b → b ≤ n → D a ⊆ D b := by
    intro a b h
    induction h with
    | refl => intro _; exact Set.Subset.rfl
    | @step b _ ih =>
      intro cap
      exact Set.Subset.trans (ih (by omega)) (links b (by omega))
  exact Set.Subset.antisymm (Set.Subset.trans (chain k n hk le_rfl) loop)
    (chain 0 k (Nat.zero_le _) hk)

end Order224

#print axioms Order224.missed_line
#print axioms Order224.line_passes_origin
#print axioms Order224.simultaneous
#print axioms Order224.mixed_zero
#print axioms Order224.shifted_branch
#print axioms Order224.unshifted
#print axioms Order224.residue_positive
#print axioms Order224.separated
#print axioms Order224.thick_silence
#print axioms Order224.wedge_gap
#print axioms Order224.cycle_equal
