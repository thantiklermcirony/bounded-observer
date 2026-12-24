import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Parity
noncomputable section

def dot (x y u v : ℝ) := x*u+y*v
def det (x y u v : ℝ) := x*v-y*u
def read (x y a b u v : ℝ) := (x*a-y*b)*u+(x*b+y*a)*v

theorem polar (x y u v : ℝ) :
    dot x y x y * dot u v u v - (dot x y u v)^2 = (det x y u v)^2 := by
  unfold det dot
  ring

theorem stack (x y a b c d : ℝ) :
    det (x*a-y*b) (x*b+y*a) (x*c-y*d) (x*d+y*c) =
      det a b c d * dot x y x y := by
  unfold dot det
  ring

theorem area (x y a b c d u v w z : ℝ) :
    det (read x y a b u v) (read x y a b w z)
        (read x y c d u v) (read x y c d w z) =
      det a b c d * det u v w z * dot x y x y := by
  unfold dot det read
  ring

theorem table (x y l m a b u v w z : ℝ) :
    det (read x y a b u v) (read x y a b w z)
        (read l m a b u v) (read l m a b w z) =
      dot a b a b * det x y l m * det u v w z := by
  unfold dot det read
  ring

theorem combination (p q x y l m a b u v : ℝ) :
    p * read x y a b u v + q * read l m a b u v =
    read (p*x+q*l) (p*y+q*m) a b u v := by
  unfold read
  ring

theorem contrast (k x y l m : ℝ) :
    k*dot (x+l) (y+m) (x+l) (y+m) - k*dot x y x y - k*dot l m l m =
    2*k*dot x y l m := by
  unfold dot
  ring

theorem discriminant (k x y l m : ℝ) :
    (k * dot x y l m)^2 - (k * dot x y x y)*(k * dot l m l m) =
    -(k * det x y l m)^2 := by
  unfold dot det
  ring

theorem eliminate (a b c d : ℝ) :
    det (a*c) (b*c) (a*d) (-b*d) = -2*a*b*c*d ∧
    dot (a*c) (b*c) (a*d) (-b*d) = c*d*(a^2-b^2) := by
  unfold det dot
  constructor <;> ring

theorem nullIff (a b c d k : ℝ) (h : k*c*d ≠ 0) :
    k * dot (a*c) (b*c) (a*d) (-b*d) = 0 ↔ b = a ∨ b = -a := by
  rw [(eliminate a b c d).2, show k * (c*d*(a^2-b^2)) = k*c*d*((a-b)*(a+b)) by ring]
  simp only [mul_eq_zero,h,false_or]
  constructor
  · rintro (h1|h1)
    · exact Or.inl (by linarith)
    · exact Or.inr (by linarith)
  · rintro (h1|h1)
    · exact Or.inl (by linarith)
    · exact Or.inr (by linarith)

theorem ratio (a b c d : ℝ) (ha : a ≠ 0) (hc : 0 < c) (hd : 0 < d) :
    let u := c^2*(a^2+b^2)
    let v := d^2*(a^2+b^2)
    let w := c*d*(a^2-b^2)
    (Real.sqrt (u*v) - w)/(Real.sqrt (u*v) + w) = (b/a)^2 := by
  dsimp
  rw [show c^2*(a^2+b^2)*(d^2*(a^2+b^2)) = (c*d*(a^2+b^2))^2 by ring,
    Real.sqrt_sq (by positivity)]
  rw [show c*d*(a^2+b^2)+c*d*(a^2-b^2) = 2*c*d*a^2 by ring]
  field_simp
  ring

theorem blind (a b k : ℝ) (hk : k ≠ 0) : (k*a)*(b/k) = a*b := by
  field_simp

end
end Parity
#print axioms Parity.polar
#print axioms Parity.stack
#print axioms Parity.area
#print axioms Parity.table
#print axioms Parity.combination
#print axioms Parity.contrast
#print axioms Parity.discriminant
#print axioms Parity.eliminate
#print axioms Parity.nullIff
#print axioms Parity.ratio
#print axioms Parity.blind
