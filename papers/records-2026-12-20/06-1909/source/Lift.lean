import Mathlib

/-! Real tangent coordinates. A complex cell is represented by all of
its real and imaginary components. The squared distance is the norm of
the full preparation, including the unobserved components. -/
noncomputable section
namespace LiftCost
variable {ι : Type} [Fintype ι]

def size (x : ι → ℝ) := ∑ i, (x i)^2
def delta (x z : ι → ℝ) := 2*∑ i, x i * z i

theorem attainable (x : ι → ℝ) (hx : 0 < size x) (d : ℝ) :
    delta x (fun i => d/(2*size x)*x i) = d := by
  unfold delta
  simp_rw [show ∀ i, x i * (d / (2 * size x) * x i) =
    d / (2 * size x) * (x i)^2 from fun i => by ring]
  rw [← Finset.mul_sum]
  change 2*(d/(2*size x)*size x)=d
  field_simp

theorem split (x z : ι → ℝ) (hx : 0 < size x) :
    4*size z = (delta x z)^2/size x +
     4*size (fun i => z i - delta x z/(2*size x)*x i) := by
  set a := delta x z/(2*size x)
  have aux : size (fun i => z i - a*x i) = size z-a*delta x z+a^2*size x := by
    unfold size delta
    rw [← mul_assoc a 2, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib,
      ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [aux]
  dsimp [a]
  field_simp
  ring

theorem lower (x z : ι → ℝ) (hx : 0 < size x) :
    (delta x z)^2/size x ≤ 4*size z := by
  rw [split x z hx]
  apply le_add_of_nonneg_right
  unfold size
  positivity

theorem attained (x : ι → ℝ) (hx : 0 < size x) (d : ℝ) :
    4*size (fun i => d/(2*size x)*x i) = d^2/size x := by
  rw [split x _ hx,attainable x hx]
  simp [size]

theorem ratio {A B C n H : ℝ} (_hA : 0 < A) (hH : 0 < H) (h : 0 < A*C-B^2) :
    3*((C*H^2-2*B*H*n+A*n^2)/(A*C-B^2))/(H^2/(A/3)) =
    1+(B*H-A*n)^2/((A*C-B^2)*H^2) := by
  set D := A*C-B^2 with hd
  have hp : 0 < D := h
  field_simp
  rw [hd]
  ring

theorem uniform_obstruction {phi ward b e p cap vol : ℝ}
    (hv : 0 < vol)
    (entropy : cap-b^2*e^2/8 ≤ vol*phi) (momentum : vol*ward ≤ b^2*p^2/4) :
    (cap-b^2*(e^2/8+p^2/4))/vol ≤ phi-ward := by
  rw [div_le_iff₀ hv]
  linarith

#print axioms ratio
#print axioms uniform_obstruction
#print axioms attainable
#print axioms split
#print axioms lower
#print axioms attained
end LiftCost
