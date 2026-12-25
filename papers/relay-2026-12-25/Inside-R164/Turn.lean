import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Turn

theorem zero (v : ℂ) (e : -v=v) : v=0 := by
  have a := congrArg Complex.re e
  have b := congrArg Complex.im e
  simp only [Complex.neg_re,Complex.neg_im] at a b
  exact Complex.ext (by simp; linarith) (by simp; linarith)

section Algebra
variable {R : Type*} [Ring R]

/-- Lowercase x,y,z stand for iX,iY,iZ. Each word is twice its pulse product. -/
def forward (x y z : R) := x * (1+y) * (z-x)
def backward (x y z : R) := (z-x) * (1+y) * x

theorem across (x y : R) (xx : x*x = -1) (yx : y*x = -(x*y)) : x*y*x=y := by
  rw [mul_assoc,yx,mul_neg,← mul_assoc,xx]
  noncomm_ring

theorem odd (x y z : R) (yx : y*x = -(x*y)) (zx : z*x = -(x*z))
    (zy : z*y = -(y*z)) : z*y*x = -(x*y*z) := by
  rw [zy,neg_mul,mul_assoc,zx,mul_neg,← mul_assoc,yx,neg_mul,neg_neg]

theorem expand (x y z : R) (xx : x*x = -1) (yx : y*x = -(x*y))
    (zx : z*x = -(x*z)) (zy : z*y = -(y*z)) :
    forward x y z = 1 + x*y*z + x*z - y ∧
    backward x y z = 1 - x*y*z - x*z - y := by
  constructor
  · calc
      _ = x*z-x*x+x*y*z-x*y*x := by unfold forward; noncomm_ring
      _ = _ := by rw [xx,across x y xx yx]; noncomm_ring
  · calc
      _ = z*x-x*x+z*y*x-x*y*x := by unfold backward; noncomm_ring
      _ = _ := by rw [xx,odd x y z yx zx zy,zx,across x y xx yx]; noncomm_ring

theorem traceZero (T : R →+ ℂ) (cyc : ∀ a b, T (a*b) = T (b*a))
    (x y : R) (xx : x*x = -1) (yx : y*x = -(x*y)) : T y = 0 := by
  have e := cyc (x*y) x
  rw [across x y xx yx,← mul_assoc,xx,neg_one_mul,map_neg] at e
  exact zero _ e.symm

theorem traceProduct (T : R →+ ℂ) (cyc : ∀ a b, T (a*b) = T (b*a))
    (x z : R) (zx : z*x = -(x*z)) : T (x*z) = 0 := by
  have e := cyc x z
  rw [zx,map_neg] at e
  exact zero _ e.symm

theorem signals (T : R →+ ℂ) (one : T 1 = 1)
    (cyc : ∀ a b, T (a*b) = T (b*a))
    (x y z : R) (xx : x*x = -1) (yx : y*x = -(x*y))
    (zx : z*x = -(x*z)) (zy : z*y = -(y*z)) :
    T (forward x y z) = 1 + T (x*y*z) ∧
    T (backward x y z) = 1 - T (x*y*z) := by
  obtain ⟨a,b⟩ := expand x y z xx yx zx zy
  simp only [a,b,map_add,map_sub,one,traceZero T cyc x y xx yx,
    traceProduct T cyc x z zx,add_zero,sub_zero,and_self]

theorem leakage (x y z m : R) :
    m*(x*y*z)+(x*y*z)*m =
    (m*x+x*m)*y*z-x*(m*y+y*m)*z+x*y*(m*z+z*m) := by noncomm_ring

theorem anticommute (x y z m : R)
    (a : m*x+x*m=0) (b : m*y+y*m=0) (c : m*z+z*m=0) :
    m*(x*y*z)+(x*y*z)*m = 0 := by
  simp [leakage x y z m,a,b,c]

theorem cancellation (T : R →+ ℂ) (cyc : ∀ a b, T (a*b) = T (b*a))
    (j m n : R) (mn : m*n=1) (nm : n*m=1) (swap : m*j+j*m=0) :
    T j = 0 := by
  have e := cyc (n*j) m
  rw [← mul_assoc m n j,mn,one_mul,mul_assoc,
    eq_neg_of_add_eq_zero_right swap,mul_neg,← mul_assoc,nm,one_mul,map_neg] at e
  exact zero _ e

end Algebra

theorem difference (z : ℂ) :
    ‖(1+z)/2‖^2 - ‖(1-z)/2‖^2 = z.re := by
  rw [Complex.sq_norm, Complex.sq_norm]
  simp [Complex.normSq_apply]
  ring

theorem measurement {R : Type*} [Ring R] (T : R →+ ℂ) (one : T 1 = 1)
    (cyc : ∀ a b, T (a*b) = T (b*a))
    (x y z : R) (xx : x*x = -1) (yx : y*x = -(x*y))
    (zx : z*x = -(x*z)) (zy : z*y = -(y*z)) :
    ‖T (forward x y z)/2‖^2 - ‖T (backward x y z)/2‖^2 = (T (x*y*z)).re := by
  obtain ⟨a,b⟩ := signals T one cyc x y z xx yx zx zy
  rw [a,b,difference]

theorem count (p q d : ℝ) (x : d≤p) (y : d≤q) :
    |p-q| ≤ p+q-2*d := by rw [abs_le]; constructor <;> linarith

theorem finite (u v b e : ℝ) (hb : 0 < b)
    (h : 2*b*|u| ≤ 2*b*v+e) :
    |u|-e/(2*b) ≤ v := by
  rw [sub_le_comm,le_div_iff₀ (by linarith : 0 < 2*b)]
  nlinarith

theorem pooledVariance (x y c : ℝ) :
    ((1+y)/2-x^2)+(x-c)^2=(1+y)/2-2*c*x+c^2 := by ring

end Turn
#print axioms Turn.zero
#print axioms Turn.across
#print axioms Turn.odd
#print axioms Turn.expand
#print axioms Turn.traceZero
#print axioms Turn.traceProduct
#print axioms Turn.signals
#print axioms Turn.leakage
#print axioms Turn.anticommute
#print axioms Turn.cancellation
#print axioms Turn.difference
#print axioms Turn.measurement
#print axioms Turn.count
#print axioms Turn.finite
#print axioms Turn.pooledVariance
