import InsideKernel.Tensor
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Module

open scoped BigOperators

namespace Edge505

variable {a b d u : ℝ}

def radial (a b d x y : ℝ) := a*x^2 + 2*d*x*y + b*y^2

def drift (u d x y : ℝ) := u*x + 2*d*y

def Lowest (a b d u : ℝ) : Prop :=
  ∀ x y : ℝ, x^2 + y^2 = 1 → a-u ≤ radial a b d x y - drift u d x y

def Fits (a b d u l : ℝ) : Prop :=
  ∀ x y : ℝ, x^2 + y^2 = 1 →
    (l - (a+b-radial a b d x y))^2 + (drift u d x y)^2 ≤ (radial a b d x y)^2

theorem leading {A B D : ℝ} (g : ∀ t : ℝ, 0 ≤ A + 2*D*t + B*t^2) :
    0 ≤ B := by
  by_contra! h
  have ha : 0 ≤ A := by simpa using g 0
  let s := (A+1)/(-B)+1
  have hs : 1 < s := by
    have : 0 < (A+1)/(-B) := div_pos (by linarith) (by linarith)
    dsimp [s]
    linarith
  have he : (-B)*s = A+1-B := by
    dsimp [s]
    rw [mul_add,mul_div_cancel₀ _ (neg_ne_zero.mpr h.ne)]
    ring
  have hz : 0 ≤ (-B)*(s^2-s) := mul_nonneg (by linarith) (by nlinarith)
  nlinarith [g s,g (-s)]

theorem bound {A B D : ℝ} (g : ∀ t : ℝ, 0 ≤ A + 2*D*t + B*t^2) :
    0 ≤ A ∧ 0 ≤ B ∧ D^2 ≤ A*B := by
  have ha : 0 ≤ A := by simpa using g 0
  have hb := leading g
  refine ⟨ha,hb,?_⟩
  rcases hb.eq_or_lt with h|h
  · subst B
    by_cases hd : D = 0
    · simp [hd]
    have e := g (-(A+1)/(2*D))
    rw [mul_div_cancel₀ _ (mul_ne_zero (by norm_num) hd)] at e
    linarith
  · have e := mul_nonneg (sq_nonneg B) (g (-D/B))
    have h1 : B^2 * (A+2*D*(-D/B)+B*(-D/B)^2) = B*(A*B-D^2) := by
      field_simp
      ring
    rw [h1] at e
    nlinarith [nonneg_of_mul_nonneg_right e h]

theorem form {A B D : ℝ} (ha : 0 ≤ A) (hb : 0 ≤ B) (hd : D^2 ≤ A*B) (x y : ℝ) :
    0 ≤ radial A B D x y := by
  unfold radial
  rcases ha.eq_or_lt with h|h
  · subst A
    have he : D = 0 := by nlinarith
    rw [he]
    nlinarith [mul_nonneg hb (sq_nonneg y)]
  · apply nonneg_of_mul_nonneg_right _ h
    nlinarith only [sq_nonneg (A*x+D*y),mul_nonneg (sub_nonneg.mpr hd) (sq_nonneg y)]

theorem chord (low : Lowest a b d u) :
    0 ≤ u/2 ∧ 0 ≤ b-a+u/2 ∧ d^2 ≤ (u/2)*(b-a+u/2) := by
  apply bound
  intro t
  let r := 1+t^2
  have hr : 0 < r := by dsimp [r]; positivity
  have circle : ((t^2-1)/r)^2 + (-2*t/r)^2 = 1 := by
    field_simp
    dsimp [r]
    ring
  have g := low _ _ circle
  have e : r^2 * (radial a b d ((t^2-1)/r) (-2*t/r) -
      drift u d ((t^2-1)/r) (-2*t/r) - (a-u)) =
      4*(u/2 + 2*d*t + (b-a+u/2)*t^2) := by
    unfold radial drift
    field_simp
    dsimp [r]
    ring
  linarith only [e,mul_nonneg (sq_nonneg r) (sub_nonneg.mpr g)]

theorem interval (low : Lowest a b d u) {h : ℝ} (left : 0 ≤ h) (right : h ≤ a-u) :
    Fits a b d u (a+b-u-2*h) := by
  obtain ⟨ha,hb,hd⟩ := chord low
  intro x y circ
  let H := radial (u/2) (b-a+u/2) d x y
  have hn : 0 ≤ H := form ha hb hd x y
  have id1 : radial a b d x y = H + a-u/2 := by
    unfold H radial
    linear_combination (a-u/2) * circ
  have id2 : 0 ≤ 2*u*H-(drift u d x y)^2 := by
    unfold H radial drift
    nlinarith only [mul_nonneg (sub_nonneg.mpr hd) (sq_nonneg y)]
  rw [id1]
  nlinarith only [id2,mul_nonneg left hn,
    mul_nonneg (show 0 ≤ u+2*h by linarith) (sub_nonneg.mpr right)]

theorem width (low : Lowest a b d u) (inside : u ≤ a) :
    Fits a b d u (a+b-u) ∧ Fits a b d u (a+b-u-2*(a-u)) := by
  constructor
  · simpa using interval low (le_refl 0) (sub_nonneg.mpr inside)
  · exact interval low (sub_nonneg.mpr inside) (le_refl _)

theorem outer {l : ℝ} (hl : Fits a b d u l) :
    (l-b)^2 ≤ (a-u)*(a+u) := by
  have p := hl 1 0 (by norm_num)
  simp only [radial,drift] at p
  linarith

theorem tangent {l : ℝ} (hl : Fits a b d a l) : l=b := by
  have e := outer hl
  nlinarith

theorem unique (low : Lowest a b d u) (inside : u ≤ a) :
    (∃! l : ℝ, Fits a b d u l) ↔ a=u := by
  constructor
  · rintro ⟨l,_,h⟩
    have p := width low inside
    linarith only [h _ p.1,h _ p.2]
  · intro he
    subst u
    exact ⟨b,by simpa using (width low inside).1,fun _ h => tangent h⟩

def AllSlices (a b d u l : ℝ) : Prop :=
  ∀ x y : ℝ, x^2+y^2=1 → ∀ m z : ℝ,
    0 ≤ radial (2*radial a b d x y - (a+b-l)) (a+b-l) (drift u d x y) m z

theorem slices (low : Lowest a b d u) (inside : u ≤ a) (l : ℝ) :
    AllSlices a b d u l ↔ Fits a b d u l := by
  constructor
  · intro h x y circ
    have hq := fun t => h x y circ 1 t
    simp only [radial,one_pow,mul_one] at hq
    unfold radial
    nlinarith only [(bound hq).2.2]
  · intro h x y circ m z
    have h1 := h x y circ
    have h2 := low x y circ
    have h3 := low (-x) (-y) (by nlinarith only [circ])
    have e : radial a b d (-x) (-y) - drift u d (-x) (-y) =
        radial a b d x y + drift u d x y := by unfold radial drift; ring
    rw [e] at h3
    have nn : 0 ≤ radial a b d x y := by linarith
    have sides : -(radial a b d x y) ≤ l-(a+b-radial a b d x y) ∧
                  l-(a+b-radial a b d x y) ≤ radial a b d x y := by
      constructor <;> nlinarith only [nn,h1,sq_nonneg (drift u d x y)]
    exact form (by linarith only [sides.1]) (by linarith only [sides.2])
      (by linarith only [h1]) m z

theorem identification (low : Lowest a b d u) (inside : u ≤ a) :
    (∃! l : ℝ, AllSlices a b d u l) ↔ a=u := by
  simp_rw [slices low inside]
  exact unique low inside

theorem comparison {s gain post : ℝ} (sign : s^2 = 1) (read : post = gain*s) :
    s*post = gain := by
  rw [read,← mul_assoc,mul_comm s gain,mul_assoc,← sq,sign,mul_one]

theorem skew (p q r s : ℝ) :
    (p*0 + r*1)*q + (p*(-1)+r*0)*s = -(p*s-q*r) ∧
    (q*0 + s*1)*p + (q*(-1)+s*0)*r = p*s-q*r := by
  constructor <;> ring

theorem coefficients (h x z r : ℝ) :
    let A := h+z
    let B := x-r
    let C := x+r
    let D := h-z
    let n := (A^2+B^2+C^2+D^2)/2
    n = h^2+x^2+z^2+r^2 ∧
    (A*C+B*D)-(A*B+C*D) = 4*r*z ∧
    ((A^2+B^2-C^2-D^2)-(A^2+C^2-B^2-D^2))/2 = -4*r*x ∧
    A*D+B*C = n-2*(z^2+r^2) ∧
    A*C-B*D = 2*x*z+2*h*r ∧
    A*B-C*D = 2*x*z-2*h*r ∧
    (A^2-B^2-C^2+D^2)/2 = n-2*(x^2+r^2) ∧
    A*D-B*C = n-2*(x^2+z^2) := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> ring

theorem covariance (x z r i j k : ℝ) :
    let A := 2*(z^2+r^2)
    let B := 2*(x^2+r^2)
    let D := -2*x*z
    let l := 2*(x^2+z^2)
    let t := A+B-l
    2*radial A B D i j - t*(i^2+j^2) + 2*(4*r*z*i-4*r*x*j)*k + t*k^2 =
      4*(z*i-x*j+r*k)^2 := by
  dsimp [radial]
  ring

def odd (x y : ℝ) := x+y-2*x*y
noncomputable def estimate (xy xz yz : ℝ) := (xy+xz-yz)/2

theorem three (x y z : ℝ) :
    x = estimate (odd x y) (odd x z) (odd y z) + x*y+x*z-y*z := by
  unfold estimate odd
  ring

theorem coincident {x y f g : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (fx : x ≤ 2*f) (gy : y ≤ 2*g) : x*y ≤ 4*(f*g) := by
  nlinarith only [mul_le_mul fx gy hy (by linarith : 0 ≤ 2*f)]

theorem triangle {p m n r i j a b c : ℝ} (h1 : m=p+i-2*a) (h2 : n=p+j-2*b)
    (h3 : r=i+j-2*c) (ha : 0 ≤ a) (hb : 0 ≤ b) (hc : 0 ≤ c)
    {f g h : ℝ} (fa : a ≤ 4*f) (gb : b ≤ 4*g) (hc' : c ≤ 4*h) :
    estimate m n r-4*h ≤ p ∧ p ≤ estimate m n r+4*(f+g) := by
  unfold estimate
  constructor <;> linarith

theorem isolated {p m n r i j : ℝ} (h1 : m=p+i) (h2 : n=p+j)
    (h3 : r=i+j) : p=estimate m n r := by
  unfold estimate
  linarith

end Edge505

#print axioms Edge505.leading
#print axioms Edge505.bound
#print axioms Edge505.form
#print axioms Edge505.chord
#print axioms Edge505.interval
#print axioms Edge505.width
#print axioms Edge505.outer
#print axioms Edge505.tangent
#print axioms Edge505.unique
#print axioms Edge505.slices
#print axioms Edge505.identification
#print axioms Edge505.comparison
#print axioms Edge505.skew
#print axioms Edge505.coefficients
#print axioms Edge505.covariance
#print axioms Edge505.three
#print axioms Edge505.coincident
#print axioms Edge505.triangle
#print axioms Edge505.isolated
