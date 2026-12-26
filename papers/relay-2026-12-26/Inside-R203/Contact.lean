import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Contact
noncomputable section

-- A supporting reading on a third ray after two reciprocal dilations.
def test (r s t : ℝ) := (t-1)*r+(1/t-1)*s

theorem spread {r s t : ℝ} (ht : 1 < t)
    (nonneg : 0 ≤ test r s t) : s ≤ t*r := by
  have h : 0 < t := by linarith
  have e : t*test r s t = (t-1)*(t*r-s) := by
    unfold test
    field_simp
    ring
  have v := mul_nonneg h.le nonneg
  rw [e] at v
  linarith [nonneg_of_mul_nonneg_right v (sub_pos.mpr ht)]

theorem narrow {r s : ℝ} (hr : 0 < r)
    (ok : ∀ t : ℝ, 1 < t → 0 ≤ test r s t) : s ≤ r := by
  by_contra! hn
  let t := (s+r)/(2*r)
  have ht : 1 < t := by
    apply (lt_div_iff₀ (by linarith : 0 < 2*r)).2
    linarith
  have h := spread ht (ok _ ht)
  have eq : t*r = (s+r)/2 := by
    unfold t
    field_simp
  linarith

theorem reciprocity {r s : ℝ} (hr : 0 < r) (hs : 0 < s)
    (ok : ∀ t : ℝ, 1 < t → 0 ≤ test r s t)
    (back : ∀ t : ℝ, 1 < t → 0 ≤ test s r t) : r = s :=
  le_antisymm (narrow hs back) (narrow hr ok)

theorem tolerance {r s t ε : ℝ} (ht : 1 < t)
    (ok : -ε ≤ test r s t) (back : -ε ≤ test s r t) :
    (t^2-1)*|r-s| ≤ (t-1)^2*(r+s)+2*t*ε := by
  have h : 0 < t := by linarith
  have e : t*test r s t = (t-1)*(t*r-s) := by
    unfold test
    field_simp
    ring
  have f : t*test s r t = (t-1)*(t*s-r) := by
    unfold test
    field_simp
    ring
  have h1 := mul_le_mul_of_nonneg_left ok h.le
  have h2 := mul_le_mul_of_nonneg_left back h.le
  rw [e] at h1
  rw [f] at h2
  rcases le_total s r with hab | hab
  · rw [abs_of_nonneg (sub_nonneg.mpr hab)]
    linarith
  · rw [abs_of_nonpos (sub_nonpos.mpr hab)]
    linarith

variable {ι : Type} [DecidableEq ι]
def factor (a : ι → ι → ℝ) (o i : ι) : ℝ := if i=o then 1 else a o i / a i o

theorem symmetrize (a : ι → ι → ℝ) (o : ι)
    (pos : ∀ i j, i ≠ j → 0 < a i j)
    (testAll : ∀ i j k, i ≠ j → j ≠ k → i ≠ k → ∀ t : ℝ, 1 < t →
      0 ≤ test (a k i * a j k / a j i) (a k j * a i k / a i j) t) :
    (∀ i, 0 < factor a o i) ∧
    (∀ i j, factor a o i * a i j = factor a o j * a j i) := by
  constructor
  · intro i
    unfold factor
    split
    · exact zero_lt_one
    · next h => exact div_pos (pos _ _ (Ne.symm h)) (pos _ _ h)
  intro i j
  by_cases same : i = j
  · rw [same]
  by_cases left : i = o
  · subst i
    simp [factor, (Ne.symm same)]
    field_simp [(pos _ _ (Ne.symm same)).ne']
  by_cases right : j = o
  · subst j
    simp [factor, same]
    field_simp [(pos _ _ same).ne']
  have ei := pos _ _ left
  have ej := pos _ _ right
  have ij := pos _ _ same
  have ji := pos _ _ (Ne.symm same)
  have e := reciprocity
    (div_pos (mul_pos (pos _ _ (Ne.symm left)) ej) ji)
    (div_pos (mul_pos (pos _ _ (Ne.symm right)) ei) ij)
    (testAll _ _ _ same right left) (testAll _ _ _ (Ne.symm same) left right)
  simp [factor,left,right]
  field_simp at e ⊢
  linarith

theorem boost (x y a b t c : ℝ) (ht : t ≠ 0) :
    2*c*(t*x)*(y/t)+a*b = 2*c*x*y+a*b := by
  field_simp

theorem gramFour (a b c d e f : ℝ) :
    (a*f)^2+(b*e)^2+(c*d)^2 - 2*(a*f*b*e+a*f*c*d+b*e*c*d) =
    (a*f-b*e-c*d)^2-4*b*e*c*d := by ring

end
end Contact

#print axioms Contact.spread
#print axioms Contact.narrow
#print axioms Contact.reciprocity
#print axioms Contact.tolerance
#print axioms Contact.symmetrize
#print axioms Contact.boost
#print axioms Contact.gramFour
