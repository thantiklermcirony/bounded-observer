import Mathlib

/-! Initial count response of paired devices, stated without an ambient space. -/
namespace Count386

theorem affine {α : Type*} (n : ℕ) (r : α → ℕ) (d : α → ℝ)
    (x y : α) (zero : r x = 0) (one : r y = 1)
    (existsRank : ∀ k ≤ n, ∃ z, r z = k)
    (pairs : ∀ a b c e, r a + r b = r c + r e → d a + d b = d c + d e)
    (v : α) (upper : r v ≤ n) : d v = d x + (r v : ℝ) * (d y - d x) := by
  suffices h : ∀ k ≤ n, ∀ w, r w = k → d w = d x + (k:ℝ) * (d y-d x) from
    h _ upper v rfl
  intro k
  induction k with
  | zero =>
    intro _ w hw
    have eq := pairs w x x x (by omega)
    simp
    linarith
  | succ k ih =>
    intro hi w hw
    obtain ⟨z,hz⟩ := existsRank k (by omega)
    have eq := pairs w x z y (by omega)
    have hz' := ih (by omega) z hz
    push_cast
    linarith

theorem all_minimal (n k : ℕ) (w : ℝ) (hw : 0 < w)
    (sum : (k:ℝ)*w = n*w) : k = n := by
  exact_mod_cast mul_right_cancel₀ hw.ne' sum

theorem rectangle (a b x : ℝ) :
    (x+1)*(a+b-x-1)-x*(a+b-x) = (a+b-1)-2*x := by ring

/-- Two comparisons of pairs around three independent first moves. -/
theorem three_moves (root c x y z xy xz yz : ℝ) :
    ((c-root)+(c+x+y+xy)-(c+x)-(c+y)) +
    ((c+x+z+xz)+(c+y+z+yz)-(c+z)-(c+x+y+z+xy+xz+yz)) = -root := by ring

theorem unavoidable (root A B : ℝ) (h : A+B = -root) :
    root ≤ |2*A| ∨ root ≤ |2*B| := by
  by_contra! small
  have ha := (abs_lt.mp small.1).1
  have hb := (abs_lt.mp small.2).1
  linarith

theorem distinguish (w t j delta tv : ℝ) (hw : 0 ≤ w)
    (short : (16:ℝ)*(38*j)^4*t^2 ≤ 3*w)
    (taylor : w/2*t^2 ≤ delta + 4/3*(38*j)^4*t^4)
    (clip : delta ≤ 2*tv) : 0 ≤ w*t^2/8 ∧ w*t^2/8 ≤ tv := by
  constructor
  · positivity
  · linarith [mul_le_mul_of_nonneg_right short (sq_nonneg t)]

end Count386
#print axioms Count386.affine
#print axioms Count386.all_minimal
#print axioms Count386.rectangle
#print axioms Count386.three_moves
#print axioms Count386.unavoidable
#print axioms Count386.distinguish
