import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Set Filter
noncomputable section
namespace Transverse
set_option maxHeartbeats 5000000

structure H where
  h00 : ℝ
  h01 : ℝ
  h02 : ℝ
  h03 : ℝ
  h04 : ℝ
  h05 : ℝ
  h11 : ℝ
  h12 : ℝ
  h13 : ℝ
  h14 : ℝ
  h15 : ℝ
  h22 : ℝ
  h23 : ℝ
  h24 : ℝ
  h25 : ℝ
  h33 : ℝ
  h34 : ℝ
  h35 : ℝ
  h44 : ℝ
  h45 : ℝ
  h55 : ℝ

def form (h : H) (x0 x1 x2 x3 x4 x5 y0 y1 y2 y3 y4 y5 : ℝ) : ℝ :=
  h.h00 * (x0*y0) +
  h.h01 * (x0*y1+x1*y0) +
  h.h02 * (x0*y2+x2*y0) +
  h.h03 * (x0*y3+x3*y0) +
  h.h04 * (x0*y4+x4*y0) +
  h.h05 * (x0*y5+x5*y0) +
  h.h11 * (x1*y1) +
  h.h12 * (x1*y2+x2*y1) +
  h.h13 * (x1*y3+x3*y1) +
  h.h14 * (x1*y4+x4*y1) +
  h.h15 * (x1*y5+x5*y1) +
  h.h22 * (x2*y2) +
  h.h23 * (x2*y3+x3*y2) +
  h.h24 * (x2*y4+x4*y2) +
  h.h25 * (x2*y5+x5*y2) +
  h.h33 * (x3*y3) +
  h.h34 * (x3*y4+x4*y3) +
  h.h35 * (x3*y5+x5*y3) +
  h.h44 * (x4*y4) +
  h.h45 * (x4*y5+x5*y4) +
  h.h55 * (x5*y5)

def probe (h : H) (x y z a b c : ℝ) : ℝ :=
  form h (x*x) (y*y) (z*z) (x*y) (x*z) (y*z)
    (-(b*b+c*c)) (-(a*a+c*c)) (-(a*a+b*b)) (a*b) (a*c) (b*c)

def passes (h : H) : Prop :=
  ∀ x y z a b c : ℝ, x*a + y*b + z*c = 0 → probe h x y z a b c = 0

def metric (r : ℝ) : H :=
  ⟨r, -r, -r, 0, 0, 0, r, -r, 0, 0, 0, r, 0, 0, 0, 4*r, 0, 0, 4*r, 0, 4*r⟩

theorem converse (r : ℝ) : passes (metric r) := by
  intro x y z a b c ortho
  have e : probe (metric r) x y z a b c = 2*r*(x*a+y*b+z*c)^2 := by
    unfold probe form metric
    dsimp
    ring
  rw [e,ortho]
  ring

theorem rigid (h : H) (hyp : passes h) : h = metric h.h00 := by
  have e0 := hyp 0 0 1 0 1 0 (by norm_num)
  have e1 := hyp 0 0 1 1 0 0 (by norm_num)
  have e2 := hyp 0 0 1 1 (-1) 0 (by norm_num)
  have e3 := hyp 0 1 0 0 0 1 (by norm_num)
  have e4 := hyp 0 1 0 1 0 0 (by norm_num)
  have e5 := hyp 0 1 0 1 0 (-1) (by norm_num)
  have e6 := hyp 1 0 0 0 0 1 (by norm_num)
  have e7 := hyp 1 0 0 0 1 (-1) (by norm_num)
  have e8 := hyp 0 1 (-1) 1 0 0 (by norm_num)
  have e9 := hyp 0 1 (-1) 0 1 1 (by norm_num)
  have e10 := hyp 0 1 (-1) 1 (-1) (-1) (by norm_num)
  have e11 := hyp 0 1 1 1 (-1) 1 (by norm_num)
  have e12 := hyp 1 (-1) 0 0 0 1 (by norm_num)
  have e13 := hyp 1 (-1) 0 1 1 0 (by norm_num)
  have e14 := hyp 1 (-1) 0 1 1 (-1) (by norm_num)
  have e15 := hyp 1 0 (-1) 0 1 0 (by norm_num)
  have e16 := hyp 1 0 (-1) 1 0 1 (by norm_num)
  have e17 := hyp 1 0 (-1) 1 (-1) 1 (by norm_num)
  have e18 := hyp 1 0 1 1 (-1) (-1) (by norm_num)
  have e19 := hyp 1 1 0 1 (-1) (-1) (by norm_num)
  norm_num [probe,form] at e0 e1 e2 e3 e4 e5 e6 e7 e8 e9 e10 e11 e12 e13 e14 e15 e16 e17 e18 e19
  cases h
  unfold metric
  simp only [H.mk.injEq] at *
  repeat' first | apply And.intro | trivial | linarith

theorem quadratic (h : H) (hyp : passes h) (x y z p q r : ℝ) :
    form h x y z p q r x y z p q r = h.h00 *
       (2*(x^2+y^2+z^2+2*(p^2+q^2+r^2))-(x+y+z)^2) := by
  conv_lhs => rw [rigid h hyp]
  unfold metric form
  dsimp
  ring

end Transverse
#print axioms Transverse.converse
#print axioms Transverse.rigid
#print axioms Transverse.quadratic
