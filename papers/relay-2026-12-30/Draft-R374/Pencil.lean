import Mathlib

/-!
R374. Gram data for a constant vector and an affine family.
The real parameter t is the shifted count k-1.
Independent real inner product spaces are allowed on the two sides.
-/

namespace Pencil374
open scoped RealInnerProductSpace
noncomputable section

structure Probes (I H : Type*) where
  A : H
  u : I → H
  v : I → H

variable {I E F : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [NormedAddCommGroup F] [InnerProductSpace ℝ F]

def atShift (X : Probes I E) (t : ℝ) (i : I) := X.u i + t • X.v i

def cross (X : Probes I E) (i j : I) := ⟪X.u i, X.v j⟫

def paired (X : Probes I E) (t s : ℝ) (i j : I) := ⟪atShift X t i, atShift X s j⟫

/-- Symmetry supplies the transposed block of this real Gram matrix. -/
structure Same (X : Probes I E) (Y : Probes I F) (t : ℝ) : Prop where
  aa : ⟪X.A,X.A⟫ = ⟪Y.A,Y.A⟫
  ax : ∀ i, ⟪X.A,atShift X t i⟫ = ⟪Y.A,atShift Y t i⟫
  xx : ∀ i j, paired X t t i j = paired Y t t i j

def Three (X : Probes I E) (Y : Probes I F) := Same X Y 0 ∧ Same X Y 1 ∧ Same X Y 2

structure Visible (X : Probes I E) (Y : Probes I F) : Prop where
  aa : ⟪X.A,X.A⟫ = ⟪Y.A,Y.A⟫
  au : ∀ i, ⟪X.A,X.u i⟫ = ⟪Y.A,Y.u i⟫
  av : ∀ i, ⟪X.A,X.v i⟫ = ⟪Y.A,Y.v i⟫
  uu : ∀ i j, ⟪X.u i,X.u j⟫ = ⟪Y.u i,Y.u j⟫
  vv : ∀ i j, ⟪X.v i,X.v j⟫ = ⟪Y.v i,Y.v j⟫
  symm : ∀ i j, cross X i j + cross X j i = cross Y i j + cross Y j i

def Mixed (X : Probes I E) (Y : Probes I F) (t s : ℝ) :=
  ∀ i j, paired X t s i j = paired Y t s i j

def Full (X : Probes I E) (Y : Probes I F) :=
  Visible X Y ∧ ∀ i j, cross X i j = cross Y i j

variable {X : Probes I E} {Y : Probes I F} {t s : ℝ}

theorem paired_formula (X : Probes I E) (t s : ℝ) (i j : I) :
    paired X t s i j =
    ⟪X.u i,X.u j⟫ + t * (cross X i j + cross X j i) +
      t*s * ⟪X.v i,X.v j⟫ + (s-t)*cross X i j := by
  simp only [paired,atShift,cross,inner_add_left,inner_add_right,
    real_inner_smul_left,real_inner_smul_right]
  rw [real_inner_comm (X.u j) (X.v i)]
  ring

theorem Visible.same (h : Visible X Y) (a : ℝ) : Same X Y a := by
  refine ⟨h.aa,?_,?_⟩
  · intro i
    simp only [atShift,inner_add_right,real_inner_smul_right,h.au,h.av]
  · intro i j
    simp only [paired_formula,h.uu,h.vv,h.symm,sub_self,zero_mul]

theorem three_iff_visible : Three X Y ↔ Visible X Y := by
  constructor
  · rintro ⟨h0,h1,h2⟩
    have au : ∀ i, ⟪X.A,X.u i⟫ = ⟪Y.A,Y.u i⟫ := by
      intro i
      simpa [atShift] using h0.ax i
    have uu : ∀ i j, ⟪X.u i,X.u j⟫ = ⟪Y.u i,Y.u j⟫ := by
      intro i j
      simpa [paired,atShift] using h0.xx i j
    refine ⟨h0.aa,au,?_,uu,?_,?_⟩
    · intro i
      simpa [atShift,inner_add_right,au i] using h1.ax i
    · intro i j
      have h := h1.xx i j
      have g := h2.xx i j
      simp only [paired_formula] at h g
      linarith only [h,g,uu i j]
    · intro i j
      have h := h1.xx i j
      have g := h2.xx i j
      simp only [paired_formula] at h g
      linarith only [h,g,uu i j]
  · exact fun h => ⟨h.same 0,h.same 1,h.same 2⟩

theorem three_iff_all : Three X Y ↔ ∀ t : ℝ, Same X Y t := by
  constructor
  · exact fun ht => (three_iff_visible.mp ht).same
  · exact fun h => ⟨h 0,h 1,h 2⟩

theorem three_iff_all_counts : Three X Y ↔ ∀ k : ℕ, 1 ≤ k → Same X Y ((k : ℝ)-1) := by
  constructor
  · exact fun h _ _ => three_iff_all.mp h _
  · intro h
    refine ⟨?_,?_,?_⟩
    · simpa using h 1 (by decide)
    · have hh := h 2 (by decide)
      norm_num at hh
      exact hh
    · have hh := h 3 (by decide)
      norm_num at hh
      exact hh

theorem alternating (h : Three X Y) (i j : I) :
    cross X i j - cross Y i j = -(cross X j i - cross Y j i) := by
  linarith only [(three_iff_visible.mp h).symm i j]

/-- The mixed discrepancy is the separation times the invisible part. -/
theorem mixed_difference (h : Three X Y) (t s : ℝ) (i j : I) :
    paired X t s i j - paired Y t s i j =
    (s-t) * (cross X i j - cross Y i j) := by
  have hv := three_iff_visible.mp h
  rw [paired_formula,paired_formula,hv.uu,hv.symm,hv.vv]
  ring

theorem mixed_entry (h : Three X Y) (hs : s ≠ t) (i j : I) :
    paired X t s i j = paired Y t s i j ↔ cross X i j = cross Y i j := by
  rw [← sub_eq_zero,mixed_difference h,mul_eq_zero,or_iff_right (sub_ne_zero.mpr hs),
    sub_eq_zero]

theorem mixed_error (h : Three X Y) (hs : s ≠ t) (i j : I) :
    |cross X i j - cross Y i j| =
      |paired X t s i j - paired Y t s i j| / |s-t| := by
  rw [mixed_difference h,abs_mul,eq_div_iff (abs_ne_zero.mpr (sub_ne_zero.mpr hs)),mul_comm]

theorem mixed_iff_full (h : Three X Y) (hs : s ≠ t) : Mixed X Y t s ↔ Full X Y := by
  constructor
  · exact fun g => ⟨three_iff_visible.mp h,fun i j => (mixed_entry h hs i j).mp (g i j)⟩
  · exact fun g i j => (mixed_entry h hs i j).mpr (g.2 i j)

/-- With the three same-count tests, one orientation per unordered pair suffices. -/
theorem triangle_iff_full [LinearOrder I] (h : Three X Y) (hs : s ≠ t) :
    (∀ i j, i < j → paired X t s i j = paired Y t s i j) ↔ Full X Y := by
  constructor
  · intro g
    refine ⟨three_iff_visible.mp h,?_⟩
    intro i j
    rcases lt_trichotomy i j with he | he | he
    · exact (mixed_entry h hs i j).mp (g i j he)
    · subst j
      linarith only [alternating h i i]
    · linarith only [alternating h i j,(mixed_entry h hs j i).mp (g j i he)]
  · exact fun g i j _ => (mixed_iff_full h hs).mpr g i j

theorem full_iff_all_mixed :
    Full X Y ↔ (∀ a, Same X Y a) ∧ ∀ a b, Mixed X Y a b := by
  constructor
  · rintro ⟨h,hc⟩
    refine ⟨three_iff_all.mp (three_iff_visible.mpr h),?_⟩
    intro a b i j
    rw [paired_formula,paired_formula,h.uu,h.vv,h.symm,hc]
  · rintro ⟨h,g⟩
    exact (mixed_iff_full (three_iff_all.mpr h) (show (1:ℝ) ≠ 0 by norm_num)).mp (g 0 1)

/-- If the full mixed block is available, a third same-count test is redundant. -/
theorem two_with_mixed : Same X Y 0 ∧ Same X Y 1 ∧ Mixed X Y 0 1 ↔ Full X Y := by
  constructor
  · rintro ⟨h0,h1,hm⟩
    have au : ∀ i, ⟪X.A,X.u i⟫ = ⟪Y.A,Y.u i⟫ := by
      intro i
      simpa [atShift] using h0.ax i
    have uu : ∀ i j, ⟪X.u i,X.u j⟫ = ⟪Y.u i,Y.u j⟫ := by
      intro i j
      simpa [paired,atShift] using h0.xx i j
    have hc : ∀ i j, cross X i j = cross Y i j := by
      intro i j
      simpa [paired_formula,uu] using hm i j
    refine ⟨⟨h0.aa,au,?_,uu,?_,?_⟩,hc⟩
    · intro i
      simpa [atShift,inner_add_right,au i] using h1.ax i
    · intro i j
      simpa [paired_formula,uu,hc] using h1.xx i j
    · intro i j
      rw [hc,hc]
  · intro h
    obtain ⟨g,hg⟩ := full_iff_all_mixed.mp h
    exact ⟨g 0,g 1,hg 0 1⟩

/-- Two opposite rotations in the real plane. -/
def turn (z : ℂ) : Probes Bool ℂ where
  A := 0
  u i := if i then Complex.I else 1
  v i := if i then -z else z*Complex.I

theorem ambiguity :
    (∀ t, Same (turn 1) (turn (-1)) t) ∧
    paired (turn 1) 0 1 false true = -1 ∧ paired (turn (-1)) 0 1 false true = 1 := by
  refine ⟨three_iff_all.mp (three_iff_visible.mpr ?_),?_,?_⟩
  · constructor
    · rfl
    · intro i
      rfl
    · intro i
      simp [turn]
    · intro i j
      rfl
    · intro i j
      cases i <;> cases j <;> norm_num [turn,Complex.inner]
    · intro i j
      cases i <;> cases j <;> norm_num [cross,turn,Complex.inner]
  · norm_num [paired,atShift,turn,Complex.inner]
  · norm_num [paired,atShift,turn,Complex.inner]

/-- Same-count comparisons at 1 and 2 alone need not extrapolate to count 3. -/
theorem two_insufficient :
    ∃ X Y : Probes Unit ℝ, Same X Y 0 ∧ Same X Y 1 ∧ ¬ Same X Y 2 := by
  let X : Probes Unit ℝ := ⟨0,fun _ => 1,fun _ => 0⟩
  let Y : Probes Unit ℝ := ⟨0,fun _ => 1,fun _ => -2⟩
  refine ⟨X,Y,?_,?_,?_⟩
  · constructor <;> norm_num [paired,atShift,X,Y]
  · constructor <;> norm_num [paired,atShift,X,Y,Real.inner_apply]
  · intro h
    have he := h.xx () ()
    norm_num [paired,atShift,X,Y,Real.inner_apply] at he

#print axioms paired_formula
#print axioms Visible.same
#print axioms three_iff_visible
#print axioms three_iff_all
#print axioms three_iff_all_counts
#print axioms alternating
#print axioms mixed_difference
#print axioms mixed_entry
#print axioms mixed_error
#print axioms mixed_iff_full
#print axioms triangle_iff_full
#print axioms full_iff_all_mixed
#print axioms two_with_mixed
#print axioms ambiguity
#print axioms two_insufficient

end
end Pencil374
