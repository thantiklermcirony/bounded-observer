import RemoteRead
noncomputable section
open Contact TwoLabs RemoteRead
namespace Copies

def odds (v : ℝ) := 1-Supply.accept v
def mode (v : ℝ) (k : ℕ) := odds v ^ k
def win (a : ℝ) := (1+advantage a a)/2

theorem rate {v : ℝ} (h : 0 < v) (q : v < 1) : 0 ≤ odds v ∧ odds v ≤ 7/8 := by
  have t := (HeatSpace.parameters h q).2.2.1
  refine ⟨sub_nonneg.mpr t,?_⟩
  rw [odds,Supply.accept,(Supply.weights v).1,Contact.speed]
  nlinarith [sq_nonneg (v^2)]

theorem fourth (a : ℝ) :
    win a = 1-2*a^2+a^6+a^8/2 := by
  unfold win advantage low high
  ring

theorem estimate {v : ℝ} (h : 0 < v) (q : v < 1) (k : ℕ) :
    1-2*((7/8:ℝ)^k)^2 ≤ win (mode v k) := by
  obtain ⟨u,z⟩ := rate h q
  have f : 0 ≤ mode v k := pow_nonneg u _
  have b : (mode v k)^2 ≤ ((7/8:ℝ)^k)^2 :=
    pow_le_pow_left₀ f (pow_le_pow_left₀ u z k) _
  rw [fourth]
  linarith [show 0 ≤ (mode v k)^6 by positivity,show 0 ≤ (mode v k)^8 by positivity]

theorem eight {v : ℝ} (h : 0 < v) (q : v < 1) :
    3/4 < win (mode v 8) ∧ 0 < advantage (mode v 8) (mode v 8) := by
  have w : 3/4 < win (mode v 8) := lt_of_lt_of_le (by norm_num) (estimate h q 8)
  refine ⟨w,?_⟩
  unfold win at w
  linarith

theorem benchmark :
    odds (Evidence.overlap 3 4) = 299047/3125000 ∧
    98168/100000 < win (odds (Evidence.overlap 3 4)) := by
  rw [fourth,odds,Supply.accept,(Supply.weights _).1,Contact.speed,Evidence.overlap]
  norm_num

open Filter Topology in
theorem boost {v : ℝ} (h : 0 < v) (q : v < 1) :
    Tendsto (fun k : ℕ => win (mode v k)) atTop (𝓝 1) := by
  have f : Tendsto (mode v) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (rate h q).1 (by linarith [(rate h q).2])
  have g : Continuous (fun x => 1-2*x^2+x^6+x^8/2 : ℝ → ℝ) := by fun_prop
  simp only [fourth]
  simpa only [Function.comp_def,zero_pow (by decide : 2 ≠ 0),zero_pow (by decide : 6 ≠ 0),
    zero_pow (by decide : 8 ≠ 0),mul_zero,sub_zero,add_zero,zero_div] using
    (g.tendsto 0).comp f

end Copies
#print axioms Copies.rate
#print axioms Copies.fourth
#print axioms Copies.estimate
#print axioms Copies.eight
#print axioms Copies.benchmark
#print axioms Copies.boost
