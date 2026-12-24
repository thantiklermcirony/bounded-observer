import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- Algebra of the reflected centrifugal chain, after the spectral reduction
   and the norm estimate in the paper. -/
namespace Flow
noncomputable section

def forward (N l x : ℝ) := (N-x)*(x+l+1)
def backward (N l x : ℝ) := x*(N-x+l+1)

theorem homogeneous (v : ℝ → ℝ)
    (cov : ∀ a r : ℝ, 0<a → 0<r → a^2*v (a*r) = v r)
    (x : ℝ) (hx : 0<x) : v x = v 1/x^2 := by
  have h := cov x 1 hx (by norm_num)
  rw [mul_one] at h
  exact (eq_div_iff (by positivity : x^2 ≠ 0)).mpr ((mul_comm _ _).trans h)

theorem reflection (N l x : ℝ) :
    forward N l (N-x) = backward N l x := by
  unfold forward backward
  ring

theorem split (N l x : ℝ) :
    backward N l x - forward N l x = (l+1)*(2*x-N) := by
  unfold forward backward
  ring

theorem topDegree (l j : ℝ) :
    (l+1)*2*j+j*(j-1)+l*(l+1) = (l+j)*(l+j+1) := by ring

theorem power (a : ℝ) : (a+1/2)^2 - 1/4 = a*(a+1) := by ring

theorem gap (a : ℝ) : (a+1)*(a+2)-a*(a+1)=2*(a+1) := by ring

theorem parityCost (x y : ℝ) (m : ℕ) (h : y-x=2*(m:ℝ)+1) : x+1≤y := by
  linarith [Nat.cast_nonneg (α:=ℝ) m]

theorem growth (p : ℕ → ℝ) (n : ℕ)
    (step : ∀ j : ℕ, j<n → p j + 1 ≤ p (j+1)) :
    p 0 + (n:ℝ) ≤ p n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have a := ih (fun j hj => step j (Nat.lt_succ_of_lt hj))
    have b := step n (Nat.lt_succ_self n)
    rw [Nat.cast_succ]
    linarith

theorem saturation (p : ℕ → ℝ) (n : ℕ)
    (step : ∀ j : ℕ, j<n → p j + 1 ≤ p (j+1))
    (hi : p n ≤ p 0 + (n:ℝ)) :
    ∀ j : ℕ, j≤n → p j=p 0+(j:ℝ) := by
  induction n with
  | zero =>
    intro j h
    rw [Nat.eq_zero_of_le_zero h]
    simp
  | succ n ih =>
    have last := step n (Nat.lt_succ_self n)
    have total := growth p (n+1) step
    intro j h
    rcases (Nat.eq_or_lt_of_le h) with e|e
    · rw [e]
      exact le_antisymm hi total
    · rw [Nat.cast_succ] at hi
      exact ih (fun i h' => step i (Nat.lt_succ_of_lt h')) (by linarith) j
        (Nat.le_of_lt_succ e)

theorem forcedBarrier (p B : ℕ → ℝ) (n : ℕ) (l : ℝ)
    (first : p 0=l+1/2)
    (step : ∀ j : ℕ, j<n → ∃ m : ℕ, p (j+1)-p j=2*(m:ℝ)+1)
    (cap : p n ≤ p 0 + (n:ℝ)) (price : ∀ j, B j=(p j)^2-1/4) :
    ∀ j : ℕ, j≤n → B j=(l+j)*(l+j+1) := by
  have small : ∀ j : ℕ, j<n → p j + 1 ≤ p (j+1) := by
    intro j hj
    obtain ⟨m,hm⟩ := step j hj
    exact parityCost _ _ m hm
  intro j hj
  rw [price, saturation p n small cap j hj, first]
  ring

theorem noAffine (l a b : ℝ) (h0 : a=l*(l+1))
    (h1 : a+b=(l+1)*(l+2)) (h2 : a+2*b=(l+2)*(l+3)) : False := by
  linarith

theorem weight (x y prod deriv : ℝ) (same : x^2=y^2)
    (moment : x*y*deriv=prod) (hd : deriv≠0) :
    x^2=|prod/deriv| := by
  rw [← moment, mul_div_cancel_right₀ _ hd]
  have h : (x^2)^2=|x*y|^2 := by
    rw [sq_abs, mul_pow]
    calc
      _ = x^2*x^2 := by ring
      _ = x^2*y^2 := by nth_rw 2 [same]
  exact (sq_eq_sq₀ (sq_nonneg x) (abs_nonneg _)).mp h

theorem normal (p k : ℝ) (h : 0<k) (norm : p*k=1) :
    p=1/k := (eq_div_iff h.ne').mpr norm

theorem chirp (T t : ℝ) (hT : 0<T) (ht : 0<t) :
    (1/T+1/t)*(T*t/(T+t))=1 := by
  have s : T+t ≠ 0 := by positivity
  field_simp
  ring

theorem horizon (T t : ℝ) (hT : 0<T) (later : T≤t) :
    0 ≤ 1/T+1/t ∧ 1/T+1/t ≤ 2/T := by
  have ht := hT.trans_le later
  constructor
  · positivity
  · linarith [one_div_le_one_div_of_le hT later,show 2/T=1/T+1/T by ring]

def relative (a b : ℝ) := (b-a)/(b+a)

theorem ratio (a b c : ℝ) (ha : 0<a) (hb : 0<b) (hc : 0<c) :
    relative a c * (1+relative a b * relative b c)=relative a b+relative b c := by
  unfold relative
  have ba : b+a ≠ 0 := by positivity
  have cb : c+b ≠ 0 := by positivity
  have ca : c+a ≠ 0 := by positivity
  field_simp
  ring

theorem remaining (a b : ℝ) (ha : 0<a) (hb : 0<b) :
    (1/a+1/b)*a*(1+relative a b)=2 := by
  unfold relative
  have ba : b+a ≠0 := by positivity
  field_simp
  ring

theorem exactVariance :
    (13:ℝ)/2 + 240*4/99 = 1069/66 := by norm_num

theorem retained (err u : ℝ) (hu : 0 ≤ u) (late : u ≤ 2/4096)
    (est : err ≤ u^2/4*(1069/66)) : err < 1/1000000 := by
  have hh := (sq_le_sq₀ hu (by norm_num : (0:ℝ)≤2/4096)).mpr late
  linarith

theorem radius (t T e k : ℝ) (hT : 0<T) :
    T^2*e-2*T*e*(t+T)+(e+k/T^2)*(t+T)^2 = e*t^2+k*(1+t/T)^2 := by
  field_simp
  ring

theorem launchCost (m a b s : ℝ) (cs : 1 ≤ m*a)
    (moment : a^2 ≤ b) (hs : 0 ≤ s) : s/8 ≤ (m/2)*m*(s*b/4) := by
  have h : 1 ≤ m^2*b := by
    linarith only [cs,sq_nonneg (m*a-1),mul_le_mul_of_nonneg_left moment (sq_nonneg m)]
  linarith only [mul_le_mul_of_nonneg_left h hs]

end
end Flow

#print axioms Flow.homogeneous
#print axioms Flow.reflection
#print axioms Flow.split
#print axioms Flow.topDegree
#print axioms Flow.power
#print axioms Flow.gap
#print axioms Flow.parityCost
#print axioms Flow.growth
#print axioms Flow.saturation
#print axioms Flow.forcedBarrier
#print axioms Flow.noAffine
#print axioms Flow.weight
#print axioms Flow.normal
#print axioms Flow.chirp
#print axioms Flow.horizon
#print axioms Flow.ratio
#print axioms Flow.remaining
#print axioms Flow.exactVariance
#print axioms Flow.retained
#print axioms Flow.radius
#print axioms Flow.launchCost
