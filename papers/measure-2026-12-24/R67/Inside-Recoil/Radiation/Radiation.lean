import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

open Polynomial
namespace Radiation

theorem interpolate_speed {ι : Type*} [DecidableEq ι] {s : Finset ι} {z : ι → ℝ}
    (hz : Set.InjOn z s) {p : ℝ[X]} (hp : p.degree < s.card) :
    p.eval 0 = ∑ i ∈ s, p.eval (z i) * (Lagrange.basis s z i).eval 0 := by
  nth_rewrite 1 [Lagrange.eq_interpolate hz hp, Lagrange.interpolate_apply]
  simp [Polynomial.eval_finsetSum]

theorem hidden_moment {ι : Type*} {s : Finset ι} {z : ι → ℝ}
    (hz : Set.InjOn z s) {p : ℝ[X]} (hp : p.degree < s.card)
    (h : ∀ i ∈ s, p.eval (z i)=0) : p.eval 0=0 := by
  classical
  rw [interpolate_speed hz hp]
  exact Finset.sum_eq_zero fun i hi => by rw [h i hi, zero_mul]

theorem one_speed_escape (M z : ℝ) (h : z ≠ 0) :
    M+z*(-M/z)=0 := by field_simp; ring

theorem two_speeds (M A B z w a : ℝ)
    (ha : A=M+z*a) (hb : B=M+w*a) (ha' : A=0) (hb' : B=0)
    (hd : z≠w) : M=0 := by
  have ht : (z-w)*a=0 := by linarith
  have hu := (mul_eq_zero.mp ht).resolve_left (sub_ne_zero.mpr hd)
  rw [hu] at ha
  linarith

theorem vanish_on_shell {ι : Type*} (s : Finset ι) (c : ι → ℝ)
    (u v : ℝ) (i : ι) (hi : i ∈ s) (hs : u=c i ^ 2*v) :
    ∏ j ∈ s, (u - c j ^ 2*v)=0 :=
  Finset.prod_eq_zero hi (sub_eq_zero.mpr hs)

theorem uniform_signal {ι : Type*} (s : Finset ι) (c : ι → ℝ) (u : ℝ) :
    ∏ j ∈ s, (u - c j ^ 2*0) = u ^ s.card := by simp

theorem signal_odd (n : ℕ) (u : ℝ) :
    (-u)^(2*n+1) = -(u^(2*n+1)) := by
  rw [pow_succ, pow_mul, neg_sq, ← pow_mul, mul_neg, ← pow_succ]

theorem signal_even (n : ℕ) (u : ℝ) :
    (-u)^(2*n) = u^(2*n) := by rw [pow_mul,neg_sq,← pow_mul]

theorem trace_cost {D V W Q p : ℝ}
    (hw : 0<W) (h : D≤V+W*Q) (decide : 1-2*p≤D) :
    (1-2*p-V)/W ≤ Q := by
  rw [div_le_iff₀ hw]
  linarith

theorem sharp_dual {B D N : ℝ} (norm : 0<N)
    (test : ∀ t : ℝ, 0 ≤ D-2*t*B+t^2*N) : B^2≤D*N := by
  have h := test (B/N)
  field_simp at h
  linarith

end Radiation
#print axioms Radiation.interpolate_speed
#print axioms Radiation.hidden_moment
#print axioms Radiation.one_speed_escape
#print axioms Radiation.two_speeds
#print axioms Radiation.vanish_on_shell
#print axioms Radiation.uniform_signal
#print axioms Radiation.signal_odd
#print axioms Radiation.signal_even
#print axioms Radiation.trace_cost
#print axioms Radiation.sharp_dual
