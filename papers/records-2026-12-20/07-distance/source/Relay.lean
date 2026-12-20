import Mathlib

/-! Squared costs of a window and the shifted window. A transition row
may be signed. Its sum must be one. No distances between sites enter. -/
noncomputable section
namespace CostRelay
variable {I T : Type} [Fintype I] [Fintype T]

def dist2 (x y : T → ℝ) : ℝ := ∑ k, (x k - y k)^2

def bary (p : I → ℝ) (f : I → T → ℝ) : T → ℝ :=
  fun k => ∑ i, p i * f i k

theorem affine_scalar (x y a b : ℝ) :
    (x-a)^2-(x-b)^2 - ((y-a)^2-(y-b)^2) = 2*(b-a)*(x-y) := by ring

/-- Differencing squared distances against one common anchor
turns a nonlinear expression into an affine expression. -/
theorem coordinate (p f z : I → ℝ) (a b : ℝ) (hp : ∑ i, p i=1)
    (e : ∀ i, z i = (f i-a)^2-(f i-b)^2) :
    ((∑ i, p i * f i)-a)^2-((∑ i, p i * f i)-b)^2 =
      ∑ i, p i*z i := by
  have h : ∀ i, p i*z i = 2*(b-a)*(p i*f i)+(a^2-b^2)*p i := by
    intro i
    rw [e]
    ring
  simp_rw [h, Finset.sum_add_distrib, ← Finset.mul_sum, hp]
  ring

theorem cost_equation (p : I → ℝ) (f : I → T → ℝ) (a b : T → ℝ)
    (hp : ∑ i, p i=1) :
    dist2 (bary p f) a - dist2 (bary p f) b =
      ∑ i, p i*(dist2 (f i) a - dist2 (f i) b) := by
  unfold dist2 bary
  simp_rw [← Finset.sum_sub_distrib, Finset.mul_sum]
  rw [Finset.sum_comm (s := Finset.univ (α := I))]
  apply Finset.sum_congr rfl
  intro t _
  exact coordinate p (fun i => f i t) _ (a t) (b t) hp (fun i => rfl)

def test (D : I → I → ℝ) (o : I) (p : I → ℝ) : I → ℝ :=
  fun j => ∑ i, p i*(D i j-D i o)

/-- This is a property of measured costs only. -/
def separates (D : I → I → ℝ) (o : I) : Prop :=
  ∀ z : I → ℝ, (∑ i, z i) = 0 → test D o z = 0 → z=0

theorem unique_row (D : I → I → ℝ) (o : I) (rank : separates D o)
    (p q : I → ℝ) (hp : ∑ i, p i = 1) (hq : ∑ i, q i = 1)
    (eq : test D o p = test D o q) : p = q := by
  apply sub_eq_zero.mp
  apply rank
  · simp [Finset.sum_sub_distrib, hp, hq]
  · funext j
    have e := congrFun eq j
    simp only [test, Pi.sub_apply, sub_mul, Finset.sum_sub_distrib,Pi.zero_apply] at *
    exact sub_eq_zero.mpr e

/-- Even two unrelated record spaces have the same transition row. -/
theorem identify {U : Type} [Fintype U]
    (f : I → T → ℝ) (g : I → U → ℝ)
    (p q : I → ℝ) (hp : ∑ i, p i = 1) (hq : ∑ i, q i = 1)
    (D : I → I → ℝ) (o : I) (rank : separates D o)
    (hf : ∀ i j, dist2 (f i) (f j) = D i j)
    (hg : ∀ i j, dist2 (g i) (g j) = D i j)
    (cross : ∀ j, dist2 (bary p f) (f j) = dist2 (bary q g) (g j)) : p=q := by
  apply unique_row D o rank p q hp hq
  funext j
  have h := congrArg₂ (· - ·) (cross j) (cross o)
  rw [cost_equation p f _ _ hp,cost_equation q g _ _ hq] at h
  simp_rw [hf,hg] at h
  exact h

#print axioms affine_scalar
#print axioms coordinate
#print axioms cost_equation
#print axioms unique_row
#print axioms identify
end CostRelay
