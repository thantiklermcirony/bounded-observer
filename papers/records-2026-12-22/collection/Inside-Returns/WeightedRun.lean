import HeatSpace
noncomputable section
open Function Finset Passage Matrix
namespace WeightedRun
variable {V : Type*} [Fintype V] [DecidableEq V] {G : SimpleGraph V} {t : Rule G} {μ : Pay V}
def point (x y : State V) : ℝ := if x=y then 1 else 0
def kernel (t : Rule G) : Matrix (State V) (State V) ℝ := fun y x => move t (point y) x
def complexK (t : Rule G) : QuietLift.Sq (State V) := fun y x => (kernel t y x : ℂ)

theorem expand (t : Rule G) (f : Pay V) (x : State V) :
    ∑ y, f y * kernel t y x = move t f x := by
  simp only [kernel,move,draw,Finset.mul_sum,mul_add,Finset.sum_add_distrib]
  rw [Finset.sum_comm (f:=fun y i => f y * (t.w i * ((1-t.p i x) * point y (update x i false)))),
    Finset.sum_comm (f:=fun y i => f y * (t.w i * (t.p i x * point y (update x i true))))]
  simp [point,mul_comm,mul_left_comm,mul_assoc]

theorem runs (t : Rule G) : ConeTime.runs t (complexK t) := by
  intro f
  ext _ x
  simp only [Matrix.mul_apply,ConeTime.row,complexK,← Complex.ofReal_mul,
    ← Complex.ofReal_sum,expand]

theorem nonnegative (t : Rule G) (x y : State V) : 0 ≤ kernel t y x := by
  have q (z : State V) : 0 ≤ point y z := by unfold point; split <;> norm_num
  refine add_nonneg (mul_nonneg t.idle (q x)) (Finset.sum_nonneg ?_)
  intro i _
  exact mul_nonneg (t.pos i).le (add_nonneg
    (mul_nonneg (sub_nonneg.mpr (t.prob i x).2.le) (q _)) (mul_nonneg (t.prob i x).1.le (q _)))

theorem total (t : Rule G) (x : State V) : ∑ y, kernel t y x = 1 := by
  have h := expand t (fun _ => 1) x
  simpa [move,draw,t.total] using h

theorem adj (s : Delay.Law t μ) (i : V) (f g : Pay V) :
    ∑ x, μ x*(f x*draw t.p i g x) =
    ∑ x, μ x*(draw t.p i f x * draw t.p i g x) := by
  rw [← s.keep i (fun x => f x*draw t.p i g x)]
  apply Finset.sum_congr rfl
  intro x _
  rw [draw]
  simp only [Delay.ignores]
  unfold draw
  ring

theorem rev (s : Delay.Law t μ) (i : V) (x y : State V) :
    μ x*draw t.p i (point y) x = μ y*draw t.p i (point x) y := by
  have a := adj s i (point x) (point y)
  have b := adj s i (point y) (point x)
  simp_rw [mul_comm (draw _ _ (point y) _) (draw _ _ (point x) _)] at b
  simpa [point] using a.trans b.symm

theorem detailed (s : Delay.Law t μ) (x y : State V) :
    μ x * kernel t y x = μ y * kernel t x y := by
  unfold kernel move
  rw [mul_add,mul_add,Finset.mul_sum,Finset.mul_sum]
  congr 1
  · by_cases h : x=y
    · rw [h]
    · simp [point,h,Ne.symm h]
  · apply Finset.sum_congr rfl
    intro i _
    linear_combination t.w i * rev s i x y

end WeightedRun

#print axioms WeightedRun.expand
#print axioms WeightedRun.runs
#print axioms WeightedRun.nonnegative
#print axioms WeightedRun.total
#print axioms WeightedRun.adj
#print axioms WeightedRun.rev
#print axioms WeightedRun.detailed
