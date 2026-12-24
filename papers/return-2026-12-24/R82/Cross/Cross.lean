import Mathlib.Analysis.SpecialFunctions.Gamma.Beta
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace Cross
noncomputable section
open Complex
open scoped ComplexConjugate

-- false = +, true = -. Entries indexed as (output i,j, input k,l).
def entries (a b : ℂ) (i j k l : Bool) : ℂ :=
  (if i = k ∧ j = l then a else 0) + (if i = l ∧ j = k then b else 0)

def eps (i j : Bool) : ℂ :=
  if i = j then 0 else if i then -1 else 1

-- C has one nonzero entry per row and column. The transpose swaps first-leg indices.
def turn (A : Bool → Bool → Bool → Bool → ℂ) (i j k l : Bool) : ℂ :=
  eps i (!i) * A (!k) j (!i) l * eps (!k) k

theorem turn_entries (a b : ℂ) : turn (entries a b) = entries (-a-b) b := by
  funext i j k l
  cases i <;> cases j <;> cases k <;> cases l <;> simp [turn, entries, eps] <;> ring

-- One regular crossed pair with nonzero exchange suffices.
theorem fixes_scale {u v a b c d : ℂ} {g : ℝ}
    (hv : u + v = I * Real.pi)
    (hu : I * g * a + u * b = 0)
    (hw : I * g * c + v * d = 0)
    (h : turn (entries a b) = entries c d) (hb : b ≠ 0) : g = Real.pi := by
  rw [turn_entries] at h
  have hc := congrFun (congrFun (congrFun (congrFun h false) true) false) true
  have hd := congrFun (congrFun (congrFun (congrFun h false) true) true) false
  simp [entries] at hc hd
  rw [← hc, ← hd] at hw
  have he : I * ((g : ℂ) - Real.pi) * b = 0 := by
    linear_combination b * hv - hu - hw
  exact ofReal_injective (sub_eq_zero.mp
    ((mul_eq_zero.mp ((mul_eq_zero.mp he).resolve_right hb)).resolve_left I_ne_zero))

def num (z : ℂ) := Gamma (1/2 + z) * Gamma (1 - z)
def scalar (z : ℂ) := -num z / num (-z)

theorem num_ne {z : ℂ} (lo : -(1/2) < z.re) (hi : z.re < 1) : num z ≠ 0 := by
  unfold num
  apply mul_ne_zero <;> apply Gamma_ne_zero_of_re_pos <;> simp <;> linarith

theorem scalar_unit (z : ℂ) (lo : -(1/2) < z.re) (hi : z.re < 1/2) :
    scalar z * scalar (-z) = 1 := by
  have hz := num_ne lo (show z.re < 1 by linarith)
  have hn : num (-z) ≠ 0 := num_ne (by simp; linarith) (by simp; linarith)
  simp only [scalar, neg_neg]
  field_simp

theorem scalar_star (z : ℂ) : scalar (conj z) = conj (scalar z) := by
  simp [scalar, num, ← Gamma_conj, map_ofNat]

theorem scalar_cross {z w : ℂ} (hw : z + w = 1/2) (hz : 0 < z.re) (hp : 0 < w.re) :
    w * scalar w = z * scalar z := by
  have hs : z.re + w.re = 1/2 := by
    simpa using congrArg Complex.re hw
  have h1 : num (-z) ≠ 0 := num_ne (by simp; linarith) (by simp; linarith)
  have h2 : num (-w) ≠ 0 := num_ne (by simp; linarith) (by simp; linarith)
  have h3 : num w = num z := by
    unfold num
    rw [show (1:ℂ)/2 + w = 1-z by linear_combination hw,
        show (1:ℂ) - w = 1/2+z by linear_combination -hw, mul_comm]
  have h4 : w * num (-z) = z * num (-w) := by
    unfold num
    rw [show (1:ℂ)/2 + -z = w by linear_combination -hw,
        show (1:ℂ)/2 + -w = z by linear_combination -hw,
        show (1:ℂ) - -z = z+1 by ring, show (1:ℂ) - -w = w+1 by ring,
        Gamma_add_one _ (show z ≠ 0 by intro h; simp [h] at hz),
        Gamma_add_one _ (show w ≠ 0 by intro h; simp [h] at hp)]
    ring
  rw [scalar, scalar, h3]
  field_simp
  linear_combination -num z * h4

def block (x s : ℂ) : ℂ := (x - I*s)/(x + I*s)

theorem block_unit {x s : ℂ} (hm : x - I*s ≠ 0) (hp : x + I*s ≠ 0) :
    block x s * block (-x) s = 1 := by
  unfold block
  rw [show -x - I*s = -(x+I*s) by ring, show -x + I*s = -(x-I*s) by ring]
  field_simp

theorem no_pole {x : ℂ} {s : ℝ} (hx : 0 < x.im) (hs : 0 < s) : x + I*s ≠ 0 := by
  intro h
  have hi := congrArg Complex.im h
  simp at hi
  linarith

theorem same_value : block 1 (1/2) ^ 2 = block 1 (1/4) * block 1 (13/16) := by
  apply Complex.ext <;>
    norm_num [block, pow_two, Complex.div_re, Complex.div_im, Complex.normSq_apply]

-- y is the square of sinh u, not the rapidity.
def slope (s y : ℝ) := 2*s/(y + s^2)
def gap (y : ℝ) := 2*slope (1/2) y - (slope (1/4) y + slope (13/16) y)

theorem gap_one : gap 1 = 64/425 := by norm_num [gap, slope]

theorem band {y : ℝ} (lo : 1/4 ≤ y) (hi : y ≤ 3) : 0 < gap y := by
  have hy : 0 < y := by linarith
  have hq : 0 < -64*y^2 + 247*y - 13 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr lo) (sub_nonneg.mpr hi)]
  have he : gap y = 32 * (-64*y^2 + 247*y - 13) /
      ((4*y + 1)*(16*y + 1)*(256*y + 169)) := by
    unfold gap slope
    field_simp
    ring
  rw [he]
  positivity

def atom (x : ℂ) (r c : ℝ) : ℂ := (c : ℂ) / (r - x)

theorem upper_atom {x : ℂ} {c : ℝ} (r : ℝ) (hx : 0 < x.im) (hc : 0 < c) :
    0 < (atom x r c).im := by
  have hn : (r:ℂ) - x ≠ 0 := by
    intro h
    have hi := congrArg Complex.im h
    simp at hi
    linarith
  have hd := Complex.normSq_pos.mpr hn
  have he : (atom x r c).im = c * x.im / Complex.normSq (r-x) := by
    simp [atom, Complex.div_im]
    ring
  rw [he]
  exact div_pos (mul_pos hc hx) hd

def pick {J : Type*} [Fintype J] (x : ℂ) (a b : ℝ) (r c : J → ℝ) : ℂ :=
  a*x + atom x 0 b + ∑ j, (atom x (r j) (c j) + atom x (-(r j)) (c j))

theorem upper_pick {J : Type*} [Fintype J] {x : ℂ} {a b : ℝ} (r c : J → ℝ)
    (hx : 0 < x.im) (ha : 0 < a) (hb : 0 < b) (hc : ∀ j, 0 < c j) :
    0 < (pick x a b r c).im := by
  unfold pick
  rw [add_im, add_im, Complex.im_sum]
  apply add_pos_of_pos_of_nonneg
  · exact add_pos (by simpa using mul_pos ha hx) (upper_atom 0 hx hb)
  · apply Finset.sum_nonneg
    intro j _
    rw [add_im]
    exact (add_pos (upper_atom _ hx (hc j)) (upper_atom _ hx (hc j))).le

-- h is displacement from a node. The other terms are collected in the regular part f.
def localFactor (c : ℂ) (f : ℂ → ℂ) (h : ℂ) : ℂ :=
  (-c + h * (f h - I)) / (-c + h * (f h + I))

theorem node_value {c : ℂ} (hc : c ≠ 0) (f : ℂ → ℂ) : localFactor c f 0 = 1 := by
  simp [localFactor, hc]

theorem node_derivative {c d : ℂ} {f : ℂ → ℂ} (hc : c ≠ 0) (hf : HasDerivAt f d 0) :
    HasDerivAt (localFactor c f) (2 * I / c) 0 := by
  have hn := ((hasDerivAt_id' (0:ℂ)).mul (hf.sub_const I)).const_add (-c)
  have hd := ((hasDerivAt_id' (0:ℂ)).mul (hf.add_const I)).const_add (-c)
  have hm := hn.div hd (by simp [hc])
  unfold localFactor
  convert hm using 1
  simp
  field_simp
  ring

theorem local_factor_eq {h : ℂ} (hh : h ≠ 0) (c : ℂ) (f : ℂ → ℂ) :
    localFactor c f h = block (-c / h + f h) 1 := by
  unfold localFactor block
  rw [mul_one]
  conv_rhs => rw [← mul_div_mul_left _ _ hh]
  congr 1 <;> field_simp <;> ring

theorem pick_odd {J : Type*} [Fintype J] (x : ℂ) (a b : ℝ) (r c : J → ℝ) :
    pick (-x) a b r c = -pick x a b r c := by
  unfold pick
  rw [neg_add, neg_add, ← Finset.sum_neg_distrib]
  congr 1
  · simp [atom, div_neg]
  · apply Finset.sum_congr rfl
    intro j _
    unfold atom
    rw [ofReal_neg, show (r j:ℂ) - -x = -(-(r j:ℂ) - x) by ring,
        show -(r j:ℂ) - -x = -((r j:ℂ) - x) by ring]
    rw [div_neg, div_neg, neg_add, add_comm]

-- z=u/(2*pi*i), w=1/2-z. These are the two normalized amplitudes.
def scattering (z : ℂ) :=
  entries (scalar z * z / (z-1/2)) (scalar z * (-(1/2)) / (z-1/2))

theorem scattering_cross {z w : ℂ} (hw : z + w = 1/2) (hz : 0 < z.re) (hp : 0 < w.re) :
    turn (scattering z) = scattering w := by
  have hn : z ≠ 0 := by intro h; simp [h] at hz
  have hm : w ≠ 0 := by intro h; simp [h] at hp
  have hs := scalar_cross hw hz hp
  unfold scattering
  rw [turn_entries, show z - 1/2 = -w by linear_combination hw,
    show w - 1/2 = -z by linear_combination hw]
  congr 1
  · field_simp
    linear_combination 2 * z * scalar z * hw + 2 * w * hs
  · field_simp
    linear_combination -hs

theorem strict_block {x : ℂ} (hx : 0 < x.im) :
    Complex.normSq (x-I) < Complex.normSq (x+I) := by
  simp [Complex.normSq_apply]
  linarith

theorem finite_contraction {J : Type*} [Fintype J] {x : ℂ} {a b : ℝ} (r c : J → ℝ)
    (hx : 0 < x.im) (ha : 0 < a) (hb : 0 < b) (hc : ∀ j, 0 < c j) :
    Complex.normSq (block (pick x a b r c) 1) < 1 := by
  have h := upper_pick r c hx ha hb hc
  have hp := strict_block h
  unfold block
  rw [mul_one, map_div₀]
  exact (div_lt_one (lt_of_le_of_lt (Complex.normSq_nonneg _) hp)).mpr hp

def relative (u : ℂ) := (u + I * Real.pi)/(u - I * Real.pi)

-- The common scalar cancels from the singlet/triplet ratio.
theorem relative_derivative (u : ℝ) :
    HasDerivAt relative
      (relative u * (-2 * I * Real.pi) / ((u : ℂ)^2 + (Real.pi : ℂ)^2)) (u : ℂ) := by
  have hm : (u:ℂ) - I * Real.pi ≠ 0 := by
    intro h
    have hi := congrArg Complex.im h
    simp at hi
  have hp : (u:ℂ) + I * Real.pi ≠ 0 := by
    intro h
    have hi := congrArg Complex.im h
    simp at hi
  have he : (u : ℂ)^2 + (Real.pi : ℂ)^2 =
      ((u:ℂ) + I * Real.pi) * ((u:ℂ) - I * Real.pi) := by
    rw [← sq_sub_sq, mul_pow, I_sq]
    ring
  have hd := ((hasDerivAt_id' (u:ℂ)).add_const (I * Real.pi)).div
    ((hasDerivAt_id' (u:ℂ)).sub_const (I * Real.pi)) hm
  unfold relative
  rw [he]
  convert hd using 1
  field_simp
  ring

end
end Cross

#print axioms Cross.turn_entries
#print axioms Cross.fixes_scale
#print axioms Cross.num_ne
#print axioms Cross.scalar_unit
#print axioms Cross.scalar_star
#print axioms Cross.scalar_cross
#print axioms Cross.block_unit
#print axioms Cross.no_pole
#print axioms Cross.same_value
#print axioms Cross.gap_one
#print axioms Cross.band
#print axioms Cross.upper_atom
#print axioms Cross.upper_pick
#print axioms Cross.node_value
#print axioms Cross.node_derivative
#print axioms Cross.local_factor_eq
#print axioms Cross.pick_odd
#print axioms Cross.scattering_cross
#print axioms Cross.strict_block
#print axioms Cross.finite_contraction
#print axioms Cross.relative_derivative
