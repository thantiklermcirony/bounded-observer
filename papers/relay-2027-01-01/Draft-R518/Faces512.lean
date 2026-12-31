import Base510
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Ring
import Mathlib.Analysis.Normed.Module.Basic

namespace Inside512
open Module Inside510
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] [FiniteDimensional ℝ V]
variable (R : Records V)

/-- Every face unit is physically positive in the chosen cone. -/
theorem unitInFace {x e : V} (hx : x ∈ R.C) (he0 : e ∈ R.part x hx)
    (unit : ∀ z ∈ R.part x hx, R.j e z = z) : e ∈ R.C := by
  by_contra he
  let A := {a : ℝ | a • x + e ∈ R.C}
  have hc : IsClosed A := R.closed.preimage
    ((continuous_id.smul continuous_const).add continuous_const)
  have ne : A.Nonempty := by
    have hm := he0
    obtain ⟨a, _, ha⟩ := hm.2
    exact ⟨a, by change a • x + e ∈ R.C; rwa [sub_neg_eq_add] at ha⟩
  have hp : ∀ a ∈ A, 0 < a := by
    intro a ha
    by_contra! h
    have k := R.add (R.scale (neg_nonneg.mpr h) hx) (show a • x + e ∈ R.C from ha)
    exact he (by simpa using k)
  have hb : BddBelow A := ⟨0,fun a ha => (hp a ha).le⟩
  let s := sInf A
  have hy : s • x + e ∈ R.C := hc.csInf_mem ne hb
  have hs : 0 < s := hp _ hy
  have outside : e ∉ R.part (s • x + e) hy := by
    intro hm
    have hxm := (R.part _ hy).smul_mem s⁻¹ (sub_mem (R.own hy) hm)
    rw [add_sub_cancel_right, inv_smul_smul₀ hs.ne'] at hxm
    obtain ⟨a, ha, h⟩ := hxm.1
    have k : s - a⁻¹ ∈ A := by
      change (s - a⁻¹) • x + e ∈ R.C
      have h' := R.scale (inv_pos.mpr ha).le h
      rw [smul_sub, inv_smul_smul₀ ha.ne'] at h'
      rw [sub_smul, sub_add_eq_add_sub]
      exact h'
    exact (not_lt_of_ge (csInf_le hb k)) (sub_lt_self s (inv_pos.mpr ha))
  have subunit : ∃ f ∈ R.part _ hy, ∀ z ∈ R.part _ hy, R.j f z = z := by
    by_cases h : ∃ z ∈ R.part _ hy, z ≠ (0 : V)
    · obtain ⟨f, hf, _, u⟩ := faceUnit R.j R.t R.symm R.pos R.inv
        (R.part _ hy) (R.prod hy) h
      exact ⟨f, hf, u⟩
    · refine ⟨0, (R.part _ hy).zero_mem, ?_⟩
      intro z hz
      have hz0 : z = 0 := by by_contra hn; exact h ⟨z, hz, hn⟩
      rw [hz0, map_zero]
  obtain ⟨f, hf, u⟩ := subunit
  have yy : s • x + e ∈ R.part x hx := add_mem ((R.part x hx).smul_mem _ (R.own hx)) he0
  have inc := R.smaller hx hy yy
  let d := e - f
  have hd : d ≠ 0 := sub_ne_zero.mpr (fun h => outside (h.symm ▸ hf))
  have kill (z : V) (hz : z ∈ R.part _ hy) : R.j d z = 0 := by
    simp only [d, map_sub R.j, LinearMap.sub_apply, unit _ (inc hz), u _ hz, sub_self]
  have right : R.j d e = d := by rw [R.symm, unit _ (sub_mem he0 (inc hf))]
  have idemp : R.j d d = d := by
    calc
      R.j d d = R.j d e - R.j d f := map_sub (R.j d) e f
      _ = d := by rw [right, kill _ hf, sub_zero]
  have pos := R.pos d hd
  rw [idemp] at pos
  have hz := congrArg R.t (kill _ (R.own hy))
  rw [map_add, map_smul, right, map_add, map_smul, smul_eq_mul, map_zero] at hz
  exact (add_pos_of_nonneg_of_pos (mul_nonneg hs.le (R.idemPositive d idemp x hx)) pos).ne' hz

theorem supportAvailable (x : V) (hx : x ∈ R.C) :
    ∃ e ∈ R.C, e ∈ R.part x hx ∧ R.j e e = e ∧ R.j e x = x := by
  by_cases h : x = 0
  · subst x
    exact ⟨0,R.zero,R.own hx,by simp,by simp⟩
  obtain ⟨e,he,_,u⟩ := faceUnit R.j R.t R.symm R.pos R.inv (R.part x hx)
    (R.prod hx) ⟨x,R.own hx,h⟩
  exact ⟨e,unitInFace R hx he u,he,u _ he,u _ (R.own hx)⟩

theorem squareAvailable (x : V) (hx : x ∈ R.C) : R.j x x ∈ R.C := by
  suffices ∀ n : ℕ, ∀ z : V, ∀ hz : z ∈ R.C, finrank ℝ (R.part z hz) = n →
      R.j z z ∈ R.C from this _ x hx rfl
  intro n
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    intro z hz hd
    by_cases h : z = 0
    · simpa [h] using R.zero
    obtain ⟨e,he,ht,u⟩ := faceUnit R.j R.t R.symm R.pos R.inv
      (R.part z hz) (R.prod hz) ⟨z,R.own hz,h⟩
    obtain ⟨s,hs,hy,lt⟩ := R.descend hz he ht
    have drop := Submodule.finrank_lt_finrank_of_lt lt
    rw [hd] at drop
    have ident : R.j z z = R.j (z - s • e) (z - s • e) +
        (2*s) • (z - s • e) + s^2 • e := by
      simp only [map_sub,map_smul,LinearMap.sub_apply,LinearMap.smul_apply,
        R.symm z e,u e he,u z (R.own hz)]
      module
    rw [ident]
    exact R.add (R.add (ih _ drop _ hy rfl) (R.scale (mul_nonneg (by norm_num) hs) hy))
      (R.scale (sq_nonneg s) (unitInFace R hz he u))

end Inside512

namespace Inside512.Clock

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    (L R : V →ₗ[ℝ] V) (S : Submodule ℝ V) (B : V → V)
    (res : ∀ x, R x - L (R x) = x)
    (into : ∀ x ∈ S, B x ∈ S)
    (orth : ∀ x ∈ S, ∀ y ∈ S, inner ℝ (R x - B x) y = 0)

include res into orth

/-- The compressed resolvent separates the missing squared norm from dissipation. -/
theorem resolventGap (x : V) (hx : x ∈ S) :
    inner ℝ x (B x) - ‖B x‖ ^ 2 =
      ‖R x - B x‖ ^ 2 - inner ℝ (L (R x)) (R x) := by
  have hx' := orth x hx x hx
  have hb := orth x hx (B x) (into x hx)
  have hr := congrArg (fun z => inner ℝ z (R x)) (res x)
  change inner ℝ (R x - L (R x)) (R x) = inner ℝ x (R x) at hr
  rw [inner_sub_left, real_inner_self_eq_norm_sq] at hr
  rw [real_inner_comm, inner_sub_right] at hx'
  rw [inner_sub_left, real_inner_self_eq_norm_sq] at hb
  rw [← real_inner_self_eq_norm_sq (R x - B x), inner_sub_left, inner_sub_right,
    inner_sub_right, real_inner_comm (R x) (B x),
    real_inner_self_eq_norm_sq, real_inner_self_eq_norm_sq]
  linarith only [hx', hb, hr]

/-- A zero gap on the whole tested subspace detects both invariance and losslessness. -/
theorem resolventZeroIff [FiniteDimensional ℝ V]
    (diss : ∀ x, inner ℝ (L x) x ≤ 0) :
    (∀ x ∈ S, inner ℝ x (B x) - ‖B x‖ ^ 2 = 0) ↔
      (∀ y ∈ S, L y ∈ S) ∧ (∀ y ∈ S, inner ℝ (L y) y = 0) := by
  let A : V →ₗ[ℝ] V := LinearMap.id - L
  have ar (x : V) : A (R x) = x := res x
  have rinj : Function.Injective R := (show Function.LeftInverse A R from ar).injective
  have ainj : Function.Injective A :=
    LinearMap.injective_iff_surjective.mpr (fun x => ⟨R x, ar x⟩)
  constructor
  · intro gap
    have both (x : V) (hx : x ∈ S) : R x ∈ S ∧ inner ℝ (L (R x)) (R x) = 0 := by
      have h := gap x hx
      rw [resolventGap L R S B res into orth x hx] at h
      have hs : ‖R x - B x‖ ^ 2 = 0 := by
        linarith only [h, diss (R x), sq_nonneg ‖R x - B x‖]
      have he : R x = B x := sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp hs))
      exact ⟨he.symm ▸ into x hx, by linarith only [hs, h]⟩
    have stays : ∀ x ∈ S, R x ∈ S := fun x hx => (both x hx).1
    have onto : Set.SurjOn R S S :=
      (LinearMap.injOn_iff_surjOn stays).mp rinj.injOn
    constructor
    · intro y hy
      obtain ⟨x, hx, rfl⟩ := onto hy
      have back : L (R x) = R x - x := by
        calc
          L (R x) = R x - (R x - L (R x)) := (sub_sub_cancel _ _).symm
          _ = R x - x := by rw [res x]
      rw [back]
      exact S.sub_mem (stays x hx) hx
    · intro y hy
      obtain ⟨x, hx, rfl⟩ := onto hy
      exact (both x hx).2
  · rintro ⟨stable, lossless⟩ x hx
    have stays : ∀ y ∈ S, A y ∈ S := fun y hy => S.sub_mem hy (stable y hy)
    have onto : Set.SurjOn A S S :=
      (LinearMap.injOn_iff_surjOn stays).mp ainj.injOn
    obtain ⟨y, hy, hey⟩ := onto hx
    have hxy : R x = y := ainj ((ar x).trans hey.symm)
    have hR : R x ∈ S := hxy.symm ▸ hy
    have hp := orth x hx _ (S.sub_mem hR (into x hx))
    rw [real_inner_self_eq_norm_sq] at hp
    rw [resolventGap L R S B res into orth x hx, hp, lossless _ hR, sub_zero]

end Inside512.Clock

namespace Inside512.Bound

/-- For an early probe phase the sine addition formula gives factor one,
regardless of the final phase. -/
theorem earlyProbe {x y : ℝ} (hy : 0 ≤ y) (hxy : y ≤ x) (h1 : y ≤ 1) :
    (x - y) * (1 - Real.cos y) ≤ x - Real.sin x := by
  have hs : 0 ≤ Real.sin y :=
    Real.sin_nonneg_of_nonneg_of_le_pi hy (by linarith only [h1, Real.two_le_pi])
  have hc : 0 ≤ Real.cos y :=
    Real.cos_nonneg_of_mem_Icc
      ⟨by linarith only [hy, Real.two_le_pi], by linarith only [h1, Real.two_le_pi]⟩
  have ha := Real.sin_add y (x - y)
  rw [add_sub_cancel] at ha
  have a := mul_le_mul_of_nonneg_left (Real.cos_le_one (x - y)) hs
  have b := mul_le_mul_of_nonneg_left (Real.sin_le (sub_nonneg.mpr hxy)) hc
  linarith only [ha, a, b, Real.sin_le hy]

/-- Uniform stopping times, with phase variables and no division at zero. -/
theorem uniformBound {x y : ℝ} (hy : 0 ≤ y) (hxy : y ≤ x) :
    (x - y) * (1 - Real.cos y) ≤ 2 * (x - Real.sin x) := by
  rcases le_total y 1 with h | h
  · linarith only [earlyProbe hy hxy h, Real.sin_le (hy.trans hxy)]
  · have h2 : 1 - Real.cos y ≤ 2 := by linarith only [Real.neg_one_le_cos y]
    have h3 := mul_le_mul_of_nonneg_left h2 (sub_nonneg.mpr hxy)
    linarith only [h3, h, Real.sin_le_one x]

/-- The normalized estimate for a positive final phase. -/
theorem uniformRate {x y : ℝ} (hx : 0 < x) (hy : 0 ≤ y) (hxy : y ≤ x) :
    (1 - y / x) * (1 - Real.cos y) ≤ 2 * (1 - Real.sin x / x) := by
  have h := div_le_div_of_nonneg_right (uniformBound hy hxy) hx.le
  rw [mul_div_right_comm, sub_div, div_self hx.ne', mul_div_assoc, sub_div,
    div_self hx.ne'] at h
  exact h

/-- Any positive survival lower bound gives a leakage multiplier. -/
theorem survivalRatio {q L D : ℝ} (h : q * L ≤ 2 * D) (hq : 0 < q) :
    L ≤ 2 * D / q :=
  (le_div_iff₀ hq).mpr (by rwa [mul_comm])

/-- Survival at least one half gives the median guarantee. -/
theorem medianBound {q L D : ℝ} (h : q * L ≤ 2 * D) (hq : 1 / 2 ≤ q) (hL : 0 ≤ L) :
    L ≤ 4 * D := by
  linarith only [h, mul_le_mul_of_nonneg_right hq hL]

end Inside512.Bound

namespace Inside512.Interaction

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

/-- A one-sided interaction cannot have a component in the Peirce half-space. -/
theorem oneSided (M X : V →ₗ[ℝ] V) (v p q : V)
    (adj : ∀ x y, inner ℝ (M x) y = inner ℝ x (M y))
    (skew : ∀ x y, inner ℝ (X x) y = - inner ℝ x (X y))
    (poly : (2:ℝ) • M (M (M v)) - (3:ℝ) • M (M v) + M v = 0)
    (forward : X p = M v) (other : X q = v - M v)
    (curv : 0 ≤ inner ℝ (X (X p)) q) :
    M v - M (M v) = 0 := by
  have k := congrArg (fun a : V => inner ℝ a v) poly
  have h := congrArg (fun a : V => inner ℝ a (M v)) poly
  change inner ℝ _ v = _ at k
  change inner ℝ _ (M v) = _ at h
  simp only [inner_add_left, inner_sub_left,real_inner_smul_left, inner_zero_left] at k h
  rw [adj _ v, adj _ v] at k
  rw [adj (M (M v))] at h
  rw [skew,forward,other,inner_sub_right] at curv
  have n : ‖M v - M (M v)‖ ^ 2 ≤ 0 := by
    rw [← real_inner_self_eq_norm_sq,inner_sub_left,inner_sub_right,inner_sub_right,
      real_inner_comm (M (M v)) (M v)]
    linarith only [k,h,curv]
  exact norm_eq_zero.mp (sq_eq_zero_iff.mp (le_antisymm n (sq_nonneg _)))

theorem balanced (a : ℝ) (l : 0 ≤ 1 - a^2) (r : 0 ≤ a^2 - 1) :
    a = 1 ∨ a = -1 := by
  have h : (a-1)*(a+1)=0 := by linarith
  rcases mul_eq_zero.mp h with hl|hr
  · exact Or.inl (by linarith)
  · exact Or.inr (by linarith)

end Inside512.Interaction

namespace Inside512.Moments

variable {ι : Type*} [Fintype ι] (p a : ι → ℝ)

/-- A zero weighted second moment annihilates every tested direction. -/
theorem vanishes (positive : ∀ i, 0 < p i) (g : ℝ → ℝ) :
    (∑ i, p i * g (a i)^2) = 0 ↔ ∀ i, g (a i) = 0 := by
  constructor
  · intro h i
    have z : p i * g (a i)^2 = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg
        (fun j _ => mul_nonneg (positive j).le (sq_nonneg (g (a j))))).mp h i (Finset.mem_univ i)
    exact sq_eq_zero_iff.mp ((mul_eq_zero.mp z).resolve_left (positive i).ne')
  · intro h
    simp [h]

theorem flatTriple (positive : ∀ i, 0 < p i) (mass : ∑ i, p i = 1)
    (b : ℝ) (mean : ∑ i, p i * a i = b) :
    (∑ i, p i * (a i)^2) = b^2 ↔ ∀ i, a i = b := by
  have eq : (∑ i, p i * (a i - b)^2) = (∑ i, p i * a i ^ 2) - b^2 := by
    calc
      _ = ∑ i, (p i * a i^2 - 2*b*(p i*a i) + b^2 * p i) := by
        apply Finset.sum_congr rfl
        intro i _
        ring
      _ = _ := by
        rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,
          ← Finset.mul_sum,mean,mass]
        ring
  rw [← sub_eq_zero,← eq]
  simpa only [sub_eq_zero] using vanishes p a positive (fun x => x-b)

theorem residual (z m n c : ℝ) (hz : 0 < z)
    (one : ∑ i, p i * a i = z)
    (two : ∑ i, p i * a i ^ 2 = m) (three : ∑ i, p i * a i ^ 3 = n)
    (fit : c = m/z) :
    (∑ i, p i * a i * (a i - c)^2) = n - m^2/z := by
  have expr : (∑ i, p i * a i * (a i - c)^2) =
      ∑ i, (p i*a i^3 - 2*c*(p i*a i^2)+c^2*(p i*a i)) := by
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [expr, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, ← Finset.mul_sum, one, two, three, fit]
  field_simp
  ring

end Inside512.Moments

#print axioms Inside512.unitInFace
#print axioms Inside512.supportAvailable
#print axioms Inside512.squareAvailable
#print axioms Inside512.Clock.resolventGap
#print axioms Inside512.Clock.resolventZeroIff
#print axioms Inside512.Bound.earlyProbe
#print axioms Inside512.Bound.uniformBound
#print axioms Inside512.Bound.uniformRate
#print axioms Inside512.Bound.survivalRatio
#print axioms Inside512.Bound.medianBound
#print axioms Inside512.Interaction.oneSided
#print axioms Inside512.Interaction.balanced
#print axioms Inside512.Moments.vanishes
#print axioms Inside512.Moments.flatTriple
#print axioms Inside512.Moments.residual
