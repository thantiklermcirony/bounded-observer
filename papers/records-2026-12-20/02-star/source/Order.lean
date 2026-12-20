import Mathlib

/-!
# Endpoint order on a flat edge

Two contractions agree at equal densities. For unequal densities the first
has an exact negative residual. Among their affine combinations only the
second attains the target. No claim about other possible rules is needed.
-/

noncomputable section
namespace EdgeOrder

def mu (g K q : ℝ) := g + 2 * K * q
def a (g K q : ℝ) := q / (2 * mu g K q)
def target (x y : ℝ) := (x + y) / 2
def usual (g K x y : ℝ) := a g K x * mu g K y + a g K y * mu g K x
def swapped (g K x y : ℝ) := a g K y * mu g K y + a g K x * mu g K x
def blend (g K x y s : ℝ) :=
  (1 - s) * usual g K x y + s * swapped g K x y

variable {g K x y : ℝ}

theorem mu_pos (hg : 0 < g) (hK : 0 < K) (hx : 0 < x) : 0 < mu g K x := by
  unfold mu
  positivity

theorem usual_residual (hg : 0 < g) (hK : 0 < K) (hx : 0 < x) (hy : 0 < y) :
    usual g K x y - target x y =
      -g * K * (x - y)^2 / (mu g K x * mu g K y) := by
  have ux := mu_pos hg hK hx
  have uy := mu_pos hg hK hy
  unfold usual a target
  field_simp
  unfold mu
  ring

theorem usual_negative (hg : 0 < g) (hK : 0 < K) (hx : 0 < x) (hy : 0 < y)
    (different : x ≠ y) : usual g K x y - target x y < 0 := by
  rw [usual_residual hg hK hx hy, neg_mul, neg_mul, neg_div]
  have sqpos := sq_pos_of_ne_zero (sub_ne_zero.mpr different)
  exact neg_neg_of_pos (div_pos (mul_pos (mul_pos hg hK) sqpos)
    (mul_pos (mu_pos hg hK hx) (mu_pos hg hK hy)))

theorem swapped_residual (hg : 0 < g) (hK : 0 < K) (hx : 0 < x) (hy : 0 < y) :
    swapped g K x y - target x y = 0 := by
  have ux := mu_pos hg hK hx
  have uy := mu_pos hg hK hy
  unfold swapped a target
  field_simp
  ring

theorem blend_residual (hg : 0 < g) (hK : 0 < K) (hx : 0 < x) (hy : 0 < y)
    (s : ℝ) : blend g K x y s - target x y =
      (1 - s) * (usual g K x y - target x y) := by
  unfold blend
  rw [sub_eq_zero.mp (swapped_residual hg hK hx hy)]
  ring

/-- The result holds for all real blend weights and hence for convex weights. -/
theorem blend_exact_iff (hg : 0 < g) (hK : 0 < K) (hx : 0 < x) (hy : 0 < y)
    (different : x ≠ y) (s : ℝ) : blend g K x y s = target x y ↔ s = 1 := by
  rw [← sub_eq_zero, blend_residual hg hK hx hy, mul_eq_zero,
    or_iff_left (usual_negative hg hK hx hy different).ne, sub_eq_zero, eq_comm]

theorem equal_density (hg : 0 < g) (hK : 0 < K) (hx : 0 < x) (s : ℝ) :
    blend g K x x s = target x x := by
  rw [← sub_eq_zero, blend_residual hg hK hx hx, usual_residual hg hK hx hx]
  simp

#print axioms mu_pos
#print axioms usual_residual
#print axioms usual_negative
#print axioms swapped_residual
#print axioms blend_residual
#print axioms blend_exact_iff
#print axioms equal_density

end EdgeOrder
