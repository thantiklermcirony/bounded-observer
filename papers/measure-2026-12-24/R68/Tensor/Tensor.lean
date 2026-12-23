import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Module.LinearMap.Defs
import Mathlib.Tactic.Module

namespace ShearRecord

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

noncomputable def tf (p : V →ₗ[ℝ] ℝ) (d x : V) : V := p x • d - (p d / 3) • x

theorem projected (p : V →ₗ[ℝ] ℝ) (d w : V) (hw : p w = 1) :
    p (tf p d w) = 2 * p d / 3 := by
  simp only [tf, map_sub, map_smul, hw, smul_eq_mul]
  ring

theorem recover (p : V →ₗ[ℝ] ℝ) (d w : V) (hw : p w = 1) :
    tf p d w + (p (tf p d w) / 2) • w = d := by
  rw [projected p d w hw]
  unfold tf
  rw [hw]
  module

theorem unique (p : V →ₗ[ℝ] ℝ) (d e w : V) (hw : p w = 1)
    (h : tf p d w = tf p e w) : d=e := by
  calc
    d = tf p d w + (p (tf p d w) / 2) • w := (recover p d w hw).symm
    _ = e := by rw [h,recover p e w hw]

theorem kernelTwo (p q : V →ₗ[ℝ] ℝ) (d e v : V) (hp : p v = 0) (hq : q v = 0) :
    tf p d v + tf q e v = -((p d + q e)/3) • v := by
  unfold tf
  rw [hp,hq]
  module

theorem recoverTwo (p q : V →ₗ[ℝ] ℝ) (d e w : V)
    (hp : p w = 1) (hq : q w = 0) :
    tf p d w + tf q e w + ((p d + q e) / 3) • w = d := by
  unfold tf
  rw [hp,hq]
  module

theorem invisible (p q r : V →ₗ[ℝ] ℝ) (d e f x : V)
    (hp : p d = 1) (hq : q e = 1) (hr : r f = 1)
    (dual : p x • d + q x • e + r x • f = x) :
    tf p d x + tf q e x + tf r f x = 0 := by
  unfold tf
  rw [hp,hq,hr]
  calc
    _ = (p x • d + q x • e + r x • f) - x := by module
    _ = 0 := by rw [dual,sub_self]

theorem separatesAxis (s c : ℝ) (hs : 0 ≤ s) (hc : c ≤ 2/3) :
    5/9 ≤ s^2+1-2*s*c := by nlinarith [sq_nonneg (s-2/3)]

theorem separatesLong (s m : ℝ) (hs : s ≤ 6/5) (hm : 7/5 < m) :
    1/5 < m-s := by linarith

end ShearRecord

#print axioms ShearRecord.projected
#print axioms ShearRecord.recover
#print axioms ShearRecord.unique
#print axioms ShearRecord.kernelTwo
#print axioms ShearRecord.recoverTwo
#print axioms ShearRecord.invisible
#print axioms ShearRecord.separatesAxis
#print axioms ShearRecord.separatesLong
