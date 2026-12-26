import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Carrier
noncomputable section
variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]

def encode (l : ℝ) (J : V →ₗ[ℝ] W) (x : V) : V × W := (x,-l • J x)

def joint (l : ℝ) (J : V →ₗ[ℝ] W) (L : W →ₗ[ℝ] V) (E : V →ₗ[ℝ] V)
    (P K : W →ₗ[ℝ] W) (u : V × W) : V × W :=
  let a := (K-P) (u.2+l • J u.1)
  (E u.1+l • L a,P u.2+a)

theorem intertwine (l : ℝ) (J : V →ₗ[ℝ] W) (L : W →ₗ[ℝ] V) (E : V →ₗ[ℝ] V)
    (P K : W →ₗ[ℝ] W) (law : ∀ x, P (J x) = J (E x)) (x : V) :
    joint l J L E P K (encode l J x) = encode l J (E x) := by
  simp [joint,encode,neg_smul,law]

theorem ordered (l : ℝ) (J : V →ₗ[ℝ] W) (L : W →ₗ[ℝ] V) (E : V →ₗ[ℝ] V)
    (P K : W →ₗ[ℝ] W) (law : ∀ x, P (J x) = J (E x))
    (G : V × W → V × W) (undo : Function.Involutive G) (n : ℕ) (x : V) :
    (G ∘ joint l J L E P K ∘ G)^[n] (G (encode l J x)) =
    G (encode l J (E^[n] x)) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ_apply',ih,Function.iterate_succ_apply' E]
    simp only [Function.comp_apply,undo _,intertwine l J L E P K law]

theorem rigid (l : ℝ) (hl : l ≠ 0) (J : V →ₗ[ℝ] W) (inj : Function.Injective J)
    (L : W →ₗ[ℝ] V) (E : V →ₗ[ℝ] V) (P K : W →ₗ[ℝ] W)
    (law : ∀ x, P (J x) = J (E x)) (x z y : V)
    (h : joint l J L E P K (encode l J x) + (z,0) = encode l J y) : z = 0 := by
  rw [intertwine l J L E P K law] at h
  have a := congrArg Prod.fst h
  have b := congrArg Prod.snd h
  simp only [encode, Prod.fst_add, Prod.snd_add,add_zero] at a b
  have d := congrArg (fun w : W => (-l)⁻¹ • w) b
  have c : E x = y := inj (by simpa only [smul_smul,inv_mul_cancel₀ (neg_ne_zero.mpr hl), one_smul] using d)
  rw [c] at a
  exact add_left_cancel (a.trans (add_zero y).symm)

theorem thresholdGap {p m c e h : ℝ} (hp : 0 ≤ p) (hm : 0 ≤ m)
    (hc : c^2 = m^2+p^2) (he : e^2 = m^2+4*p^2) (pos : 0 ≤ e)
    (compete : h ≤ c) : p-m ≤ e-h := by
  have u : c ≤ m+p := by nlinarith [mul_nonneg hm hp]
  have v : 2*p ≤ e := by nlinarith [sq_nonneg m]
  linarith

end
end Carrier

#print axioms Carrier.intertwine
#print axioms Carrier.ordered
#print axioms Carrier.rigid
#print axioms Carrier.thresholdGap
