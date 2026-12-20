import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/- Algebra for two-wave sources. The field equations and the finite rank
calculations are separate from these identities. -/
namespace WaveSources

theorem rational_pair (n w : ℝ) :
    (n^2+w)^2 - w*(4*n)^2/4 = (n^2-w)^2 := by ring

theorem on_shell (l k w : ℝ) (h : l^2 = 1+w*k^2/4) :
    l^2 - (k/2)^2*w = 1 := by linarith

theorem source_transverse (l k w u v : ℝ) (hu : u=0) :
    l^2*u - k^2/4*((-w)*v+w*v) = 0 := by rw [hu]; ring

theorem two_nodes_fail (a b x y : ℝ) (hx : 1<x) (hy : 1<y)
    (h0 : a+b=1) (h1 : a*x+b*y=1) (h2 : a*x^2+b*y^2=1) : False := by
  have hz : (x-1)*(y-1)=0 := by
    linear_combination -(x*y)*h0 + (x+y)*h1 - h2
  exact (ne_of_gt (mul_pos (sub_pos.mpr hx) (sub_pos.mpr hy))) hz

theorem cancel_gradient (s t u c : ℝ) (h : s=1) (g : t=0) :
    s*u-t*c/4=u := by rw [h,g]; ring

theorem moment_difference (w x y : ℝ) (hw : 0<w) (h : x=1+w*y/4) (hx : x=1) :
    y=0 := by
  have hc : w*y=0 := by linarith
  exact (mul_eq_zero.mp hc).resolve_left (ne_of_gt hw)

theorem matched_background (a b c d : ℝ) (h : b=d) :
    (a+b)-(c+d)=a-c := by rw [h]; ring

end WaveSources
