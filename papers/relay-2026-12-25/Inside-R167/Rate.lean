import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

open Filter Topology

namespace Rate

theorem outside {x y t : ℝ} (tt : 1≤t) (live : 0≤y)
    (drift : (t+3)*y ≤ t*x) : y*(t+1)^2 ≤ x*t^2 := by
  calc
    _ ≤ y*((t+3)*t) := by
      apply mul_le_mul_of_nonneg_left _ live
      nlinarith
    _ = (t+3)*y*t := by ring
    _ ≤ (t*x)*t := mul_le_mul_of_nonneg_right drift (by linarith)
    _ = _ := by ring

theorem interior {x y t b C A : ℝ} (tt : 1≤t) (bb : 0<b)
    (aa : 0≤A) (warm : 4≤b*t) (floor : 4*C≤A*b)
    (now : x*t^2≤A)
    (drift : (1+b/2)*(y*(t+1)^2) ≤ x*t*(t+1)+C) :
    y*(t+1)^2 ≤ A := by
  have low : 0<t := by linarith
  have gap : x*t ≤ A*b/4 := by
    apply le_of_mul_le_mul_right _ low
    have a := mul_le_mul_of_nonneg_left warm aa
    nlinarith
  apply le_of_mul_le_mul_left _ (by linarith : 0<1+b/2)
  nlinarith

theorem bound (d : ℕ → ℝ) (N : ℕ) (b C A : ℝ)
    (bb : 0<b) (aa : 0≤A) (warm : 4≤b*((N:ℝ)+1)) (floor : 4*C≤A*b)
    (live : ∀ n, 0≤d n)
    (start : d N*((N:ℝ)+1)^2≤A)
    (step : ∀ n, N≤n →
      ((n:ℝ)+4)*d (n+1) ≤ ((n:ℝ)+1)*d n ∨
      (1+b/2)*(d (n+1)*((n:ℝ)+2)^2) ≤ d n*((n:ℝ)+1)*((n:ℝ)+2)+C) :
    ∀ n, N≤n → d n*((n:ℝ)+1)^2≤A := by
  intro n hn
  induction n,hn using Nat.le_induction with
  | base => exact start
  | succ n hn ih =>
    have lo : 1≤(n:ℝ)+1 := by simp
    have eq : ((n+1:ℕ):ℝ)+1=(n:ℝ)+1+1 := by simp
    rw [eq]
    have w : 4≤b*((n:ℝ)+1) :=
      warm.trans (mul_le_mul_of_nonneg_left (by exact_mod_cast Nat.add_le_add_right hn 1) bb.le)
    rcases step n hn with h|h
    · apply le_trans (outside lo (live (n+1)) _) ih
      rw [show (n:ℝ)+1+3=n+4 by ring]
      exact h
    · apply interior lo bb aa w floor ih
      rw [show (n:ℝ)+1+1=n+2 by ring]
      exact h

theorem tends (d : ℕ → ℝ) (N : ℕ) (A : ℝ)
    (live : ∀ n, 0≤d n) (upper : ∀ n, N≤n → d n*((n:ℝ)+1)^2≤A) :
    Tendsto d atTop (𝓝 0) := by
  have div : Tendsto (fun n : ℕ => A / ((n:ℝ)+1)^2) atTop (𝓝 0) := by
    apply tendsto_const_nhds.div_atTop
    refine tendsto_atTop_mono (fun n : ℕ => ?_) (tendsto_natCast_atTop_atTop (R := ℝ))
    nlinarith [Nat.cast_nonneg (α:=ℝ) n]
  apply squeeze_zero' (Eventually.of_forall live) _ div
  filter_upwards [eventually_ge_atTop N] with n hn
  exact (le_div_iff₀ (by positivity : (0:ℝ)<((n:ℝ)+1)^2)).mpr (upper n hn)

theorem step {t x y G e b k r : ℝ} (lo : 1≤t) (bb : 0<b)
    (diss : 0≤G) (account : (t+1)*y=t*x-t*G+e)
    (inside : -2*y<e → b*r^2≤G ∧ 2*y≤r^2 ∧ e≤k*r) :
    (t+3)*y≤t*x ∨ (1+b/2)*(y*(t+1)^2)≤x*t*(t+1)+k^2/b := by
  have t0 : 0≤t := by linarith
  by_cases h : e≤ -2*y
  · left
    nlinarith
  right
  obtain ⟨g,u,v⟩ := inside (lt_of_not_ge h)
  have w : (t+1)*y ≤ t*x - (t+1)/2*(b*r^2)+k*r := by
    have hg := mul_le_mul_of_nonneg_left g t0
    have hr := mul_nonneg (sub_nonneg.mpr lo) (mul_nonneg bb.le (sq_nonneg r))
    linarith
  have a := mul_le_mul_of_nonneg_right w (show 0≤t+1 by linarith)
  have c := mul_le_mul_of_nonneg_left u (show 0≤b*(t+1)^2 by positivity)
  have s : k*((t+1)*r) - b*((t+1)*r)^2/4 ≤ k^2/b := by
    rw [le_div_iff₀ bb]
    nlinarith [sq_nonneg (b*((t+1)*r)-2*k)]
  linear_combination a+c/4+s

/-- The entropy proof supplies these scalar conditions. The discrete conclusion
needs no uniform spectral gap for full density matrices near the boundary. -/
theorem convergence (d G e r : ℕ → ℝ) (b k : ℝ)
    (bb : 0<b) (live : ∀ n, 0≤d n) (diss : ∀ n, 0≤G n)
    (account : ∀ n : ℕ, ((n:ℝ)+2)*d (n+1)=
      ((n:ℝ)+1)*d n-((n:ℝ)+1)*G n+e n)
    (inside : ∀ n, -2*d (n+1)<e n →
      b*(r n)^2≤G n ∧ 2*d (n+1)≤(r n)^2 ∧ e n≤k*r n) :
    Tendsto d atTop (𝓝 0) := by
  obtain ⟨N,hN⟩ := exists_nat_gt (4/b)
  let A := max (d N*((N:ℝ)+1)^2) (4*(k^2/b)/b)
  have warm : 4≤b*((N:ℝ)+1) := by
    rw [div_lt_iff₀ bb] at hN
    linarith
  have aa : 0≤A := le_trans (mul_nonneg (live N) (sq_nonneg _)) (le_max_left _ _)
  have floor : 4*(k^2/b)≤A*b := (div_le_iff₀ bb).mp (le_max_right _ _)
  apply tends d N A live
  apply bound d N b (k^2/b) A bb aa warm floor live (le_max_left _ _)
  intro n _
  have a := step (t:=(n:ℝ)+1) (x:=d n) (y:=d (n+1))
    (by simp) bb (diss n) (by rw [show (n:ℝ)+1+1=n+2 by ring]; exact account n) (inside n)
  rw [show (n:ℝ)+1+1=n+2 by ring,show (n:ℝ)+1+3=n+4 by ring] at a
  exact a

end Rate
#print axioms Rate.outside
#print axioms Rate.interior
#print axioms Rate.bound
#print axioms Rate.tends
#print axioms Rate.step
#print axioms Rate.convergence
