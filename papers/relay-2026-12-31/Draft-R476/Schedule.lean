import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! Clock shifts for a single pass. The overlap identity uses
real inner products and extends by polarization to complex overlaps. -/
namespace Schedule476

theorem crossing (t L d : ℕ) (period : 0 < t) (h : 2*t ≤ L)
    (hd : 0 < d) (end_d : d < L) :
    ∃ i, i < t ∧ t ≤ i+d ∧ i+d < L := by
  refine ⟨t-d, ?_⟩
  omega

theorem shift {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]
    (V : H → H) (iso : ∀ x y, inner ℝ (V x) (V y) = inner ℝ x y)
    (x y : ℕ → H) (hx : ∀ i, x (i+1) = V (x i))
    (hy : ∀ i, y (i+1) = V (y i)) (i j : ℕ) :
    inner ℝ (x i) (y (j+i)) = inner ℝ (x 0) (y j) := by
  induction i with
  | zero => simp
  | succ i ih =>
    rw [← Nat.add_assoc,hx,hy,iso,ih]

theorem separation (x y z : ℝ)
    (a : x-y ≤ 4*z) (b : x+y ≤ 4*z) : x ≤ 4*z := by linarith

theorem diameter_bound (a b e : ℝ) (he : 0 ≤ e)
    (ab : a ≤ b+2*e) (sep : 3*b^2 ≤ (8*e)^2) :
    a ≤ 7*e := by
  have : b ≤ 5*e := by
    by_contra! bad
    nlinarith
  linarith

theorem purity (n d m z : ℝ) (nn : 0 < n)
    (mn : 0 < m) (g : (m*n)^2 ≤ d*n*(m*n + m*(m-1)*n*z^2))
    (k : 0 < 1+(m-1)*z^2) :
    m/(1+(m-1)*z^2) ≤ d := by
  rw [div_le_iff₀ k]
  apply le_of_mul_le_mul_left _ (show 0 < m*n by positivity)
  apply le_of_mul_le_mul_left _ nn
  nlinarith

theorem full_clock (m d : ℝ) (a : 0 < m) (eq : m^2 ≤ d*m) :
    m ≤ d := by
  rw [sq] at eq
  exact le_of_mul_le_mul_right eq a

theorem phase_doubling (c s : ℝ) (unit : c^2+s^2 = 1) :
    c*c-s*s = 2*c*c-1 := by nlinarith

theorem duration : 4*36261+16384=(161428:ℕ) ∧
    2*36261+16384=(88906:ℕ) := by decide

end Schedule476

#print axioms Schedule476.crossing
#print axioms Schedule476.shift
#print axioms Schedule476.separation
#print axioms Schedule476.diameter_bound
#print axioms Schedule476.purity
#print axioms Schedule476.full_clock
#print axioms Schedule476.phase_doubling
#print axioms Schedule476.duration
