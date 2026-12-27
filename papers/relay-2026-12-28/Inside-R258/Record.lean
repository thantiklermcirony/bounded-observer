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
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record258
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

/- Finite charge-transfer identities. -/
open Finset

theorem end_obstruction (M m A a ε : ℝ)
    (hs : |(M+A)-A| ≤ ε) (hi : |(m+a)-a| ≤ ε) :
    max |M| |m| ≤ ε := by
  simp only [add_sub_cancel_right] at hs hi
  exact max_le hs hi

theorem no_wrap (z N k r : ℤ) (hd : N ∣ z)
    (hs : |z| ≤ 2*k*r) (hn : 2*k*r < N) : z = 0 := by
  by_contra h
  have hdiv : N ∣ |z| := by
    rcases le_total 0 z with h' | h'
    · rwa [abs_of_nonneg h']
    · rw [abs_of_nonpos h']; exact dvd_neg.mpr hd
  have hf : N ≤ |z| := Int.le_of_dvd (abs_pos.mpr h) hdiv
  linarith

theorem trace_mismatch (M A d : ℂ) (ha : A ≠ 0) (hm : M ≠ d) : M*A ≠ d*A := by
  exact fun h => hm (mul_right_cancel₀ ha h)

theorem unit_leakage (p q : ℝ) (hs : p^2+q^2 = 1) (hp : p=0) (hq : 0 ≤ q) :
    q=1 := by nlinarith

variable {R : Type*} [CommRing R]
theorem axial_cancel : 3 * (-1:R)*3^2 + 3*3^2 = 0 := by ring

theorem cup_defect (T T₀ v a g dg : R) :
    a*(T-v*T₀)*dg+g*(a*v*T)-a*T*dg = g*(a*v*T)-T₀*(a*v*dg) := by ring

theorem invariant_edge (T T₀ v d : R) : (T-v*d)-v*(T₀-d)=T-v*T₀ := by ring

theorem invariant_sum (L anomaly d : R) (h : anomaly=0) : L-anomaly*d=L := by rw [h]; ring

theorem clock_shift (F F' G G' Q b : R) (h : F'-F=b*Q) (k : G'-G=b*Q) :
    G'-F'=G-F := by
  linear_combination k - h

theorem full_correction (F F' S S' G G' q p b : R)
    (hf : F'-F=b*q) (hs : S'-S=b*p) (hg : G'-G=b*p) :
    (F'-S'+G')-(F-S+G)=b*q := by
  linear_combination hf - hs + hg

theorem telescopes (I : ℕ → R) (n : ℕ) :
    ∑ j ∈ range n, (I (j+1)-I j) = I n-I 0 := by
  induction n with
  | zero => simp
  | succ k ih => rw [sum_range_succ,ih]; ring

variable {ι : Type*} [Fintype ι]
theorem dressing (x d : ι → R) (b : R) :
    (∑ j, (x j+3*b)*d j)-(∑ j, x j*d j)=b*(3*∑ j,d j) := by
  rw [← sum_sub_distrib, mul_sum, mul_sum]
  apply sum_congr rfl
  intro _ _
  ring

theorem inverse_dressing (x d : ι → R) (b k : R) (hk : k*3=1) :
    k*((∑ j, (x j+3*b)*d j)-(∑ j, x j*d j))=b*∑ j,d j := by
  rw [dressing]
  linear_combination (b*∑ j,d j) * hk

theorem encoded_phase (u θ n : ι → R) (G : R) :
    G-(∑ j, n j*(u j+3*θ j))-G = -(∑ j,n j*u j) - ∑ j,(3*n j)*θ j := by
  simp_rw [mul_add, sum_add_distrib]
  have hh : ∑ j,n j*(3*θ j) = ∑ j,(3*n j)*θ j := by
    apply sum_congr rfl
    intro _ _
    ring
  rw [hh]
  ring

theorem charge_range (n : ℤ) (lo : 0 ≤ n) (hi : n ≤ 4) :
    |3*n| ≤ 12 ∧ (2:ℤ)*12+1<27 := by rw [abs_of_nonneg (by omega : 0 ≤ 3*n)]; omega

theorem penalty (E J L b c : ℝ) (hn : 1 ≤ b) (hj : J ≤ L)
    (h : E-J*b ≤ c) : E+(L-J) ≤ c+L*b := by nlinarith

theorem convex_lower (x : ι → ℝ) (a : ℝ) (ha : ∀ i, a ≤ x i) :
    (Fintype.card ι:ℝ)*a ≤ ∑ i,x i := by
  calc
    _ = ∑ _i : ι,a := by simp
    _ ≤ _ := sum_le_sum fun i _ => ha i

theorem compress_code {A : Type*} [Ring A] (H J P K : A)
    (hp : P*J=J) (hh : H*J=J*K) : (P*H*P)*J=J*K := by
  rw [mul_assoc, hp, mul_assoc, hh, ← mul_assoc, hp]

theorem rotated_code {A : Type*} [Ring A] (H J K V W U : A)
    (hw : W*J=J*U) (hv : V*J*U=J) (hh : H*J=J*K) (hc : K*U=U*K) :
    V*H*W*J=J*K := by
  rw [mul_assoc, hw, ← mul_assoc, mul_assoc V H J, hh]
  calc
    _ = V*J*(K*U) := by noncomm_ring
    _ = _ := by rw [hc,← mul_assoc,hv]

/- Full-space obstructions. The finite character is the charge multiplicity
   generating polynomial after a harmless monomial shift. -/
theorem clock_pair_block (z : R) :
    1+z+z^2+z^3+z^4+z^5=(1+z^3)*(1+z+z^2) := by ring

theorem clock_factor (z : R) :
    (1-z)*(1+z^3)*(1+z+z^2)*(1+z^6+z^12+z^18)=1-z^24 := by ring

theorem odd_level (z : R) (h : z= -1) :
    (1+z^3)*(1+z+z^2)*(1+z^6+z^12+z^18)+z^24=1 := by
  rw [h]
  ring

theorem simple_root_value (z : ℤ) (h : z= -1) :
    (1-z+z^2)*(1+z+z^2)*(1+z^6+z^12+z^18)=12 := by
  rw [h]
  norm_num

theorem root_count {S : Type*} [CommRing S] [IsDomain S]
    (u v w : S) (k n : ℕ) (hu : u ≠ 0) (hv : ¬ u ∣ v)
    (he : u^k*v = u^n*w) : n ≤ k := by
  by_contra! h
  obtain ⟨r, hr⟩ := Nat.exists_eq_add_of_le (show k+1 ≤ n from h)
  subst n
  rw [pow_add, pow_succ, mul_assoc, mul_assoc] at he
  have hh := mul_left_cancel₀ (pow_ne_zero k hu) he
  exact hv ⟨_,hh⟩

theorem no_odd_trace {A : Type*} [Ring A] (T : A →+ ℂ)
    (cyc : ∀ x y, T (x*y) = T (y*x))
    (D X : A) (hx : X*X=1) (ha : X*D= -(D*X)) :
    T D=0 := by
  have hh : T D= - T D := by
    calc
      _ = T (X*(X*D)) := by rw [← mul_assoc, hx, one_mul]
      _ = T (X*D*X) := cyc X (X*D)
      _ = _ := by rw [ha,neg_mul,mul_assoc,hx,mul_one,map_neg]
  linear_combination hh / 2

theorem car_involution {A : Type*} [Ring A] (c d : A)
    (hc : c*c=0) (hd : d*d=0) (h : c*d+d*c=1) :
    (c+d)*(c+d)=1 := by
  rw [add_mul,mul_add,mul_add,hc,hd,zero_add,add_zero,h]

theorem paired_range (b p : ℤ) (h : b = -3 ∨ b = 3) (hp : p=0 ∨ p=1) :
    -11 ≤ b+3*p ∧ b+3*p ≤ 12 := by omega

theorem static_bound (s g l : ℝ)
    (h : s*(g+s) ≤ l^2) : s*g ≤ l^2 := by nlinarith [sq_nonneg s]

theorem probe_margin (p z err : ℝ) (hp : 66/100*(1/256-1/4096) ≤ p)
    (hz : z ≤ 64*(1/256+1/4096)^2) (he : err ≤ 6/10000) :
    z+err < 0.0018 ∧ 0.0018 < p-err := by constructor <;> linarith

theorem extension_capacity {S : Type*} [CommRing S] [IsDomain S]
    (z h : S) (D : ℤ) (k l n : ℕ) (eval : S →+* ℤ)
    (hz : eval z = -1) (hd : D ≠ 0) (hu : 1+z ≠ 0)
    (he : (D:S) * ((1+z^3)*(1+z+z^2)*(1+z^6+z^12+z^18))^k *
         ((1+z^3)*(1+z+z^2)*(1+z^6+z^12+z^18) + z^24)^l =
         (1+z^3)^n*h) : n ≤ k := by
  let a := (1-z+z^2)*(1+z+z^2)*(1+z^6+z^12+z^18)
  let b := (1+z^3)*(1+z+z^2)*(1+z^6+z^12+z^18)+z^24
  have ha : eval a=12 := by dsimp [a]; simp only [map_mul,map_add,map_one,map_sub,map_pow,hz]; norm_num
  have hb : eval b=1 := by dsimp [b]; simp only [map_mul,map_add,map_one,map_pow,hz]; norm_num
  have h3 : 1+z^3=(1+z)*(1-z+z^2) := by ring
  have hf : (1+z^3)*(1+z+z^2)*(1+z^6+z^12+z^18)=(1+z)*a := by dsimp [a]; ring
  apply root_count (1+z) ((D:S)*a^k*b^l) ((1-z+z^2)^n*h) k n hu
  · rintro ⟨w,hw⟩
    have hh := congrArg eval hw
    simp only [map_mul,map_add,map_one,map_pow,map_intCast,hz,ha,hb] at hh
    norm_num at hh
    exact hd hh
  · change (D:S) * _ ^ k * b^l = (1+z^3)^n*h at he
    rw [hf,mul_pow (1+z) a,h3,mul_pow (1+z) (1-z+z^2)] at he
    calc
      _ = (D:S) * ((1+z)^k*a^k)*b^l := by ac_rfl
      _ = _ := by rw [he, mul_assoc]

end

#print axioms end_obstruction
#print axioms no_wrap
#print axioms trace_mismatch
#print axioms unit_leakage
#print axioms axial_cancel
#print axioms cup_defect
#print axioms invariant_edge
#print axioms invariant_sum
#print axioms clock_shift
#print axioms full_correction
#print axioms telescopes
#print axioms dressing
#print axioms inverse_dressing
#print axioms encoded_phase
#print axioms charge_range
#print axioms penalty
#print axioms convex_lower
#print axioms compress_code
#print axioms rotated_code
#print axioms clock_pair_block
#print axioms clock_factor
#print axioms odd_level
#print axioms simple_root_value
#print axioms root_count
#print axioms no_odd_trace
#print axioms car_involution
#print axioms paired_range
#print axioms static_bound
#print axioms probe_margin
#print axioms extension_capacity
end Record258
