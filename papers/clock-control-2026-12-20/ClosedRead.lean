import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The conservation, field and propagation arguments are in
   Sealed.md and Reference.md. -/
namespace ClosedRead

theorem trace_split (e z x y : ℝ) : -e+x+y+z = x+y-(e-z) := by ring

theorem null_identity (t b c : ℝ) (h : t+b = 0) (k : 2*b+c = 0) :
    2*t = c := by linarith

theorem shear_disk (x y h : ℝ) (hp : h^2 ≤ x*y) :
    (x-y)^2+(2*h)^2 ≤ (x+y)^2 := by nlinarith

theorem moment_support (p q u v a b : ℝ)
    (ha : 0 ≤ a) (hb : 0 ≤ b)
    (h1 : p^2+q^2 ≤ a^2) (h2 : u^2+v^2 ≤ b^2) :
    p*u+q*v ≤ a*b := by
  have h3 := mul_le_mul_of_nonneg_right h1 (show 0 ≤ u^2+v^2 by nlinarith [sq_nonneg u,sq_nonneg v])
  have h4 := mul_le_mul_of_nonneg_left h2 (sq_nonneg a)
  have h5 : (p*u+q*v)^2 ≤ (a*b)^2 := by
    nlinarith [sq_nonneg (p*v-q*u)]
  nlinarith [mul_nonneg ha hb]

theorem signed_budget (x y a b m : ℝ) (hx : x ≤ m) (hy : y ≤ m)
    (ha : a ≤ x) (hb : b ≤ y) :
    x-y + a+b ≤ 2*m ∧ y-x + a+b ≤ 2*m := by constructor <;> linarith

theorem transverse_speed (a b c d : ℝ) (hb : 0 ≤ b)
    (hs : a^2 ≤ b*c) (hc : c ≤ d) : a^2 ≤ b*d := by
  nlinarith [mul_le_mul_of_nonneg_left hc hb]

theorem reflected_gradient (x y z a b c : ℝ) :
    (2*x*(x*a+y*b+z*c)-(x^2+y^2+z^2)*a)^2+
    (2*y*(x*a+y*b+z*c)-(x^2+y^2+z^2)*b)^2+
    (2*z*(x*a+y*b+z*c)-(x^2+y^2+z^2)*c)^2 =
    (x^2+y^2+z^2)^2*(a^2+b^2+c^2) := by ring

theorem field_bound (e : ℝ)
    (hs : e^2 * (99/100 * 4 * (314/100) * (95/100)) ≤ (325/1000000)^2) :
    e < 1/10000 := by nlinarith

theorem rest_budget (p q s : ℝ)
    (hp : p ≤ 6 * (1/10000)^2 * 30000 * (5/4) * 2)
    (hq : q ≤ 8 * (1/10000) * (5/4) * 2)
    (hs : s ≤ p+q) : s < 7/1000 := by linarith

theorem same_clock (h a k : ℝ) : (h+a)+(k-a)=(h-a)+(k+a) := by ring

theorem split_lapse (h a k t : ℝ) :
    (h+a)+t*(k-a)-((h-a)+t*(k+a)) = 2*a*(1-t) := by ring

theorem photon_gap (b e n : ℝ) :
    (b+n)+e = (b+e+n)+0 := by ring

theorem filtered_variance (v t n : ℝ) (ht : t = 5/4) (hn : n < 389/9900)
    (h : v ≤ t*n) : v < 1/20 := by rw [ht] at h; linarith

theorem read_margin (s d m : ℝ) (hs : 9/10 < s)
    (hd : 951/1000 < d) (hm : s*d - 1/1000 ≤ m) :
    85/100 < m := by nlinarith

theorem error_budget (a b c m : ℝ) (ha : a ≤ 5/100000) (hb : b ≤ 8/100000)
    (hc : c ≤ 1/1000000) (hm : m ≤ 2*(a+b+c)) : m < 1/1000 := by linarith

theorem gate (k : ℕ) :
    (17:ℤ)*256 ≤ 40*(2*(k:ℤ)-256) ↔ 183 ≤ k := by omega

theorem adverse_margin (u b : ℝ) (hu : 85/100 < u) (hb : b ≤ 3/100) :
    b + 395/1000 ≤ 17/40 ∧ 17/40 + 395/1000 < u-b := by constructor <;> linarith

end ClosedRead
