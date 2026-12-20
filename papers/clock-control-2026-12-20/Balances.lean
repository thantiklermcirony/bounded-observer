import Mathlib.LinearAlgebra.Basis.VectorSpace
import Mathlib.LinearAlgebra.Isomorphisms
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- Finite route and collision identities. Smooth shells, the realization of
integer paths and the hypotheses on physical access are treated on paper. -/
namespace Balances
section Factor
variable {V W : Type*} [AddCommGroup V] [AddCommGroup W] [Module ℝ V] [Module ℝ W]

theorem factors (A : V →ₗ[ℝ] W) (f : V →ₗ[ℝ] ℝ) :
    (∀ x, A x = 0 → f x = 0) ↔ ∃ g : W →ₗ[ℝ] ℝ, f = g.comp A := by
  constructor
  · intro h
    have le : A.ker ≤ f.ker := fun x hx ↦
      LinearMap.mem_ker.mpr (h x (LinearMap.mem_ker.mp hx))
    let b := (A.ker.liftQ f le).comp A.quotKerEquivRange.symm.toLinearMap
    obtain ⟨g, hg⟩ := b.exists_extend
    refine ⟨g, ?_⟩
    ext x
    have hx : A x ∈ A.range := ⟨x, rfl⟩
    have hh := DFunLike.congr_fun hg (⟨A x,hx⟩ : A.range)
    change g (A x) = (A.ker.liftQ f le) (A.quotKerEquivRange.symm ⟨A x,hx⟩) at hh
    rw [A.quotKerEquivRange_symm_apply_image] at hh
    exact hh.symm
  · rintro ⟨g,rfl⟩ x hx
    rw [LinearMap.comp_apply, hx, map_zero]

theorem detected (A : V →ₗ[ℝ] W) (f : V →ₗ[ℝ] ℝ)
    (h : ¬ ∃ g : W →ₗ[ℝ] ℝ, f = g.comp A) :
    ∃ x, A x = 0 ∧ f x ≠ 0 := by
  by_contra! hh
  exact h ((factors A f).mp hh)
end Factor

section Accounting
variable {I J D : Type*} [Fintype I] [Fintype D]

theorem moment (s t : I → J) (X : J → ℝ) (a : I → ℝ)
    (h : ∀ z : J → ℝ, ∑ i, a i * z (t i) = ∑ i, a i * z (s i)) :
    ∑ i, a i * (X (t i) - X (s i)) = 0 := by
  simp only [mul_sub, Finset.sum_sub_distrib, h X, sub_self]

theorem cancel_edges (s t : I → J) (p : I → D → ℝ) (X : J → D → ℝ)
    (w f : I → ℝ)
    (h : ∀ j : D, ∀ z : J → ℝ,
      ∑ i, (w i*p i j)*z (t i) = ∑ i, (w i*p i j)*z (s i))
    (b : ∀ i, f i = ∑ j, p i j * (X (t i) j - X (s i) j)) :
    ∑ i, w i * f i = 0 := by
  simp only [b, Finset.mul_sum, ← mul_assoc]
  rw [Finset.sum_comm]
  exact Finset.sum_eq_zero (fun j _ ↦ moment s t (fun a ↦ X a j) (fun i ↦ w i*p i j) (h j))

/-- The common derivative identity for a segment convolution implies local balance. -/
theorem make_balance (c b : I → ℝ) (v : I → D → ℝ)
    (G : D → ℝ) (outgoing incoming : I → ℝ)
    (m : ∀ k, ∑ i, c i * b i * v i k = 0)
    (d : ∀ i, outgoing i - incoming i = ∑ k, v i k * G k) :
    ∑ i, c i * b i * (outgoing i - incoming i) = 0 := by
  simp only [d, Finset.mul_sum, ← mul_assoc]
  rw [Finset.sum_comm]
  simp only [← Finset.sum_mul, m, zero_mul, Finset.sum_const_zero]

theorem same_totals [Fintype J] (c r : I → ℝ) (w : I → J → ℝ)
    (h : ∀ i, ∑ j, w i j = 1) :
    ∑ i, ∑ j, c i * w i j * r i = ∑ i, c i * r i := by
  simp only [← Finset.sum_mul, ← Finset.mul_sum, h, mul_one]
end Accounting

section Shell

/-- Two distinct slopes determine the scalar multiplying the velocity difference. -/
theorem triangle (x y z w a b c : ℝ)
    (hne : x*w-y*z ≠ 0)
    (h : (a-c)*x+(b-c)*z = 0) (k : (a-c)*y+(b-c)*w = 0) :
    a = c ∧ b = c := by
  have ha : (a-c)*(x*w-y*z) = 0 := by
    calc
      _ = ((a-c)*x+(b-c)*z)*w - ((a-c)*y+(b-c)*w)*z := by ring
      _ = 0 := by rw [h,k]; ring
  have hb : (b-c)*(x*w-y*z) = 0 := by
    calc
      _ = ((a-c)*y+(b-c)*w)*x - ((a-c)*x+(b-c)*z)*y := by ring
      _ = 0 := by rw [h,k]; ring
  exact ⟨sub_eq_zero.mp ((mul_eq_zero.mp ha).resolve_right hne),
         sub_eq_zero.mp ((mul_eq_zero.mp hb).resolve_right hne)⟩

/-- Reflection (u,z) ↦ (-u+2bz,z) in tangent coordinates. -/
theorem opposite_recoil (T H B : ℝ)
    (h : T/6 = -(H*B) - T/6) : T = -3*H*B := by linarith

theorem curl_contraction (n R H tr : ℝ) (hn : 0 < n)
    (h : n*R + R - R - tr*H = 0) : R = (tr/n)*H := by
  apply mul_left_cancel₀ hn.ne'
  rw [← mul_assoc, mul_div_cancel₀ _ hn.ne']
  linarith

theorem quadratic_seed (l T b H : ℝ)
    (h : T + 3*b*H = 0) : l*T + 3*(l*b)*H = 0 := by
  calc
    _ = l*(T + 3*b*H) := by ring
    _ = 0 := by rw [h,mul_zero]

theorem complete_shell (c E d q : ℝ)
    (h : c/2*E^2+d*E=q) : (c*E+d)^2 = 2*c*q+d^2 := by rw [← h]; ring

/-- Derivative of the massive action on a flat leg. -/
theorem stress_phase (m h u r L : ℝ)
    (hclock : 2*m*r = -h) (hphase : L = -m*r+u) :
    L = h/2+u := by linarith

end Shell

section Masses

/-- Splitting a squared length into two contributions forces the product rule.
Here U is the common diagonal function of the spatial components. -/
theorem polar_product (T U : ℝ →+ ℝ)
    (h : ∀ x, T (x^2) = x * U x) (x y : ℝ) :
    2 * T (x*y) = x * U y + y * U x := by
  have e := h (x+y)
  rw [show (x+y)^2 = x^2 + y^2 + (x*y+x*y) by ring,
      map_add, map_add, map_add, h x, h y, map_add] at e
  linarith

theorem force_derivation (T U : ℝ →+ ℝ)
    (h : ∀ x, T (x^2) = x * U x) (hz : U 1 = 0) :
    (∀ x, U x = 2 * T x) ∧ (∀ x y, T (x*y) = x*T y + y*T x) := by
  have eq : ∀ x, U x = 2 * T x := by
    intro x
    have e := polar_product T U h x 1
    rw [mul_one, hz, mul_zero, one_mul, zero_add] at e
    exact e.symm
  refine ⟨eq, ?_⟩
  intro x y
  have e := polar_product T U h x y
  rw [eq, eq] at e
  linarith

theorem shell_residual (T : ℝ →+ ℝ)
    (h : ∀ x y, T (x*y) = x*T y + y*T x)
    (t x y z m : ℝ) (p : t^2-x^2-y^2-z^2=m^2) :
    t*(2*T t)-x*(2*T x)-y*(2*T y)-z*(2*T z) = 2*m*T m := by
  have e := congrArg T p
  simp only [map_sub, sq, h] at e
  linarith

theorem tied_masses (T : ℝ →+ ℝ)
    (h : ∀ x y, T (x*y) = x*T y + y*T x)
    (x y : ℝ) (e : y = x*x) : T y = 2*x*T x := by
  rw [e,h]
  ring
end Masses

end Balances
