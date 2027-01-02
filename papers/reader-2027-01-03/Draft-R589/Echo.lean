import Mathlib
namespace Echo

theorem anchor (y : ℝ) (large : 1<y) (race : 4*y^3-3*y=(2*y^2-1)^2) :
    4*y^3-4*y-1=0 := by
  have h : (y-1)*(4*y^3-4*y-1)=0 := by linear_combination -race
  exact (mul_eq_zero.mp h).resolve_left (by linarith)

theorem one_anchor (x y : ℝ) (hx : 1<x) (hy : 1<y)
    (a : 4*x^3-4*x-1=0) (b : 4*y^3-4*y-1=0) : x=y := by
  have h : (x-y)*(4*(x^2+x*y+y^2)-4)=0 := by linear_combination a-b
  have k : 1 < x*y := by nlinarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right (by nlinarith [sq_nonneg x,sq_nonneg y]))

/-- Determinant of multiplication by a+b y+c y² modulo y³=y+1/4. -/
def N (a b c : ℚ) : ℚ :=
  a*((a+c)*(a+c)-b*(b+c/4)) - (c/4)*(b*(a+c)-c*(b+c/4)) + (b/4)*(b*b-c*(a+c))

theorem square_norm (a b c : ℚ) :
    N (a^2+b*c/2) (2*a*b+2*b*c+c^2/4) (b^2+2*a*c+c^2) = N a b c ^2 := by
  unfold N
  ring

theorem obstruction (q : ℚ) : q^2 ≠ 85/4 := by
  intro bad
  have e : ((2*q : ℚ):ℝ)^2 = 85 := by
    have k : (2*q)^2=85 := by linear_combination 4*bad
    exact_mod_cast k
  have irr : Irrational (Real.sqrt 85) := by norm_num
  rw [← e,Real.sqrt_sq_eq_abs,← Rat.cast_abs] at irr
  exact irr ⟨_,rfl⟩

theorem no_root (a b c : ℚ)
    (u : a^2+b*c/2=1) (v : 2*a*b+2*b*c+c^2/4=1)
    (w : b^2+2*a*c+c^2=4) : False := by
  have h := square_norm a b c
  rw [u,v,w] at h
  exact obstruction (N a b c) (by rw [← h]; norm_num [N])

theorem ratio (y : ℝ) (a : 4*y^3-4*y-1=0) :
    ((2*y^2-1)*y)^2-1 = (y^2-1)*(4*y^2+y+1) := by
  linear_combination (y*(y^2-1))*a

/-- A finite order grid controls any monotone display on every bracket. -/
theorem bracket (g : ℝ → ℝ) (mono : Monotone g) (x u v b : ℝ)
    (l : u ≤ x) (r : x ≤ v) (h : v-u ≤ b)
    (a : g u = u + g 0) (c : g v = v + g 0) :
    |g x - (x+g 0)| ≤ b := by
  rw [abs_le]
  constructor <;> linarith [mono l,mono r]

end Echo
#print axioms Echo.anchor
#print axioms Echo.one_anchor
#print axioms Echo.square_norm
#print axioms Echo.obstruction
#print axioms Echo.no_root
#print axioms Echo.ratio
#print axioms Echo.bracket
