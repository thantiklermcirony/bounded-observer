import Mathlib

/-!
R574. Finite atomic moment determinacy, transfer from return probabilities,
and observable algebra. All results below are conditional on the stated
model premises; no geometric identification is postulated by Lean.
-/
noncomputable section
namespace ReturnLaw
open Finset

def moment (s : Finset ℝ) (w : ℝ → ℝ) (j : ℕ) : ℝ :=
  ∑ z ∈ s, w z * z ^ j

theorem vandermonde (s : Finset ℝ) (w : ℝ → ℝ)
    (h : ∀ j < s.card, moment s w j = 0) :
    ∀ z ∈ s, w z = 0 := by
  classical
  induction s using Finset.induction_on generalizing w with
  | empty => simp
  | @insert a s ha ih =>
    have hc : (insert a s).card = s.card + 1 := card_insert_of_notMem ha
    have drop : ∀ z ∈ s, w z * (z - a) = 0 := by
      apply ih (fun z => w z * (z-a))
      intro j hj
      have hj' := h j (by omega)
      have hk := h (j+1) (by omega)
      have shift : moment s (fun z => w z * (z-a)) j =
          moment (insert a s) w (j+1) - a * moment (insert a s) w j := by
        unfold moment
        rw [sum_insert ha, sum_insert ha, mul_add, add_sub_add_comm,
          Finset.mul_sum, ← sum_sub_distrib]
        have he : w a * a ^ (j+1) - a * (w a * a ^ j) = 0 := by ring
        rw [he,zero_add]
        exact sum_congr rfl (fun z _ => by ring)
      rw [shift,hj',hk]
      ring
    have hz : ∀ z ∈ s, w z = 0 := by
      intro z hzs
      exact (mul_eq_zero.mp (drop z hzs)).resolve_right
        (sub_ne_zero.mpr (by intro hza; exact ha (hza ▸ hzs)))
    intro z hzs
    rcases mem_insert.mp hzs with rfl | hzs
    · have h₀ := h 0 (by omega)
      simp only [moment, sum_insert ha, pow_zero,mul_one,sum_eq_zero hz,add_zero] at h₀
      exact h₀
    · exact hz z hzs

theorem common_support (s : Finset ℝ) (p q : ℝ → ℝ)
    (h : ∀ j < s.card, moment s p j = moment s q j) :
    ∀ z ∈ s, p z = q z := by
  have hz : ∀ j < s.card, moment s (fun z => p z-q z) j = 0 := by
    intro j hj
    simpa only [moment,sub_mul,sum_sub_distrib,sub_eq_zero] using h j hj
  intro z hzs
  exact sub_eq_zero.mp (vandermonde s _ hz z hzs)

theorem from_union {n : ℕ} (s t : Finset ℝ) (p q : ℝ → ℝ)
    (hs : s.card ≤ n) (ht : t.card ≤ n)
    (h : ∀ j < 2*n, moment s p j = moment t q j) (g : ℝ → ℝ) :
    ∑ z ∈ s, p z * g z = ∑ z ∈ t, q z * g z := by
  classical
  let u := s ∪ t
  have hc : u.card ≤ 2*n := by
    have hu := card_union_le s t
    unfold u
    omega
  let extend (v : Finset ℝ) (f : ℝ → ℝ) := fun z => if z ∈ v then f z else 0
  have expand (v : Finset ℝ) (hv : v ⊆ u) (f g' : ℝ → ℝ) :
      ∑ z ∈ u, extend v f z * g' z = ∑ z ∈ v, f z * g' z := by
    rw [← sum_subset hv (f := fun z => extend v f z * g' z)
      (fun i _ hi => by simp [extend, hi])]
    exact sum_congr rfl (fun z hz => by simp [extend,hz])
  have hu : ∀ z ∈ u, extend s p z = extend t q z := by
    apply common_support
    intro j hj
    unfold moment
    rw [expand s subset_union_left,expand t subset_union_right]
    exact h j (lt_of_lt_of_le hj hc)
  rw [← expand s subset_union_left,← expand t subset_union_right]
  exact sum_congr rfl (fun z hz => by rw [hu z hz])

def signal (a : ℝ) (D : ℕ → ℝ) : ℕ → ℝ
  | 0 => 1
  | j+1 => a^j * ∑ k ∈ range (j+1), (-1:ℝ)^k * (j.choose k) * D k

theorem signal_eq {N : ℕ} (a : ℝ) (D E : ℕ → ℝ)
    (he : ∀ k, k+2 ≤ 2*N → D k = E k) :
    ∀ j < 2*N, signal a D j = signal a E j := by
  intro j hj
  cases j with
  | zero => rfl
  | succ j =>
    simp only [signal]
    congr 1
    apply sum_congr rfl
    intro k hk
    have hc := mem_range.mp hk
    rw [he k (by omega)]

theorem exact_mass {N : ℕ} (s t : Finset ℝ) (p q : ℝ → ℝ)
    (a : ℝ) (D E : ℕ → ℝ) (hs : s.card ≤ N) (ht : t.card ≤ N)
    (hd : ∀ j, moment s p j = signal a D j)
    (he : ∀ j, moment t q j = signal a E j)
    (h : ∀ k, k+2 ≤ 2*N → D k = E k) :
    a^2 * ∑ z ∈ s, p z * z⁻¹ = a^2 * ∑ z ∈ t, q z * z⁻¹ := by
  refine congrArg (fun v => a^2*v) (from_union s t p q hs ht ?_ (fun z => z⁻¹))
  intro j hj
  rw [hd,he,signal_eq a D E h j hj]

end ReturnLaw
#print axioms ReturnLaw.vandermonde
#print axioms ReturnLaw.common_support
#print axioms ReturnLaw.from_union
#print axioms ReturnLaw.signal_eq
#print axioms ReturnLaw.exact_mass

namespace ReturnLaw
open Finset

def observed (s : Finset ℝ) (p : ℝ → ℝ) (a : ℝ) (k : ℕ) : ℝ :=
  ∑ z ∈ s, p z * z * (1-z/a)^k

theorem alternating (x : ℝ) (j : ℕ) :
    (∑ k ∈ range (j+1), (-1:ℝ)^k * (j.choose k) * (1-x)^k) = x^j := by
  have h := add_pow (-(1-x)) (1:ℝ) j
  rw [show -(1-x)+1=x by ring] at h
  refine Eq.trans ?_ h.symm
  apply sum_congr rfl
  intro k _
  rw [one_pow,neg_eq_neg_one_mul (1-x),mul_pow]
  ring

theorem observe_moment (s : Finset ℝ) (p : ℝ → ℝ) (a : ℝ)
    (ha : 0 < a) (hp : ∑ z ∈ s, p z = 1) (j : ℕ) :
    moment s p j = signal a (observed s p a) j := by
  cases j with
  | zero => simpa [moment,signal] using hp
  | succ j =>
    simp only [signal,observed,Finset.mul_sum]
    rw [sum_comm]
    unfold moment
    refine sum_congr rfl fun z _ => ?_
    calc
      p z * z^(j+1) = a^j * (p z*z) * (z/a)^j := by
        rw [div_pow]
        field_simp
        ring
      _ = _ := by
        rw [← alternating (z/a) j, mul_sum]
        exact sum_congr rfl (fun k _ => by ring)

theorem observation_theorem {N : ℕ} (s t : Finset ℝ) (p q : ℝ → ℝ)
    (a : ℝ) (ha : 0 < a) (hs : s.card ≤ N) (ht : t.card ≤ N)
    (hp : ∑ z ∈ s, p z = 1) (hq : ∑ z ∈ t, q z = 1)
    (h : ∀ k, k+2 ≤ 2*N → observed s p a k = observed t q a k) :
    (∀ k, observed s p a k = observed t q a k) ∧
    a^2 * ∑ z ∈ s, p z * z⁻¹ = a^2 * ∑ z ∈ t, q z * z⁻¹ := by
  have he : ∀ j < 2*N, moment s p j = moment t q j := by
    intro j hj
    rw [observe_moment s p a ha hp,observe_moment t q a ha hq,
      signal_eq a _ _ h j hj]
  refine ⟨?_,exact_mass s t p q a _ _ hs ht
    (observe_moment s p a ha hp) (observe_moment t q a ha hq) h⟩
  intro k
  unfold observed
  simpa only [mul_assoc] using from_union s t p q hs ht he
    (fun z => z * (1-z/a)^k)

theorem squared_balance {N : ℕ} (s t : Finset ℝ) (p q : ℝ → ℝ)
    (a b : ℝ) (ha : 0 < a) (hb : 0 < b) (hs : s.card ≤ N) (ht : t.card ≤ N)
    (hp : ∑ z ∈ s, p z = 1) (hq : ∑ z ∈ t, q z = 1)
    (h : ∀ j < 2*N, signal a (observed s p a) j = signal b (observed t q b) j) :
    b^2 * (a^2 * ∑ z ∈ s, p z * z⁻¹) =
      a^2 * (b^2 * ∑ z ∈ t, q z * z⁻¹) := by
  have he : ∀ j < 2*N, moment s p j = moment t q j := by
    intro j hj
    rw [observe_moment s p a ha hp,observe_moment t q b hb hq,h j hj]
  rw [from_union s t p q hs ht he (fun z => z⁻¹)]
  ring

theorem residual (s : Finset ℝ) (p Q : ℝ → ℝ)
    (hz : ∀ z ∈ s, 0 < z) :
    ∑ z ∈ s, p z * (z⁻¹-(2*Q z-z*(Q z)^2)) =
    ∑ z ∈ s, p z * ((1-z*Q z)^2/z) := by
  apply sum_congr rfl
  intro z hzs
  have hh := hz z hzs
  field_simp
  ring

theorem lower (s : Finset ℝ) (p Q : ℝ → ℝ)
    (hz : ∀ z ∈ s, 0 < z) (hp : ∀ z ∈ s, 0 ≤ p z) :
    (∑ z ∈ s, p z * (2*Q z-z*(Q z)^2)) ≤ ∑ z ∈ s, p z * z⁻¹ := by
  rw [← sub_nonneg, ← sum_sub_distrib]
  simp_rw [← mul_sub]
  rw [residual s p Q hz]
  exact sum_nonneg (fun z hzs => mul_nonneg (hp z hzs)
    (div_nonneg (sq_nonneg _) (hz z hzs).le))

theorem three_tick (x y a b : ℝ) :
    x*a*x + y*b*y - (x*a*y+y*b*x) = (y-x)*(y*b-x*a) := by ring

theorem dilation (x a t r : ℝ) (hr : 0 < r) :
    (t*x-x)*(t*x*(t/r*a)-x*a) = x^2*a*(t-1)*(t^2-r)/r := by
  field_simp

theorem two_tick (a b c d : ℝ)
    (h₁ : a+b+c+d=0) (h₂ : a+2*b+c+d=0) (h₃ : a+b+c+2*d=0) :
    b=0 ∧ d=0 ∧ c = -a := by
  constructor
  · linarith
  constructor <;> linarith

end ReturnLaw
#print axioms ReturnLaw.alternating
#print axioms ReturnLaw.observe_moment
#print axioms ReturnLaw.observation_theorem
#print axioms ReturnLaw.squared_balance
#print axioms ReturnLaw.residual
#print axioms ReturnLaw.lower
#print axioms ReturnLaw.three_tick
#print axioms ReturnLaw.dilation
#print axioms ReturnLaw.two_tick

namespace Monitor
open Finset

def surv (s : Finset ℝ) (w : ℝ → ℝ) (j : ℕ) := ReturnLaw.moment s w j
def long (a b c d e : ℝ) := a + 2*b - 7*c - 8*d + 16*e
def short (a b c : ℝ) := 4*a - 12*b + 9*c

theorem long_reversible (s : Finset ℝ) (w : ℝ → ℝ)
    (hp : ∀ x ∈ s, 0 ≤ w x) :
    0 ≤ long (surv s w 0) (surv s w 1) (surv s w 2) (surv s w 3) (surv s w 4) := by
  have h : long (surv s w 0) (surv s w 1) (surv s w 2) (surv s w 3) (surv s w 4)
      = ∑ x ∈ s, w x * (4*x^2-x-1)^2 := by
    unfold long surv ReturnLaw.moment
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    exact sum_congr rfl (fun x _ => by ring)
  rw [h]
  exact sum_nonneg (fun i hi => mul_nonneg (hp i hi) (sq_nonneg _))

theorem short_reversible (s : Finset ℝ) (w : ℝ → ℝ)
    (hp : ∀ x ∈ s, 0 ≤ w x) :
    0 ≤ short (surv s w 0) (surv s w 1) (surv s w 2) := by
  have h : short (surv s w 0) (surv s w 1) (surv s w 2)
      = ∑ x ∈ s, w x * (3*x-2)^2 := by
    unfold short surv ReturnLaw.moment
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib, ← Finset.sum_sub_distrib]
    exact sum_congr rfl (fun x _ => by ring)
  rw [h]
  exact sum_nonneg (fun i hi => mul_nonneg (hp i hi) (sq_nonneg _))

structure State where
  u : ℝ
  v : ℝ
  w : ℝ

def start (z : ℝ) : State := ⟨1/2, 1/4, -z/2⟩
def step (z : ℝ) (r : State) : State :=
  ⟨r.v/2, r.u/2 + r.v/4 - r.w/2, z*(r.v-r.w)/2⟩
def reading (r : State) := r.u+r.v
def state (z : ℝ) : ℕ → State
  | 0 => start z
  | n+1 => step z (state z n)
def S (z : ℝ) (n : ℕ) := reading (state z n)

theorem first (z : ℝ) :
    short (S z 0) (S z 1) (S z 2) = 27/64 - 15*z/8 - 9*z^2/8 := by
  norm_num [short,S,reading,state,start,step]
  ring

theorem second (z : ℝ) :
    long (S z 0) (S z 1) (S z 2) (S z 3) (S z 4) =
       z * (-1 + 5*z/4 + z^2 - z^3/2) := by
  norm_num [long,S,reading,state,start,step]
  ring

theorem determinant (z : ℝ) :
    let a := S z 0
    let b := S z 1
    let c := S z 2
    let d := S z 3
    let e := S z 4
    a*(c*e-d^2)-b*(b*e-c*d)+c*(b*d-c^2) = -z*(1+z)^3/512 := by
  norm_num [S,reading,state,start,step]
  ring

theorem separated (z : ℝ) (hz : 0 < z) :
    short (S z 0) (S z 1) (S z 2) / 12 ≤ -5*z/128 ∨
    long (S z 0) (S z 1) (S z 2) (S z 3) (S z 4) / 16 ≤ -5*z/128 := by
  rw [first,second]
  by_cases he : z ≤ 1/4
  · right
    have hu : -1 + 5*z/4 + z^2 - z^3/2 ≤ -(5:ℝ)/8 := by
      nlinarith [pow_le_pow_left₀ hz.le he 2, pow_nonneg hz.le 3]
    linarith [mul_le_mul_of_nonneg_left hu hz.le]
  · left
    nlinarith [sq_nonneg (z-1/4)]

theorem detected (z : ℝ) (hz : 0 < z) :
    short (S z 0) (S z 1) (S z 2) < 0 ∨
    long (S z 0) (S z 1) (S z 2) (S z 3) (S z 4) < 0 := by
  rcases separated z hz with h | h
  · left; linarith
  · right; linarith

theorem cannot_match (z : ℝ) (hz : 0 < z)
    (s : Finset ℝ) (w : ℝ → ℝ) (hp : ∀ x ∈ s, 0 ≤ w x) :
    ¬ ∀ k ≤ 4, S z k = surv s w k := by
  intro h
  have bad := detected z hz
  rw [h 0 (by decide),h 1 (by decide),h 2 (by decide),h 3 (by decide),h 4 (by decide)] at bad
  exact bad.elim (not_lt.mpr (short_reversible s w hp)) (not_lt.mpr (long_reversible s w hp))

end Monitor
#print axioms Monitor.long_reversible
#print axioms Monitor.short_reversible
#print axioms Monitor.first
#print axioms Monitor.second
#print axioms Monitor.determinant
#print axioms Monitor.separated
#print axioms Monitor.detected
#print axioms Monitor.cannot_match
