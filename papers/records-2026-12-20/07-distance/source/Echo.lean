import Mathlib

/-! Exact and approximate delay calibration in finite records.
Here p is a positive outcome table, x the tangent to a target change
and u the tangent to a controlled delay. Fixed stochastic readouts act
linearly on all three. Impossible output bins have been removed. -/
noncomputable section
namespace EchoCalibration

variable {ι κ : Type} [Fintype ι] [Fintype κ]

def cost (p x : ι → ℝ) := ∑ i, (x i)^2 / p i
def pair (p x u : ι → ℝ) := ∑ i, x i * u i / p i
def slope (p x u : ι → ℝ) := pair p x u / cost p u
def err (x u : ι → ℝ) (r : ℝ) : ι → ℝ := fun i => x i - r*u i
def residual (p x u : ι → ℝ) := cost p (err x u (slope p x u))
def observe (K : κ → ι → ℝ) (p : ι → ℝ) : κ → ℝ := fun j => ∑ i, K j i*p i

theorem cost_nonneg {p : ι → ℝ} (hp : ∀ i, 0 < p i) (x : ι → ℝ) :
    0 ≤ cost p x :=
  Finset.sum_nonneg fun i _ => div_nonneg (sq_nonneg _) (hp i).le

theorem zero_cost {p x : ι → ℝ} (hp : ∀ i, 0 < p i) :
    cost p x = 0 ↔ ∀ i, x i = 0 := by
  constructor
  · intro h i
    have t := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i _ => div_nonneg (sq_nonneg (x i)) (hp i).le)).mp h i (Finset.mem_univ i)
    exact sq_eq_zero_iff.mp ((div_eq_zero_iff.mp t).resolve_right (hp i).ne')
  · intro h
    simp [cost,h]

theorem expand (p x u : ι → ℝ) (r : ℝ) :
    cost p (err x u r) = cost p x - 2*r*pair p x u + r^2*cost p u := by
  unfold cost pair err
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib,
      ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem min_error {p x u : ι → ℝ} (hu : 0 < cost p u) :
    residual p x u = cost p x - (pair p x u)^2 / cost p u := by
  rw [residual,expand,slope]
  field_simp
  ring

theorem pythagoras {p x u : ι → ℝ} (hu : 0 < cost p u) (r : ℝ) :
    cost p (err x u r) = residual p x u + (r-slope p x u)^2 * cost p u := by
  rw [expand,min_error hu,slope]
  field_simp
  ring

theorem zero_residual {p x u : ι → ℝ} (hp : ∀ i, 0 < p i) :
    residual p x u = 0 ↔ ∀ i, x i = slope p x u * u i := by
  unfold residual
  rw [zero_cost hp]
  simp only [err, sub_eq_zero]

theorem rank_test {p x u : ι → ℝ} (hp : ∀ i, 0 < p i) (hu : 0 < cost p u) :
    cost p x * cost p u - pair p x u ^ 2 = 0 ↔ ∀ i, x i = slope p x u * u i := by
  rw [← zero_residual hp, min_error hu, sub_eq_zero, sub_eq_zero, eq_div_iff hu.ne']

theorem calibration {p x u : ι → ℝ} {r : ℝ} (hu : 0 < cost p u)
    (h : ∀ i, x i = r*u i) :
    slope p x u = r ∧ cost p x / cost p u = r^2 := by
  constructor
  · apply (div_eq_iff hu.ne').mpr
    unfold pair cost
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    rw [h i]
    ring
  · apply (div_eq_iff hu.ne').mpr
    unfold cost
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    rw [h i]
    ring

omit [Fintype κ] in
theorem observe_err (K : κ → ι → ℝ) (x u : ι → ℝ) (r : ℝ) :
    observe K (err x u r) = err (observe K x) (observe K u) r := by
  funext j
  unfold observe err
  rw [Finset.mul_sum,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem common_readout {p x u : ι → ℝ} {r : ℝ} (K : κ → ι → ℝ)
    (h : ∀ i, x i = r*u i) (hK : 0 < cost (observe K p) (observe K u)) :
    slope (observe K p) (observe K x) (observe K u) = r ∧
      cost (observe K p) (observe K x) / cost (observe K p) (observe K u) = r^2 := by
  apply calibration hK
  intro j
  unfold observe
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  rw [h i]
  ring

/-- Fisher contraction in a single output bin, by expanding a square. -/
theorem bin_bound {p : ι → ℝ} (v k : ι → ℝ)
    (hp : ∀ i, 0 < p i) (hk : ∀ i, 0 ≤ k i) (hw : 0 < ∑ i, k i*p i) :
    (∑ i, k i*v i)^2 / (∑ i, k i*p i) ≤ ∑ i, k i*(v i^2/p i) := by
  set w := ∑ i, k i*p i
  set y := ∑ i, k i*v i
  let r := y/w
  have point (i : ι) :
      2*r*(k i*v i) - r^2*(k i*p i) ≤ k i*(v i^2/p i) := by
    have h := mul_nonneg (hk i) (sq_nonneg (v i-r*p i))
    have q := hp i
    field_simp
    nlinarith
  have all := Finset.sum_le_sum (s:=Finset.univ) (fun i _ => point i)
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum] at all
  have coeff : y^2/w = 2*r*y - r^2*w := by
    dsimp [r]
    field_simp
    ring
  rw [coeff]
  exact all

theorem contraction {p : ι → ℝ} {K : κ → ι → ℝ}
    (hp : ∀ i, 0 < p i) (ho : ∀ j, 0 < observe K p j)
    (hk : ∀ j i, 0 ≤ K j i) (hs : ∀ i, ∑ j, K j i = 1) (v : ι → ℝ) :
    cost (observe K p) (observe K v) ≤ cost p v := by
  have h := Finset.sum_le_sum (s:=Finset.univ)
    (fun j _ => bin_bound v (K j) hp (hk j) (ho j))
  rw [Finset.sum_comm (f:=fun j i => K j i*(v i^2 / p i))] at h
  simp only [← Finset.sum_mul,hs,one_mul] at h
  exact h

theorem robust {p x u : ι → ℝ} {K : κ → ι → ℝ}
    (hp : ∀ i, 0 < p i) (ho : ∀ j, 0 < observe K p j)
    (hk : ∀ j i, 0 ≤ K j i) (hs : ∀ i, ∑ j, K j i = 1)
    (hK : 0 < cost (observe K p) (observe K u)) :
    (slope p x u - slope (observe K p) (observe K x) (observe K u))^2 ≤
      residual p x u / cost (observe K p) (observe K u) := by
  apply (le_div_iff₀ hK).mpr
  have h := contraction hp ho hk hs (err x u (slope p x u))
  rw [observe_err,pythagoras hK] at h
  exact (le_add_of_nonneg_left (cost_nonneg ho _)).trans h

/-- Optimize a translated quadratic bound, including identical retained costs. -/
theorem quadratic_bound {c d R a b : ℝ}
    (hd : 0 < d) (le : d ≤ c)
    (bound : ∀ t : ℝ, (t-b)^2 * d ≤ R + (t-a)^2 * c) :
    (a-b)^2 ≤ R * (1/d - 1/c) := by
  have hc := hd.trans_le le
  rcases le.eq_or_lt with h|h
  · subst d
    by_cases eq : a = b
    · simp [eq]
    · have han : a-b ≠ 0 := sub_ne_zero.mpr eq
      have pos : 0 < c*(a-b)^2 := mul_pos hc (sq_pos_of_ne_zero han)
      set t := a+R/(2*c*(a-b))
      have key : (t-b)^2*c - (t-a)^2*c = c*(a-b)^2+R := by
        dsimp [t]
        field_simp
        ring
      linarith [bound t]
  · have hcd := sub_pos.mpr h
    set t := a+(a-b)*d/(c-d)
    have key : (t-b)^2*d - (t-a)^2*c = (a-b)^2*c*d/(c-d) := by
      dsimp [t]
      field_simp
      ring
    have k : (a-b)^2*c*d/(c-d) ≤ R := by linarith [bound t]
    have kk := (div_le_iff₀ hcd).mp k
    field_simp
    linarith

/-- A stochastic receiver cannot bias the slope when it preserves delay
information. For lossy receivers this bounds the bias by the residual
times the change in inverse information. -/
theorem sharp {p x u : ι → ℝ} {K : κ → ι → ℝ}
    (hp : ∀ i, 0 < p i) (ho : ∀ j, 0 < observe K p j)
    (hk : ∀ j i, 0 ≤ K j i) (hs : ∀ i, ∑ j, K j i = 1)
    (hK : 0 < cost (observe K p) (observe K u)) :
    (slope p x u - slope (observe K p) (observe K x) (observe K u))^2 ≤
      residual p x u * (1 / cost (observe K p) (observe K u) - 1 / cost p u) := by
  have hcost := contraction hp ho hk hs u
  apply quadratic_bound hK hcost
  intro t
  have h := contraction hp ho hk hs (err x u t)
  rw [observe_err,pythagoras hK,pythagoras (hK.trans_le hcost)] at h
  exact (le_add_of_nonneg_left (cost_nonneg ho _)).trans h

/-- If the retained residual can be measured, only the loss of residual
information appears in the sharp bound. -/
theorem residual_loss {p x u : ι → ℝ} {K : κ → ι → ℝ}
    (hp : ∀ i, 0 < p i) (ho : ∀ j, 0 < observe K p j)
    (hk : ∀ j i, 0 ≤ K j i) (hs : ∀ i, ∑ j, K j i = 1)
    (hK : 0 < cost (observe K p) (observe K u)) :
    (slope p x u - slope (observe K p) (observe K x) (observe K u))^2 ≤
      (residual p x u - residual (observe K p) (observe K x) (observe K u)) *
      (1 / cost (observe K p) (observe K u) - 1 / cost p u) := by
  have hcost := contraction hp ho hk hs u
  apply quadratic_bound hK hcost
  intro t
  have h := contraction hp ho hk hs (err x u t)
  rw [observe_err,pythagoras hK,pythagoras (hK.trans_le hcost)] at h
  linarith

theorem residual_monotone {p x u : ι → ℝ} {K : κ → ι → ℝ}
    (hp : ∀ i, 0 < p i) (ho : ∀ j, 0 < observe K p j)
    (hk : ∀ j i, 0 ≤ K j i) (hs : ∀ i, ∑ j, K j i = 1)
    (hK : 0 < cost (observe K p) (observe K u)) :
    residual (observe K p) (observe K x) (observe K u) ≤ residual p x u := by
  have h := contraction hp ho hk hs (err x u (slope p x u))
  rw [observe_err,pythagoras hK] at h
  exact (le_add_of_nonneg_right (mul_nonneg (sq_nonneg _) hK.le)).trans h

/-- The two complementary bins of any informative binary detector
give the ratio of event derivatives. -/
theorem binary_slope {a v : ℝ} (ha : 0 < a) (hb : a < 1) (hv : v ≠ 0) (z : ℝ) :
    (z*v/a+(-z)*(-v)/(1-a))/(v^2/a+(-v)^2/(1-a)) = z/v := by
  have hb' := sub_pos.mpr hb
  have hz : 0 < v^2/a+(-v)^2/(1-a) := by positivity
  apply (div_eq_div_iff hz.ne' hv).mpr
  ring

omit [Fintype ι] in
/-- Every informative binary event having slope r forces a single delay
tangent. Test singletons, then pair each blind atom with an active one. -/
theorem binary_converse {x u : ι → ℝ} {r : ℝ}
    (active : ∃ j, u j ≠ 0)
    (agree : ∀ s : Finset ι, (∑ i ∈ s, u i) ≠ 0 →
      (∑ i ∈ s, x i) / (∑ i ∈ s, u i) = r) :
    ∀ i, x i = r * u i := by
  classical
  have single (j : ι) (hj : u j ≠ 0) : x j = r * u j := by
    apply (div_eq_iff hj).mp
    simpa using agree {j} (by simpa using hj)
  intro i
  by_cases hi : u i = 0
  · obtain ⟨j,hj⟩ := active
    have hn : i ≠ j := by intro h; subst i; contradiction
    have both : (x i+x j)/u j = r := by
      simpa [hn,hi] using agree {i,j} (by simpa [hn,hi] using hj)
    rw [hi,mul_zero]
    linarith [(div_eq_iff hj).mp both,single j hj]
  · exact single i hi

/-- Recover the proper radial factor from independently calibrated response
and reciprocal clock readings, on one static ray with positive travel time. -/
theorem proper {N n B t : ℝ} (hN : 0 < N) (hn : 0 < n) (ht : 0 < t) :
    ((2*n*t)/(2*N*t)) * (2*N*B/n) / 2 = B := by
  field_simp

#print axioms cost_nonneg
#print axioms zero_cost
#print axioms expand
#print axioms min_error
#print axioms pythagoras
#print axioms zero_residual
#print axioms rank_test
#print axioms calibration
#print axioms observe_err
#print axioms common_readout
#print axioms bin_bound
#print axioms contraction
#print axioms robust
#print axioms quadratic_bound
#print axioms sharp
#print axioms residual_loss
#print axioms residual_monotone
#print axioms binary_slope
#print axioms binary_converse
#print axioms proper
end EchoCalibration
