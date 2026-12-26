import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Weight

theorem equal_plane {x y a b : ℝ} (hb : b ≠ 0) (i : x*a+b=0) (j : y*a+b=0) :
    x=y := by
  have h : a ≠ 0 := by
    intro h
    rw [h, mul_zero, zero_add] at i
    exact hb i
  apply mul_right_cancel₀ h
  linarith

theorem axisymmetric {x y z a b c i j k : ℝ}
    (xy : y*a+i=0) (xz : z*a+i=0) (yx : x*b+j=0) (yz : z*b+j=0)
    (zx : x*c+k=0) (zy : y*c+k=0) :
    (i ≠ 0 → y=z) ∧ (j ≠ 0 → x=z) ∧ (k ≠ 0 → x=y) :=
  ⟨fun h => equal_plane h xy xz, fun h => equal_plane h yx yz,
    fun h => equal_plane h zx zy⟩

theorem normal {c s k : ℝ} (unit : c^2-s^2=1) :
    (-k*c-s)^2-(k^2-1)=(c+k*s)^2 := by
  linarith [congrArg (fun x : ℝ => k^2*x) unit]

-- a2 is the quadratic coefficient of the axial center,
-- y4 the quartic coefficient of the transverse rapidity squared.
theorem step {h k a2 y4 : ℝ}
    (moment : 4*k=3*h) (totalP : 2*a2+k=0)
    (totalE : y4/2+1/24=a2^2/2+k*a2+1/24-k^2/4) :
    -4*y4/3+2*h*a2=k^2/3 := by
  have ha : a2 = -k/2 := by linarith
  have hh : h = 4*k/3 := by linarith
  rw [ha] at totalE
  rw [ha,hh]
  linarith

theorem fourth {h k a2 y4 : ℝ}
    (moment : 4*k=3*h) (totalP : 2*a2+k=0)
    (totalE : y4/2+1/24=a2^2/2+k*a2+1/24-k^2/4)
    (accept : -4*y4/3+2*h*a2=0) : h=0 := by
  have eq := step moment totalP totalE
  have hk : k=0 := by nlinarith
  linarith

#print axioms equal_plane
#print axioms axisymmetric
#print axioms normal
#print axioms step
#print axioms fourth
end Weight
