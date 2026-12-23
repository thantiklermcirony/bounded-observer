import Mathlib.Analysis.Real.Sqrt
import Mathlib.Topology.Algebra.Order.Field
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

namespace WaveThreshold

theorem slope (a b c d : ℝ) (h : a*d-b*c=1) :
    (a*a+b*b)*(c*c+d*d)-(a*c+b*d)^2=1 := by
  rw [show (a*a+b*b)*(c*c+d*d)-(a*c+b*d)^2=(a*d-b*c)^2 by ring,h]
  norm_num

theorem wronskian (a b y p v q k : ℝ) :
    (k*p)*q + y*(-k*b*v) - (-k*a*y)*v - p*(k*q) = k*(a-b)*y*v := by ring

theorem contrast (a b u v : ℝ) (ha : 0<a) (hb : 0<b) :
    ((a+b)^2+(u-v)^2)/(4*a*b) =
    1+((a-b)^2+(u-v)^2)/(4*a*b) := by
  field_simp
  ring

theorem gaussian (a b : ℝ) (ha : 0<a) (hb : 0<b) :
    4*a*b/(a+b)^2 = 1-((a-b)/(a+b))^2 := by
  have h : 0<a+b := by linarith
  field_simp
  ring

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem projected (x y : E) (hx : ‖x‖=1) (hy : ‖y‖=1) :
    ‖y - (inner ℝ x y) • x‖^2 = 1-(inner ℝ x y)^2 := by
  rw [norm_sub_sq_real, real_inner_smul_right, real_inner_comm y x, norm_smul,
      hx,hy,mul_one,Real.norm_eq_abs,sq_abs]
  ring

theorem mean_gap (x y u v : E) (r s f : ℝ)
    (hx : inner ℝ x x = 1) (hy : inner ℝ y y = 1)
    (hr : inner ℝ u x = r) (hs : inner ℝ y v = s)
    (h : inner ℝ u y = inner ℝ x v) (hf : inner ℝ x y = f) :
    (s-r)*f =
      inner ℝ (u-r • x) (y-f • x) - inner ℝ (x-f • y) (v-s • y) := by
  simp only [inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
             hr,hs,h,hf,hx,hy]
  ring

theorem critical (F d t r : ℝ)
    (hf : 0 ≤ F) (hd : 0 ≤ d)
    (he : d*F ≤ t*r) (hn : r^2=1-F^2) :
    (d^2+t^2)*F^2 ≤ t^2 := by
  have hh := pow_le_pow_left₀ (mul_nonneg hd hf) he 2
  rw [mul_pow,mul_pow,hn] at hh
  linarith

theorem dose (a z e : ℝ) (hz : z ≠ 0) :
    a*e^4/z^2=(a/z)*(e^4/z) := by field_simp

theorem critical_cost (z e g a r : ℝ) (he : e ≠ 0)
    (hv : z^2=a*g*e^4) (hz : z ≠ 0) (hr : r=(a/z)^2) :
    z^2/e^8=g^2*r := by
  rw [hr]
  field_simp
  nlinarith [congrArg (fun w : ℝ => w^2) hv]

open Filter Topology

/-- m = |drive| / sqrt h, t = sqrt h / strength^4, δ can bound both the
mean error after rescaling and the calibration remainder. The inputs are
the two memory-only upper bounds and the calibrated lower bound. -/
theorem threshold {m t δ f p q : ℕ → ℝ} (C : ℝ)
    (hδ : Tendsto δ atTop (𝓝 0))
    (hm : ∀ n, 0 ≤ m n) (ht : ∀ n, 0 ≤ t n)
    (hf : ∀ n, f n ≤ 1)
    (hread : ∀ n, 3 * p n ≤ 1 + 2 * f n)
    (hgap : ∀ n, m n * f n ≤ C * (Real.sqrt (1 - (f n)^2) + δ n))
    (hsignal : ∀ n, t n * (p n - 1/3 - C*(m n + (m n)^2)) ≤ C * m n)
    (hcal : ∀ n, 1-C*(t n+(t n)^2+δ n) ≤ q n ∧ q n ≤ 1)
    (hopt : ∀ n, q n ≤ p n) :
    Tendsto p atTop (𝓝 1) ↔ Tendsto (fun n => (t n)^2) atTop (𝓝 0) := by
  have hc : Tendsto (fun _ : ℕ => C) atTop (𝓝 C) := tendsto_const_nhds
  have h1 : Tendsto (fun _ : ℕ => (1:ℝ)) atTop (𝓝 1) := tendsto_const_nhds
  have h0 : Tendsto (fun _ : ℕ => (0:ℝ)) atTop (𝓝 0) := tendsto_const_nhds
  constructor
  · intro hp
    have hF : Tendsto f atTop (𝓝 1) := by
      have l : Tendsto (fun n => (3*p n-1)/2) atTop (𝓝 1) := by
        convert (((tendsto_const_nhds (x:=(3:ℝ))).mul hp).sub h1).div_const 2 using 1
        norm_num
      exact tendsto_of_tendsto_of_tendsto_of_le_of_le l h1
        (fun n => by dsimp; linarith [hread n]) hf
    have hz : Tendsto (fun n => C*(Real.sqrt (1-(f n)^2)+δ n)) atTop (𝓝 0) := by
      simpa using hc.mul (((h1.sub (hF.pow 2)).sqrt).add hδ)
    have hM : Tendsto m atTop (𝓝 0) := by
      have b := hz.div hF (by norm_num)
      rw [zero_div] at b
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le' h0 b (Eventually.of_forall hm) ?_
      filter_upwards [hF.eventually_const_lt (show (0:ℝ)<1 by norm_num)] with n hn
      exact (le_div_iff₀ hn).mpr (hgap n)
    have hl : Tendsto (fun n => p n - 1/3 - C*(m n+(m n)^2)) atTop (𝓝 (1-1/3)) := by
      simpa using (hp.sub (tendsto_const_nhds (x:=(1/3:ℝ)))).sub (hc.mul (hM.add (hM.pow 2)))
    have hT : Tendsto t atTop (𝓝 0) := by
      have b := (hc.mul hM).div hl (by norm_num)
      rw [mul_zero, zero_div] at b
      refine tendsto_of_tendsto_of_tendsto_of_le_of_le' h0 b (Eventually.of_forall ht) ?_
      filter_upwards [hl.eventually_const_lt (show (0:ℝ)<1-1/3 by norm_num)] with n hn
      exact (le_div_iff₀ hn).mpr (hsignal n)
    simpa using hT.pow 2
  · intro hsq
    have hT : Tendsto t atTop (𝓝 0) := by
      simpa [Real.sqrt_sq (ht _)] using hsq.sqrt
    have l : Tendsto (fun n => 1-C*(t n+(t n)^2+δ n)) atTop (𝓝 1) := by
      simpa using h1.sub (hc.mul ((hT.add hsq).add hδ))
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le l h1
      (fun n => (hcal n).1.trans (hopt n)) ?_
    intro n
    dsimp
    linarith [hf n, hread n]

end WaveThreshold
#print axioms WaveThreshold.slope
#print axioms WaveThreshold.wronskian
#print axioms WaveThreshold.contrast
#print axioms WaveThreshold.gaussian
#print axioms WaveThreshold.projected
#print axioms WaveThreshold.mean_gap
#print axioms WaveThreshold.critical
#print axioms WaveThreshold.dose
#print axioms WaveThreshold.critical_cost
#print axioms WaveThreshold.threshold
