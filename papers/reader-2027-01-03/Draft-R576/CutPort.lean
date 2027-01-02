import Mathlib

/-!
Algebra of the paired equilibrium-port experiment in Sixth.md.
The cell census and the physical sampling rule are inputs.
-/
noncomputable section
namespace CutPort

def readout (left right odds : ℝ) : ℝ :=
  (left + odds * right) / (1 + odds)

def slope (a b c d : ℝ) : ℝ := a + 8*b + 15*c + 8*d
def offset (b c d : ℝ) : ℝ := -20*b - 45*c - 24*d
def score (a b c d sites edges : ℝ) : ℝ :=
  a*edges + 2*b*(4*edges - 10*sites) +
  3*c*(5*edges - 15*sites) + 4*d*(2*edges - 6*sites)

theorem score_eq (a b c d sites edges : ℝ) :
    score a b c d sites edges =
    slope a b c d * edges + offset b c d * sites := by
  unfold score slope offset
  ring

theorem readout_eq {l r p q : ℝ} (h : l ≠ r) (hp : 0 < p) (hq : 0 < q) :
    readout l r p = readout l r q ↔ p = q := by
  constructor
  · intro e
    unfold readout at e
    have g := (div_eq_div_iff (by linarith : 1+p ≠ 0) (by linarith : 1+q ≠ 0)).mp e
    have f : (l-r)*(p-q) = 0 := by nlinarith
    exact sub_eq_zero.mp ((mul_eq_zero.mp f).resolve_left (sub_ne_zero.mpr h))
  · rintro rfl
    rfl

theorem dilation_eq {l r p u : ℝ} (h : l ≠ r) (hp : 0 < p) (hu : u ≠ 0)
    (x : ℝ) :
    readout l r (p * Real.exp (u*x)) = readout l r p ↔ x = 0 := by
  rw [readout_eq h (mul_pos hp (Real.exp_pos _)) hp]
  constructor
  · intro e
    have ht : Real.exp (u*x) = Real.exp 0 :=
      mul_left_cancel₀ hp.ne' (by rw [e,Real.exp_zero,mul_one])
    exact (mul_eq_zero.mp (Real.exp_injective ht)).resolve_left hu
  · rintro rfl
    rw [mul_zero,Real.exp_zero,mul_one]

theorem two_cuts (a b c d : ℝ) {p q u v : ℝ}
    (hp : 0 < p) (hq : 0 < q) (hu : u ≠ 0) (hv : v ≠ 0) :
    (readout (1/144) (1/162) (p * Real.exp (u*score a b c d 18 270)) =
     readout (1/144) (1/162) p ∧
     readout (1/81) (1/162) (q * Real.exp (v*score a b c d 81 1863)) =
     readout (1/81) (1/162) q) ↔
    ∀ sites edges : ℝ, score a b c d sites edges = 0 := by
  rw [dilation_eq (by norm_num : (1:ℝ)/144 ≠ 1/162) hp hu,
      dilation_eq (by norm_num : (1:ℝ)/81 ≠ 1/162) hq hv]
  constructor
  · rintro ⟨x,y⟩ sites edges
    rw [score_eq] at x y ⊢
    have hl : slope a b c d = 0 := by linarith
    have hm : offset b c d = 0 := by linarith
    rw [hl,hm,zero_mul,zero_mul,zero_add]
  · intro h
    exact ⟨h 18 270, h 81 1863⟩

theorem remaining_family (a b c d : ℝ) :
    (∀ sites edges : ℝ, score a b c d sites edges = 0) ↔
    (a = -4*b/3 ∧ d = -5*b/6 - 15*c/8) := by
  constructor
  · intro h
    have x := h 0 1
    have y := h 1 0
    unfold score at x y
    constructor <;> linarith
  · rintro ⟨rfl,rfl⟩ s e
    unfold score
    ring

theorem prices {n g n' g' : ℝ}
    (h : n + 15*g = n' + 15*g')
    (k : 81*(n + 23*g) = 81*(n' + 23*g')) :
    n = n' ∧ g = g' := by
  constructor <;> linarith

end CutPort
#print axioms CutPort.score_eq
#print axioms CutPort.readout_eq
#print axioms CutPort.dilation_eq
#print axioms CutPort.two_cuts
#print axioms CutPort.remaining_family
#print axioms CutPort.prices
