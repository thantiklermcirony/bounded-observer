import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Composition
noncomputable section

def response (f : ℤ → ℝ) (n : ℕ) : ℝ :=
  ((f n - f 0) + n * (f (-1) - f 0)) / ((n:ℝ) * ((n:ℝ)+1))

def base (f : ℤ → ℝ) : ℝ := (f 1 + f (-1))/2 - f 0
def tilt (f : ℤ → ℝ) : ℝ := (f 1 - f (-1))/2
def reverse (f : ℤ → ℝ) (i : ℤ) := f (-i)

def order (x g : ℝ) : Prop :=
  ∀ d : ℝ, 0 < d → d < 1 → (1-d)*x ≤ g ∧ g ≤ (1+d)*x

-- A skip with nonzero-arm probabilities w, n*w and residual 1-(1+n)*w.
theorem centered (n w : ℝ) :
    w*n + (n*w)*(-1) = 0 ∧ w*n^2 + (n*w)*(-1)^2 = n*(n+1)*w := by
  constructor <;> ring

theorem cost (f : ℤ → ℝ) (n : ℕ) (hn : 1 ≤ (n:ℝ)) (w : ℝ) :
    w * f n + (n*w) * f (-1) + (1-((n:ℝ)+1)*w) * f 0 - f 0 =
      n*((n:ℝ)+1)*w*response f n := by
  have h : (n:ℝ) ≠ 0 := by linarith
  have h' : (n:ℝ)+1 ≠ 0 := by linarith
  unfold response
  field_simp
  ring

theorem sharpOrder (x g : ℝ) : order x g ↔ x = g ∧ 0 ≤ g := by
  constructor
  · intro h
    have h0 := h (1/2) (by norm_num) (by norm_num)
    have hx : 0 ≤ x := by linarith [h0.1,h0.2]
    have hg : 0 ≤ g := by linarith [h0.1]
    have hd : 0 < x+g+1 := by linarith
    refine ⟨le_antisymm ?_ ?_,hg⟩
    · by_contra! q
      have he := (h ((x-g)/(x+g+1)) (div_pos (by linarith) hd)
        ((div_lt_iff₀ hd).mpr (by linarith))).1
      field_simp at he
      nlinarith [mul_pos (sub_pos.mpr q) (show 0 < g+1 by linarith)]
    · by_contra! q
      have he := (h ((g-x)/(x+g+1)) (div_pos (by linarith) hd)
        ((div_lt_iff₀ hd).mpr (by linarith))).2
      field_simp at he
      nlinarith [mul_pos (sub_pos.mpr q) (show 0 < g+1 by linarith)]
  · rintro ⟨rfl,hx⟩ d hd _
    constructor <;> nlinarith

theorem positiveRay (f : ℤ → ℝ)
    (h : ∀ n : ℕ, 0 < n → order (response f n) (base f)) (n : ℕ) :
    f n = f 0 + n * tilt f + (n:ℝ)^2 * base f := by
  by_cases h0 : n = 0
  · subst n
    simp
  have hn : 0 < n := Nat.pos_of_ne_zero h0
  have h1 : 0 < (n:ℝ) := by exact_mod_cast hn
  have he := ((sharpOrder _ _).mp (h n hn)).1
  unfold response at he
  have h2 : 0 < (n:ℝ)+1 := by linarith
  have ha := (div_eq_iff (mul_pos h1 h2).ne').mp he
  unfold base tilt
  unfold base at ha
  linarith

theorem singleLaunch (f : ℤ → ℝ)
    (hp : ∀ n : ℕ, 0 < n → order (response f n) (base f))
    (hm : ∀ n : ℕ, 0 < n → order (response (reverse f) n) (base (reverse f))) :
    0 ≤ base f ∧ ∀ i : ℤ, f i = f 0 + (i:ℝ) * tilt f + (i:ℝ)^2 * base f := by
  refine ⟨((sharpOrder _ _).mp (hp 1 (by norm_num))).2, ?_⟩
  intro i
  obtain ⟨n, rfl | rfl⟩ : ∃ n : ℕ, i = n ∨ i = -(n:ℤ) := ⟨i.natAbs,by omega⟩
  · push_cast
    exact positiveRay f hp n
  · have eq := positiveRay (reverse f) hm n
    simp only [base,tilt,reverse,neg_neg,neg_zero] at eq ⊢
    push_cast
    linarith

def change (f : ℤ → ℝ) (j : ℤ) : ℝ := (f (j+1) + f (j-1))/2 - f j

theorem sameCharge (f : ℤ → ℝ)
    (hq : ∀ i : ℤ, f i = f 0 + (i:ℝ) * tilt f + (i:ℝ)^2 * base f)
    (i : ℤ) : change f i = base f := by
  unfold change
  rw [hq (i+1), hq (i-1), hq i]
  push_cast
  ring

theorem noExcess (f : ℤ → ℝ)
    (hp : ∀ n : ℕ, 0 < n → order (response f n) (base f))
    (hm : ∀ n : ℕ, 0 < n → order (response (reverse f) n) (base (reverse f)))
    (i : ℤ) : change (change f) i = 0 := by
  have h := sameCharge f (singleLaunch f hp hm).2
  change (change f (i+1) + change f (i-1))/2 - change f i = 0
  rw [h,h,h]
  ring

theorem finiteTolerance (x g d e : ℝ) (hd : 0 < d)
    (hl : (1-d)*x ≤ g+e) (hu : g ≤ (1+d)*x+e) :
    (1-d) * |x-g| ≤ d*g + e := by
  by_cases a : g ≤ x
  · rw [abs_of_nonneg (sub_nonneg.mpr a)]
    linarith
  · rw [abs_of_neg (sub_neg.mpr (lt_of_not_ge a))]
    nlinarith

theorem binaryCost (a b k : ℝ) (h : 0 < a+b) :
    (b*(a^2+k)+a*(b^2+k))/(a+b) = a*b+k := by
  apply (div_eq_iff h.ne').mpr
  ring

theorem binaryExcess (k : ℝ) :
    ((9+k)-4*(4+k)+6*(1+k)-4*0+(1+k))/4 = k := by ring

def sepGap (x : ℝ) : ℝ :=
  2*((3/16)*(3/8)*(1-(4*x^3-3*x)) + (3/16)*(7/16)*(1-(2*x^2-1))
     + (3/8)*(7/16)*(1-x)) - (1-x^2)

theorem gapFactor (x : ℝ) :
    sepGap x = (1-x)*(36*x^2-7*x-13)/64 := by
  unfold sepGap
  ring

theorem gapCertificate (x : ℝ) (lo : 93/100 ≤ x) (hi : x ≤ 94/100) :
    1/100 < sepGap x := by
  rw [gapFactor]
  have u : 11 < 36*x^2-7*x-13 := by nlinarith
  nlinarith [mul_nonneg (show 0 ≤ 1-x-6/100 by linarith)
    (show 0 ≤ 36*x^2-7*x-13-11 by linarith)]

theorem ringDiscount (g : ℝ) :
    3/16*(2*(8-2)*(2*8+1)/(8^2-1)*g)+3/8*g+7/16*0 = 55/56*g := by
  ring

theorem violationDespiteError (g e a b : ℝ) (he : 112*e < g)
    (ha : a ≤ 55/56*g+e) (hb : g-e ≤ b) : a < b := by
  linarith

theorem adjacentPhaseBounds (t x : ℝ) (lo : 6/17 ≤ t)
    (hi : t ≤ 44/119) (hl : 1-t^2/2 ≤ x) (hu : x ≤ 1-t^2/2+t^4/24) :
    93/100 ≤ x ∧ x ≤ 94/100 := by
  have a : (6/17:ℝ)^2 ≤ t^2 := by nlinarith
  have b : t^2 ≤ (44/119:ℝ)^2 := by nlinarith
  have c : t^4 ≤ (44/119:ℝ)^4 := by nlinarith [sq_nonneg t]
  constructor <;> linarith

end
end Composition

#print axioms Composition.centered
#print axioms Composition.cost
#print axioms Composition.sharpOrder
#print axioms Composition.positiveRay
#print axioms Composition.singleLaunch
#print axioms Composition.sameCharge
#print axioms Composition.noExcess
#print axioms Composition.finiteTolerance
#print axioms Composition.binaryCost
#print axioms Composition.binaryExcess
#print axioms Composition.gapFactor
#print axioms Composition.gapCertificate
#print axioms Composition.ringDiscount
#print axioms Composition.violationDespiteError
#print axioms Composition.adjacentPhaseBounds
