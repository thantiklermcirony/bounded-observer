import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Tilt421

def normSq (x y z : ℝ) := x^2+y^2+z^2

theorem tiltedResidual (A B C D E a : ℝ) :
    normSq (-D+a*E) (A-a*C) (C+(1-B)*a-a) =
    normSq (A-a*C) (C-a*B) (D-a*E) := by
  unfold normSq
  ring

theorem planeWitness (A B C a : ℝ) :
    (A-a*C)-a*(C+(1-B)*a)+a^2 = A-2*a*C+a^2*B := by ring

theorem normalDistance (A B C D E a : ℝ)
    (p q s : ℝ) (hp : p=a*q) (hq : q=a*s) (t u : ℝ) (ht : t=a*u) :
    normSq ((A-p)-a*(C-q)) ((C-q)-a*(B-s)) ((D-t)-a*(E-u)) =
    normSq (A-a*C) (C-a*B) (D-a*E) := by
  unfold normSq
  rw [hp,hq,ht]
  ring

theorem blockBound (m v x y : ℝ) :
    (m*x+v*y)^2+(v*x-m*y)^2 = (m^2+v^2)*(x^2+y^2) := by ring

theorem pairMinor (A B C a : ℝ) :
    B*(A-2*a*C+a^2*B) = (A*B-C^2)+(C-a*B)^2 := by ring

variable {ι : Type*} [Fintype ι]
open Finset

noncomputable def signal (w r : ι → ℝ) (a : ℝ) : ℝ :=
  ∑ i, w i * (r i - a)^2

theorem sumWitness (w r : ι → ℝ) (a : ℝ) :
    signal w r a =
    (∑ i, w i * r i^2) - 2*a*(∑ i, w i * r i) + a^2*(∑ i, w i) := by
  unfold signal
  rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  ring

theorem zeroSignal (w r : ι → ℝ) (a : ℝ) (hw : ∀ i, 0 < w i) :
    signal w r a = 0 ↔ ∀ i, r i=a := by
  constructor
  · intro h i
    have ht : w i*(r i-a)^2 ≤ signal w r a :=
      single_le_sum (f := fun j => w j*(r j-a)^2)
        (fun j _ => mul_nonneg (hw j).le (sq_nonneg _)) (mem_univ i)
    rw [h] at ht
    by_contra ne
    exact (not_lt_of_ge ht) (mul_pos (hw i) (sq_pos_of_ne_zero (sub_ne_zero.mpr ne)))
  · intro h
    simp [signal,h]

theorem oneRate (w r : ι → ℝ) (hw : ∀ i, 0 < w i) (hb : 0 < ∑ i, w i)
    (A B C : ℝ) (aa : A=∑ i, w i*r i^2) (bb : B=∑ i, w i) (cc : C=∑ i, w i*r i) :
    A*B=C^2 ↔ ∀ i, r i=C/B := by
  rw [← zeroSignal w r (C/B) hw, sumWitness, ← aa, ← bb, ← cc]
  have hB : B≠0 := ne_of_gt (bb.symm ▸ hb)
  field_simp
  constructor <;> intro h <;> linarith

end Tilt421

#print axioms Tilt421.tiltedResidual
#print axioms Tilt421.planeWitness
#print axioms Tilt421.normalDistance
#print axioms Tilt421.blockBound
#print axioms Tilt421.pairMinor
#print axioms Tilt421.sumWitness
#print axioms Tilt421.zeroSignal
#print axioms Tilt421.oneRate
