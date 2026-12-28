import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp

namespace Pair330
noncomputable section

/-- Arguments are in lexicographic order 00, 01, 10, 11. -/
def diff (x y z w : ℝ) := w + x - z - y

theorem unchanged (x y z w f₀ f₁ g₀ g₁ : ℝ) :
    diff (x+f₀+g₀) (y+f₀+g₁) (z+f₁+g₀) (w+f₁+g₁) = diff x y z w := by
  unfold diff
  ring

theorem separable (x y z w : ℝ) :
    diff x y z w = 0 ↔ ∃ f₀ f₁ g₀ g₁ : ℝ,
      x=f₀+g₀ ∧ y=f₀+g₁ ∧ z=f₁+g₀ ∧ w=f₁+g₁ := by
  unfold diff
  constructor
  · intro h
    exact ⟨0,z-x,x,y,by ring,by ring,by ring,by linarith⟩
  · rintro ⟨f₀,f₁,g₀,g₁,rfl,rfl,rfl,rfl⟩
    ring

theorem robust_diff (x y z w a b c d e : ℝ)
    (h₀ : |x-a| ≤ e) (h₁ : |y-b| ≤ e) (h₂ : |z-c| ≤ e) (h₃ : |w-d| ≤ e) :
    |diff x y z w - diff a b c d| ≤ 4*e := by
  unfold diff
  rw [abs_le] at *
  constructor <;> linarith

def fits (x y z w f₀ f₁ g₀ g₁ e : ℝ) : Prop :=
  |x-(f₀+g₀)| ≤ e ∧ |y-(f₀+g₁)| ≤ e ∧ |z-(f₁+g₀)| ≤ e ∧ |w-(f₁+g₁)| ≤ e

theorem lower (x y z w f₀ f₁ g₀ g₁ e : ℝ)
    (h : fits x y z w f₀ f₁ g₀ g₁ e) : |diff x y z w|/4 ≤ e := by
  obtain ⟨a,b,c,d⟩ := h
  have h' := robust_diff _ _ _ _ _ _ _ _ e a b c d
  rw [(separable _ _ _ _).mpr ⟨f₀,f₁,g₀,g₁,rfl,rfl,rfl,rfl⟩, sub_zero] at h'
  linarith

theorem checkerboard (x y z w : ℝ) :
    ∃ f₀ f₁ g₀ g₁ : ℝ, let t := diff x y z w / 4
      x-(f₀+g₀) = t ∧ y-(f₀+g₁) = -t ∧ z-(f₁+g₀) = -t ∧ w-(f₁+g₁) = t := by
  let t := diff x y z w / 4
  refine ⟨0,z+t-(x-t),x-t,y+t,?_⟩
  dsimp only [t,diff]
  constructor
  · ring
  constructor
  · ring
  constructor <;> ring

theorem minimax (x y z w e : ℝ) :
    (∃ f₀ f₁ g₀ g₁, fits x y z w f₀ f₁ g₀ g₁ e) ↔ |diff x y z w|/4 ≤ e := by
  constructor
  · rintro ⟨f₀,f₁,g₀,g₁,h⟩
    exact lower _ _ _ _ _ _ _ _ _ h
  · intro h
    obtain ⟨f₀,f₁,g₀,g₁,a,b,c,d⟩ := checkerboard x y z w
    refine ⟨f₀,f₁,g₀,g₁,?_⟩
    unfold fits
    rw [a,b,c,d,abs_neg,abs_div,abs_of_pos (by norm_num : (0:ℝ)<4)]
    exact ⟨h,h,h,h⟩

/-- The factors below multiply to the squared overlap. -/
theorem product_bound (x y s r : ℝ) (hr : r ≤ 1)
    (hx : 1-r ≤ x) (hy : 1-r ≤ y) (product : s^2=x*y) :
    1-2*r ≤ s^2 := by
  have hn : 0 ≤ 1-r := by linarith
  have h := mul_le_mul hx hy hn (hn.trans hx)
  nlinarith [sq_nonneg r]

theorem overlap (x y s r : ℝ) (hr : r ≤ 1/20) (hs : 0 ≤ s)
    (hx : 1-r ≤ x) (hy : 1-r ≤ y) (product : s^2=x*y) :
    95/100 ≤ s := by
  have h1 : 95/100 ≤ x := by linarith
  have h2 : 95/100 ≤ y := by linarith
  have h := mul_le_mul h1 h2 (by norm_num) (by linarith)
  nlinarith

/-- If one is given amplitude bounds instead, a distinct threshold is needed. -/
theorem amplitude_product (x y s r : ℝ) (hr : r ≤ 1/40)
    (hx : 1-r ≤ x) (hy : 1-r ≤ y) (product : s=x*y) :
    95/100 ≤ s := by
  have hn : 0 ≤ 1-r := by linarith
  have h := mul_le_mul hx hy hn (hn.trans hx)
  nlinarith [sq_nonneg r]

theorem transfer_ceiling (d p g : ℝ) (hd : 0 < d) (bound : d^2*p ≤ (2*g)^2) :
    p ≤ 4*g^2/d^2 := by
  rw [le_div_iff₀ (by positivity)]
  linarith

theorem detuned (d p g : ℝ) (hd : 0 < d) (hg : 0 ≤ g) (large : 20*g ≤ d)
    (bound : d^2*p ≤ (2*g)^2) : p ≤ 1/100 := by
  apply (transfer_ceiling d p g hd bound).trans
  rw [div_le_iff₀ (by positivity)]
  have h := (sq_le_sq₀ (by positivity : 0 ≤ 20*g) hd.le).mpr large
  linarith

theorem chord (s : ℝ) (hs : 0 ≤ s) (h1 : s ≤ 1) :
    s ≤ Real.sin (Real.pi*s/2) := by
  rw [show Real.pi*s/2 = Real.pi/2*s by ring]
  exact Real.le_sin_mul hs h1

theorem allowance (m g : ℝ) (hm : 0 < m) (hg : 0 ≤ g) (small : g ≤ m/100) :
    Real.pi*g/m ≤ 4/100 := by
  rw [div_le_iff₀ hm]
  linarith [mul_le_mul_of_nonneg_right Real.pi_lt_four.le hg]

theorem null_amplitude (s g m a : ℝ) (hs : 95/100 ≤ s) (h1 : s ≤ 1)
    (hm : 0 < m) (hg : 0 ≤ g) (small : g ≤ m/100)
    (model : Real.sin (Real.pi*s/2) - Real.pi*g/m ≤ a) :
    91/100 ≤ a := by
  linarith [chord s (by linarith) h1, allowance m g hm hg small]

theorem null_probability (s g m a p : ℝ) (hs : 95/100 ≤ s) (h1 : s ≤ 1)
    (hm : 0 < m) (hg : 0 ≤ g) (small : g ≤ m/100)
    (model : Real.sin (Real.pi*s/2) - Real.pi*g/m ≤ a) (prob : a^2 ≤ p) :
    8281/10000 ≤ p := by
  have h := null_amplitude s g m a hs h1 hm hg small model
  nlinarith

theorem contrast (p q : ℝ) (hp : 8281/10000 ≤ p) (hq : q ≤ 1/100) :
    8181/10000 ≤ p-q := by linarith

#print axioms unchanged
#print axioms separable
#print axioms robust_diff
#print axioms lower
#print axioms checkerboard
#print axioms minimax
#print axioms product_bound
#print axioms overlap
#print axioms amplitude_product
#print axioms transfer_ceiling
#print axioms detuned
#print axioms chord
#print axioms allowance
#print axioms null_amplitude
#print axioms null_probability
#print axioms contrast

end
end Pair330
