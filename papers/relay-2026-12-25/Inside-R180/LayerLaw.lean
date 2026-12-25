import Mathlib.Tactic.LinearCombination
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.LinearAlgebra.Lagrange
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

noncomputable section
open Finset
namespace LayerLaw

/- Finite sums of distinct exponential samples. No order on the field is needed. -/
theorem invertSamples {K : Type*} [Field K] (S : Finset K) (w : K → K)
    (seen : ∀ n : ℕ, n < S.card → (∑ x ∈ S, w x * x^n) = 0) :
    ∀ x ∈ S, w x = 0 := by
  classical
  induction S using Finset.induction_on generalizing w with
  | empty => simp
  | @insert a S ha ih =>
    have old : ∀ x ∈ S, w x * (x-a) = 0 := by
      apply ih (fun x => w x * (x-a))
      intro n hn
      have h0 := seen n (by rw [card_insert_of_notMem ha]; omega)
      have h1 := seen (n+1) (by rw [card_insert_of_notMem ha]; omega)
      rw [sum_insert ha] at h0 h1
      have simpEq (x : K) :
          w x * (x-a) * x^n = w x * x^(n+1) - a*(w x*x^n) := by ring
      simp only [simpEq,sum_sub_distrib,← mul_sum]
      rw [pow_succ] at h1
      linear_combination h1 - a*h0
    have zero : ∀ x ∈ S, w x = 0 := by
      intro x hx
      exact (mul_eq_zero.mp (old x hx)).resolve_right
        (sub_ne_zero.mpr (ne_of_mem_of_not_mem hx ha))
    intro x hx
    rcases mem_insert.mp hx with hx|hx
    · subst x
      have t := seen 0 (by simp)
      rw [sum_insert ha, sum_eq_zero (fun y hy => by rw [zero y hy,zero_mul])] at t
      simpa using t
    · exact zero _ hx


theorem positiveProducts (S : Finset ℝ) (w : ℝ → ℝ)
    (hp : ∀ x ∈ S, 0 < x)
    (data : ∀ n : ℕ, n < S.card → (∑ x ∈ S, w x * x^(n+2)) = 0) :
    ∀ x ∈ S, w x = 0 := by
  have eq := invertSamples S (fun x => w x*x^2) (by
    intro n hn
    convert data n hn using 1
    apply sum_congr rfl
    intro x _
    ring)
  exact fun x hx => (mul_eq_zero.mp (eq x hx)).resolve_right (pow_ne_zero _ (hp x hx).ne')

/- At each new line the measured coefficients are triangular combinations of the moments. -/
theorem undoTriangle (N : ℕ) (a : ℕ → ℕ → ℝ) (m : ℕ → ℝ)
    (diag : ∀ i < N, a i i ≠ 0)
    (eq : ∀ i < N, (∑ j ∈ range (i+1), a i j * m j) = 0) :
    ∀ i < N, m i = 0 := by
  intro i
  induction i using Nat.strong_induction_on with
  | ind i ih =>
    intro hi
    have t := eq i hi
    rw [sum_range_succ, sum_eq_zero (fun j hj => by
      have hji := mem_range.mp hj
      rw [ih j hji (lt_trans hji hi),mul_zero]), zero_add] at t
    exact (mul_eq_zero.mp t).resolve_left (diag i hi)

theorem recoverLine (S : Finset ℝ) (w : ℝ → ℝ) (a : ℕ → ℕ → ℝ)
    (hp : ∀ x ∈ S, 0 < x) (diag : ∀ i < S.card, a i i ≠ 0)
    (eq : ∀ i < S.card, (∑ j ∈ range (i+1), a i j * ∑ x ∈ S, w x*x^(j+2)) = 0) :
    ∀ x ∈ S, w x = 0 := by
  exact positiveProducts S w hp (undoTriangle S.card a _ diag eq)

theorem parabola (p v m : ℝ) (hm : 0 < m) :
    p*v - m*v^2/2 ≤ p^2/(2*m) := by
  rw [le_div_iff₀ (by positivity)]
  nlinarith [sq_nonneg (p-m*v)]

theorem reciprocalGap (a t : ℝ) (ha : 0 ≤ a) (ht : 0 ≤ t) :
    (1+t)/(1+t+a) - 1/(1+a) ≤ t/4 := by
  field_simp
  nlinarith [mul_nonneg ht (sq_nonneg (a-1)), mul_nonneg (sq_nonneg t) ha]

theorem velocityCost (p m s v : ℝ) (stationary : p=v*(m+s)) :
    p*v-m*v^2/2 = m*v^2/2 + s*v^2 := by rw [stationary]; ring

theorem centeredDifference (x h : ℝ) (hx : h < x) (hh : 0 < h) :
    (1/(x-h)-1/(x+h))/(2*h) = 1/(x^2-h^2) := by
  have hp : 0 < x := lt_trans hh hx
  have h1 := sub_pos.mpr hx
  rw [sq_sub_sq]
  field_simp
  ring

theorem missedVariance {ι κ : Type*} (I : Finset ι) (J : Finset κ)
    (w : ι → ℝ) (v : κ → ℝ) (x : ι → κ → ℝ) (f : ι → ℝ) (m : ℝ)
    (hv : ∑ j ∈ J, v j = 1) (hf : ∀ i ∈ I, ∑ j ∈ J, v j*x i j = f i) :
    (∑ i ∈ I, w i * ∑ j ∈ J, v j*x i j^2) - m^2 -
      ((∑ i ∈ I, w i*f i^2) - m^2) =
        ∑ i ∈ I, w i * ∑ j ∈ J, v j*(x i j-f i)^2 := by
  rw [sub_sub_sub_cancel_right, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i hi
  have eq (j : κ) : v j*(x i j-f i)^2 =
      v j*x i j^2 - 2*f i*(v j*x i j) + v j*(f i)^2 := by ring
  simp only [eq,sum_add_distrib,sum_sub_distrib,← mul_sum,← sum_mul,hv,hf i hi]
  ring

theorem springMinimum (s k x z : ℝ) (hs : 0 < s) (hk : 0 < k) :
    z^2/s + k*(z-x)^2 - k*x^2/(1+k*s) =
      ((1+k*s)*z-k*s*x)^2/(s*(1+k*s)) := by
  field_simp
  ring

theorem springDifference (k s t : ℝ) (hk : 0 < k) (hs : 0 ≤ s) (ht : 0 ≤ t) :
    k/(1+k*s) - k/(1+k*t) = k^2*(t-s)/((1+k*s)*(1+k*t)) := by
  field_simp
  ring

theorem springExpansion (k z : ℝ) (hk : 0 < k) (hz : 0 ≤ z) :
    k/(1+k*z) = k - k^2*z + k^3*z^2 - k^4*z^3/(1+k*z) := by
  field_simp
  ring

theorem oneLayer (k c m : ℝ) (hk : 0 < k) (hc : 0 < c) :
    let a := k^2/(2*c)
    let b := k^3/(4*c^2)
    a^2/b = k ∧ a^3/(2*b^2) = c ∧ (m+k)-a^2/b = m := by
  dsimp
  refine ⟨?_,?_,?_⟩ <;> field_simp <;> ring

/- The analytic recursion supplies the triangularity hypothesis below.
   A competing chain can have any finite depth. -/
structure Joint where
  k : ℝ
  c : ℝ
  m : ℝ
  hk : 0 < k
  hc : 0 < c

def signature (x : Joint) : ℝ × ℝ × ℝ :=
  (x.m + x.k, x.k^2/(2*x.c), x.k^3/(4*x.c^2))

def decode (v : ℝ × ℝ × ℝ) : ℝ × ℝ × ℝ :=
  (v.2.1^2/v.2.2, v.2.1^3/(2*v.2.2^2), v.1-v.2.1^2/v.2.2)

theorem decodeJoint (x : Joint) : decode (signature x) = (x.k,x.c,x.m) := by
  exact Prod.ext (oneLayer x.k x.c x.m x.hk x.hc).1
    (Prod.ext (oneLayer x.k x.c x.m x.hk x.hc).2.1
      (oneLayer x.k x.c x.m x.hk x.hc).2.2)

theorem signatureUnique (x y : Joint) (h : signature x = signature y) : x = y := by
  have t := congrArg decode h
  rw [decodeJoint,decodeJoint] at t
  cases x
  cases y
  simp only [Prod.mk.injEq] at t
  obtain ⟨rfl,rfl,rfl⟩ := t
  rfl

abbrev Series := ℕ → ℝ
def Same (a b : Series) (n : ℕ) := ∀ j ≤ n, a j = b j

structure Response where
  endcap : ℝ → Series
  step : Joint → Series → Series
  last0 : ∀ m, endcap m 0 = m
  last1 : ∀ m, endcap m 1 = 0
  head : ∀ x a, (step x a 0, -(step x a 1), step x a 2) = signature x
  next : ∀ x a b n, (∀ j < n, a j = b j) →
    ∃ t : ℝ, t ≠ 0 ∧ step x a (n+3) - step x b (n+3) = t*(a n - b n)

def Response.run (r : Response) (m : ℝ) : List Joint → Series
  | [] => r.endcap m
  | x :: xs => r.step x (r.run m xs)

theorem seesJoint (r : Response) (x : Joint) (a : Series) :
    r.step x a 1 ≠ 0 := by
  have h : -(r.step x a 1) = x.k^2/(2*x.c) :=
    congrArg (fun v : ℝ × ℝ × ℝ => v.2.1) (r.head x a)
  have hk := x.hk
  have hc := x.hc
  have hp : 0 < x.k^2/(2*x.c) := by positivity
  linarith

theorem peel (r : Response) (x : Joint) (a b : Series) (n : ℕ)
    (h : Same (r.step x a) (r.step x b) (n+3)) : Same a b n := by
  intro j
  induction j using Nat.strong_induction_on with
  | ind j ih =>
    intro hj
    obtain ⟨t,ht,e⟩ := r.next x a b j (fun i hi => ih i hi (by omega))
    rw [h (j+3) (by omega),sub_self] at e
    exact sub_eq_zero.mp ((mul_eq_zero.mp e.symm).resolve_left ht)

theorem fullDepth (r : Response) (m u : ℝ) (xs ys : List Joint)
    (h : Same (r.run m xs) (r.run u ys) (3*xs.length+1)) :
    xs = ys ∧ m = u := by
  induction xs generalizing ys with
  | nil =>
    cases ys with
    | nil =>
      have e := h 0 (by omega)
      simp only [Response.run,r.last0] at e
      exact ⟨rfl,e⟩
    | cons y ys =>
      have e := h 1 (by omega)
      simp only [Response.run,r.last1] at e
      exact False.elim (seesJoint r y _ e.symm)
  | cons x xs ih =>
    cases ys with
    | nil =>
      have e := h 1 (by omega)
      simp only [Response.run,r.last1] at e
      exact False.elim (seesJoint r x _ e)
    | cons y ys =>
      simp only [List.length_cons,Response.run] at h
      have eq : signature x = signature y := by
        rw [← r.head x (r.run m xs),← r.head y (r.run u ys)]
        rw [h 0 (by omega),h 1 (by omega),h 2 (by omega)]
      obtain rfl := signatureUnique x y eq
      obtain ⟨e,f⟩ := ih ys (peel r x _ _ _ (fun j hj => h j (by omega)))
      exact ⟨congrArg (List.cons x) e,f⟩

theorem indexUnique (i j : ℕ) (hi : 1 ≤ i) (hj : 1 ≤ j)
    (h : 2+7*(i-1)=2+7*(j-1)) : i=j := by omega

theorem newDelay (c a r : ℝ) (hc : 0 < c) (ha : 0 < a) (hr : 0 < r) :
    0 < a^2/(c*r) := by positivity

theorem shellSuccess (e f : ℝ) (he : e ≤ 81/100000) (hf : f ≤ 81/100000) :
    (1+e+f)/2 < 501/1000 := by linarith

theorem finiteLow (q r : ℝ) (hq : 159/1000 ≤ q) (h : r ≤ 2/1000000) :
    49/10000 < (1/16)*(q-5/64)-r := by linarith

theorem finiteHigh (q r : ℝ) (hq : q ≤ 1/1000) (hr : r ≤ 2/1000000) :
    q/16+r ≤ 65/1000000 := by linarith

end LayerLaw
#print axioms LayerLaw.invertSamples
#print axioms LayerLaw.positiveProducts
#print axioms LayerLaw.undoTriangle
#print axioms LayerLaw.recoverLine
#print axioms LayerLaw.parabola
#print axioms LayerLaw.reciprocalGap
#print axioms LayerLaw.velocityCost
#print axioms LayerLaw.centeredDifference
#print axioms LayerLaw.missedVariance
#print axioms LayerLaw.springMinimum
#print axioms LayerLaw.springDifference
#print axioms LayerLaw.springExpansion
#print axioms LayerLaw.oneLayer
#print axioms LayerLaw.decodeJoint
#print axioms LayerLaw.signatureUnique
#print axioms LayerLaw.seesJoint
#print axioms LayerLaw.peel
#print axioms LayerLaw.fullDepth
#print axioms LayerLaw.indexUnique
#print axioms LayerLaw.newDelay
#print axioms LayerLaw.shellSuccess
#print axioms LayerLaw.finiteLow
#print axioms LayerLaw.finiteHigh
