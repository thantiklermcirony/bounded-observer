import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- FourWays.md works with a positive additive carrier semigroup.
Only reassociation and exchange are used on that semigroup. -/
namespace RouteLaw
section Counts
variable {M : Type*} [AddCommSemigroup M]

def defect (f : M → ℝ) (x y : M) :=
  f (x+y+y) - 2*f (x+y) + f x - 2*f y

def cross (f : M → ℝ) (x y : M) :=
  f (x+y) - f x - f y

theorem symmetric (f : M → ℝ) (x y : M) : cross f x y = cross f y x := by
  unfold cross
  rw [add_comm x y]
  ring

theorem split_identity (f : M → ℝ) (x y z : M) :
    2*(cross f (x+y) z - cross f x z - cross f y z) =
    defect f x (y+z) - 2*defect f (x+y) z +
    defect f x z - defect f (x+z+z) y := by
  unfold cross defect
  rw [show x+(y+z)+(y+z)=x+z+z+y+y by ac_rfl,
      show x+y+z+z=x+z+z+y by ac_rfl, ← add_assoc x y z]
  ring

theorem double_identity (f : M → ℝ) (u : M) :
    2*(f (u+u)-4*f u) = defect f u u + 2*defect f (u+u) u +
      defect f (u+u+u) u - defect f u (u+u) := by
  unfold defect
  simp only [add_assoc]
  ring

theorem additive (f : M → ℝ) (h : ∀ x y, defect f x y = 0) (x y z : M) :
    cross f (x+y) z = cross f x z + cross f y z := by
  have g := split_identity f x y z
  simp only [h] at g
  linarith

theorem bilinear (f : M → ℝ) (h : ∀ x y, defect f x y = 0) (x y z : M) :
    cross f x (y+z) = cross f x y + cross f x z := by
  rw [symmetric f x (y+z),additive f h,symmetric f x y,symmetric f x z]

theorem recover (f : M → ℝ) (h : ∀ x y, defect f x y = 0) (x : M) :
    cross f x x = 2*f x := by
  have g := double_identity f x
  simp only [h] at g
  unfold cross
  linarith

theorem four_ways (f : M → ℝ) :
    (∀ x y, defect f x y = 0) ↔
      ∃ B : M → M → ℝ, (∀ x y, B x y = B y x) ∧
        (∀ x y z, B (x+y) z = B x z + B y z) ∧ (∀ x, B x x = 2*f x) := by
  constructor
  · exact fun h => ⟨cross f, symmetric f, additive f h, recover f h⟩
  · rintro ⟨B,s,a,d⟩ x y
    have r : ∀ i j k, B i (j+k) = B i j + B i k := by
      intro i j k
      rw [s i (j+k), a, s i j, s i k]
    have w := d (x+y+y)
    have u := d (x+y)
    simp only [a,r] at w u
    unfold defect
    linarith [d x,d y]

theorem unique (f : M → ℝ) (B : M → M → ℝ)
    (s : ∀ x y, B x y = B y x) (a : ∀ x y z, B (x+y) z = B x z + B y z)
    (d : ∀ x, B x x = 2*f x) (x y : M) : B x y = cross f x y := by
  have g := d (x+y)
  rw [a, s x (x+y), s y (x+y), a, a, s y x] at g
  unfold cross
  linarith [d x, d y]

theorem error (f : M → ℝ) (x y z : M) (e : ℝ)
    (h : ∀ i j, -e ≤ defect f i j ∧ defect f i j ≤ e) :
    -(5*e/2) ≤ cross f (x+y) z - cross f x z - cross f y z ∧
    cross f (x+y) z - cross f x z - cross f y z ≤ 5*e/2 := by
  obtain ⟨a,b⟩ := h x (y+z)
  obtain ⟨c,d⟩ := h (x+y) z
  obtain ⟨g,i⟩ := h x z
  obtain ⟨j,k⟩ := h (x+z+z) y
  constructor <;> linarith [split_identity f x y z]

end Counts

section Charges
variable {M C : Type*} [AddCommSemigroup M] [AddCommMonoid C]

def excess (f : M → C → ℝ) (u : M) (c : C) := f u c - f u 0

omit [AddCommSemigroup M] in
theorem charge_local (f : M → C → ℝ)
    (h : ∀ u c d, f u c + f u d = f u (c+d) + f u 0) (u : M) (c d : C) :
    excess f u (c+d) = excess f u c + excess f u d := by
  unfold excess
  linarith [h u c d]

theorem charge_routes (f : M → C → ℝ)
    (h : ∀ u v c, f u c + f v c + f (u+v) 0 = f u 0 + f v 0 + f (u+v) c)
    (u v : M) (c : C) : excess f (u+v) c = excess f u c + excess f v c := by
  unfold excess
  linarith [h u v c]

theorem charged_form (f : M → C → ℝ)
    (hf : ∀ u v, defect (fun x => f x 0) u v = 0)
    (ha : ∀ u c d, f u c + f u d = f u (c+d) + f u 0)
    (hb : ∀ u v c, f u c + f v c + f (u+v) 0 = f u 0 + f v 0 + f (u+v) c) :
    ∃ B : M → M → ℝ, ∃ A : M → C → ℝ,
      (∀ u v, B u v = B v u) ∧ (∀ u v w, B (u+v) w = B u w + B v w) ∧
      (∀ u c d, A u (c+d) = A u c + A u d) ∧
      (∀ u v c, A (u+v) c = A u c + A v c) ∧
      (∀ u c, 2*f u c = B u u + 2*A u c) := by
  obtain ⟨B,s,a,d⟩ := (four_ways _).mp hf
  refine ⟨B,excess f,s,a,charge_local f ha,charge_routes f hb,?_⟩
  intro u c
  rw [d]
  unfold excess
  ring
end Charges

theorem tent_mass (a b c : ℝ) (h : a = 1/2) (g : b = a-2*a^2+4*a^3/3)
    (hc : c = 6*b) : c = 1 := by
  rw [h] at g
  rw [g] at hc
  norm_num at hc
  exact hc

theorem length_error (n e b : ℝ) (h : b = 5*e/2) :
    (5/4)*(n-1)*(n-2)*e + (n-1)*b = (5/4)*n*(n-1)*e := by rw [h]; ring

theorem shear_third (x : ℝ) (h : -(4/3)*x = 0) : x = 0 := by linarith

theorem shear_fourth (x y : ℝ) (h : (28/9-1)*x-4*(4/3-1)*y = 0)
    (k : x+2*y=0) : y = 0 := by linarith

theorem shear_fifth (x y z : ℝ) (h : -(160/27)*x+5*(16/9)*y=0)
    (g : x+2*y=0) (k : y+z=0) : z = 0 := by linarith

theorem prolongation (r s w : ℝ) (h3 : r=0) (h4 : 4*r+2*s=0)
    (h6 : 5*s+w=0) : w=0 := by linarith
end RouteLaw
