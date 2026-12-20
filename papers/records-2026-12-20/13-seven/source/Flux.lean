import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/- Local algebra for crossing tests. The existence of the matches, the
   differentiable energies and the geometric interpretation are hypotheses. -/
namespace Flux

section
variable {V : Type*} [AddCommGroup V] [Module ℝ V]

theorem reweight (r s : ℝ) (u : V) (h : 0 < s) : (r/s) • (s • u) = r • u := by
  rw [← mul_smul, div_mul_cancel₀ r h.ne']

/-- Each comparison leaves one invisible component, but the same
    difference cannot point along two independent normals. -/
theorem two_cuts (d n m : V) (a b : ℝ)
    (first : d = a • n) (second : d = b • m)
    (ind : ∀ x y : ℝ, x • n = y • m → x = 0) : d = 0 := by
  have h := ind a b (first.symm.trans second)
  rw [first,h,zero_smul]

/-- Recombine positive and negative readings to test a signed relation. -/
theorem signed_swap (k : V) (A B C D : V) (r s t u : ℝ)
    (test : k + (-min r 0) • A + (-min s 0) • B + (-min t 0) • C + (-min u 0) • D =
      max r 0 • A + max s 0 • B + max t 0 • C + max u 0 • D) :
    k = r • A + s • B + t • C + u • D := by
  have split (x : ℝ) (a : V) : max x 0 • a = x • a + (-min x 0) • a := by
    rcases le_total x 0 with h|h
    · rw [max_eq_right h, min_eq_left h, neg_smul, add_neg_cancel, zero_smul]
    · rw [max_eq_left h, min_eq_right h, neg_zero, zero_smul, add_zero]
  rw [split r,split s,split t,split u] at test
  rw [← sub_eq_iff_eq_add,← sub_eq_iff_eq_add,← sub_eq_iff_eq_add,
    ← sub_eq_iff_eq_add] at test
  rw [← test]
  abel

/-- A fixed map that fits four anchors must fit any replacement of them. -/
theorem extend {W : Type*} [AddCommGroup W] [Module ℝ W]
    (M : V →ₗ[ℝ] W) (q A B C D : V) (d : W) (r s t u : ℝ)
    (rep : q = r • A + s • B + t • C + u • D)
    (test : d = r • M A + s • M B + t • M C + u • M D) :
    d = M q := by
  rw [rep,test]
  simp

end

theorem rest (m c : ℝ) (hm : 0 < m) (balance : c*m=0) : c=0 :=
  (mul_eq_zero.mp balance).resolve_right hm.ne'

theorem curl (a f vi vj bi bj dij dji hij hji : ℝ)
    (sym : dij = dji) (hess : hij = hji)
    (i : dij = (a*vj+bj)*vi + f*hij)
    (j : dji = (a*vi+bi)*vj + f*hji) :
    bj*vi = bi*vj := by
  rw [hess] at i
  linarith

theorem no_tilt (bi bj vi vj wi wj : ℝ)
    (v : bj*vi = bi*vj) (w : bj*wi = bi*wj)
    (rich : vi*wj - vj*wi ≠ 0) : bi=0 ∧ bj=0 := by
  constructor
  · apply (mul_eq_zero.mp (show (vi*wj - vj*wi)*bi=0 by
      linear_combination wi*v - vi*w)).resolve_left
    exact rich
  · apply (mul_eq_zero.mp (show (vi*wj - vj*wi)*bj=0 by
      linear_combination wj*v - vj*w)).resolve_left
    exact rich

/-- E along a radial segment is differentiable. Once a E v = D p is
    known, the displayed first-order identity integrates exactly. -/
theorem integrate (e : ℝ → ℝ) (v : ℝ → ℝ) (a D : ℝ)
    (ha : a ≠ 0) (de : ∀ t, HasDerivAt e (v t) t)
    (price : ∀ t, a * e t * v t = D * t) :
    (e 1)^2 = (e 0)^2 + D/a := by
  let f (t : ℝ) := (e t)^2 - (D/a)*t^2
  have df (t : ℝ) : HasDerivAt f 0 t := by
    have p := ((de t).pow 2).sub (((hasDerivAt_id' t).pow 2).const_mul (D/a))
    have k : (2:ℕ)*(e t)^(2-1)*v t - D/a*((2:ℕ)*t^(2-1)*1) = (0:ℝ) := by
      norm_num
      field_simp
      linarith [price t]
    rwa [k] at p
  have h := is_const_of_deriv_eq_zero (f:=f)
    (fun t => (df t).differentiableAt) (fun t => (df t).deriv) 1 0
  simp [f] at h
  linarith

theorem phase_test (e v cp p : ℝ)
    (ev : e*v = cp) (flat : p=e*v) : cp=p := ev.symm.trans flat.symm

theorem remaining_scalar (d a b : ℝ) (balance : d + a*b = 0)
    (conserved : b=0) : d=0 := by simpa [conserved] using balance

#print axioms reweight
#print axioms two_cuts
#print axioms signed_swap
#print axioms extend
#print axioms rest
#print axioms curl
#print axioms no_tilt
#print axioms integrate
#print axioms phase_test
#print axioms remaining_scalar
end Flux


