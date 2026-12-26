import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Radar216
noncomputable section

theorem cancel (u v p q o : ℝ) :
    ((u+p+o)+(u-p-o))/2 = u ∧
    (((u+p+o)-(u-p-o))-((v+q+o)-(v-q-o)))/2 = p-q := by
  constructor <;> ring

theorem polar (x y z : ℝ) : (x+y-(x+y-2*z))/2=z := by ring

-- The x and y are the squared time factors. K absorbs rate and basis.
theorem cancel_basis {K p q x y : ℝ} (hk : 0 < K) (hq : 0 < q) (hx : 0 < x) (hy : 0 < y) :
    (K*p/x^4)/(K*q/y^4) = (p/q)*(y/x)^4 := by
  field_simp

theorem change {a x y : ℝ} (ha : 0 < a) (hx : 0 < x) (hy : 0 < y) :
    (a*y^4)/(a*x^4)=(y/x)^4 := by
  field_simp

-- Relative phase lag with arbitrary changes of synchronization.
theorem phase (x y δ : ℝ) : (-y+δ)-(-x+δ)=x-y := by ring

def diff (x y z a b c d e f g h i : ℝ) :=
  2*(a*x+b*y+c*z) + d*x^2 + e*y^2 + f*z^2 + 2*(g*x*y+h*x*z+i*y*z)

theorem axis {a d r : ℝ} (hr : 0 < r) (p : 2*(a*r)+d*r^2=0)
    (n : 2*(a*(-r))+d*(-r)^2=0) : a=0 ∧ d=0 := by
  have h : a*r=0 := by linarith
  have j : d*r^2=0 := by linarith
  exact ⟨(mul_eq_zero.mp h).resolve_right hr.ne',
    (mul_eq_zero.mp j).resolve_right (pow_ne_zero _ hr.ne')⟩

theorem nine {a b c d e f g h i r : ℝ} (hr : 0 < r)
    (x : diff r 0 0 a b c d e f g h i=0)
    (x' : diff (-r) 0 0 a b c d e f g h i=0)
    (y : diff 0 r 0 a b c d e f g h i=0)
    (y' : diff 0 (-r) 0 a b c d e f g h i=0)
    (z : diff 0 0 r a b c d e f g h i=0)
    (z' : diff 0 0 (-r) a b c d e f g h i=0)
    (xy : diff r r 0 a b c d e f g h i=0)
    (xz : diff r 0 r a b c d e f g h i=0)
    (yz : diff 0 r r a b c d e f g h i=0) :
    ∀ u v w, diff u v w a b c d e f g h i=0 := by
  unfold diff at *
  obtain ⟨ha,hd⟩ := axis (a:=a) (d:=d) hr (by linarith only [x]) (by linarith only [x'])
  obtain ⟨hb,he⟩ := axis (a:=b) (d:=e) hr (by linarith only [y]) (by linarith only [y'])
  obtain ⟨hc,hf⟩ := axis (a:=c) (d:=f) hr (by linarith only [z]) (by linarith only [z'])
  rw [ha,hb,hc,hd,he,hf] at xy xz yz
  have cross : ∀ j : ℝ, j*r^2=0 → j=0 :=
    fun _ t => (mul_eq_zero.mp t).resolve_right (pow_ne_zero _ hr.ne')
  have hg := cross g (by linarith only [xy])
  have hh := cross h (by linarith only [xz])
  have hi := cross i (by linarith only [yz])
  intro u v w
  rw [ha,hb,hc,hd,he,hf,hg,hh,hi]
  ring

theorem isotropic {s : ℝ} (hs : s < 1) :
    (4-s)/(1-s)-1=3/(1-s) ∧
    ((4-s)/(1-s))^4/4 = 64*((1-s/4)/(1-s))^4 := by
  have h : 0 < 1-s := by linarith
  constructor <;> field_simp <;> ring

theorem resource {s : ℝ} (hs : s < 1) :
    ((4-s)/(1-s)-1)^3/27=1/(1-s)^3 := by
  rw [(isotropic hs).1]
  have h : 0 < 1-s := by linarith
  field_simp
  ring

theorem matched {ρ : ℝ} (hr : 0 < ρ) :
    ρ^4/4 < 1024 ↔ ρ < 8 := by
  have h : 0 < (ρ+8)*(ρ^2+64) := mul_pos (by linarith) (by nlinarith [sq_nonneg ρ])
  constructor
  · intro e
    by_contra! he
    linarith only [e,mul_nonneg (sub_nonneg.mpr he) h.le]
  · intro e
    linarith only [mul_pos (sub_pos.mpr e) h]
end
end Radar216

#print axioms Radar216.cancel
#print axioms Radar216.polar
#print axioms Radar216.cancel_basis
#print axioms Radar216.change
#print axioms Radar216.phase
#print axioms Radar216.axis
#print axioms Radar216.nine
#print axioms Radar216.isotropic
#print axioms Radar216.resource
#print axioms Radar216.matched
