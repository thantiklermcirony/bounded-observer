import Ends
import Inside
noncomputable section
open Reading Slope Room Prepare Ends
open scoped InnerProductSpace
namespace InternalRecord

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
variable {ι : Type*} [Fintype ι] {n e : ℝ}

/-- The two commuting compressions are the clock blocks after transporting
the measurement back through the circuit. At the inlet the response is
computed from a ready apparatus. At the outlet the bit is measured directly. -/
def reading (v : V) (A Z : Op V) :=
  (⟪v,A v⟫_ℂ).re / (⟪v,Z v⟫_ℂ).re

theorem one (G B A Z : Op V) (v u : V)
    (generated : B ∈ Algebra.adjoin ℂ ({G} : Set (Op V)))
    (sym : ∀ x y, ⟪B x,y⟫_ℂ = ⟪x,B y⟫_ℂ)
    (hv : ‖v‖ = 1) (hu : ‖u‖ = 1) (travel : B v = u)
    (test : ‖B u‖^2 = 1) (signal : Commute A G) (mass : Commute Z G)
    (present : 0 < (⟪v,Z v⟫_ℂ).re)
    (w q p : ι → ℝ) (N : ι → ℕ) (R : ∀ i, Run n (q i) (p i) e (N i))
    (hn : 8 ≤ n) (hp : ∀ i, 0 ≤ w i) (hw : ∑ i, w i = 1)
    (hq : ∀ i, |q i/n| ≤ 1) {m : ℝ} (hm : |m| ≤ 1)
    (center : ∑ i, w i*(q i/n-m) = 0) (k : ℕ)
    (ready : reading v A Z = ∑ i, w i*read (R i) k) :
    let variance := ∑ i, w i*(q i/n-m)^2
    let err := target m - reading u A Z
    let loss := (1-1/n)^k + 2*e*(1-(1-1/n)^k)
    0 < (⟪u,Z u⟫_ℂ).re ∧
    variance/4-2/n-loss ≤ err ∧ err ≤ 2*variance+2/n+loss := by
  have eq := (criterion G B generated sym v u hv hu travel).mpr test
  have out : reading u A Z = reading v A Z := by
    unfold reading
    rw [eq A signal,eq Z mass]
  dsimp only
  rw [out,ready,eq Z mass]
  exact ⟨present,Inside.prediction w q p N R hn hp hw hq hm center k⟩

end InternalRecord

#print axioms InternalRecord.one
