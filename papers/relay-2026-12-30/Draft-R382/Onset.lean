import Mathlib

/-! A supporting line for cosine as a function of squared angle, and its
application to the step response of a positive finite spectrum. -/
namespace Onset382
open Real Set
noncomputable section

theorem sine_ray {x y : ℝ} (hx : 0 ≤ x) (hxy : x ≤ y) (hy : y ≤ π) :
    x * sin y ≤ y * sin x := by
  by_cases h0 : y = 0
  · simp [h0]
  have hp : 0 < y := lt_of_le_of_ne (hx.trans hxy) (Ne.symm h0)
  have h := strictConcaveOn_sin_Icc.concaveOn.2 ⟨le_rfl, pi_pos.le⟩
    ⟨hp.le, hy⟩ (sub_nonneg.mpr ((div_le_one hp).mpr hxy))
    (div_nonneg hx hp.le) (sub_add_cancel 1 (x/y))
  simp only [smul_eq_mul, sin_zero, mul_zero, zero_add, div_mul_cancel₀ x h0] at h
  rw [div_mul_eq_mul_div, div_le_iff₀ hp] at h
  simpa only [mul_comm y] using h

theorem upper_ray {a x : ℝ} (ha : 0 < a) (ha' : a ≤ π/2) (hx : a ≤ x) :
    a * sin x ≤ x * sin a := by
  by_cases h : x ≤ π
  · exact sine_ray ha.le hx h
  have low := mul_le_sin ha.le ha'
  have pos : 0 ≤ sin a := sin_nonneg_of_nonneg_of_le_pi ha.le (by linarith [pi_pos])
  have h1 := mul_le_mul_of_nonneg_left low pi_pos.le
  have h2 : π * (2 / π * a) = 2*a := by field_simp
  nlinarith [mul_le_mul_of_nonneg_right (le_of_not_ge h) pos,
    mul_le_mul_of_nonneg_left (sin_le_one x) ha.le]

theorem support {a x : ℝ} (ha : 0 < a) (ha' : a ≤ π/2) (hx : 0 ≤ x) :
    2*a*cos a + sin a * a^2 ≤ 2*a*cos x + sin a * x^2 := by
  let g : ℝ → ℝ := fun y => 2*a*cos y + sin a*y^2
  let v : ℝ → ℝ := fun y => 2*(y*sin a-a*sin y)
  have hd : ∀ y, HasDerivAt g (v y) y := by
    intro y
    dsimp [v,g]
    convert ((hasDerivAt_cos y).const_mul (2*a)).add
      (((hasDerivAt_id' y).pow 2).const_mul (sin a)) using 1
    ring
  have hc : Continuous g := continuous_iff_continuousAt.mpr fun y => (hd y).continuousAt
  rcases le_total x a with h|h
  · have hanti : AntitoneOn g (Icc 0 a) := by
      refine antitoneOn_of_hasDerivWithinAt_nonpos (f' := v) (convex_Icc 0 a)
        hc.continuousOn (fun y _ => (hd y).hasDerivWithinAt) ?_
      intro y hy
      have hya := interior_subset hy
      dsimp [v]
      linarith [sine_ray hya.1 hya.2 (by linarith [pi_pos])]
    exact hanti ⟨hx,h⟩ ⟨ha.le, le_rfl⟩ h
  · have hmono : MonotoneOn g (Ici a) := by
      refine monotoneOn_of_hasDerivWithinAt_nonneg (f' := v) (convex_Ici a)
        hc.continuousOn (fun y _ => (hd y).hasDerivWithinAt) ?_
      intro y hy
      dsimp [v]
      linarith [upper_ray ha ha' (show a ≤ y from interior_subset hy)]
    exact hmono (mem_Ici.mpr (le_refl a)) (mem_Ici.mpr h) h

variable {ι : Type*} [Fintype ι]
def gain (w : ι → ℝ) := ∑ i, w i
def cost (w freq : ι → ℝ) := ∑ i, w i * freq i ^ 2
def step (w freq : ι → ℝ) (t : ℝ) := ∑ i, w i * (1 - cos (t * freq i))

theorem fraction (w freq : ι → ℝ) (t a : ℝ) (ht : 0 ≤ t)
    (ha : 0 < a) (ha' : a ≤ π/2) (hw : ∀ i, 0 ≤ w i) (hf : ∀ i, 0 ≤ freq i)
    (reached : (1-cos a)*gain w ≤ step w freq t) :
    a^2 * gain w ≤ t^2 * cost w freq := by
  have s : 2*a * step w freq t + sin a * a^2 * gain w ≤
      2*a*((1-cos a)*gain w) + sin a * t^2 * cost w freq := by
    unfold step gain cost
    simp only [Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro i _
    have u := support ha ha' (mul_nonneg ht (hf i))
    linarith only [mul_le_mul_of_nonneg_left u (hw i)]
  have hp : 0 < sin a := sin_pos_of_pos_of_lt_pi ha (by linarith [pi_pos])
  apply le_of_mul_le_mul_left _ hp
  linarith only [s, mul_le_mul_of_nonneg_left reached (show 0 ≤ 2*a by positivity)]

theorem half (w freq : ι → ℝ) (t : ℝ) (ht : 0 ≤ t)
    (hw : ∀ i, 0 ≤ w i) (hf : ∀ i, 0 ≤ freq i)
    (reached : gain w/2 ≤ step w freq t) :
    (π/3)^2 * gain w ≤ t^2 * cost w freq := by
  refine fraction w freq t (π/3) ht (by positivity) (by linarith [pi_pos]) hw hf ?_
  rw [cos_pi_div_three]
  linarith

variable {S : Type*} [Fintype S]

def form (K : S → S → ℝ) (x : S → ℝ) := ∑ i, ∑ j, K i j * (x i * x j)

def kernel (z : S → ι → ℝ) (w freq : ι → ℝ) (i j : S) :=
  ∑ a, (w a * freq a ^ 2) * (z i a * z j a)

def weights (z : S → ι → ℝ) (w : ι → ℝ) (x : S → ℝ) (a : ι) :=
  w a * (∑ i, x i * z i a)^2

theorem expand (z : S → ι → ℝ) (w freq : ι → ℝ) (x : S → ℝ) :
    form (kernel z w freq) x = cost (weights z w x) freq := by
  unfold form kernel cost weights
  simp only [Finset.sum_mul]
  conv_lhs =>
    enter [2, i]
    rw [Finset.sum_comm]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl (fun a _ => ?_)
  rw [sq (∑ i, x i * z i a)]
  simp only [Finset.mul_sum, Finset.sum_mul]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  refine Finset.sum_congr rfl (fun j _ => ?_)
  ring

def loss (K : S → S → ℝ) (x y : S → ℝ) :=
  ∑ i, ∑ j, |K i j| * ((x i-x j)^2 + (y i-y j)^2)/2

theorem pair (K : S → S → ℝ) (x y : S → ℝ) (r : ℝ)
    (h : ∀ i, x i ^ 2 + y i ^ 2 = r^2) :
    form K x + form K y ≤ form K (fun _ => r) + loss K x y := by
  unfold form loss
  simp only [← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i _
  apply Finset.sum_le_sum
  intro j _
  have h0 := mul_nonneg (show 0 ≤ K i j + |K i j| by linarith [neg_le_abs (K i j)])
    (add_nonneg (sq_nonneg (x i-x j)) (sq_nonneg (y i-y j)))
  linarith only [h0, congrArg (fun t : ℝ => K i j*t) (h i), congrArg (fun t : ℝ => K i j*t) (h j)]

theorem witness (z : S → ι → ℝ) (w freq : ι → ℝ) (x y : S → ℝ) (r t : ℝ)
    (h : ∀ i, x i ^ 2 + y i ^ 2 = r^2) (ht : 0 ≤ t)
    (hw : ∀ i, 0 ≤ w i) (hf : ∀ i, 0 ≤ freq i)
    (reached : gain (weights z w x) / 2 ≤ step (weights z w x) freq t) :
    (π/3)^2 * gain (weights z w x) ≤
      t^2 * (form (kernel z w freq) (fun _ => r) + loss (kernel z w freq) x y) := by
  have h1 := pair (kernel z w freq) x y r h
  rw [expand, expand z w freq y] at h1
  have hn (a : S → ℝ) (i : ι) : 0 ≤ weights z w a i :=
    mul_nonneg (hw i) (sq_nonneg _)
  have hc : 0 ≤ cost (weights z w y) freq :=
    Finset.sum_nonneg fun i _ => mul_nonneg (hn y i) (sq_nonneg _)
  exact le_trans (half _ _ t ht (hn x) hf reached)
    (mul_le_mul_of_nonneg_left (le_trans (le_add_of_nonneg_right hc) h1) (sq_nonneg t))

theorem heat (F D P τ h M : ℝ)
    (ht : 0 < τ) (hh : h ≠ 0)
    (need : D ≤ F) (cal : M*τ ≤ 3*D/2)
    (work : h^2 * τ^2/2*F - h^2 * τ^3/6*M ≤ P) :
    h^2*τ^2/4*D ≤ P := by
  have hp : 0 < h^2 * τ^2 := mul_pos (sq_pos_of_ne_zero hh) (sq_pos_of_pos ht)
  linarith only [work, mul_le_mul_of_nonneg_left need hp.le, mul_le_mul_of_nonneg_left cal hp.le]

end
end Onset382
#print axioms Onset382.sine_ray
#print axioms Onset382.upper_ray
#print axioms Onset382.support
#print axioms Onset382.fraction
#print axioms Onset382.half

#print axioms Onset382.expand
#print axioms Onset382.pair
#print axioms Onset382.witness
#print axioms Onset382.heat
