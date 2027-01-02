import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Basic.Real.Basic

namespace Inside554
noncomputable section

/-- One coincidence bin. p and q are route-exclusive marker masses.
    r is twice the rejected score, before input normalization. -/
structure Cell where
  p : ℝ
  q : ℝ
  r : ℝ → ℝ → ℝ

def rate (onlyA onlyB both neither : Cell) :=
  (onlyA.r 1 1 + onlyB.r 1 1 + both.r 1 1 + neither.r 1 1) / 4

def score (onlyA onlyB both : Cell) :=
  (onlyA.p + both.p) + (onlyB.q + both.q)
    - 3 * ((onlyA.q + both.q) + (onlyB.p + both.p))

/-- Two one-sided contrasts with errors on the same unnormalized scale. -/
theorem finite (a b c d : Cell) (ea eb : ℝ)
    (ha : 2*a.p - 6*a.q ≤ 3*a.r 1 1 - a.r 1 3 + ea)
    (hb : 2*b.q - 6*b.p ≤ 3*b.r 1 1 - b.r 3 1 + eb)
    (hpa : 0 ≤ a.r 1 3) (hpb : 0 ≤ b.r 3 1)
    (hpc : 0 ≤ c.r 1 1) (hpd : 0 ≤ d.r 1 1)
    (hc : 0 ≤ c.p + c.q) :
    2 * score a b c ≤ 12 * rate a b c d + ea + eb := by
  unfold score rate
  linarith only [ha, hb, hpa, hpb, hpc, hpd, hc]

def Quad (a : Cell) : Prop :=
  ∃ k : ℝ, ∀ x y : ℝ, 0 ≤ x → 0 ≤ y →
    a.r x y = a.p*x^2 + a.q*y^2 - 2*k*x*y

theorem contrasts (a : Cell) (h : Quad a) :
    3*a.r 1 1 - a.r 1 3 = 2*a.p - 6*a.q ∧
    3*a.r 1 1 - a.r 3 1 = 2*a.q - 6*a.p := by
  obtain ⟨k, h⟩ := h
  rw [h 1 1 (by norm_num) (by norm_num), h 1 3 (by norm_num) (by norm_num),
    h 3 1 (by norm_num) (by norm_num)]
  constructor <;> ring

/-- Only the four prescribed marginals are required. No independence hypothesis. -/
theorem eighth (a b c d : Cell) (ha : Quad a) (hb : Quad b)
    (hpa : 0 ≤ a.r 1 3) (hpb : 0 ≤ b.r 3 1)
    (hpc : 0 ≤ c.r 1 1) (hpd : 0 ≤ d.r 1 1) (hc : 0 ≤ c.p + c.q)
    (ap : a.p + c.p = 9/16) (aq : a.q + c.q = 1/16)
    (bp : b.p + c.p = 1/16) (bq : b.q + c.q = 9/16) :
    1/8 ≤ rate a b c d := by
  have e := finite a b c d 0 0
    (by rw [(contrasts a ha).1, add_zero])
    (by rw [(contrasts b hb).2, add_zero]) hpa hpb hpc hpd hc
  unfold score at e
  linarith only [e, ap, aq, bp, bq]

def exampleCell (i j : ℝ) : Cell := ⟨i^2/16, j^2/16, fun x y => (i*x-j*y)^2/16⟩

theorem example_valid (i j : ℝ) :
    Quad (exampleCell i j) ∧ ∀ x y : ℝ, 0 ≤ (exampleCell i j).r x y ∧
    (exampleCell i j).r x y ≤ 2*((exampleCell i j).p*x^2+(exampleCell i j).q*y^2) := by
  constructor
  · refine ⟨i*j/16, ?_⟩
    intro x y _ _
    simp only [exampleCell]
    ring
  · intro x y
    simp only [exampleCell]
    constructor
    · nlinarith only [sq_nonneg (i*x-j*y)]
    · nlinarith only [sq_nonneg (i*x+j*y)]

theorem sharp :
    let a := exampleCell 3 1
    let b := exampleCell 1 3
    let c := exampleCell 0 0
    let d := (⟨6/16, 6/16, fun x y => 6*(x-y)^2/16⟩ : Cell)
    a.p+c.p = 9/16 ∧ a.q+c.q = 1/16 ∧ b.p+c.p = 1/16 ∧ b.q+c.q = 9/16 ∧
    a.p+b.p+c.p+d.p = 1 ∧ a.q+b.q+c.q+d.q = 1 ∧ rate a b c d = 1/8 := by
  norm_num [exampleCell, rate]

/-- Exact slack. Even a retained record of the overlap matters. -/
theorem balance (a b c d : Cell) (ha : Quad a) (hb : Quad b) :
    12 * rate a b c d - 2 * score a b c =
    a.r 1 3 + b.r 3 1 + 3*c.r 1 1 + 3*d.r 1 1 + 4*(c.p+c.q) := by
  unfold rate score
  linarith only [(contrasts a ha).1, (contrasts b hb).2]

/-- A strict correction if both distinguished marker events coincide. -/
theorem retained (a b c d : Cell) (ha : Quad a) (hb : Quad b)
    (hpa : 0 ≤ a.r 1 3) (hpb : 0 ≤ b.r 3 1)
    (hpc : 0 ≤ c.r 1 1) (hpd : 0 ≤ d.r 1 1)
    (margins : score a b c = 3/4) :
    1/8 + (c.p+c.q)/3 ≤ rate a b c d := by
  linarith only [balance a b c d ha hb, margins, hpa, hpb, hpc, hpd]

theorem middle_valid :
    let d := (⟨6/16, 6/16, fun x y => 6*(x-y)^2/16⟩ : Cell)
    Quad d ∧ ∀ x y : ℝ, 0 ≤ d.r x y ∧
      d.r x y ≤ 2*(d.p*x^2+d.q*y^2) := by
  constructor
  · refine ⟨6/16, ?_⟩
    intro x y _ _
    ring
  · intro x y
    constructor
    · nlinarith only [sq_nonneg (x-y)]
    · nlinarith only [sq_nonneg (x+y)]

/-! What can break when only marginal scores are quadratic?
    All rejection entries in this section use units of 1/32. -/
namespace Marginal

def a (x y : ℝ) := (3*x-y)^2

def b (x y : ℝ) := (x-3*y)^2

def t (k x y : ℝ) := 16*(x^2+y^2) - 2*(3+k)*x*y

def overlap (x y : ℝ) := min (a x y) (b x y)

def Valid (x y u v w z : ℝ) : Prop :=
  (0 ≤ u ∧ u ≤ 16*x^2) ∧ (0 ≤ v ∧ v ≤ 2*(x^2+y^2)) ∧
  (0 ≤ w ∧ w ≤ 14*(x^2+y^2)) ∧ (0 ≤ z ∧ z ≤ 16*y^2)

theorem half (x y k : ℝ) (hy : 0 ≤ y) (hxy : y ≤ x)
    (hk : 0 ≤ k) (hk2 : k^2 ≤ 105) :
    Valid x y (a x y - b x y) (b x y) (t k x y - a x y) 0 := by
  unfold Valid a b t
  have hx := hy.trans hxy
  have h1 := mul_nonneg (sub_nonneg.mpr hxy) (show 0 ≤ x + y by linarith)
  have h2 := mul_nonneg (sub_nonneg.mpr hxy) (show 0 ≤ x + 7*y by linarith)
  have h3 := mul_nonneg (sub_nonneg.mpr hk2) (sq_nonneg y)
  have h4 := mul_nonneg (mul_nonneg hk hx) hy
  refine ⟨⟨?_, ?_⟩, ⟨sq_nonneg _, ?_⟩, ⟨?_, ?_⟩, ⟨le_rfl, ?_⟩⟩
  · nlinarith only [h1]
  · nlinarith only [sq_nonneg x, sq_nonneg y]
  · nlinarith only [h2]
  · nlinarith only [h3, sq_nonneg (7*x-k*y)]
  · nlinarith only [h1, h4, sq_nonneg x]
  · nlinarith only [sq_nonneg y]

theorem lossless (x y k : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hk : 0 ≤ k) (hk2 : k^2 ≤ 105) :
    let v := overlap x y
    Valid x y (a x y - v) v (t k x y - a x y - b x y + v) (b x y - v) := by
  dsimp only [overlap]
  rcases le_total y x with h|h
  · have he : b x y ≤ a x y := by
      unfold a b
      nlinarith only [mul_nonneg (sub_nonneg.mpr h) (add_nonneg hx hy)]
    rw [min_eq_right he, sub_self, sub_add_cancel]
    exact half x y k hy h hk hk2
  · have he : a x y ≤ b x y := by
      unfold a b
      nlinarith only [mul_nonneg (sub_nonneg.mpr h) (add_nonneg hx hy)]
    rw [min_eq_left he, sub_self]
    have hs := half y x k hx h hk hk2
    rw [show a y x = b x y by unfold a b; ring,
        show b y x = a x y by unfold a b; ring,
        show t k y x = t k x y by unfold t; ring] at hs
    rw [show t k x y - a x y - b x y + a x y = t k x y - b x y by ring]
    unfold Valid at hs ⊢
    rw [add_comm (y^2) (x^2)] at hs
    exact ⟨hs.2.2.2, hs.2.1, hs.2.2.1, hs.1⟩

theorem marginals (x y k v : ℝ) :
    let u := a x y - v
    let w := t k x y - a x y - b x y + v
    let z := b x y - v
    u+v = a x y ∧ v+z = b x y ∧ w+z = 7*x^2+15*y^2-2*k*x*y ∧
    u+w = 15*x^2+7*y^2-2*k*x*y ∧ u+v+w+z = t k x y := by
  dsimp only [a,b,t]
  refine ⟨?_, ?_, ?_, ?_, ?_⟩ <;> ring

theorem counter :
    t 10 1 1 / 64 = 3/32 ∧ t 10 1 1 / 64 < 1/8 ∧
    (∀ x y : ℝ, 0 ≤ x → 0 ≤ y →
      let v := overlap x y
      Valid x y (a x y - v) v (t 10 x y - a x y - b x y + v) (b x y - v)) := by
  refine ⟨?_, ?_, fun x y hx hy => lossless x y 10 hx hy (by norm_num) (by norm_num)⟩ <;>
    norm_num [t]

#print axioms half
#print axioms lossless
#print axioms marginals
#print axioms counter
end Marginal

/-- One extra statistic can determine all four joint readings. -/
def mix (w x y z : ℝ) := y + z - w - x

theorem recover (w x y z a b c d : ℝ) :
    w*a+x*b+y*c+z*d =
    z*(a+b+c+d)+(w-z)*(a+c)+(x-z)*(b+c)+mix w x y z*c := by
  unfold mix
  ring

theorem complete (w x y z a b c d i j k l : ℝ)
    (h : mix w x y z ≠ 0) (ht : a+b+c+d = i+j+k+l)
    (ha : a+c = i+k) (hb : b+c = j+k)
    (hs : w*a+x*b+y*c+z*d = w*i+x*j+y*k+z*l) :
    a=i ∧ b=j ∧ c=k ∧ d=l := by
  rw [recover w x y z a b c d, recover w x y z i j k l, ht, ha, hb] at hs
  have hc := mul_left_cancel₀ h (add_left_cancel hs)
  refine ⟨?_, ?_, hc, ?_⟩ <;> linarith only [ha, hb, ht, hc]

/-- Same unit total and half marginals, all mass on opposite pairs of cells. -/
theorem blind (w x y z : ℝ) (h : mix w x y z = 0) :
    w*(1/2)+x*(1/2)+y*0+z*0 = w*0+x*0+y*(1/2)+z*(1/2) := by
  unfold mix at h
  linarith only [h]

theorem parity (a b c : ℝ) :
    mix 1 1 0 0 = -2 ∧
    2*a = (a+b)+(a+c)-(b+c) ∧ 2*b = (a+b)+(b+c)-(a+c) := by
  unfold mix
  refine ⟨?_, ?_, ?_⟩ <;> ring

#print axioms recover
#print axioms complete
#print axioms blind
#print axioms parity

#print axioms balance
#print axioms retained
#print axioms middle_valid
#print axioms finite
#print axioms contrasts
#print axioms eighth
#print axioms example_valid
#print axioms sharp
end
end Inside554
