import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

open Finset
namespace Record293
noncomputable section
set_option maxHeartbeats 1000000

section Algebra
variable {R : Type*} [Ring R]

theorem split_operator (P X : R) :
    P*X*P-(1-P)*X*(1-P)=P*X+X*P-X := by noncomm_ring

theorem average_operator {ι : Type*} (s : Finset ι) (P : ι → R) (X : R) :
    ∑ i ∈ s, (P i*X*P i-(1-P i)*X*(1-P i)) =
    (∑ i ∈ s, P i)*X+X*(∑ i ∈ s, P i)-s.card • X := by
  simp_rw [split_operator]
  rw [sum_sub_distrib, sum_add_distrib, sum_const, sum_mul, mul_sum]

theorem signed_support {ι : Type*} (s : Finset ι) (P : ι → R)
    (X S : R) (r : ℕ) (hl : S*X=X) (hr : X*S=X)
    (pool : ∑ i ∈ s, P i=r • S) :
    ∑ i ∈ s, (P i*X*P i-(1-P i)*X*(1-P i)) =
    r • X + r • X - s.card • X := by
  rw [average_operator,pool,smul_mul_assoc,mul_smul_comm,hl,hr]

end Algebra

theorem complementary_difference (p a b c : ℝ) (h : c=p-2*a+b) :
    b-c=2*a-p := by linarith

theorem orthogonal_probe (c s : ℝ) :
    2*s*(c/2)-c*s=0 := by ring

theorem hidden_gap (p q c x : ℝ) (hx : |x| ≤ 1) (hc : 0 ≤ c)
    (h : p-q=c*x) : |p-q| ≤ c := by
  rw [h,abs_mul,abs_of_nonneg hc]
  simpa using mul_le_mul_of_nonneg_left hx hc

theorem complementary_effects (c : ℝ) :
    (1+c)/2-(1-c)/2=c := by ring

theorem spectral_overlap (x y : ℝ) (h : x+y=1) :
    1-4*x*y=(x-y)^2 := by
  nlinarith [congrArg (fun t : ℝ => t^2) h]

theorem guaranteed_ray (p f : ℝ)
    (h : (2*p-1)^2 ≤ 1-f) : f ≤ 4*p*(1-p) := by linarith

theorem prefix_weight (p : ℝ) :
    2*(p^2+(1-p)^2)-1=(2*p-1)^2 := by ring

theorem time_budget (L p : ℝ) (hp : 0 < p) (hu : p ≤ 1) (hl : 0 ≤ L) :
    1-L*(1-p)/(2*p) ≤ 1 := by
  have h : 0 ≤ L*(1-p)/(2*p) :=
    div_nonneg (mul_nonneg hl (by linarith)) (by positivity)
  linarith


section Samples

theorem threshold (m k : ℕ) : 2*(m:ℤ)-2*k>m/2 ↔ 4*k<3*m := by omega

theorem deflation_bound (b z h : ℝ) (hb : 0 ≤ b) (hh : 0 ≤ h)
    (hquad : z^2/2-2*b*z ≤ h^2*b^2) : z ≤ (4+2*h)*b := by
  by_contra! gt
  have prod := mul_pos (sub_pos.mpr gt)
    (show 0 < z+2*h*b by nlinarith [mul_nonneg hh hb])
  nlinarith [sq_nonneg (h*b),mul_nonneg hh (sq_nonneg b)]

theorem small_projection (h b t z : ℝ)
    (hs : 128*(1+h^2)*b^2 < t)
    (hz : 0 ≤ z) (hu : z ≤ (4+2*h)*b) : 4*z^2 < t := by
  have u := mul_nonneg (sub_nonneg.mpr hu) (show 0 ≤ (4+2*h)*b+z by linarith)
  nlinarith [sq_nonneg ((4-2*h)*b),sq_nonneg (h*b)]

theorem subspace_budget (h : ℝ) :
    (4/3)*(4+3*h)^2 ≤ 128*(1+h^2) := by nlinarith [sq_nonneg (4-3*h)]

theorem core_cancellation (r u x y : ℝ) (h : u+x+y=r) :
    (u^2-u*r+2*u*x)+(u^2-u*r+2*u*y)=0 := by
  rw [← h]
  ring

theorem core_gap (g t : ℝ) : (1/2+g*t)-(1/2-g*t)=2*g*t := by ring

theorem core_contrast (s x y u : ℝ)
    (h1 : x ≤ s) (h2 : y ≤ s)
    (h : 2*s ≤ x+y+u) : |x-y| ≤ u := by
  rw [abs_le]
  constructor <;> linarith

theorem core_divergence (t u x y : ℝ) (h : |x-y| ≤ u) (g : |x-y| ≤ t-u) :
    (x-y)^2/u+(x-y)^2/(t-u) ≤ t := by
  have haux : ∀ w : ℝ, |x-y| ≤ w → (x-y)^2/w ≤ w := by
    intro w hw
    rcases (le_trans (abs_nonneg _) hw).eq_or_lt with he | hp
    · simp [← he]
    · rw [div_le_iff₀ hp]
      nlinarith [sq_abs (x-y),mul_self_le_mul_self (abs_nonneg _) hw]
  linarith [haux u h,haux (t-u) g]

theorem scale_hard (n d g : ℝ) (hn : n*16*d^2=1/16)
    (hg : (160*g)^2=d) : n*(4*g)^4 = 1/(256*40^4) := by
  rw [← hg] at hn
  linarith

end Samples


section Tape

theorem label_pair (x y : ℕ) (u : ℝ) (hx : (x:ℝ)-u<1)
    (ha : u ≤ x) (hy : (y:ℝ)-u<1) (hb : u ≤ y) : x=y := by
  have h1 : x<y+1 := by exact_mod_cast (show (x:ℝ)<(y:ℝ)+1 by linarith)
  have h2 : y<x+1 := by exact_mod_cast (show (y:ℝ)<(x:ℝ)+1 by linarith)
  omega

theorem six_axes_impossible (s : ℝ) (he : s=6+30/9) (hl : 36/3 ≤ s) :
    False := by linarith

theorem paired_dimension (x y : ℕ) (hx : 0<x) (hy : x=y) (h : x+y ≤ 3) :
    x=1 ∧ y=1 := by omega

theorem no_short_tape (R n : ℕ) (h : 12 ≤ R) (h1 : R ≠ 12)
    (h2 : R=13 → ∃ u : ℕ, R=2*u) (h3 : 2*R ≤ n) : 28 ≤ n := by
  by_cases e : R=13
  · obtain ⟨u, hu⟩ := h2 e
    omega
  · omega

theorem schedule_step (L K : ℕ) (hk : K+1=2^(L+1)) :
    (2*K+1)+1=2^(L+2) := by rw [pow_succ,← hk]; omega

theorem schedule_count (L : ℕ) :
    2^L * (2^(L+1)-1) + 2^L = 2 * 4^L := by
  have hh : 0 < (2:ℕ)^(L+1) := by positivity
  rw [← Nat.mul_succ,← Nat.add_one,Nat.sub_add_cancel hh,pow_succ,show (4:ℕ)=2*2 by rfl,mul_pow]
  ring

theorem two_costs : 2^2*(2^3-1)=28 ∧ 4*196*28*4*2*2=351232 := by decide

end Tape


section Copy

theorem leakage_square (b c t : ℝ) (h : b=c*t) (ht : t^2 ≤ b) :
    b ≤ c^2 := by
  by_contra! bad
  have hp := mul_pos (show 0 < b by nlinarith [sq_nonneg c]) (sub_pos.mpr bad)
  have h1 : b^2=c^2*t^2 := by rw [h]; ring
  nlinarith [mul_le_mul_of_nonneg_left ht (sq_nonneg c)]

theorem three_residues (a b c L U N : ℤ) (hab : a<b) (hbc : b<c)
    (h : L ≤ a) (h1 : c+N ≤ U) : N+2 ≤ U-L := by omega

theorem sector_minima (N g a b B : ℝ)
    (h : g ≤ N*(b-a)) (hs : N*b + 2*(N+2) ≤ N*(a+B)) :
    2*(N+2)+g ≤ N*B := by linarith

theorem width_tick (B g d : ℝ) (h : 12+g ≤ 4*B) (ha : d ≤ g) :
    3+d/4 ≤ B := by linarith

theorem perfect_width (B : ℝ) (h : 3+(1/2)/4 ≤ B) :
    1/24 ≤ (B-3)/3 := by linarith

theorem lamp_reset (x : ℝ) :
    (5/9)^2+(4/9)^2+2*(5/9)*(4/9)*x=(41+40*x)/81 := by ring

theorem marker_law (x y d R : ℝ) (h : x^2+y^2+d^2=1)
    (hr : R=(41+40*x)/81) :
    ((81*R-41)/40)^2+d^2+y^2=1 := by rw [hr]; linarith

theorem copy_bound (u y d : ℝ) (h : u^2+y^2+d^2=1) :
    u^2+d^2 ≤ 1 := by nlinarith [sq_nonneg y]

theorem perfect_copy (R y : ℝ) (h : ((81*R-41)/40)^2+1+y^2=1) :
    R=41/81 := by nlinarith [sq_nonneg y]

theorem real_part_only (y R : ℝ) (h : R=(41+40*0)/81)
    (e : 0^2+y^2=1) : R=41/81 ∧ y^2=1 := by constructor <;> linarith

theorem perfect_reset (d y : ℝ) (h : ((81*(1:ℝ)-41)/40)^2+d^2+y^2=1) :
    d=0 ∧ y=0 := by constructor <;> nlinarith [sq_nonneg d,sq_nonneg y]

end Copy
section Echo

theorem error_cost {ι : Type*} (s : Finset ι) (c y e : ι → ℝ)
    (X z t d : ℝ) (hX : X=z+∑ i ∈ s, c i*y i)
    (hz : |z| ≤ t*d) (he : ∀ i ∈ s, |y i| ≤ e i) :
    |X| ≤ t*d+∑ i ∈ s, |c i| * e i := by
  rw [hX]
  refine le_trans (abs_add_le _ _) (add_le_add hz ?_)
  refine le_trans (abs_sum_le_sum_abs _ _) (sum_le_sum ?_)
  intro i hi
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (he i hi) (abs_nonneg _)

theorem upper_contact (d t g : ℝ) (h : d ≤ t*g) (hg : 0 < g) : d/g ≤ t :=
  (div_le_iff₀ hg).mpr h

theorem gap_contact (d g : ℝ) (hg : 0 < g) : d/g*g=d := div_mul_cancel₀ d hg.ne'

theorem complementary_rotation (u : ℝ) : (1+u)/2-(1-u)/2=u := by ring

theorem residual (x s : ℝ) :
    (1-x)^2+4*x*(1-s)=(x-(2*s-1))^2+4*s*(1-s) := by ring

theorem norm_witness (x y r w t : ℝ) (h : r^2+w^2=t^2) :
    (r*x+w*y)^2+(w*x-r*y)^2=t^2*(x^2+y^2) := by rw [← h]; ring

theorem support_plane (g h t x r y : ℝ)
    (ht : r^2+y^2=t^2) :
    t^2*((x-h)^2+g^2)-(r*(h-x)+g*y)^2=(g*r-(h-x)*y)^2 := by
  rw [← ht]
  ring

theorem sharp_support (h g t : ℝ) (h1 : g^2+h^2=1) :
    h*(h*t)+g*(g*t)=t := by linear_combination t*h1

theorem noise_inverse (h g d r t u : ℝ) (hu : d=h*r+g*u)
    (hg : 0 < g) (ht : r^2+u^2=t^2) :
    r^2+((d-h*r)/g)^2=t^2 := by
  rw [hu,add_sub_cancel_left,mul_div_cancel_left₀ _ hg.ne']
  exact ht

end Echo
end

#print axioms split_operator
#print axioms average_operator
#print axioms signed_support
#print axioms complementary_difference
#print axioms orthogonal_probe
#print axioms hidden_gap
#print axioms complementary_effects
#print axioms spectral_overlap
#print axioms guaranteed_ray
#print axioms prefix_weight
#print axioms time_budget
#print axioms threshold
#print axioms deflation_bound
#print axioms small_projection
#print axioms subspace_budget
#print axioms core_cancellation
#print axioms core_gap
#print axioms core_contrast
#print axioms core_divergence
#print axioms scale_hard
#print axioms label_pair
#print axioms six_axes_impossible
#print axioms paired_dimension
#print axioms no_short_tape
#print axioms schedule_step
#print axioms schedule_count
#print axioms two_costs
#print axioms leakage_square
#print axioms three_residues
#print axioms sector_minima
#print axioms width_tick
#print axioms perfect_width
#print axioms lamp_reset
#print axioms marker_law
#print axioms copy_bound
#print axioms perfect_copy
#print axioms real_part_only
#print axioms perfect_reset
#print axioms error_cost
#print axioms upper_contact
#print axioms gap_contact
#print axioms complementary_rotation
#print axioms residual
#print axioms norm_witness
#print axioms support_plane
#print axioms sharp_support
#print axioms noise_inverse
end Record293
