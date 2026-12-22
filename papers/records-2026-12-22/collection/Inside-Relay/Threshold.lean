import PhaseWindow
import ThreePorts
noncomputable section
open Real ClockFrame ReadingTime BlankCost BandEdge NodeAverage PhaseWindow
open Immediate MustMeet Writer ThreePorts
open scoped InnerProductSpace
namespace Threshold
variable {n h R F : ℕ} {ι Y : Type*} [Fintype ι] [Fintype Y]
  {X : ι → Space n} {q : ι → ℝ} {p : Fin n → ℝ} {t b W : ℝ}

theorem rigid (room : Room p X q h R F t b W)
    (ret : Returns p X (h*R) t) (narrow : t*W < 2*π) :
    Grid p X (h*R) t := by
  classical
  intro i j w
  let S := Finset.univ.filter (fun l => weight X i l ≠ 0)
  have ne : S.Nonempty := ⟨j,Finset.mem_filter.mpr ⟨Finset.mem_univ _,w.ne'⟩⟩
  obtain ⟨l,v,g⟩ := Finset.exists_min_image S (cost p) ne
  have live := (Finset.mem_filter.mp v).2
  have k := Nat.mul_pos room.device.read.period_pos room.device.read.turns_pos
  have ht := room.device.time
  have any (m : Fin n) (u : weight X i m ≠ 0) :
      cost p l ≤ cost p m ∧ cost p m ≤ cost p l + 2*half (h*R) t ∧
      ∃ r : Fin (h*R), t * (cost p m - (cost p l + half (h*R) t)) = node (h*R) r := by
    have low := g m (Finset.mem_filter.mpr ⟨Finset.mem_univ _,u⟩)
    have hi : t*(cost p m-cost p l) < 2*π :=
      lt_of_le_of_lt (mul_le_mul_of_nonneg_left (by linarith [(room.window l).1,
        (room.window m).2]) ht.le) narrow
    exact ⟨low,quantize k ht low hi (same ret i l m live u)⟩
  have bd := bracket room.device i (cost p l) (cost p l + 2*half (h*R) t)
    (fun m u => ⟨(any m u).1,(any m u).2.1⟩)
  have eq : average p X i = cost p l + half (h*R) t := by linarith
  obtain ⟨r,o⟩ := (any j w.ne').2.2
  rw [energy,eq,o]
  exact Finset.mem_image.mpr ⟨r,Finset.mem_univ _,rfl⟩

theorem fullTurn {y : Y} {f : ι → Y} {B : Ports ι Y (h*R) n} {α : Type*} [Fintype α]
    (room : Room p X q h R F t b W) (k : 1 < h*R)
    (ret : Returns p X (h*R) t)
    (a : runs p X t B (latch (h:=h) (R:=R) y f))
    (i j : ι) (change : y ≠ f i) (diff : f j ≠ f i)
    (L : α → Space n →ₗ[ℂ] Space n) (sum : ∀ v, generator p v = ∑ m, L m v)
    (each : ∀ m, blind B (L m)) : 2*π ≤ t*W := by
  by_contra! narrow
  obtain ⟨live,dead⟩ := difference room k (rigid room ret narrow) a i j diff
  apply live
  refine Eq.trans ?_ dead
  unfold entry
  rw [sum,sum,inner_sum,inner_sum]
  refine Finset.sum_congr rfl fun m _ => ?_
  exact each m _ _ (by intro eq; have u := congrArg Fin.val eq; exact Nat.zero_ne_one u)
    y (f i) change i j

end Threshold

#print axioms Threshold.rigid
#print axioms Threshold.fullTurn
