import Mathlib

namespace Perfect
abbrev C := ℤ × ℤ
def conjP (a : C) : C := (a.1,-a.2)
def plus (a b : C) : C := (a.1+b.1,a.2+b.2)
def times (a b : C) : C := (a.1*b.1-a.2*b.2,a.1*b.2+a.2*b.1)
def weight (a : C) : ℤ := a.1*a.1+a.2*a.2

/-- Entries are twice the transition amplitudes in a Z-preserving gauge. -/
def unit (neg row col : Bool) : C :=
  let w : C := if col then (if row then (1,1) else (-1,-1)) else (1,-1)
  if neg then conjP w else w

theorem orthogonal : ∀ s x y : Bool,
    plus (times (conjP (unit s false x)) (unit s false y))
         (times (conjP (unit s true x)) (unit s true y))
     = if x = y then ((4,0):C) else ((0,0):C) := by decide +kernel

def route (s x u y : Bool) : C := times (unit s y u) (unit s u x)

def path (s a b c d u v : Bool) : C :=
  times (route false a u c) (route s b v d)

/-- Coherently add the two routes compatible with one parity answer. -/
def signal (s a b c d p : Bool) : C :=
  plus (path s a b c d false p) (path s a b c d true (!p))

theorem exhaustive : ∀ s a b c d p : Bool,
    weight (signal s a b c d p) =
      if xor (xor (xor a b) p) (xor c d) = (!s) then 64 else 0 := by
  decide +kernel

theorem resolved : ∀ s x u y : Bool, weight (route s x u y) = 4 := by
  decide +kernel

theorem pathSquare (z w : C) : weight (times z w) = weight z * weight w := by
  simp only [times, weight]
  ring

theorem resolvedPair (s a b c d u v : Bool) : weight (path s a b c d u v) = 16 := by
  rw [path,pathSquare,resolved,resolved]
  norm_num

theorem productAngle (x : ℝ) :
    1 - 4/27*(1-x^2)*(2-2*x)^2 = (2*x+1)^2 * (4*x^2-12*x+11)/27 := by ring

theorem peak (x : ℝ) :
    4/27*(1-x^2)*(2-2*x)^2 = 1 ↔ x = -1/2 := by
  have p : 0 < 4*x^2-12*x+11 := by nlinarith [sq_nonneg (2*x-3)]
  constructor
  · intro e
    have k := productAngle x
    rw [e,sub_self] at k
    have z : (2*x+1)^2 = 0 := by
      have h := (div_eq_zero_iff.mp k.symm).resolve_right (by norm_num)
      exact (mul_eq_zero.mp h).resolve_right p.ne'
    nlinarith
  · intro e
    rw [e]
    norm_num

theorem retained (p d q e : ℝ) (hp : 0 < p) :
    q ≤ (1+p*min d e)/2 ↔ (2*q-1)/p ≤ d ∧ (2*q-1)/p ≤ e := by
  rw [← le_min_iff,div_le_iff₀ hp]
  constructor <;> intro h <;> nlinarith

end Perfect
#print axioms Perfect.orthogonal
#print axioms Perfect.exhaustive
#print axioms Perfect.resolved
#print axioms Perfect.pathSquare
#print axioms Perfect.resolvedPair
#print axioms Perfect.productAngle
#print axioms Perfect.peak
#print axioms Perfect.retained
