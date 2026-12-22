import Interval
import Repeat
import Tuning
import Price
noncomputable section
open Finset Edge
open scoped RealInnerProductSpace
namespace Hold

/-- The two-sided finite-size mean estimate at unit source order.
The first expression is the mode expansion. The second uses the uniform chain. -/
theorem mean {ι : Type} [Fintype ι] (a b z e p : ι → ℝ) (u r f : ℝ)
    (hu : 2*u ≤ 1) (scale : (Fintype.card ι : ℝ)*u = 1)
    (ha : ∑ i, a i ^ 2 = 1) (hb : ∑ i, b i ^ 2 = 1)
    (modes : ∀ i, 2*|z i| ≤ 2-a i ^2-b i ^2)
    (overlap : f = ∑ i, a i * b i * z i)
    (weights : ∀ i, p i ≤ 2*u) (pos : ∀ i, 0 ≤ e i * p i)
    (moment : ∑ i, e i * p i = 1)
    (edge : f = 1-r^2/2*(1-∑ i, p i^2)-∑ i, e i*p i^2) :
    u/2 ≤ 1-(1+f)/2 ∧ 1-(1+f)/2 ≤ r^2/4+u := by
  have lo := Modes.one a b z u hu scale ha hb modes
  have hi := Interval.average r (∑ i, p i ^ 2) _ u
    (sum_nonneg fun _ _ => sq_nonneg _) (Modes.width _ _ _ weights pos moment)
  constructor <;> linarith

/-- A mixed, charge-neutral tag after propagation. The first two rows
are U a and U b. Loss from the missing initial block is h = x*z+y^2. -/
theorem one {ι : Type} [Fintype ι]
    (U J D : (ι → ℝ) →ₗ[ℝ] (ι → ℝ)) (a b : ι → ℝ)
    (x y z w : ℝ) (r K : ℝ)
    (comm : ∀ q, U (J q + r • D q) = J (U q) + r • D (U q))
    (start : J a = -b) (endpt : D a = 0)
    (unit : ∀ q, len (U q) = len q)
    (ha : len a = 1) (hb : len b = 1)
    (orth : ∀ q, len (J q) = len q)
    (link : len (D (U a)) = len (U a) - x^2 - w^2)
    (hx : |x| ≤ K) (hy : |y| ≤ K) (hz : |z| ≤ (1+r)*K) :
    1-r^2/4-(2+r)*K^2/2 ≤
      (1+(-dot (J (U a)) (U b) - (x*z+y^2)))/2 := by
  rw [Edge.one U J D a b r x w _ comm start endpt unit ha hb orth link]
  exact Interval.window x w y z K r hx hy hz

/-- The final probability after all conditioned readings includes the
back-action of earlier projections. Each bound in 'good' concerns a fresh run. -/
theorem readFive {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (v : E) (y q r : ℕ → E) (init : y 0 = v) (unit : ‖v‖ = 1)
    (updates : ∀ j, y (j+1) = y j - q j)
    (py : ∀ j, ⟪y j,q j⟫ = ‖q j‖^2)
    (pr : ∀ j, ⟪v,q j⟫ = ⟪r j,q j⟫)
    (good : ∀ j ∈ range 5, ‖r j‖^2 ≤ 265/1000000) :
    9947/10000 ≤ ‖y 5‖^2 := by
  have bound := Repeat.one v y q r init unit updates py pr 5 _ good
  norm_num at bound
  linarith

theorem corner (d u : ℝ) (h : u=1-Real.sqrt 2/2) :
    2*u*d - u^2*(4*d-d) = 2*d*(Real.sqrt 2 - 5/4) := by
  subst u
  have hs := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  linear_combination (-3*d/4)*hs

end Hold

#print axioms Hold.mean
#print axioms Hold.one
#print axioms Hold.readFive
#print axioms Hold.corner
