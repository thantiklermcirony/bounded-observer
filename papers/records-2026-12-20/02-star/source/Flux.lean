import Mathlib

/-!
# Exact equilibrium and window response on a finite graph

The positive-sign graph Laplacian uses real symmetric weights. No positivity,
connectivity or smooth limit is needed. The response functional below is an
input. Its physical interpretation as a geometric area variation is separate.
The field equation on the support of the window is also an explicit input.
-/

noncomputable section
namespace GraphFlux

variable {V : Type*} [Fintype V]

def L (w : V → V → ℝ) (f : V → ℝ) (i : V) : ℝ :=
  ∑ j, w i j * (f i - f j)

def response (w : V → V → ℝ) (W u : V → ℝ) : ℝ :=
  4 * ((∑ i with W i = 0, u i * (-L w W i)) -
       (∑ i with W i ≠ 0, u i * L w W i))

def source (W ρ : V → ℝ) : ℝ := ∑ i, W i * ρ i

variable {w : V → V → ℝ} {W U u ρ : V → ℝ} {κ : ℝ}

/-- Discrete Green identity. Each pair of off-diagonal terms is exchanged
using symmetry. No division by a vertex degree is involved. -/
theorem green (sym : ∀ i j, w i j = w j i) (f g : V → ℝ) :
    (∑ i, f i * L w g i) = ∑ i, g i * L w f i := by
  have flip : (∑ i, ∑ j, f i * w i j * g j) =
      ∑ i, ∑ j, g i * w i j * f j := by
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    rw [sym j i]
    ring
  simp only [L, Finset.mul_sum, mul_sub, Finset.sum_sub_distrib]
  simp only [← mul_assoc]
  rw [flip]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

/-- Joining the inside and outside sums does not require symmetry. -/
theorem combine (w : V → V → ℝ) (W u : V → ℝ) :
    response w W u = -4 * ∑ i, u i * L w W i := by
  have cut := Finset.sum_filter_add_sum_filter_not Finset.univ
    (fun i => W i = 0) (fun i => u i * L w W i)
  unfold response
  rw [← cut]
  simp only [mul_neg, Finset.sum_neg_distrib, ne_eq]
  ring

theorem transfer (sym : ∀ i j, w i j = w j i) (W u : V → ℝ) :
    response w W u = -4 * ∑ i, W i * L w u i := by
  rw [combine, green sym]

/-- Exact defect for arbitrary fields, including fields away from equilibrium. -/
theorem residual (sym : ∀ i j, w i j = w j i) (W u ρ : V → ℝ) (κ : ℝ) :
    response w W u + 4 * κ * source W ρ =
      -4 * ∑ i, W i * (L w u i - κ * ρ i) := by
  rw [transfer sym]
  unfold source
  simp only [mul_sub, Finset.sum_sub_distrib]
  have factor : (∑ i, W i * (κ * ρ i)) = κ * ∑ i, W i * ρ i := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [factor]
  ring

/-- The equation is needed only at vertices where the window is nonzero. -/
theorem balance (sym : ∀ i j, w i j = w j i)
    (eqn : ∀ i, W i ≠ 0 → L w u i = κ * ρ i) :
    response w W u = -4 * κ * source W ρ := by
  have h := residual sym W u ρ κ
  have zero : (∑ i, W i * (L w u i - κ * ρ i)) = 0 := by
    apply Finset.sum_eq_zero
    intro i _
    by_cases hi : W i = 0
    · rw [hi, zero_mul]
    · rw [eqn i hi, sub_self, mul_zero]
  rw [zero] at h
  linarith

/-- A zero integral against every window supported in S detects every
coordinate in S. In particular delta windows suffice for the converse. -/
theorem all_windows_iff (sym : ∀ i j, w i j = w j i)
    (S : Set V) (u ρ : V → ℝ) (κ : ℝ) :
    (∀ W : V → ℝ, (∀ i, W i ≠ 0 → i ∈ S) →
      response w W u = -4 * κ * source W ρ) ↔
    ∀ i ∈ S, L w u i = κ * ρ i := by
  classical
  constructor
  · intro all i hi
    have test := all (fun j => if j = i then 1 else 0) (by
      intro j hj
      by_cases h : j = i
      · exact h.symm ▸ hi
      · simp [h] at hj)
    rw [transfer sym] at test
    simp [source, ite_mul] at test
    linarith
  · intro eqn W inside
    exact balance sym fun i hi => eqn i (inside i hi)

/-- A closed finite graph cannot support a net nonzero source in equilibrium.
An interior equation leaves the exterior free to supply the opposite flux. -/
theorem closed_total (sym : ∀ i j, w i j = w j i)
    (eqn : ∀ i, L w u i = κ * ρ i) : κ * ∑ i, ρ i = 0 := by
  have eq := green sym (fun _ => 1) u
  simp only [eqn, one_mul, ← Finset.mul_sum] at eq
  simpa [L] using eq

/-- If the field perturbation vanishes off the source and LW vanishes on the
source, there is no response. A constant window near the source has this property. -/
theorem local_obstruction (w : V → V → ℝ) (W u ρ : V → ℝ) (κ : ℝ)
    (locality : ∀ i, ρ i = 0 → u i = 0)
    (interior : ∀ i, ρ i ≠ 0 → L w W i = 0)
    (signal : κ * source W ρ ≠ 0) :
    response w W u ≠ -4 * κ * source W ρ := by
  rw [combine]
  have zero : (∑ i, u i * L w W i) = 0 := by
    apply Finset.sum_eq_zero
    intro i _
    by_cases hi : ρ i = 0
    · rw [locality i hi, zero_mul]
    · rw [interior i hi, mul_zero]
  rw [zero, mul_zero, mul_assoc]
  exact Ne.symm (mul_ne_zero (by norm_num) signal)

/-- For a concentrated perturbation the response sees only LW at the source. -/
theorem point_response (w : V → V → ℝ) (W u : V → ℝ) (r : V)
    (locality : ∀ i, i ≠ r → u i = 0) :
    response w W u = -4 * (u r * L w W r) := by
  rw [combine, Finset.sum_eq_single r]
  · intro i _ hi
    rw [locality i hi, zero_mul]
  · simp

/-- This version applies to windows with nonzero Laplacian at the source.
The same point-supported field cannot realize two incompatible window ratios.
Here q is the strength of a source at r, so its two weighted sums are qW(r)
and qU(r). No division by window values or Laplacians is needed. -/
theorem two_window_obstruction (w : V → V → ℝ) (W U u : V → ℝ)
    (r : V) (κ q : ℝ) (locality : ∀ i, i ≠ r → u i = 0)
    (signal : κ * q ≠ 0)
    (incompatible : W r * L w U r ≠ U r * L w W r) :
    ¬ (response w W u = -4 * κ * (q * W r) ∧
       response w U u = -4 * κ * (q * U r)) := by
  rintro ⟨a,b⟩
  rw [point_response w W u r locality] at a
  rw [point_response w U u r locality] at b
  apply incompatible
  apply mul_left_cancel₀ signal
  linear_combination (L w U r / 4) * a - (L w W r / 4) * b

/-- Standard quadratic ball window. D is the squared distance from a fixed
center. Its sublevel sets need not come from any particular metric here. -/
def ball (D : V → ℝ) (R : ℝ) (i : V) : ℝ :=
  max (R ^ 2 - D i) 0 / (2 * R)

omit [Fintype V] in
theorem ball_value (D : V → ℝ) {R : ℝ} (pos : 0 < R) (i : V)
    (inside : D i ≤ R ^ 2) :
    2 * R * ball D R i = R ^ 2 - D i := by
  rw [ball, max_eq_left (sub_nonneg.mpr inside)]
  field_simp

/-- A source and its response both supported strictly inside a ball.
For the field, the one-edge neighborhood must be inside as well. -/
def interior_data (w : V → V → ℝ) (D u ρ : V → ℝ) (R : ℝ) : Prop :=
  (∀ i, ρ i ≠ 0 → D i ≤ R ^ 2) ∧
  (∀ i, u i ≠ 0 → D i ≤ R ^ 2 ∧ ∀ j, w i j ≠ 0 → D j ≤ R ^ 2)

theorem interior_moment (w : V → V → ℝ) (D u ρ : V → ℝ)
    {R : ℝ} (pos : 0 < R) (inside : interior_data w D u ρ R)
    (eqn : response w (ball D R) u = -4 * κ * source (ball D R) ρ) :
    (∑ i, u i * L w D i) =
      κ * ((∑ i, D i * ρ i) - R ^ 2 * ∑ i, ρ i) := by
  have lhs : 2 * R * (∑ i, u i * L w (ball D R) i) =
      -(∑ i, u i * L w D i) := by
    rw [Finset.mul_sum, ← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro i _
    by_cases hi : u i = 0
    · simp [hi]
    obtain ⟨h, hn⟩ := inside.2 i hi
    simp only [L, Finset.mul_sum, ← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro j _
    by_cases hj : w i j = 0
    · simp [hj]
    linear_combination u i * w i j * (ball_value D pos i h) -
      u i * w i j * (ball_value D pos j (hn j hj))
  have rhs : 2 * R * source (ball D R) ρ =
      R ^ 2 * (∑ i, ρ i) - ∑ i, D i * ρ i := by
    rw [source, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    by_cases hi : ρ i = 0
    · simp [hi]
    linear_combination ρ i * (ball_value D pos i (inside.1 i hi))
  rw [combine] at eqn
  linear_combination lhs - κ * rhs + (R / 2) * eqn

/-- A compact disturbance with nonzero net source cannot obey the same law at
two enclosing radii. The field may spread beyond the source. It only needs to
vanish before the boundary layer of the smaller ball. -/
theorem nested_ball_obstruction (w : V → V → ℝ) (D u ρ : V → ℝ)
    (κ : ℝ) {a b : ℝ} (ha : 0 < a) (hab : a < b)
    (inside : interior_data w D u ρ a) (net : κ * (∑ i, ρ i) ≠ 0) :
    ¬ (response w (ball D a) u = -4 * κ * source (ball D a) ρ ∧
       response w (ball D b) u = -4 * κ * source (ball D b) ρ) := by
  rintro ⟨ea, eb⟩
  have less : a ^ 2 < b ^ 2 := by nlinarith
  have outer : interior_data w D u ρ b := by
    refine ⟨fun i hi => (inside.1 i hi).trans less.le, ?_⟩
    intro i hi
    obtain ⟨h, hn⟩ := inside.2 i hi
    exact ⟨h.trans less.le, fun j hj => (hn j hj).trans less.le⟩
  have ma := interior_moment w D u ρ ha inside ea
  have mb := interior_moment w D u ρ (ha.trans hab) outer eb
  apply mul_ne_zero net (sub_ne_zero.mpr less.ne)
  linear_combination ma - mb

#print axioms green
#print axioms combine
#print axioms transfer
#print axioms residual
#print axioms balance
#print axioms all_windows_iff
#print axioms closed_total
#print axioms local_obstruction
#print axioms point_response
#print axioms two_window_obstruction
#print axioms ball_value
#print axioms interior_moment
#print axioms nested_ball_obstruction

end GraphFlux
