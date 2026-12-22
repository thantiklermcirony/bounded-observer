import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

import Mathlib.Tactic.FieldSimp

import Mathlib.Algebra.Order.BigOperators.Group.Finset

namespace Population

/- Local algebra and inference rules. The spatial and temporal proofs supply
   the premises of these statements. -/

theorem gradient (a b k : ℝ) :
    ((a+b-k)/2) * 2 = a+b-k := by ring

theorem coupling (a b g : ℝ) :
    2*g*((a-3)*(b-3)) + 9*(g*(g-2)-a*b/3) =
      9*g^2+2*(a*b-3*a-3*b)*g-3*a*b := by ring

theorem upper_edge (n m : ℝ) :
    let a := n*(n+2)
    let b := m*(m+2)
    let g := -n*m
    9*g^2+2*(a*b-3*a-3*b)*g-3*a*b =
      2*n*m*(n-1)*(m-1)*(3-(n+3)*(m+3)) := by
  dsimp; ring

theorem adjacent (n : ℝ) :
    let a := n*(n+2)
    let b := (n+1)*(n+3)
    let g := (a+b-3)/2
    9*g^2+2*(a*b-3*a-3*b)*g-3*a*b = 2*(n*(n+3)+3)*(a-3)*(b-3) := by
  dsimp; ring

theorem second_case (a b : ℝ) :
    9*2^2+2*(a*b-3*a-3*b)*2-3*a*b=(a-12)*(b-12)-108 := by ring

theorem third_case (a b : ℝ) :
    9*3^2+2*(a*b-3*a-3*b)*3-3*a*b=3*((a-6)*(b-6)-9) := by ring

theorem nonnegative_sum (a b h : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    0 ≤ 2*a*b*h^2 := by
  exact mul_nonneg (mul_nonneg (mul_nonneg (by norm_num) ha) hb) (sq_nonneg _)

theorem identify_high (A p q : ℝ) (h : 0 < A)
    (hp : 0 ≤ p) (hq : 0 ≤ q)
    (same : 2*A*p^2=2*A*q^2) : p=q := by
  have e : p^2=q^2 := mul_left_cancel₀ (mul_pos (by norm_num) h).ne' same
  nlinarith

theorem identify_next (A p b u v : ℝ) (h : 0 < A) (hp : 0 < p)
    (same : b+4*A*p*u=b+4*A*p*v) : u=v := by
  exact mul_left_cancel₀ (mul_pos (mul_pos (by norm_num) h) hp).ne' (add_left_cancel same)

theorem forbidden_lower (M i n m : ℕ) (hn : n < i) (hm : m ≤ M) :
    n+m<M+i := by omega

theorem forced_partner (M i n : ℕ) (hn : n ≤ M) (h : M+i ≤ i+n) :
    n=M := by omega

/- Index from the highest degree down. If the tail correction is a function
   of already identified coordinates, equality propagates down the list. -/
theorem triangular_inverse (p q a b c : ℕ → ℝ) (L : ℕ)
    (hp : 0 < p 0) (hq : 0 < q 0) (hA : ∀ i, i ≤ L → 0 < a i)
    (top : 2*a 0*p 0^2 = 2*a 0*q 0^2)
    (rest : ∀ i, 0 < i → i ≤ L →
        b i+4*a i*p 0*p i=c i+4*a i*q 0*q i)
    (tail_eq : ∀ i, i ≤ L → (∀ j, j < i → p j=q j) → b i=c i) :
    ∀ i, i ≤ L → p i=q i := by
  have k := identify_high _ _ _ (hA 0 (Nat.zero_le _)) hp.le hq.le top
  intro i
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    intro hi
    by_cases h : i=0
    · rw [h]; exact k
    · have step := rest i (Nat.pos_of_ne_zero h) hi
      have bc := tail_eq i hi (fun j hj => ih j hj (le_trans hj.le hi))
      rw [← k, ← bc] at step
      exact identify_next _ _ _ _ _ (hA i hi) hp step

theorem positive_overlap :
    (1586/10000000:ℝ)-1/10^18-(374/1000)*(9/100000+1/10^8)-26/10^7 >
    12/100000 := by norm_num

theorem fourth_cancel (a b c d x t : ℝ) :
    let f := fun y : ℝ => a+b*y+c*y^2+d*y^3
    f (x-2*t)-4*f (x-t)+6*f x-4*f (x+t)+f (x+2*t)=0 := by
  dsimp; ring

theorem two_clocks (H k p q v dv : ℝ) (C : k = -(v*p-dv*q)) :
    let D := p+3*H*q/2
    let h := dv+3*H*v/2
    k=h*q-v*D := by dsimp; rw [C]; ring

theorem orthogonal_drive (w d q h v : ℝ) :
    (h*d+w^2*v*q)^2+w^2*(h*q-v*d)^2 =
      (h^2+w^2*v^2)*(d^2+w^2*q^2) := by ring

theorem drive_cap (w d q h v : ℝ) :
    2*w*(h*d+w^2*v*q)*(h*q-v*d) ≤ (h^2+w^2*v^2)*(d^2+w^2*q^2) := by
  rw [← orthogonal_drive]
  nlinarith [sq_nonneg (h*d+w^2*v*q-w*(h*q-v*d))]

theorem shifted_jet (p q v s k m H P dv : ℝ) :
    let D := p+3*H*q/2
    let h := dv+3*H*v/2
    (-3*H*p-(k^2+m^2-2*s^2-3*v^2)*q+dv*P)
      +3/2*(-v^2*q+H*(p+v*P)) =
      -3*H*D/2-(m^2+k^2-(2*s^2+3*v^2/2+9*H^2/4))*q+h*P := by
  dsimp; ring

theorem energy_jet (p q h v P H W k G : ℝ) :
    p*(-3*H*p/2-(W^2-G)*q+h*P)+W^2*q*(p-3*H*q/2+v*P)-H*k^2*q^2 =
    -3*H*(p^2+W^2*q^2)/2-H*k^2*q^2+G*p*q+(h*p+W^2*v*q)*P := by ring

theorem transition_budget :
    (1+8/100000:ℝ)*(443/100+209/100)<7 := by norm_num

theorem low_bin :
    (1004/1000:ℝ)*(6001/10000)^2 < (602/1000)^2 := by norm_num

theorem high_bin :
    (52/100000:ℝ)*7^2 < (602/1000)^2 := by norm_num

theorem var_bound {α : Type} (S : Finset α) (a b : α → ℝ)
    (cap : ℝ) (ha : ∀ i ∈ S, 0 ≤ a i) (hb : ∀ i ∈ S, b i ≤ cap) :
    (∑ i ∈ S, a i * b i) ≤ (∑ i ∈ S, a i)*cap := by
  rw [Finset.sum_mul]
  exact Finset.sum_le_sum fun i h => mul_le_mul_of_nonneg_left (hb i h) (ha i h)

theorem floor_bound (signal noise cap var : ℝ)
    (hc : 0 < cap) (h : signal-6*noise ≤ var*cap) :
    (signal-6*noise)/cap ≤ var := (div_le_iff₀ hc).mpr h

theorem centered_range (x b : ℝ) (h : 0 ≤ x) (k : x ≤ b) :
    (x-b/2)^2 ≤ b^2/4 := by nlinarith

theorem disjoint_error {α : Type} (S : Finset α) (mass loss : α → ℝ)
    (h : (∑ i ∈ S, mass i) ≤ 1)
    (d : ∀ i ∈ S, 1-mass i ≤ loss i) :
    (S.card:ℝ)-1 ≤ ∑ i ∈ S, loss i := by
  have low := Finset.sum_le_sum d
  rw [Finset.sum_sub_distrib, Finset.sum_const, nsmul_eq_mul, mul_one] at low
  linarith

theorem spare_coordinates : (47432:ℕ)-((63+1)*(739-1)+1) = 199 := by norm_num

theorem full_cover (N d : ℕ) (h : d+2 ≤ N) :
    (d+1)*(2-1)+1 ≤ N := by omega

theorem composition_moments (x : ℝ) (h : x^2 = 6*x-3) :
    x^3=33*x-18 := by linear_combination (x+6)*h

theorem no_zero_cost (K c : ℝ) (hk : 0 < K) (hc : 0 < c) :
    0 < K*c^2 := mul_pos hk (pow_pos hc _)

theorem covariance_perturbation (e t d : ℝ) (he : 0 ≤ e)
    (ht : |t| ≤ e) (hd : |d| ≤ 1) :
    |((1+t)^2-1)*d| ≤ 2*e+e^2 := by
  rw [abs_mul]
  have k : |(1+t)^2-1| ≤ 2*e+e^2 := by
    rw [show (1+t)^2-1=2*t+t^2 by ring]
    apply le_trans (abs_add_le _ _)
    rw [abs_mul, abs_pow, abs_of_pos (show (0:ℝ) < 2 by norm_num)]
    nlinarith [abs_nonneg t]
  nlinarith [mul_le_mul_of_nonneg_left hd (abs_nonneg ((1+t)^2-1)), abs_nonneg d]

theorem interior_gap (c a t u : ℝ) (h : c-a > 114/10000)
    (ht : |t-c| ≤ 57/10000) (hu : |u-a| ≤ 57/10000) : t>u := by
  have s := (abs_le.mp ht).1
  have r := (abs_le.mp hu).2
  linarith
end Population

#print axioms Population.gradient
#print axioms Population.coupling
#print axioms Population.upper_edge
#print axioms Population.adjacent
#print axioms Population.second_case
#print axioms Population.third_case
#print axioms Population.nonnegative_sum
#print axioms Population.identify_high
#print axioms Population.identify_next
#print axioms Population.forbidden_lower
#print axioms Population.forced_partner
#print axioms Population.triangular_inverse
#print axioms Population.positive_overlap
#print axioms Population.fourth_cancel
#print axioms Population.two_clocks
#print axioms Population.orthogonal_drive
#print axioms Population.drive_cap
#print axioms Population.shifted_jet
#print axioms Population.energy_jet
#print axioms Population.transition_budget
#print axioms Population.low_bin
#print axioms Population.high_bin
#print axioms Population.var_bound
#print axioms Population.floor_bound
#print axioms Population.centered_range
#print axioms Population.disjoint_error
#print axioms Population.spare_coordinates
#print axioms Population.full_cover
#print axioms Population.composition_moments
#print axioms Population.no_zero_cost
#print axioms Population.covariance_perturbation
#print axioms Population.interior_gap
