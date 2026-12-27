import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NoncommRing
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open Set
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record264
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

/- Scalar and matrix steps for R264. The state preparation, operational
identifications, net covering and phase-estimation analysis are on paper. -/

variable {n : Type*} [Fintype n] [DecidableEq n]
open scoped ComplexConjugate

theorem observable_unchanged (U H : Matrix n n ℂ) (hu : Uᴴ * U = 1)
    (h : H * U = U * H) : Uᴴ * (H * U) = H := by
  rw [h,← Matrix.mul_assoc,hu,Matrix.one_mul]

theorem distant_expectation (U H ρ : Matrix n n ℂ) (hu : Uᴴ * U = 1)
    (h : H * U = U * H) : trace (H * (U * ρ * Uᴴ)) = trace (H * ρ) := by
  rw [← Matrix.mul_assoc,← Matrix.mul_assoc,Matrix.trace_mul_comm]
  simp only [Matrix.mul_assoc]
  rw [← Matrix.mul_assoc H U,← Matrix.mul_assoc Uᴴ,observable_unchanged U H hu h]

theorem reverse_control (U V : Matrix n n ℂ) (hu : Uᴴ * U = 1) :
    (V * Uᴴ) * U = V := by rw [Matrix.mul_assoc,hu,Matrix.mul_one]

theorem undo_known_change (U V : Matrix n n ℂ) (hu : Uᴴ * U = 1) (ρ : Matrix n n ℂ) :
    (V * Uᴴ) * (U * ρ * Uᴴ) * (V * Uᴴ)ᴴ = V * ρ * Vᴴ := by
  rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
  simp only [Matrix.mul_assoc]
  rw [← Matrix.mul_assoc Uᴴ U,hu,Matrix.one_mul,← Matrix.mul_assoc Uᴴ U,hu,Matrix.one_mul]

theorem turn_is_involution (P V : Matrix n n ℂ) (hp : P * P = 1) (hv : V * Vᴴ = 1)
    (hw : Vᴴ * V = 1) : (Vᴴ * P * V) * (Vᴴ * P * V) = 1 := by
  simp only [Matrix.mul_assoc]
  rw [← Matrix.mul_assoc V Vᴴ, hv, Matrix.one_mul,← Matrix.mul_assoc P P, hp, Matrix.one_mul,hw]

theorem phase_weight (z a : ℝ) (h : |a| ≤ 1) : z*a ≤ |z| := by
  have := abs_mul z a
  exact le_trans (le_abs_self _) (by rw [this]; exact mul_le_of_le_one_right (abs_nonneg _) h)

theorem sign_attains (x : ℝ) : x*(if x < 0 then -1 else 1) = |x| := by
  split
  · rw [abs_of_neg ‹_›]; ring
  · rw [abs_of_nonneg (not_lt.mp ‹_›),mul_one]

theorem sign_optimal {ι : Type*} (s : Finset ι) (x a : ι → ℝ) (h : ∀ i ∈ s, |a i| ≤ 1) :
    (∑ i ∈ s, x i * a i) ≤ ∑ i ∈ s, x i * (if x i < 0 then -1 else 1) := by
  simp_rw [sign_attains]
  exact Finset.sum_le_sum fun i hi => phase_weight (x i) (a i) (h i hi)

def lower (x y z : ℝ) := (1+x^2+y^2+z^2)/4
def upper (x y z : ℝ) := (1+x+y+z)/4

theorem bell_ceil {x y z a b c p : ℝ} (test : 4*p=1+a+b+c)
    (h : a ≤ x) (g : b ≤ y) (f : c ≤ z) : p ≤ upper x y z := by
  unfold upper
  linarith

theorem amplitudes_to_turn {x y z p : ℝ} (test : p ≤ upper x y z)
    (h : x ≤ 1) (g : y ≤ 1) : 4*p-3 ≤ z := by
  unfold upper at test
  linarith

theorem parity_turn {p q z : ℝ} (hs : p ≤ q) (h : z = q - (1-q)) :
    2*p-1 ≤ z := by linarith

theorem isometry_scale (x y z : ℝ) :
    1 + x^2 + y^2 + z^2 = 4*lower x y z := by unfold lower; ring

theorem coherent_decoder_bound {s x y z a p : ℝ} (hn : s^2 = 1+x^2+y^2+z^2)
    (amp : 2*s*a = 1+x^2+y^2+z^2) (pr : a^2 ≤ p) : lower x y z ≤ p := by
  have h : s ≠ 0 := by intro e; rw [e] at hn; nlinarith [sq_nonneg x,sq_nonneg y,sq_nonneg z]
  have he : s*(2*a-s) = 0 := by linarith
  have eq := (mul_eq_zero.mp he).resolve_left h
  unfold lower
  rw [← hn,show s = 2*a by linarith]
  nlinarith

theorem lower_below_upper (x y z : ℝ) (hx : x ∈ Icc (0:ℝ) 1)
    (hy : y ∈ Icc (0:ℝ) 1) (hz : z ∈ Icc (0:ℝ) 1) :
    lower x y z ≤ upper x y z := by
  unfold lower upper
  nlinarith [mul_nonneg hx.1 (sub_nonneg.mpr hx.2),mul_nonneg hy.1 (sub_nonneg.mpr hy.2),
             mul_nonneg hz.1 (sub_nonneg.mpr hz.2)]

theorem three_perfect (p : ℝ) (l : lower 1 1 1 ≤ p) (h : p ≤ upper 1 1 1) :
    p=1 := by norm_num [lower,upper] at *; linarith

theorem single_perfect (p : ℝ) (l : lower 0 0 1 ≤ p) (h : p ≤ upper 0 0 1) :
    p=1/2 := by norm_num [lower,upper] at *; linarith

theorem scalar_upper_square {p q : ℝ}
    (h : (p-1/4)^2 ≤ (1/4)*(1-1/4)*(4*q-1)) :
    (4*p-1)^2 ≤ 3*(4*q-1) := by linarith

theorem scalar_upper {p q : ℝ} (hq : 1/4 ≤ q)
    (h : (4*p-1)^2 ≤ 3*(4*q-1)) :
    p ≤ (1+Real.sqrt (3*(4*q-1)))/4 := by
  have g := Real.sq_sqrt (show 0 ≤ 3*(4*q-1) by linarith)
  nlinarith [Real.sqrt_nonneg (3*(4*q-1))]

theorem isotropic_sharp (p : ℝ) : (4*p-1)^2 = 3*(4*(p^2+(1-p)^2/3)-1) := by ring

theorem phase_miss_loss {l e b : ℝ} (he : 0 ≤ e) (hb : 0 ≤ b)
    (hp : b ≤ 1) (h : l^2*b ≤ e^2) : 2*l*b ≤ 2*e := by
  have h1 : l^2*b*b ≤ e^2 := le_trans (mul_le_of_le_one_right
    (mul_nonneg (sq_nonneg l) hb) hp) h
  nlinarith

theorem phase_total_loss {ι : Type*} (s : Finset ι) (l b : ι → ℝ)
    (e : ℝ) (he : 0 ≤ e) (hb : ∀ i ∈ s, b i ∈ Icc (0:ℝ) 1)
    (h : ∀ i ∈ s, |l i|^2*b i ≤ e^2) :
    (∑ i ∈ s, 2*|l i| * b i) ≤ 2*s.card*e := by
  calc
    _ ≤ ∑ _i ∈ s, 2*e := Finset.sum_le_sum fun i hi =>
      phase_miss_loss he (hb i hi).1 (hb i hi).2 (h i hi)
    _ = _ := by simp; ring

theorem wire_count (m g : ℕ) (h : m ≤ 2*g) (need : 7 ≤ m) : 4 ≤ g := by omega

theorem example_gate_bound (d : ℕ) (h : 2000000 < 2*d + 1) : 1000000 ≤ d := by omega

theorem example_gap (p : ℝ) (h : 95/100 ≤ p) : (9:ℝ)/10 ≤ 2*p-1 := by linarith

def crossing (a b c d e f x : ℝ) := e*x + f*x^2 - (a/x^3 + b/x^2 + c/x + d)

theorem numerator (a b c d e f x : ℝ) (h : 0 < x) :
    x^4 * crossing a b c d e f x =
    -a*x-b*x^2-c*x^3-d*x^4+e*x^5+f*x^6 := by
  unfold crossing
  field_simp
  ring

theorem crossing_strict {a b c e f x y : ℝ} (d : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (he : 0 < e) (hf : 0 < f)
    (hx : 0 < x) (h : x < y) :
    crossing a b c d e f x < crossing a b c d e f y := by
  have h2 : x^2 < y^2 := by nlinarith
  have h3 : x^3 < y^3 := by
    nlinarith [mul_lt_mul_of_pos_right h2 hx, mul_lt_mul_of_pos_left h (show 0 < y^2 by nlinarith)]
  have hx2 : 0 < x^2 := by positivity
  have hx3 : 0 < x^3 := by positivity
  unfold crossing
  linarith [div_lt_div_of_pos_left ha hx3 h3, div_lt_div_of_pos_left hb hx2 h2,
    div_lt_div_of_pos_left hc hx h, mul_lt_mul_of_pos_left h he, mul_lt_mul_of_pos_left h2 hf]

theorem unique_switch {a b c d e f x y : ℝ}
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (he : 0 < e) (hf : 0 < f)
    (hx : 0 < x) (hy : 0 < y) (ux : crossing a b c d e f x=0)
    (uy : crossing a b c d e f y=0) : x=y := by
  rcases lt_trichotomy x y with g | g | g
  · linarith [crossing_strict d ha hb hc he hf hx g]
  · exact g
  · linarith [crossing_strict d ha hb hc he hf hy g]

theorem normalize_delivery (a b c d e f t : ℝ) (h : t < 1) :
    -a*t*(1-t)^6-b*t^2*(1-t)^5-c*t^3*(1-t)^4-d*t^4*(1-t)^3
       +e*t^5*(1-t)^2+f*t^6*(1-t) =
    (1-t)^7*(-a*(t/(1-t))-b*(t/(1-t))^2-c*(t/(1-t))^3-d*(t/(1-t))^4+
       e*(t/(1-t))^5+f*(t/(1-t))^6) := by
  have z : 1-t ≠ 0 := by linarith
  field_simp

def sent (s : ℝ) := 4*s/(1+s)^2

theorem shared_contact {s : ℝ} : 2*(s-(-s))/((1+s)*(1-(-s))) = sent s := by
  unfold sent
  rw [sub_neg_eq_add,sub_neg_eq_add,pow_two]
  ring

theorem missed_pair (s : ℝ) (h : 0 ≤ s) :
    1-sent s = ((1-s)/(1+s))^2 := by
  unfold sent
  have hp : 0 < 1+s := by linarith
  field_simp
  ring

theorem sent_mono {s t : ℝ} (hs : 0 ≤ s) (ht : t < 1) (h : s < t) :
    sent s < sent t := by
  have a : 0 < 1+s := by linarith
  have b : 0 < 1+t := by linarith
  have c : 0 < 1-s*t := by nlinarith
  unfold sent
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith [mul_pos (sub_pos.mpr h) c]

theorem contact_inverse {s : ℝ} (hs : 0 ≤ s) (ht : s ≤ 1) :
    (1-Real.sqrt (1-sent s))/(1+Real.sqrt (1-sent s)) = s := by
  have a : 0 < 1+s := by linarith
  have b := div_nonneg (sub_nonneg.mpr ht) a.le
  rw [missed_pair s hs,Real.sqrt_sq b]
  have g : 0 < 1+(1-s)/(1+s) := by linarith
  apply (div_eq_iff g.ne').2
  field_simp
  ring

theorem half_speed : sent (1/2) = 8/9 := by norm_num [sent]

theorem interaction_preserves {R : Type*} [Ring R] (Q X V : R)
    (h : Q * V = V * Q) (g : Q * X = X * Q) : Q * (V*X) = (V*X)*Q := by
  rw [← mul_assoc,h,mul_assoc,g,mul_assoc]

theorem two_sign_changes {R : Type*} [Ring R] (Q B C : R)
    (h : Q*B = -(B*Q)) (g : Q*C = -(C*Q)) : Q*(B*C) = (B*C)*Q := by
  rw [← mul_assoc,h,neg_mul,mul_assoc,g,mul_neg,neg_neg,mul_assoc]

theorem opposite_sector {R : Type*} [Ring R] (Q X a : R)
    (h : Q*X = -(X*Q)) (g : Q*a=a) : Q*(X*a) = -(X*a) := by
  rw [← mul_assoc,h,neg_mul,mul_assoc,g]

theorem conjugate_global (U X Z : Matrix n n ℂ) (hu : Uᴴ*U=1)
    (hx : X*U=U*X) (hz : Z*U=U*Z) :
    Uᴴ*(X*U) = X ∧ Uᴴ*(Z*U) = Z :=
  ⟨observable_unchanged U X hu hx,observable_unchanged U Z hu hz⟩

theorem extract_branch {R : Type*} [Monoid R] (X a : R)
    (h : X * X = 1) : X*(X*a) = a := by rw [← mul_assoc,h,one_mul]

theorem odd_repetition (k : ℕ) : (-1:ℂ)^(2*k+1) = -1 := by
  rw [pow_succ,pow_mul]
  norm_num

end

#print axioms observable_unchanged
#print axioms distant_expectation
#print axioms reverse_control
#print axioms undo_known_change
#print axioms turn_is_involution
#print axioms phase_weight
#print axioms sign_attains
#print axioms sign_optimal
#print axioms bell_ceil
#print axioms amplitudes_to_turn
#print axioms parity_turn
#print axioms isometry_scale
#print axioms coherent_decoder_bound
#print axioms lower_below_upper
#print axioms three_perfect
#print axioms single_perfect
#print axioms scalar_upper_square
#print axioms scalar_upper
#print axioms isotropic_sharp
#print axioms phase_miss_loss
#print axioms phase_total_loss
#print axioms wire_count
#print axioms example_gate_bound
#print axioms example_gap
#print axioms numerator
#print axioms crossing_strict
#print axioms unique_switch
#print axioms normalize_delivery
#print axioms shared_contact
#print axioms missed_pair
#print axioms sent_mono
#print axioms contact_inverse
#print axioms half_speed
#print axioms interaction_preserves
#print axioms two_sign_changes
#print axioms opposite_sector
#print axioms conjugate_global
#print axioms extract_branch
#print axioms odd_repetition
end Record264
