import Passage
noncomputable section
open Function Finset Passage
namespace Delay
variable {V : Type*} [Fintype V] [DecidableEq V] {G : SimpleGraph V}

def read (μ : Pay V) (i : V) (f : Pay V) := ∑ x, μ x * (bit i x * f x)
def corr (t : Rule G) (μ : Pay V) (i j : V) (n : ℕ) := read μ i (run t j n)
structure Law (t : Rule G) (μ : Pay V) : Prop where
  pos : ∀ x, 0 < μ x
  keep : ∀ (i : V) (g : Pay V), ∑ x, μ x * draw t.p i g x = ∑ x, μ x * g x

variable {t : Rule G} {μ : Pay V}

theorem ignores (t : Rule G) (i : V) (f : Pay V) (x : State V) (b : Bool) :
    draw t.p i f (update x i b) = draw t.p i f x := by
  have eq : t.p i (update x i b) = t.p i x := by
    have c := t.far i i (by simp) x
    cases e : x i <;> cases b
    · simp [← e]
    · rw [← c, ← e, Function.update_eq_self]
    · rw [c, ← e, Function.update_eq_self]
    · simp [← e]
  simp only [draw,eq,Function.update_idem]

theorem away (s : Law t μ) (f : Pay V) {i j : V} (h : i ≠ j) :
    read μ i (draw t.p j f) = read μ i f := by
  have eq := s.keep j (fun x => bit i x * f x)
  refine Eq.trans ?_ eq
  apply Finset.sum_congr rfl
  intro x _
  simp only [draw,bit,Function.update_of_ne h]
  ring

theorem variance (s : Law t μ) (i : V) (f : Pay V) :
    read μ i f - read μ i (draw t.p i f) =
    ∑ x, μ x*(2*t.p i x*(1-t.p i x)*(f (update x i true)-f (update x i false))) := by
  unfold read
  rw [← s.keep i (fun x => bit i x * f x),
    ← s.keep i (fun x => bit i x * draw t.p i f x),← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro x _
  have e : bit i (update x i true) = 1 := by simp [bit]
  have d : bit i (update x i false) = -1 := by simp [bit]
  rw [draw,draw]
  simp only [ignores,e,d]
  unfold draw
  ring

theorem split (t : Rule G) (μ : Pay V) (i : V) (f : Pay V) :
    read μ i (move t f) = t.a * read μ i f + ∑ j, t.w j * read μ i (draw t.p j f) := by
  unfold read move
  simp only [mul_add,Finset.mul_sum,Finset.sum_add_distrib]
  congr 1
  · apply Finset.sum_congr rfl
    intro x _
    ring
  · rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro j _
    apply Finset.sum_congr rfl
    intro x _
    ring

theorem decrement (s : Law t μ) (i : V) (f : Pay V) :
    read μ i f - read μ i (move t f) = t.w i * (read μ i f - read μ i (draw t.p i f)) := by
  rw [split]
  have z := congrArg (fun x => x * read μ i f) t.total
  simp only [add_mul,one_mul,Finset.sum_mul] at z
  have g : (∑ j, t.w j * read μ i f) - (∑ j, t.w j * read μ i (draw t.p j f)) =
      t.w i * read μ i f - t.w i * read μ i (draw t.p i f) := by
    rw [← Finset.sum_sub_distrib]
    exact Finset.sum_eq_single_of_mem i (mem_univ i)
      (fun j _ hj => by rw [away s f (Ne.symm hj),sub_self])
  linarith

theorem same (s : Law t μ) (i j : V) (n : ℕ) (h : ∀ p : G.Walk i j, n ≤ p.length) :
    corr t μ i j n = corr t μ i j 0 := by
  induction n with
  | zero => rfl
  | succ n ih =>
    have z := early t j n i h
    have eq := decrement s i (run t j n)
    rw [variance s] at eq
    unfold flat at z
    simp only [z,sub_self,mul_zero,Finset.sum_const_zero] at eq
    exact (sub_eq_zero.mp eq).symm.trans (ih fun p => le_trans (Nat.le_succ n) (h p))

theorem first (s : Law t μ) {i j : V} (p : G.Walk i j) :
    corr t μ i j (p.length+1) < corr t μ i j p.length := by
  apply sub_pos.mp
  unfold corr
  rw [run,decrement s,variance s]
  apply mul_pos (t.pos i)
  refine Finset.sum_pos ?_ Finset.univ_nonempty
  intro x _
  exact mul_pos (s.pos x) (mul_pos (mul_pos (mul_pos (by norm_num)
    (t.prob i x).1) (sub_pos.mpr (t.prob i x).2)) (sub_pos.mpr (travel t p x)))

end Delay

#print axioms Delay.ignores
#print axioms Delay.away
#print axioms Delay.variance
#print axioms Delay.split
#print axioms Delay.decrement
#print axioms Delay.same
#print axioms Delay.first
