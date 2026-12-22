import Mathlib
namespace CofactorCheck

-- On diagonal slots C(diag(x,y,z)) is the matrix with zero diagonal
-- and off diagonal entries z/2, y/2, x/2 in slots 12,13,23.
noncomputable def diagDet (x y z : ℝ) : ℝ :=
  0 * (0 * 0 - (x/2)^2) - (z/2) * ((z/2)*0 - (x/2)*(y/2)) +
    (y/2) * ((z/2)*(x/2) - 0*(y/2))

theorem diagBlock (x y z : ℝ) : diagDet x y z = x*y*z/4 := by
  unfold diagDet
  ring

-- The 11 component of C(I) Hess Q(K) = -K. Others follow by
-- permutation, and the off-diagonal entries use (-1/2)*2 = -1.
theorem inverseTrace (x y z : ℝ) :
    ((2*y-(x+y+z)) + (2*z-(x+y+z)))/2 = -x := by ring

-- With n=e3 the principal part of D:δY(K) is (D×K)_33.
-- a,b,c,d are D_11, D_22, D_33, D_12, and x,y,z,w are the entries of K.
theorem ricciSymbol (a b c d x y z w : ℝ) :
    a*(-x/2) + b*(-y/2) + c*((2*z-z-(x+y+z))/2) + 2*d*(-w/2)
      - (a+b+c)/2 * (-x/2-y/2+(2*z-z-(x+y+z))/2) =
    (a*y + b*x)/2-d*w := by ring

-- The 33 component after differentiating the transverse condition
-- on the linear branch. For an off-diagonal W, VW = kW.
theorem transverse (k : ℝ) (hk : k ≠ 0) : 2 * (0 - k*k) ≠ 0 := by
  rw [zero_sub]
  exact mul_ne_zero (by norm_num) (neg_ne_zero.mpr (mul_ne_zero hk hk))

-- If a 1D flux has a linear differential bound at a point,
-- its derivative must vanish at a zero, even for an approximate test.
theorem limitingTest (d C : ℝ) (hs : ∀ ε : ℝ, 0 < ε → |d| ≤ C*|(0:ℝ)| + ε) :
    d = 0 := by
  by_contra ne
  have hp := abs_pos.mpr ne
  have h := hs (|d|/2) (by linarith)
  rw [abs_zero, mul_zero] at h
  linarith

#print axioms diagBlock
#print axioms inverseTrace
#print axioms ricciSymbol
#print axioms transverse
#print axioms limitingTest
end CofactorCheck
