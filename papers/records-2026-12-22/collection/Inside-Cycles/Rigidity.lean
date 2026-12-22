import Matter
noncomputable section
open Matrix Fresh Reuse Polynomial Filter

namespace ClosedRun

/-- In the unnormalized basis U,D the physical exchange has polynomial entries.
The identity on the original state is independent of all external correlations. -/
theorem swap (n : ℕ) {Z X : Type*} (A : Reuse.In n Z X) :
    let a := (n : ℂ)⁻¹
    let U := put A
    let D := Stream.no A
    exchange U = a • U + D ∧ exchange D = (1-a^2) • U - a • D := by
  dsimp only [Stream.no]
  rw [map_sub,back,map_smul]
  constructor <;> module

theorem projection {n : ℕ} (hn : 0 < n) {Z X : Type*} (A : Reuse.In n Z X) :
    orig (put A) = put A ∧ orig (Stream.no A) = 0 ∧
    (∀ F : Reuse.Out n Z X, cross F = exchange (orig (exchange F))) := by
  obtain ⟨u,v,_,_⟩ := blocks hn A
  refine ⟨u,?_,fun F => rfl⟩
  rw [Stream.no,map_sub,map_smul,u,v,sub_self]

variable {I : Type*} [Fintype I]

/-- Real coordinates can also hold both halves of a complex amplitude.
The grammar over-approximates physical operations, imposing only the
normalization needed for the final conclusion. -/
inductive Run (I : Type*) where
  | ready (initial : I → ℝ)
  | work (S T : Matrix I I ℝ) (prior : Run I)
  | exchange13 (prior : Run I)
  | combine (left right : Run I)

def wire (x : ℝ) : Run I → I → ℝ × ℝ
  | .ready f, i => (f i,0)
  | .work S T r, i => (∑ j, S i j * (wire x r j).1, ∑ j, T i j * (wire x r j).2)
  | .exchange13 r, i =>
    let w := wire x r i
    (x*w.1 + (1-x^2)*w.2, w.1-x*w.2)
  | .combine r s, i => wire x r i + wire x s i

def formal : Run I → I → ℝ[X] × ℝ[X]
  | .ready f, i => (C (f i),0)
  | .work S T r, i =>
    (∑ j, C (S i j) * (formal r j).1, ∑ j, C (T i j) * (formal r j).2)
  | .exchange13 r, i =>
    let w := formal r i
    (X*w.1 + (1-X^2)*w.2, w.1-X*w.2)
  | .combine r s, i => formal r i + formal s i

theorem symbolic (r : Run I) (x : ℝ) (i : I) :
    (eval x (formal r i).1, eval x (formal r i).2) = wire x r i := by
  induction r generalizing i with
  | ready => simp [wire,formal]
  | work S T r ih =>
    simp only [wire,formal,← ih,eval_finsetSum,eval_mul,eval_C]
  | exchange13 r ih =>
    simp [formal,wire,← ih]
  | combine r s hr hs =>
    simp [formal,wire,← hr,← hs]

theorem constant (P : I → ℝ[X]) (h : Set.Infinite {x : ℝ | ∑ i, (eval x (P i))^2 = 1}) :
    ∀ i, P i = C ((P i).coeff 0) := by
  have e : ∑ i, (P i)^2 = (1 : ℝ[X]) := by
    apply Polynomial.eq_of_infinite_eval_eq
    simpa only [eval_finsetSum,eval_pow,eval_one] using h
  intro i
  apply eq_C_of_degree_le_zero
  by_contra! big
  have l := (P i).tendsto_norm_atTop big
    (z := fun x : ℝ => x) (l := atTop) (tendsto_norm_atTop_atTop)
  obtain ⟨x,hx⟩ := (tendsto_atTop.mp l 2).exists
  rw [Real.norm_eq_abs] at hx
  have b : (eval x (P i))^2 ≤ ∑ j, (eval x (P j))^2 :=
    Finset.single_le_sum (fun j _ => sq_nonneg (eval x (P j))) (Finset.mem_univ i)
  have s := congrArg (eval x) e
  simp only [eval_finsetSum,eval_pow,eval_one] at s
  nlinarith [sq_abs (eval x (P i))]

def intact (r : Run I) (x : ℝ) : Prop :=
  ∑ i, (wire x r i).1^2 = 1

theorem rigid (r : Run I) (ok : Set.Infinite {x | intact r x}) (x y : ℝ) (i : I) :
    (wire x r i).1 = (wire y r i).1 := by
  have h : Set.Infinite {z : ℝ | ∑ j, (eval z (formal r j).1)^2 = 1} := by
    simpa only [intact,← symbolic] using ok
  have e := constant (fun j => (formal r j).1) h i
  rw [← symbolic,← symbolic,e,eval_C,eval_C]

theorem every_size (r : Run I) (ok : ∀ n : ℕ, 1 < n → intact r (1/(n : ℝ))) :
    ∀ x y i, (wire x r i).1 = (wire y r i).1 := by
  apply rigid
  have h : Function.Injective (fun k : ℕ => 1 / ((↑(k+2) : ℝ))) := by
    intro a b e
    simp at e
    exact e
  apply (Set.infinite_range_of_injective h).mono
  rintro _ ⟨k,rfl⟩
  exact ok (k+2) (by omega)

end ClosedRun

#print axioms ClosedRun.swap
#print axioms ClosedRun.projection
#print axioms ClosedRun.symbolic
#print axioms ClosedRun.constant
#print axioms ClosedRun.rigid
#print axioms ClosedRun.every_size
