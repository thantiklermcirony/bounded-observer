import Mathlib

/-! A dimension witness using the sign of an ordered measurement. A complex
Hilbert space may be used as a real Hilbert space with the real inner product.
In that application m = B g and h = i C g. The proof needs no size of E. -/
noncomputable section
open Module
open scoped InnerProductSpace
namespace Ordered
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]

def power (u : E) : ℝ := ⟪u,u⟫_ℝ

theorem nonneg (u : E) : 0 ≤ power u := by
  rw [power, real_inner_self_eq_norm_sq]
  exact sq_nonneg _

def loss (s : ℝ) (A X : E →ₗ[ℝ] E) (m v : E) : ℝ :=
  ((s^2+1)*(power (s • m - (2:ℝ) • v) + power (s • m + (2:ℝ) • v)) -
   power ((s • A + X) (s • m - (2:ℝ) • v)) -
   power ((s • A - X) (s • m + (2:ℝ) • v))) / 2

theorem pair (y z : E) :
    power (y+z) + power (y-z) = 2*(power y + power z) := by
  simp only [power, inner_add_left, inner_add_right, inner_sub_left, inner_sub_right]
  ring

theorem reduce_loss (s : ℝ) (A X : E →ₗ[ℝ] E) (m v w : E)
    (hm : power m = 1) (hx : X m = -w) :
    loss s A X m v = (s^2+1)*(s^2 + 4*power v) -
    power (s^2 • A m - (2:ℝ) • X v) - s^2 * power (w + (2:ℝ) • A v) := by
  have plus : (s • A + X) (s • m - (2:ℝ) • v) =
      (s^2 • A m - (2:ℝ) • X v) - s • (w + (2:ℝ) • A v) := by
    rw [LinearMap.add_apply, LinearMap.smul_apply, map_sub, map_sub, map_smul, map_smul,
      map_smul, map_smul, hx]
    module
  have minus : (s • A - X) (s • m + (2:ℝ) • v) =
      (s^2 • A m - (2:ℝ) • X v) + s • (w + (2:ℝ) • A v) := by
    rw [LinearMap.sub_apply, LinearMap.smul_apply, map_add, map_add, map_smul, map_smul,
      map_smul, map_smul, hx]
    module
  have hom (t : ℝ) (z : E) : power (t • z) = t^2 * power z := by
    simp only [power, real_inner_smul_left, real_inner_smul_right]
    ring
  unfold loss
  rw [plus, minus, add_comm (power (_ - _)), pair, ← sub_add_eq_sub_sub,
    add_comm (power (_ - _)), pair, hom, hom, hom, hm]
  ring

theorem certificate (s : ℝ) (A X : E →ₗ[ℝ] E) (m h v w : E)
    (ha : A.IsSymmetric) (hx : X.IsSymmetric) (hm : power m = 1) (hh : power h = 1)
    (hw : X m = -w) (hv : X h = -v) :
    loss s A X m v + power ((s^2 • A m - (2:ℝ) • X v) - (s^2+1) • h)
       + s^2 * power (w - (2:ℝ) • A v) =
    (s^2+1)*(1+2*s^2*(1-⟪h,A m⟫_ℝ)) - 8*s^2*⟪v,A w⟫_ℝ := by
  rw [reduce_loss s A X m v w hm hw]
  have e : ⟪h, X v⟫_ℝ = -⟪v,v⟫_ℝ := by rw [← hx, hv, inner_neg_left]
  have f : ⟪w,A v⟫_ℝ = ⟪v,A w⟫_ℝ := by rw [← ha, real_inner_comm]
  unfold power at *
  simp only [inner_add_left, inner_sub_left, inner_add_right, inner_sub_right,
    real_inner_smul_left, real_inner_smul_right, real_inner_comm h (A m),
    real_inner_comm h (X v), real_inner_comm w (A v), f, e, hh]
  ring

theorem bound (s δ : ℝ) (A X : E →ₗ[ℝ] E) (m h v w : E)
    (ha : A.IsSymmetric) (hx : X.IsSymmetric) (hm : power m = 1) (hh : power h = 1)
    (hw : X m = -w) (hv : X h = -v) (test : -δ ≤ loss s A X m v) :
    8*s^2*⟪v,A w⟫_ℝ ≤ (s^2+1)*(1+2*s^2*(1-⟪h,A m⟫_ℝ)) + δ := by
  have k := certificate s A X m h v w ha hx hm hh hw hv
  linarith only [k, test, nonneg ((s^2 • A m - (2:ℝ) • X v) - (s^2+1) • h),
    mul_nonneg (sq_nonneg s) (nonneg (w - (2:ℝ) • A v))]


def adjusted (s a : ℝ) (A X : E →ₗ[ℝ] E) (m v : E) : ℝ :=
  loss s A X m v + s*a*(power (s • m - (2:ℝ) • v) - power (s • m + (2:ℝ) • v))

theorem three [FiniteDimensional ℝ V]
    (F : V →ₗ[ℝ] ℝ × ℝ × ℝ) (onto : Function.Surjective F)
    (s δ : ℝ) (A : E →ₗ[ℝ] E) (K : V →ₗ[ℝ] E →ₗ[ℝ] E)
    (m h r l : E) (ha : A.IsSymmetric) (hx : ∀ x, (K x).IsSymmetric)
    (hm : power m = 1) (hh : power h = 1)
    (test : ∀ x, ‖x‖ = 1 → -δ ≤ adjusted s (F x).1 A (K x) m
      ((F x).2.2 • r - K x h))
    (signal : ∀ x, ‖x‖ = 1 → (s^2+1)*(1+2*s^2*(1-⟪h,A m⟫_ℝ)) + δ <
      8*s^2*⟪(F x).2.2 • r - K x h,A ((F x).2.1 • l - K x m)⟫_ℝ) :
    finrank ℝ V = 3 := by
  have inj : Function.Injective F := by
    apply (injective_iff_map_eq_zero _).mpr
    intro y hy
    by_contra hne
    let x := ‖y‖⁻¹ • y
    have one : ‖x‖ = 1 := by
      rw [show x = ‖y‖⁻¹ • y by rfl, norm_smul, Real.norm_of_nonneg
        (inv_nonneg.mpr (norm_nonneg y)), inv_mul_cancel₀ (norm_ne_zero_iff.mpr hne)]
    have zero : F x = 0 := by simp [x,hy]
    have t := test x one
    have u := signal x one
    simp only [adjusted, zero, Prod.fst_zero, Prod.snd_zero, zero_smul, zero_sub,
      mul_zero, zero_mul, add_zero] at t u
    exact (not_le_of_gt u) (bound s δ A (K x) m h (-(K x h)) (-(K x m))
      ha (hx x) hm hh (neg_neg _).symm (neg_neg _).symm t)
  have eq := (LinearEquiv.ofBijective F ⟨inj,onto⟩).finrank_eq
  rw [finrank_prod, finrank_prod, finrank_self] at eq
  exact eq

theorem eighth (A X : E →ₗ[ℝ] E) (m h : E)
    (ha : A.IsSymmetric) (hx : X.IsSymmetric) (hm : power m = 1) (hh : power h = 1)
    (sat : ⟪h,A m⟫_ℝ = 1) (test : ∀ s : ℝ, 0 ≤ loss s A X m (-(X h))) :
    ⟪-(X h), A (-(X m))⟫_ℝ ≤ 1/8 := by
  by_contra! hn
  let b := 8*⟪-(X h),A (-(X m))⟫_ℝ - 1
  have hb : 0 < b := by unfold b; linarith
  let s := Real.sqrt (2/b)
  have hs : s^2 * b = 2 := by
    rw [show s = Real.sqrt (2/b) by rfl, Real.sq_sqrt (by positivity),
      div_mul_cancel₀ _ hb.ne']
  have t := test s
  have k := bound s 0 A X m h (-(X h)) (-(X m)) ha hx hm hh (neg_neg _).symm
    (neg_neg _).symm (by simpa only [neg_zero] using t)
  rw [sat] at k
  unfold b at hs
  linarith only [k, hs]

end Ordered
end
#print axioms Ordered.nonneg
#print axioms Ordered.pair
#print axioms Ordered.reduce_loss
#print axioms Ordered.certificate
#print axioms Ordered.bound
#print axioms Ordered.three
#print axioms Ordered.eighth
