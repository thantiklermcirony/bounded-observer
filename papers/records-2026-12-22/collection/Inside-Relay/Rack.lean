import BlankCost
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost
open scoped InnerProductSpace
namespace Rack

variable {ι Y : Type*} [Fintype ι] [Fintype Y] [DecidableEq ι] [DecidableEq Y] {K n : ℕ}
variable (e : (ι × Y × Fin K) ≃ Fin n) (y : Y)

omit [Fintype ι] [Fintype Y] in
def lift (i : ι) (x : Space K) : Space n :=
  WithLp.toLp 2 fun l => if (e.symm l).1 = i ∧ (e.symm l).2.1 = y then x (e.symm l).2.2 else 0

def frame (i : ι) := lift e y i (Attainment.X K ())

omit [Fintype ι] [Fintype Y] in
theorem atCell (i j : ι) (z : Y) (l : Fin K) (x : Space K) :
    lift e y i x (e (j,z,l)) = if j = i ∧ z = y then x l else 0 := by
  simp [lift]

theorem sumBy (f : Fin n → ℝ) (i : ι) :
    (∑ j, weight (frame e y) i j * f j) =
      ∑ l : Fin K, (1/(K:ℝ))*f (e (i,y,l)) := by
  rw [← e.sum_comp]
  simp only [Fintype.sum_prod_type,weight,frame,atCell]
  rw [Fintype.sum_eq_single i]
  · rw [Fintype.sum_eq_single y]
    · refine Finset.sum_congr rfl fun l _ => ?_
      simp only [and_self,ite_true,Attainment.X,WithLp.ofLp_toLp,Complex.norm_real,
        Real.norm_of_nonneg (sqrt_nonneg _),Real.sq_sqrt (by positivity : 0 ≤ 1 / (K:ℝ))]
    · intro z hz
      simp [hz]
  · intro j hj
    simp [hj]

theorem dots (i j : ι) (x z : Space K) :
    ⟪lift e y i x,lift e y j z⟫_ℂ = if i=j then ⟪x,z⟫_ℂ else 0 := by
  simp only [EuclideanSpace.inner_eq_star_dotProduct,dotProduct,Pi.star_apply]
  rw [← e.sum_comp]
  simp only [Fintype.sum_prod_type,atCell]
  rw [Fintype.sum_eq_single i]
  · rw [Fintype.sum_eq_single y]
    · by_cases u : i = j <;> simp [u]
    · intro a h
      simp [h]
  · intro a h
    simp [h]

omit [Fintype ι] [Fintype Y] in
theorem scaled (i : ι) (x : Space K) (c : ℂ) :
    lift e y i (c • x) = c • lift e y i x := by
  ext j
  obtain ⟨⟨a,z,l⟩,rfl⟩ := e.surjective j
  simp [atCell, mul_ite]

end Rack

#print axioms Rack.atCell
#print axioms Rack.sumBy
#print axioms Rack.dots
#print axioms Rack.scaled
