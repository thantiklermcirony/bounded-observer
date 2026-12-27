import Mathlib.RingTheory.Polynomial.Cyclotomic.Eval
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Complex.Trigonometric
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Real Finset
namespace Record291
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000

theorem switch_polynomial (u : ℝ) (hu : 0 ≤ u) (h : u ≤ 1) :
    4*u^3-3*u ≤ (2*u^2-1)^2 := by
  have pos : 0 ≤ (1-u)*(1+4*u*(1-u^2)) := by
    have : 0 ≤ 1-u^2 := by nlinarith
    exact mul_nonneg (by linarith) (by positivity)
  linarith

theorem half_saving (x : ℝ) (hx : 0 ≤ x) (h : x ≤ π/2) :
    cos (x+x/2) ≤ cos x^2 := by
  have k := switch_polynomial (cos (x/2))
    (cos_nonneg_of_mem_Icc ⟨by linarith [Real.pi_pos],by linarith⟩) (cos_le_one _)
  rw [← cos_three_mul,← cos_two_mul,show 3*(x/2)=x+x/2 by ring,
    show 2*(x/2)=x by ring] at k
  exact k

theorem switched_bound (x y : ℝ) (hx : 0 ≤ x) (lo : x ≤ y) (hi : y ≤ π/2) :
    cos (y+x/2) ≤ cos x * cos y := by
  have hp := Real.pi_pos
  have sm := Real.strictMonoOn_sin.monotoneOn
    (show x ∈ Set.Icc (-(π/2)) (π/2) from ⟨by linarith,by linarith⟩)
    (show y ∈ Set.Icc (-(π/2)) (π/2) from ⟨by linarith,hi⟩) lo
  have h := half_saving x hx (by linarith)
  have m := Real.strictAntiOn_cos.antitoneOn
    (show x/2 ∈ Set.Icc 0 π from ⟨by linarith,by linarith⟩)
    (show x ∈ Set.Icc 0 π from ⟨hx,by linarith⟩) (by linarith)
  have n := Real.strictAntiOn_cos.antitoneOn
    (show x ∈ Set.Icc 0 π from ⟨hx,by linarith⟩)
    (show y ∈ Set.Icc 0 π from ⟨by linarith,by linarith⟩) lo
  rw [cos_add] at h ⊢
  nlinarith [mul_nonneg (sub_nonneg.mpr m) (sub_nonneg.mpr n),
    mul_le_mul_of_nonneg_right sm (sin_nonneg_of_nonneg_of_le_pi
      (show 0 ≤ x/2 by linarith) (by linarith))]

theorem two_runs (a b x : ℝ) (lo : 0 ≤ x) (ha : x ≤ a) (hb : x ≤ b) (hi : a+b ≤ π/2) :
    cos x * cos (a+b-x) ≤ cos a * cos b := by
  have h := mul_nonneg (sin_nonneg_of_nonneg_of_le_pi
    (show 0 ≤ a-x by linarith) (by linarith [Real.pi_pos]))
    (sin_nonneg_of_nonneg_of_le_pi (show 0 ≤ b-x by linarith) (by linarith [Real.pi_pos]))
  rw [sin_sub,sin_sub] at h
  rw [cos_sub,cos_add,sin_add]
  linear_combination h + (cos a * cos b)*sin_sq_add_cos_sq x

theorem middle (c s u v : ℝ) (hs : s ≤ c) (hu : 0 ≤ sin u) (hv : 0 ≤ sin v) :
    c*cos (u+v) ≤ c*cos u*cos v - s*sin u*sin v := by
  rw [cos_add]
  nlinarith [mul_nonneg (sub_nonneg.mpr hs) (mul_nonneg hu hv)]


theorem first_bayes (p q r : ℝ) (lo : 0 ≤ q) (hi : q ≤ 1) :
    min r ((1-r)*p) ≤ r*q + (1-r)*((1-q)*p) := by
  have a := mul_le_mul_of_nonneg_right (min_le_left r ((1-r)*p)) lo
  have b := mul_le_mul_of_nonneg_right (min_le_right r ((1-r)*p)) (sub_nonneg.mpr hi)
  linarith

theorem first_minimax (p q : ℝ) (hp : 0 ≤ p) :
    p/(1+p) ≤ max q ((1-q)*p) := by
  rw [div_le_iff₀ (by positivity)]
  nlinarith [le_max_right q ((1-q)*p),mul_le_mul_of_nonneg_right
    (le_max_left q ((1-q)*p)) hp]

theorem balanced (p : ℝ) (hp : 0 ≤ p) :
    (1-p/(1+p))*p=p/(1+p) := by
  field_simp
  ring

theorem complete_or_guess (p e : ℝ) :
    p*(1-e)+(1-p)/2=1/2+p*(1/2-e) := by ring


/- A real sign barrier on the occupied energy interval. -/
def barrier : ℕ → ℝ → ℝ
  | 0,_ => 1
  | n+1,x => (π-x)*barrier n (x-π)

theorem barrier_first (n : ℕ) (x : ℝ) (hx : x < π) : 0 < barrier n x := by
  induction n generalizing x with
  | zero => simp [barrier]
  | succ n ih =>
    rw [barrier]
    exact mul_pos (sub_pos.mpr hx) (ih _ (by linarith [Real.pi_pos]))

theorem shift_barrier (n : ℕ) (x : ℝ) :
    sin x * barrier (n+1) x = (x-π)*(sin (x-π)*barrier n (x-π)) := by
  rw [barrier, sin_sub, cos_pi, sin_pi]
  ring

theorem barrier_nonneg (n : ℕ) (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ (n+1:ℝ)*π) :
    0 ≤ sin x * barrier n x := by
  induction n generalizing x with
  | zero =>
    simp only [Nat.cast_zero,zero_add,one_mul] at hi
    rw [barrier, mul_one]
    exact sin_nonneg_of_nonneg_of_le_pi lo hi
  | succ n ih =>
    by_cases h : x < π
    · exact mul_nonneg (sin_nonneg_of_nonneg_of_le_pi lo h.le) (barrier_first _ _ h).le
    · rw [shift_barrier]
      push_cast at hi
      exact mul_nonneg (by linarith) (ih _ (by linarith) (by linarith))

theorem barrier_grid (n : ℕ) (x : ℝ) (lo : 0 ≤ x) (hi : x ≤ (n+1:ℝ)*π)
    (eq : sin x * barrier n x=0) :
    ∃ j : ℕ, j ≤ n+1 ∧ x=j*π := by
  induction n generalizing x with
  | zero =>
    simp only [Nat.cast_zero,zero_add,one_mul] at hi
    by_cases a : x=0
    · exact ⟨0,by decide,by rw [a];simp⟩
    by_cases b : x=π
    · exact ⟨1,by decide,by rw [b];simp⟩
    have w := sin_pos_of_pos_of_lt_pi (lt_of_le_of_ne lo (Ne.symm a)) (lt_of_le_of_ne hi b)
    simp [barrier,w.ne'] at eq
  | succ n ih =>
    by_cases a : x=0
    · exact ⟨0,by omega,by rw [a];simp⟩
    by_cases b : x=π
    · exact ⟨1,by omega,by rw [b];simp⟩
    rcases lt_or_gt_of_ne b with h|h
    · have w := mul_pos (sin_pos_of_pos_of_lt_pi (lt_of_le_of_ne lo (Ne.symm a)) h)
        (barrier_first (n+1) x h)
      exact False.elim (w.ne' eq)
    rw [shift_barrier] at eq
    push_cast at hi
    obtain ⟨j,hj,r⟩ := ih (x-π) (by linarith) (by linarith)
      ((mul_eq_zero.mp eq).resolve_left (by linarith))
    exact ⟨j+1,by omega,by push_cast;linarith⟩

variable {ι : Type*} [Fintype ι]

theorem occupied_grid (n : ℕ) (x w : ι → ℝ)
    (rangeX : ∀ i, 0 ≤ x i ∧ x i ≤ (n+1:ℝ)*π)
    (nw : ∀ i, 0 ≤ w i)
    (moment : ∑ i, w i*(sin (x i)*barrier n (x i))=0)
    (k : ι) (hk : 0 < w k) :
    ∃ j : ℕ, j ≤ n+1 ∧ x k=j*π := by
  have nonneg (i : ι) : 0 ≤ w i*(sin (x i)*barrier n (x i)) :=
    mul_nonneg (nw _) (barrier_nonneg _ _ (rangeX i).1 (rangeX i).2)
  have e := (sum_eq_zero_iff_of_nonneg (s:=univ) (fun i _ => nonneg i)).mp moment k (mem_univ k)
  exact barrier_grid _ _ (rangeX k).1 (rangeX k).2 ((mul_eq_zero.mp e).resolve_left hk.ne')

theorem clock_width (n : ℕ) (x w : ι → ℝ)
    (low : ∀ i, 0 ≤ x i) (nw : ∀ i, 0 ≤ w i)
    (k : ι) (hk : 0 < w k) (base : x k=0)
    (B : ℝ) (cap : ∀ i, x i ≤ B)
    (moments : ∀ h : ℝ, ∑ i, w i*(sin (x i+h)*barrier n (x i+h))=0) :
    (n+1:ℝ)*π ≤ B := by
  by_contra! he
  let h := min (((n+1:ℝ)*π-B)/2) (π/2)
  have ph : 0 < h := lt_min (by linarith) (by linarith [Real.pi_pos])
  have sh : h < π := lt_of_le_of_lt (min_le_right _ _) (by linarith [Real.pi_pos])
  have cap' : ∀ i, 0 ≤ x i+h ∧ x i+h ≤ (n+1:ℝ)*π := by
    intro i
    have a : h ≤ ((n+1:ℝ)*π-B)/2 := min_le_left _ _
    constructor <;> linarith [low i,cap i]
  obtain ⟨j,_,eq⟩ := occupied_grid n (fun i => x i+h) w cap' nw (moments h) k hk
  cases j with
  | zero =>
    rw [Nat.cast_zero] at eq
    linarith
  | succ j =>
    push_cast at eq
    have m : 0 ≤ (j:ℝ)*π := by positivity
    linarith

theorem controlled_leakage (a q b ε : ℝ) (h : |a-q|≤b) (u : |q|≤ε) :
    |a| ≤ b+ε := by
  rw [show a=a-q+q by ring]
  exact le_trans (abs_add_le _ _) (add_le_add h u)


theorem moment_dual (a b e : ι → ℝ) (h : ∑ i, a i*b i=0)
    (total : ∑ i, a i^2 ≤ 1) (cap : ∑ i, (e i-b i)^2 ≤ 1) :
    |∑ i, a i*e i| ≤ 1 := by
  have u : 0 ≤ ∑ i, (a i+(e i-b i))^2 := sum_nonneg (fun _ _ => sq_nonneg _)
  have v : 0 ≤ ∑ i, (a i-(e i-b i))^2 := sum_nonneg (fun _ _ => sq_nonneg _)
  simp only [add_sq (a _),sub_sq (a _),mul_assoc,mul_sub,Finset.sum_add_distrib,
      Finset.sum_sub_distrib,← Finset.mul_sum] at u v
  rw [abs_le]
  constructor <;> linarith

theorem probability_gap (a b : ℝ) (h : 1-a ≤ 2*b) :
    1-a^2 ≤ 4*b := by
  nlinarith [sq_nonneg (1-a)]


theorem clock_cost (D b p : ℝ) (hd : 0 < D)
    (h : (1-p)^2+p*D^2 ≤ (1-p+D^2*b^2/2)^2) :
    (1-D^2*b^4/4)/(1+b^2) ≤ 1-p := by
  rw [div_le_iff₀ (by positivity)]
  apply le_of_mul_le_mul_left _ (sq_pos_of_pos hd)
  linarith

theorem phase_cost (x L : ℝ) (geodesic : π^2 ≤ L^2+(x-π)^2) :
    x*(2*π-x) ≤ L^2 := by linarith

theorem least_motion (n : ℝ) (hn : 0<n) :
    (2*π/n)*(2*π-2*π/n) = (2*π)^2*(n-1)/n^2 := by
  field_simp

theorem sparse_cost (x : ℝ) (k : ℤ) :
    x*(1-x)+(2*x-1)*(x+(k:ℝ)) ≤ (x+(k:ℝ))^2 := by
  have h : 0 ≤ (k:ℝ)*((k:ℝ)+1) := by
    rcases (show k ≤ -1 ∨ 0 ≤ k by omega) with a|a
    · have w : (k:ℝ) ≤ -1 := by exact_mod_cast a
      exact mul_nonneg_of_nonpos_of_nonpos (by linarith) (by linarith)
    · have w : (0:ℝ) ≤ k := by exact_mod_cast a
      positivity
  linarith

theorem endpoint_loss (p δ : ℝ) :
    1-(1-2*p*(1-cos δ))^2=4*p*(1-cos δ)*(1-p*(1-cos δ)) := by ring

theorem interpolating_weights (m : ℕ) (e : Fin (m+1) → ℝ)
    (weighted : ∑ i : Fin (m+1), (m.choose i.val:ℝ)*e i = 2) :
    ∑ i : Fin (m+1), (m.choose i.val:ℝ)*(2/(2:ℝ)^m-e i) = 0 := by
  simp only [mul_sub,sum_sub_distrib,← Finset.sum_mul,weighted]
  have h : ∑ i : Fin (m+1), (m.choose i.val:ℝ) = (2:ℝ)^m := by
    rw [Fin.sum_univ_eq_sum_range (fun i => (m.choose i:ℝ)) (m+1)]
    exact_mod_cast Nat.sum_range_choose m
  rw [h]
  field_simp
  ring


/- Evaluation at one turns spectral factors into dimension constraints.
   The construction of the factors from the Fourier support is on paper. -/
open Polynomial

theorem dimension_from_factors {α : Type*} (s : Finset α)
    (P : α → ℤ[X]) (r : α → ℕ) (A : ℤ[X]) (N d : ℤ)
    (pos : 0 < N) (base : ∏ i ∈ s, (P i).eval 1 = N)
    (size : A.eval 1 = N*d)
    (div : (∏ i ∈ s, (P i)^(r i+1)) ∣ A) :
    (∏ i ∈ s, ((P i).eval 1)^(r i)) ∣ d := by
  let f := Polynomial.evalRingHom (1:ℤ)
  have h := map_dvd f div
  rw [map_prod] at h
  simp only [Polynomial.eval_pow,Polynomial.eval_mul,pow_succ,prod_mul_distrib,f,Polynomial.coe_evalRingHom,base,size] at h
  rw [mul_comm _ N] at h
  exact (mul_dvd_mul_iff_left pos.ne').mp h

theorem twelve_readings {d : ℤ} (A : ℤ[X]) (size : A.eval 1=12*d)
    (div : (cyclotomic 2 ℤ)^6*(cyclotomic 3 ℤ)^4*(cyclotomic 4 ℤ)^3 ∣ A) :
    (3456:ℤ) ∣ d := by
  have h := map_dvd (Polynomial.evalRingHom (1:ℤ)) div
  have k : (cyclotomic 4 ℤ).eval 1 = 2 := by
    simpa using (eval_one_cyclotomic_prime_pow (R:=ℤ) (p:=2) 1)
  have u : (cyclotomic 2 ℤ).eval 1 = 2 := by
    simp
  have v : (cyclotomic 3 ℤ).eval 1 = 3 := by
    simp
  simp only [Polynomial.coe_evalRingHom,eval_mul,eval_pow,k,u,v,size] at h
  apply (mul_dvd_mul_iff_left (show (12:ℤ) ≠ 0 by decide)).mp
  norm_num at h ⊢
  exact h

theorem prime_readings {p : ℕ} [Fact p.Prime] {d : ℤ} (A : ℤ[X]) (j : ℕ)
    (size : A.eval 1=(p:ℤ)*d) (div : (cyclotomic p ℤ)^(j+1) ∣ A) :
    (p:ℤ)^j ∣ d := by
  have h := map_dvd (Polynomial.evalRingHom (1:ℤ)) div
  simp only [Polynomial.coe_evalRingHom,eval_pow,eval_one_cyclotomic_prime,size] at h
  rw [pow_succ'] at h
  have pos := (Fact.out (p:=p.Prime)).pos
  exact (mul_dvd_mul_iff_left (show (p:ℤ) ≠ 0 by positivity)).mp h

theorem no_small_room (N d k : ℕ) (h : N^k ∣ d) (hd : 0<d) :
    ¬ d < N^k := not_lt.mpr (Nat.le_of_dvd hd h)

theorem error_certificate (complete success : ℝ) (h : success ≤ 1)
    (hp : 0 ≤ complete) (late : complete ≤ (986/1000)^2) :
    complete*success+(1-complete)/2 ≤ 986098/1000000 := by
  linarith [mul_le_mul_of_nonneg_left h hp]

theorem amplitude_saving (p : ℝ) (z : ℝ)
    (loss : p ≤ 640*Real.exp z) (a : ℝ) (h : 1-a ≤ 2*p) :
    1-2560*Real.exp z ≤ a^2 := by
  linarith [probability_gap a p h]


theorem cut_average (D a c m x : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (hm : c ≤ m) (hx : x ≤ -a) (avg : 2-2*x*m ≤ 4*D) :
    1+a*c ≤ 2*D := by
  have : 0 ≤ m := hc.trans hm
  linarith [mul_le_mul_of_nonneg_right hx this, mul_le_mul_of_nonneg_left hm ha]

theorem cut_floor (D a c y : ℝ) (ha : 0 ≤ a) (hc : 0 ≤ c)
    (hy : 0 ≤ y) (root : 2*y^2+a*y=1) (miss : c^2=1-D)
    (avg : 1+a*c ≤ 2*D) :
    1-y^2 ≤ D := by
  by_contra! h
  have hcy : y < c := by nlinarith
  nlinarith [mul_nonneg ha (sub_nonneg.mpr hcy.le)]

theorem cut_root (a : ℝ) : 2*((√(a^2+8)-a)/4)^2+a*((√(a^2+8)-a)/4)=1 := by
  linarith [Real.sq_sqrt (show 0 ≤ a^2+8 by positivity)]


theorem interval_trace (m e c p : ℝ)
    (hm : 0 < m) (lo : 1-e^2 ≤ c) (hi : c ≤ m*(1-p)) :
    p ≤ 1-(1-e^2)/m := by
  have h : (1-e^2)/m ≤ 1-p := (div_le_iff₀ hm).mpr (by linarith)
  linarith

theorem twelve_five (p c : ℝ)
    (lo : 1-((2:ℝ)^5/120+2^7/5040)^2 ≤ c) (hi : c ≤ 5*(1-p)) :
    p ≤ 405364/496125 := by
  linarith

theorem twelve_six (r : ℝ) (h : r ≤ ((2:ℝ)^6/720+2^6/720)^2) :
    1961/2025 ≤ 1-r := by
  linarith

end

#print axioms switch_polynomial
#print axioms half_saving
#print axioms switched_bound
#print axioms two_runs
#print axioms middle
#print axioms first_bayes
#print axioms first_minimax
#print axioms balanced
#print axioms complete_or_guess
#print axioms barrier_first
#print axioms shift_barrier
#print axioms barrier_nonneg
#print axioms barrier_grid
#print axioms occupied_grid
#print axioms clock_width
#print axioms controlled_leakage
#print axioms moment_dual
#print axioms probability_gap
#print axioms clock_cost
#print axioms phase_cost
#print axioms least_motion
#print axioms sparse_cost
#print axioms endpoint_loss
#print axioms interpolating_weights
#print axioms dimension_from_factors
#print axioms twelve_readings
#print axioms prime_readings
#print axioms no_small_room
#print axioms error_certificate
#print axioms amplitude_saving
#print axioms cut_average
#print axioms cut_floor
#print axioms cut_root
#print axioms interval_trace
#print axioms twelve_five
#print axioms twelve_six
end Record291
