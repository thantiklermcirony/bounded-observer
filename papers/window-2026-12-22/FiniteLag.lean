import LocalEcho
noncomputable section
open Real TwoSlopes
namespace FiniteLag

variable {ι : Type*} [Fintype ι] {P R z : ι → ℝ} {b s : ℝ}

def moment (P R z : ι → ℝ) (s : ℝ) :=
  ∑ i, ∑ j, P i * R j * sin (s * (z i - z j))

def short (z : ι → ℝ) (s : ℝ) := ∀ i j, |s*(z i-z j)| ≤ π/2

theorem skew (P R z : ι → ℝ) (s : ℝ) {g : ℝ → ℝ} (hg : ∀ x, g (-x) = -g x) :
    ∑ i, ∑ j, (P i * R j - P j * R i) * g (s * (z i - z j)) =
      2 * ∑ i, ∑ j, P i * R j * g (s * (z i - z j)) := by
  have e : ∑ i, ∑ j, P j * R i * g (s * (z i - z j)) =
      -(∑ i, ∑ j, P i * R j * g (s * (z i - z j))) := by
    rw [Finset.sum_comm]
    simp only [← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    rw [← neg_sub (z i) (z j),mul_neg,hg,mul_neg]
  simp only [sub_mul,Finset.sum_sub_distrib,e]
  ring

theorem linear (p : ∑ i, P i = 1) (r : ∑ i, R i = 1) (z : ι → ℝ) (s : ℝ) :
    ∑ i, ∑ j, (P i * R j - P j * R i) * (s * (z i - z j)) =
      2 * (s * (drift P z + drift R (-z))) := by
  rw [skew P R z s (g:=fun y => y) (fun _ => rfl)]
  have pt (i j : ι) : P i * R j * (s*(z i-z j)) =
      s * (R j * (P i*z i)) + s * (P i * (R j * (-z j))) := by ring
  simp only [pt,Finset.sum_add_distrib,← Finset.mul_sum,← Finset.sum_mul,p,r,one_mul,
    drift,Pi.neg_apply]
  ring

omit [Fintype ι] in
theorem coeff (p : ∀ i, 0 ≤ P i) (tilt : ∀ i, P i * exp (b-z i) = R i)
    (i j : ι) (le : z j ≤ z i) : 0 ≤ P i * R j - P j * R i := by
  rw [← tilt j,← tilt i,← mul_assoc,← mul_assoc,mul_comm (P j) (P i)]
  exact sub_nonneg.mpr (mul_le_mul_of_nonneg_left
    (exp_le_exp.mpr (by linarith)) (mul_nonneg (p i) (p j)))

theorem box (h : Balance P z b) (k : Balance R (-z) (-b))
    (tilt : ∀ i, P i * exp (b-z i) = R i) (a : 0 ≤ s) (f : short z s) :
    2/π * (s * (drift P z + drift R (-z))) ≤ moment P R z s ∧
    moment P R z s ≤ s * (drift P z + drift R (-z)) := by
  let X (i j : ι) := (P i * R j - P j * R i) * (s * (z i-z j))
  let Y (i j : ι) := (P i * R j - P j * R i) * sin (s * (z i-z j))
  have point (i j : ι) (g : z j ≤ z i) :
      2/π * X i j ≤ Y i j ∧ Y i j ≤ X i j := by
    have pos := mul_nonneg a (sub_nonneg.mpr g)
    have w := coeff h.positive tilt i j g
    have l := mul_le_mul_of_nonneg_left
      (Real.mul_le_sin pos ((le_abs_self _).trans (f i j))) w
    rw [mul_left_comm _ (2/π)] at l
    exact ⟨l,mul_le_mul_of_nonneg_left (Real.sin_le pos) w⟩
  have all (i j : ι) : 2/π * X i j ≤ Y i j ∧ Y i j ≤ X i j := by
    rcases le_total (z j) (z i) with g|g
    · exact point i j g
    · have u : X i j = X j i := by unfold X; ring
      have v : Y i j = Y j i := by
        unfold Y
        rw [← neg_sub (z j) (z i),mul_neg,Real.sin_neg]
        ring
      rw [u,v]
      exact point j i g
  have lo : 2/π * (∑ i, ∑ j, X i j) ≤ ∑ i, ∑ j, Y i j := by
    simp only [Finset.mul_sum]
    exact Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => (all i j).1
  have hi : ∑ i, ∑ j, Y i j ≤ ∑ i, ∑ j, X i j :=
    Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => (all i j).2
  have l : ∑ i, ∑ j, X i j = 2 * (s * (drift P z + drift R (-z))) :=
    linear h.total k.total z s
  have q : ∑ i, ∑ j, Y i j = 2 * moment P R z s := skew _ _ _ _ Real.sin_neg
  rw [l,q] at lo hi
  constructor <;> linarith

end FiniteLag

#print axioms FiniteLag.skew
#print axioms FiniteLag.linear
#print axioms FiniteLag.coeff
#print axioms FiniteLag.box
