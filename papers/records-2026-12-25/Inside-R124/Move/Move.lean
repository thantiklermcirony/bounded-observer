import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- Two probability laws on the same output ticks. All squared distances
   are genuine second moments around the two distinct input ticks.
   The bound on contrast by affinity is an explicit hypothesis. -/
namespace Move
open Real Set
noncomputable section
variable {ι : Type*}

def affinity (s : Finset ι) (P Q : ι → ℝ) : ℝ :=
  ∑ i ∈ s, √(P i * Q i)

def cost (s : Finset ι) (P Q u v : ι → ℝ) : ℝ :=
  (∑ i ∈ s, (P i * u i ^ 2 + Q i * v i ^ 2))/2

theorem point_identity (p q u v : ℝ) :
    (p+q)*(p*u^2+q*v^2) = (p*u-q*v)^2 + p*q*(u+v)^2 := by ring

theorem point_cost (p q u v d : ℝ)
    (hp : 0 ≤ p) (hq : 0 ≤ q) (hd : 0 ≤ d) (tri : d ≤ u+v) :
    (d * √(p*q))^2 ≤ (p+q)*(p*u^2+q*v^2) := by
  rw [mul_pow,Real.sq_sqrt (mul_nonneg hp hq),point_identity]
  linarith only [sq_nonneg (p*u-q*v),
    mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hd tri 2) (mul_nonneg hp hq)]

theorem movement (s : Finset ι) (P Q u v : ι → ℝ) (d C : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ P i) (hq : ∀ i ∈ s, 0 ≤ Q i)
    (p1 : ∑ i ∈ s, P i = 1) (q1 : ∑ i ∈ s, Q i = 1)
    (hd : 0 ≤ d) (tri : ∀ i ∈ s, d ≤ u i + v i)
    (hc : 0 ≤ C) (bound : C ≤ affinity s P Q) :
    d^2*C^2/4 ≤ cost s P Q u v := by
  have h := Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul s
    (f:=fun i => P i + Q i) (g:=fun i => P i*u i^2+Q i*v i^2)
    (r:=fun i => d * √(P i * Q i))
    (fun i hi => add_nonneg (hp i hi) (hq i hi))
    (fun i hi => add_nonneg (mul_nonneg (hp i hi) (sq_nonneg _))
      (mul_nonneg (hq i hi) (sq_nonneg _)))
    (fun i hi => point_cost _ _ _ _ _ (hp i hi) (hq i hi) hd (tri i hi))
  rw [← Finset.mul_sum,Finset.sum_add_distrib,p1,q1,mul_pow] at h
  unfold cost
  unfold affinity at bound
  linarith only [h,mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hc bound 2) (sq_nonneg d)]

theorem swapped (p d : ℝ) (hp : p ∈ Icc (0:ℝ) 1) :
    let q := 1-p
    let C := 2*√(p*q)
    √(p*q)+√(q*p) = C ∧
      (p*(q*d)^2+q*(p*d)^2+q*(p*d)^2+p*(q*d)^2)/2 = d^2*C^2/4 := by
  intro q C
  have hq : 0 ≤ q := sub_nonneg.mpr hp.2
  constructor
  · unfold C; rw [mul_comm q p,two_mul]
  · unfold C; rw [mul_pow 2 (√(p*q)) 2,Real.sq_sqrt (mul_nonneg hp.1 hq)]
    unfold q
    ring

theorem any_contrast (C : ℝ) (hc : C ∈ Icc (0:ℝ) 1) :
    ∃ p ∈ Icc (0:ℝ) 1, C = 2*√(p*(1-p)) := by
  have u : 0 ≤ 1-C^2 := by linarith [pow_le_pow_left₀ hc.1 hc.2 2]
  have k := Real.sq_sqrt u
  have t : √(1-C^2) ≤ 1 := Real.sqrt_le_iff.mpr ⟨by norm_num,by linarith [sq_nonneg C]⟩
  refine ⟨(1+√(1-C^2))/2,
    ⟨by positivity,by linarith⟩,?_⟩
  rw [show (1+√(1-C^2))/2*(1-(1+√(1-C^2))/2) = (C/2)^2 by linarith,
      Real.sqrt_sq (by linarith [hc.1] : 0 ≤ C/2)]
  ring

/- Three nonnegative remainders characterize every saturating design. -/
def localLoss (p q u v d C : ℝ) : ℝ :=
  (√p*u-(d*C/2)*√q)^2 + (√q*v-(d*C/2)*√p)^2 +
    d*C*√(p*q)*(u+v-d)

theorem local_identity (p q u v d C : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) :
    localLoss p q u v d C =
    (p*u^2+q*v^2) + d^2*C^2/4*(p+q) - d^2*C*√(p*q) := by
  unfold localLoss
  rw [Real.sqrt_mul hp]
  linear_combination (u^2+d^2*C^2/4)*(Real.sq_sqrt hp)
    + (v^2+d^2*C^2/4)*(Real.sq_sqrt hq)

theorem deficit (s : Finset ι) (P Q u v : ι → ℝ) (d C : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ P i) (hq : ∀ i ∈ s, 0 ≤ Q i)
    (p1 : ∑ i ∈ s, P i = 1) (q1 : ∑ i ∈ s, Q i = 1) :
    2*(cost s P Q u v - d^2*C^2/4) =
    (∑ i ∈ s, localLoss (P i) (Q i) (u i) (v i) d C) + d^2*C*(affinity s P Q-C) := by
  have z := Finset.sum_congr (s₁:=s) rfl
    (fun i hi => local_identity _ _ (u i) (v i) d C (hp i hi) (hq i hi))
  rw [z,Finset.sum_sub_distrib, Finset.sum_add_distrib,
      ← Finset.mul_sum,← Finset.mul_sum,Finset.sum_add_distrib (f:=P) (g:=Q),p1,q1]
  unfold cost affinity
  ring

theorem saturation (s : Finset ι) (P Q u v : ι → ℝ) (d C : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ P i) (hq : ∀ i ∈ s, 0 ≤ Q i)
    (p1 : ∑ i ∈ s, P i = 1) (q1 : ∑ i ∈ s, Q i = 1)
    (hd : 0 < d) (tri : ∀ i ∈ s, d ≤ u i + v i)
    (hc : 0 < C) (bound : C ≤ affinity s P Q) :
    cost s P Q u v = d^2*C^2/4 ↔ affinity s P Q = C ∧
      ∀ i ∈ s, localLoss (P i) (Q i) (u i) (v i) d C = 0 := by
  have h := deficit s P Q u v d C hp hq p1 q1
  have g : ∀ i ∈ s, 0 ≤ localLoss (P i) (Q i) (u i) (v i) d C := by
    intro i hi
    exact add_nonneg (add_nonneg (sq_nonneg _) (sq_nonneg _))
      (mul_nonneg (by positivity) (sub_nonneg.mpr (tri i hi)))
  constructor
  · intro hcost
    have z := (add_eq_zero_iff_of_nonneg (Finset.sum_nonneg g)
      (mul_nonneg (show 0 ≤ d^2*C by positivity) (sub_nonneg.mpr bound))).mp
      (by linarith only [h,hcost])
    exact ⟨sub_eq_zero.mp ((mul_eq_zero.mp z.2).resolve_left (by positivity)),
      (Finset.sum_eq_zero_iff_of_nonneg g).mp z.1⟩
  · rintro ⟨hz,hg⟩
    rw [Finset.sum_eq_zero hg,hz] at h
    linarith only [h]

theorem active_geometry (p q u v d C : ℝ) (hp : 0 < p) (hq : 0 ≤ q)
    (hd : 0 < d) (hc : 0 < C) (tri : d ≤ u+v) (z : localLoss p q u v d C = 0) :
    0 < q ∧ u+v=d ∧ u*v=d^2*C^2/4 ∧ p*u=q*v := by
  have h := (add_eq_zero_iff_of_nonneg
    (add_nonneg (sq_nonneg (√p*u-(d*C/2)*√q)) (sq_nonneg (√q*v-(d*C/2)*√p)))
    (mul_nonneg (show 0 ≤ d*C*√(p*q) by positivity) (sub_nonneg.mpr tri))).mp z
  have l := sq_eq_zero_iff.mp ((add_eq_zero_iff_of_nonneg
    (sq_nonneg _) (sq_nonneg _)).mp h.1).1
  have r := sq_eq_zero_iff.mp ((add_eq_zero_iff_of_nonneg
    (sq_nonneg _) (sq_nonneg _)).mp h.1).2
  have qpos : 0 < q := by
    rcases hq.eq_or_lt with e|e
    · rw [← e,Real.sqrt_zero,zero_mul] at r
      have : 0 < d*C/2*√p := by positivity
      linarith
    exact e
  refine ⟨qpos,sub_eq_zero.mp ((mul_eq_zero.mp h.2).resolve_left (by positivity)),?_,?_⟩
  · apply mul_left_cancel₀ (show √p*√q ≠ 0 by positivity)
    linear_combination √q*v*l + (d*C/2)*√q*r
  · linear_combination √p*l - √q*r - u*Real.sq_sqrt hp.le + v*Real.sq_sqrt hq

theorem identical (s : Finset ι) (P Q : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ P i) (hq : ∀ i ∈ s, 0 ≤ Q i)
    (p1 : ∑ i ∈ s, P i = 1) (q1 : ∑ i ∈ s, Q i = 1)
    (perfect : 1 ≤ affinity s P Q) : ∀ i ∈ s, P i = Q i := by
  have z : (∑ i ∈ s, (√(P i)-√(Q i))^2) =
      ∑ i ∈ s, (P i+Q i - 2*√(P i*Q i)) := by
    apply Finset.sum_congr rfl
    intro i hi
    rw [sub_sq, Real.sq_sqrt (hp i hi), Real.sq_sqrt (hq i hi),Real.sqrt_mul (hp i hi)]
    ring
  rw [Finset.sum_sub_distrib,Finset.sum_add_distrib,p1,q1,← Finset.mul_sum] at z
  have h : ∀ i ∈ s, 0 ≤ (√(P i)-√(Q i))^2 := fun _ _ => sq_nonneg _
  unfold affinity at perfect
  have w := (Finset.sum_eq_zero_iff_of_nonneg h).mp
    (by linarith only [z,perfect,Finset.sum_nonneg h])
  intro i hi
  have e := sub_eq_zero.mp (sq_eq_zero_iff.mp (w i hi))
  exact (Real.sq_sqrt (hp i hi)).symm.trans
    ((congrArg (fun x : ℝ => x^2) e).trans (Real.sq_sqrt (hq i hi)))

theorem perfect_cost (s : Finset ι) (P Q u v : ι → ℝ) (m : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ P i) (hq : ∀ i ∈ s, 0 ≤ Q i)
    (p1 : ∑ i ∈ s, P i = 1) (q1 : ∑ i ∈ s, Q i = 1)
    (perfect : 1 ≤ affinity s P Q)
    (floor : ∀ i ∈ s, m ≤ (u i^2+v i^2)/2) : m ≤ cost s P Q u v := by
  have eq := identical s P Q hp hq p1 q1 perfect
  have t : (∑ i ∈ s, P i * (2*m)) ≤ ∑ i ∈ s, (P i*u i^2+Q i*v i^2) := by
    apply Finset.sum_le_sum
    intro i hi
    rw [← eq i hi,← mul_add]
    exact mul_le_mul_of_nonneg_left (by linarith [floor i hi]) (hp i hi)
  rw [← Finset.sum_mul,p1] at t
  unfold cost
  linarith only [t]

theorem odd_distance (u v k : ℕ) (h : 2*k+1 ≤ u+v) :
    ((2*(k:ℝ)+1)^2+1)/4 ≤ ((u:ℝ)^2+(v:ℝ)^2)/2 := by
  have tri : 2*(k:ℝ)+1 ≤ (u:ℝ)+v := by exact_mod_cast h
  have z := pow_le_pow_left₀ (by positivity) tri 2
  by_cases e : u=v
  · have r : 2*(k:ℝ)+2 ≤ (u:ℝ)+v := by
      exact_mod_cast (show 2*k+2 ≤ u+v by omega)
    linarith [pow_le_pow_left₀ (by positivity) r 2, sq_nonneg ((u:ℝ)-v)]
  have diff : (1:ℝ) ≤ ((u:ℝ)-v)^2 := by
    rcases lt_or_gt_of_ne e with h₁|h₁
    · have a : (u:ℝ)+1 ≤ v := by exact_mod_cast h₁
      linarith [pow_le_pow_left₀ (by norm_num) (show (1:ℝ) ≤ v-(u:ℝ) by linarith) 2]
    · have a : (v:ℝ)+1 ≤ u := by exact_mod_cast h₁
      exact le_trans (by norm_num : (1:ℝ) ≤ 1^2)
        (pow_le_pow_left₀ (by norm_num) (show (1:ℝ) ≤ u-(v:ℝ) by linarith) 2)
  linarith only [z,diff]

theorem odd_midpoints (k : ℕ) :
    ((k:ℝ)^2+((k:ℝ)+1)^2)/2 = ((2*(k:ℝ)+1)^2+1)/4 := by ring

/- A dual certificate usable on an arbitrary tick geometry, including
   gaps in the available midpoints. -/
theorem dual_point (p q u v b t : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q)
    (hu : b ≤ u^2) (hv : b ≤ v^2) (det : t^2 ≤ (u^2-b)*(v^2-b)) :
    b*(p+q) + 2*t*√(p*q) ≤ p*u^2+q*v^2 := by
  have z : 2*t*√(p*q) ≤ p*(u^2-b)+q*(v^2-b) := by
    apply le_of_sq_le_sq _
      (add_nonneg (mul_nonneg hp (sub_nonneg.mpr hu)) (mul_nonneg hq (sub_nonneg.mpr hv)))
    rw [mul_pow (2*t),Real.sq_sqrt (mul_nonneg hp hq)]
    linarith only [mul_le_mul_of_nonneg_right det (mul_nonneg hp hq),
      sq_nonneg (p*(u^2-b)-q*(v^2-b))]
  linarith only [z]

theorem dual_bound (s : Finset ι) (P Q u v : ι → ℝ) (C b t : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ P i) (hq : ∀ i ∈ s, 0 ≤ Q i)
    (p1 : ∑ i ∈ s, P i = 1) (q1 : ∑ i ∈ s, Q i = 1)
    (bound : C ≤ affinity s P Q) (ht : 0 ≤ t)
    (hu : ∀ i ∈ s, b ≤ u i^2) (hv : ∀ i ∈ s, b ≤ v i^2)
    (det : ∀ i ∈ s, t^2 ≤ (u i^2-b)*(v i^2-b)) :
    b+t*C ≤ cost s P Q u v := by
  have h := Finset.sum_le_sum (s:=s) (fun i hi =>
    dual_point _ _ _ _ b t (hp i hi) (hq i hi) (hu i hi) (hv i hi) (det i hi))
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum,
    Finset.sum_add_distrib (f:=P) (g:=Q), p1,q1] at h
  unfold affinity at bound
  unfold cost
  linarith only [h,mul_le_mul_of_nonneg_left bound ht]

theorem dual_square (u v d z : ℝ) (geo : u+v=d) :
    16*(u^2-(z-d^2)/4)*(v^2-(z-d^2)/4) =
    ((u-v)^2-z)^2 + 4*d^2*(d^2-z) := by
  rw [← geo]
  ring

/- The weighted identity holds for every finite number of input arms. -/
def center (s : Finset ι) (w x : ι → ℝ) : ℝ := ∑ i ∈ s, w i*x i
def scatter (s : Finset ι) (w x : ι → ℝ) (y : ℝ) : ℝ :=
  ∑ i ∈ s, w i*(x i-y)^2

theorem expand (s : Finset ι) (w x : ι → ℝ) (y : ℝ)
    (w1 : ∑ i ∈ s, w i = 1) :
    scatter s w x y = (∑ i ∈ s, w i*x i^2) - 2*y*center s w x + y^2 := by
  have h : (∑ i ∈ s, w i*(x i-y)^2) =
      ∑ i ∈ s, (w i*x i^2 - 2*y*(w i*x i) + w i*y^2) := by
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [scatter,h,Finset.sum_add_distrib,Finset.sum_sub_distrib,
      ← Finset.mul_sum,← Finset.sum_mul,w1,one_mul,center]

theorem variance (s : Finset ι) (w x : ι → ℝ) (y : ℝ)
    (w1 : ∑ i ∈ s, w i = 1) :
    scatter s w x y = (center s w x - y)^2 +
      (∑ i ∈ s, w i * (∑ j ∈ s, w j*(x j-x i)^2))/2 := by
  let m := ∑ j ∈ s, w j*x j^2
  have h : (∑ i ∈ s, w i * (∑ j ∈ s, w j*(x j-x i)^2)) =
      ∑ i ∈ s, (w i*m - 2*center s w x*(w i*x i) + w i*x i^2) := by
    apply Finset.sum_congr rfl
    intro i _
    change w i * scatter s w x (x i) = _
    rw [expand _ _ _ _ w1]
    unfold m
    ring
  rw [expand _ _ _ _ w1,h, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum,← Finset.sum_mul,w1]
  unfold m center
  ring

/- On a line segment, choose z ≤ d² and a squared displacement x²
   nearest to z in the allowed set. The same supporting line touches
   every tied mirrored pair. -/
theorem grid_bound (s : Finset ι) (P Q u v : ι → ℝ) (d C z x t : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ P i) (hq : ∀ i ∈ s, 0 ≤ Q i)
    (p1 : ∑ i ∈ s, P i = 1) (q1 : ∑ i ∈ s, Q i = 1)
    (bound : C ≤ affinity s P Q) (hz : z ≤ d^2)
    (geo : ∀ i ∈ s, u i+v i=d)
    (near : ∀ i ∈ s, (x^2-z)^2 ≤ ((u i-v i)^2-z)^2)
    (ht : 0 ≤ t) (slope : 16*t^2 = (x^2-z)^2 + 4*d^2*(d^2-z)) :
    (z-d^2)/4+t*C ≤ cost s P Q u v := by
  apply dual_bound s P Q u v C _ t hp hq p1 q1 bound ht
  · intro i _
    linarith only [hz,sq_nonneg (u i)]
  · intro i _
    linarith only [hz,sq_nonneg (v i)]
  · intro i hi
    linarith only [near i hi,dual_square (u i) (v i) d z (geo i hi),slope]

theorem grid_pair (d x z : ℝ) (hd : 0 < d) (hx : 0 ≤ x) (hz : z ≤ d^2) :
    let r := 2*d^2+x^2-z
    let p := (1+2*d*x/r)/2
    let C := 2*√(p*(1-p))
    let t := r*C/4
    p ∈ Icc (0:ℝ) 1 ∧ 0 ≤ t ∧
    16*t^2 = (x^2-z)^2 + 4*d^2*(d^2-z) ∧
    p*((d-x)/2)^2+(1-p)*((d+x)/2)^2 = (z-d^2)/4+t*C := by
  intro r p C t
  have hr : 0 < r := by
    unfold r
    linarith only [hz,sq_pos_of_pos hd,sq_nonneg x]
  have up : 2*d*x/r ≤ 1 := by
    apply (div_le_iff₀ hr).mpr
    unfold r
    linarith only [hz,sq_nonneg (d-x)]
  have hp : p ∈ Icc (0:ℝ) 1 := by
    unfold p
    exact ⟨by positivity,by linarith⟩
  have hm : 0 ≤ p*(1-p) := mul_nonneg hp.1 (sub_nonneg.mpr hp.2)
  have hC : C^2 = 4*p*(1-p) := by
    unfold C
    rw [mul_pow,Real.sq_sqrt hm]
    ring
  have e : r*(2*p-1) = 2*d*x := by
    unfold p
    field_simp
    ring
  have id : (2*d^2+x^2-z)^2 - (2*d*x)^2 = (x^2-z)^2 + 4*d^2*(d^2-z) := by ring
  refine ⟨hp,by unfold t C; positivity,?_,?_⟩
  · change r^2 - (2*d*x)^2 = _ at id
    rw [← id,← e]
    unfold t
    linear_combination r^2*hC
  · have c : r=2*d^2+x^2-z := rfl
    unfold t
    linear_combination -(r/4)*hC + ((2*p-1)/4)*e + c/4

theorem interpolate (b t C D L M z : ℝ) (h : L = b+t*C) (k : M = b+t*D) :
    z*L+(1-z)*M = b+t*(z*C+(1-z)*D) := by rw [h,k]; ring

theorem odd_floor (s : Finset ι) (P Q : ι → ℝ) (u v : ι → ℕ) (k : ℕ)
    (hp : ∀ i ∈ s, 0 ≤ P i) (hq : ∀ i ∈ s, 0 ≤ Q i)
    (p1 : ∑ i ∈ s, P i = 1) (q1 : ∑ i ∈ s, Q i = 1)
    (perfect : 1 ≤ affinity s P Q) (ht : ∀ i ∈ s, 2*k+1 ≤ u i + v i) :
    ((2*(k:ℝ)+1)^2+1)/4 ≤ cost s P Q (fun i => (u i:ℝ)) (fun i => (v i:ℝ)) :=
  perfect_cost _ _ _ _ _ _ hp hq p1 q1 perfect (fun i hi => odd_distance _ _ _ (ht i hi))

/- Last curved segment for a symmetric line grid. Suppose the closest
   available midpoint displacement is x (twice the distance to center).
   When d*sqrt(1-C^2) ≤ x, its two nearest ticks suffice. -/
theorem last_arc (s : Finset ι) (P Q u v : ι → ℝ) (d C x r : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ P i) (hq : ∀ i ∈ s, 0 ≤ Q i)
    (p1 : ∑ i ∈ s, P i = 1) (q1 : ∑ i ∈ s, Q i = 1)
    (bound : C ≤ affinity s P Q) (hc : 0 ≤ C)
    (hd : 0 < d) (hr : 0 < r) (unit : C^2+r^2=1)
    (region : d*r ≤ x) (hx : x ≤ d)
    (geo : ∀ i ∈ s, u i+v i=d)
    (near : ∀ i ∈ s, x^2 ≤ (u i-v i)^2) :
    d^2*C^2/4+(x-d*r)^2/4 ≤ cost s P Q u v := by
  let z := 2*d^2+x^2-2*d*x/r
  let t := d*x*C/(2*r)
  have pos := (mul_pos hd hr).le.trans region
  have h : d^2 ≤ d*x/r := (le_div_iff₀ hr).mpr (by
    linarith only [mul_le_mul_of_nonneg_left region hd.le])
  have hz : z ≤ x^2 := by unfold z; rw [mul_assoc, mul_div_assoc]; linarith
  have a : ∀ i ∈ s, (x^2-z)^2 ≤ ((u i-v i)^2-z)^2 :=
    fun i hi => pow_le_pow_left₀ (sub_nonneg.mpr hz)
      (sub_le_sub (near i hi) le_rfl) 2
  have slope : 16*t^2 = (x^2-z)^2 + 4*d^2*(d^2-z) := by
    unfold t z
    field_simp
    linear_combination 16*d^2*x^2*unit
  have g := grid_bound s P Q u v d C z x t hp hq p1 q1 bound
    (hz.trans (pow_le_pow_left₀ pos hx 2)) geo a (by unfold t; positivity) slope
  have eq : d^2*C^2/4+(x-d*r)^2/4 = (z-d^2)/4+t*C := by
    unfold z t
    field_simp
    linear_combination 2*(r*d^2-2*d*x)*unit
  exact eq.trans_le g

theorem last_pair (d x C r : ℝ) (hc : 0 ≤ C) (hr : 0 ≤ r) (unit : C^2+r^2=1) :
    let p := (1+r)/2
    p ∈ Icc (0:ℝ) 1 ∧ 2*√(p*(1-p))=C ∧
    p*((d-x)/2)^2+(1-p)*((d+x)/2)^2 = d^2*C^2/4+(x-d*r)^2/4 := by
  intro p
  have h : r ≤ 1 := by nlinarith [sq_nonneg C]
  refine ⟨⟨by unfold p; positivity,by unfold p; linarith⟩,?_,?_⟩
  · rw [show p*(1-p)=(C/2)^2 by unfold p; linarith,
      Real.sqrt_sq (by linarith : 0 ≤ C/2)]
    ring
  · unfold p
    linear_combination -(d^2/4)*unit

/- Between two tied mirror pairs the same line is attained by a
   four-output channel. Each conditional law uses opposite signs
   within each pair and the same pair-selection probabilities. -/
theorem scaled_root (w p : ℝ) (hw : 0 ≤ w) :
    √((w*p)*(w*(1-p))) = w*√(p*(1-p)) := by
  rw [show (w*p)*(w*(1-p))=w^2*(p*(1-p)) by ring,Real.sqrt_mul (sq_nonneg _),
    Real.sqrt_sq hw]

theorem pair_mixture (p q u v a b k t w : ℝ) (hw : w ∈ Icc (0:ℝ) 1)
    (left : p*u^2+(1-p)*v^2 = b+t*(2*√(p*(1-p))))
    (right : q*a^2+(1-q)*k^2 = b+t*(2*√(q*(1-q)))) :
    let C := 2*√((w*p)*(w*(1-p))) + 2*√(((1-w)*q)*((1-w)*(1-q)))
    C = w*(2*√(p*(1-p)))+(1-w)*(2*√(q*(1-q))) ∧
      (w*p)*u^2+(w*(1-p))*v^2+((1-w)*q)*a^2+((1-w)*(1-q))*k^2 = b+t*C := by
  intro C
  have eq : C = w*(2*√(p*(1-p)))+(1-w)*(2*√(q*(1-q))) := by
    unfold C
    rw [scaled_root _ _ hw.1,scaled_root _ _ (sub_nonneg.mpr hw.2)]
    ring
  refine ⟨eq,?_⟩
  rw [eq]
  linear_combination w*left + (1-w)*right

theorem pair_order (d x y z : ℝ) (hd : 0 < d) (hx : 0 ≤ x) (hxy : x < y)
    (hy : y ≤ d) (hz : z ≤ d^2) :
    2*d*x/(2*d^2+x^2-z) < 2*d*y/(2*d^2+y^2-z) := by
  have h : x*y < d^2 := by
    have t := mul_lt_mul_of_pos_right hxy (hx.trans_lt hxy)
    linarith [pow_le_pow_left₀ (hx.trans hxy.le) hy 2]
  have pos (v : ℝ) : 0 < 2*d^2+v^2-z := by
    linarith [sq_pos_of_pos hd,sq_nonneg v]
  rw [div_lt_div_iff₀ (pos x) (pos y)]
  have k := mul_pos (mul_pos (show 0 < 2*d by positivity) (sub_pos.mpr hxy))
      (show 0 < 2*d^2-z-x*y by linarith)
  linarith only [k]

theorem switch (x y : ℝ) :
    (x^2-(x^2+y^2)/2)^2 = (y^2-(x^2+y^2)/2)^2 := by ring

#print axioms point_identity
#print axioms point_cost
#print axioms movement
#print axioms swapped
#print axioms any_contrast
#print axioms local_identity
#print axioms deficit
#print axioms saturation
#print axioms active_geometry
#print axioms identical
#print axioms perfect_cost
#print axioms odd_distance
#print axioms odd_midpoints
#print axioms dual_point
#print axioms dual_bound
#print axioms dual_square
#print axioms expand
#print axioms variance
#print axioms grid_bound
#print axioms grid_pair
#print axioms interpolate
#print axioms odd_floor
#print axioms last_arc
#print axioms last_pair
#print axioms scaled_root
#print axioms pair_mixture
#print axioms pair_order
#print axioms switch
end
end Move
