import Mathlib
noncomputable section
namespace Phase

variable {V : Type*} (R : V → V → Prop)

def connected := ∀ x y : V, Relation.ReflTransGen R x y
def quiet (a : V → ℂ) := ∀ x y, R x y → a x + a y = 0
def colours := ∃ c : V → Bool, ∀ x y, R x y → c x ≠ c y

variable {R}

theorem along {a : V → ℂ} (h : quiet R a) {x y : V}
    (path : Relation.ReflTransGen R x y) : a y = a x ∨ a y = -a x := by
  induction path with
  | refl => exact Or.inl rfl
  | tail _ e ih =>
    have u := h _ _ e
    rcases ih with l|l
    · right; linear_combination u-l
    · left; linear_combination u-l

theorem unique {a b : V → ℂ} (g : connected R) (h : quiet R a) (k : quiet R b)
    {x : V} (hx : a x ≠ 0) : ∀ y, b y = b x / a x * a y := by
  intro y
  have p := g x y
  induction p with
  | refl => field_simp
  | tail _ e ih =>
    have u := k _ _ e
    have v := h _ _ e
    linear_combination u - ih - b x / a x * v

theorem criterion [Nonempty V] (g : connected R) :
    (∃ a : V → ℂ, quiet R a ∧ ∃ x, a x ≠ 0) ↔ colours R := by
  classical
  constructor
  · rintro ⟨a,h,x,e⟩
    refine ⟨fun y => decide (a y = a x),?_⟩
    intro i j edge
    have s := h i j edge
    have d : -a x ≠ a x := by
      intro l
      apply e
      linear_combination -l/2
    rcases along h (g x i) with t|t
    · have u : a j = -a x := by linear_combination s-t
      simp [t,u,d]
    · have u : a j = a x := by linear_combination s-t
      simp [t,u,d]
  · rintro ⟨c,h⟩
    refine ⟨fun x => if c x then 1 else -1,?_,?_⟩
    · intro i j e
      have f := h i j e
      cases a : c i <;> cases b : c j <;> simp_all
    · obtain ⟨x⟩ := ‹Nonempty V›
      refine ⟨x, ?_⟩
      simp only
      split <;> norm_num

/-- Each edge is one distinct output channel. -/
theorem zero {E : Type*} [Fintype E] (s t : E → V) (w : E → ℝ) (pos : ∀ e, 0 < w e)
    (cover : ∀ i j, R i j ↔ ∃ e, s e=i ∧ t e=j) (a : V → ℂ) :
    (∑ e, w e * ‖a (s e) + a (t e)‖ ^ 2) = 0 ↔ quiet R a := by
  rw [Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => mul_nonneg (pos i).le (sq_nonneg _))]
  constructor
  · intro z i j e
    obtain ⟨f,rfl,rfl⟩ := (cover i j).mp e
    exact norm_eq_zero.mp (sq_eq_zero_iff.mp
      ((mul_eq_zero.mp (z f (Finset.mem_univ _))).resolve_left (pos f).ne'))
  · intro z i _
    rw [z _ _ ((cover _ _).mpr ⟨i,rfl,rfl⟩),norm_zero]
    ring

theorem born [Nonempty V] (g : connected R)
    {E : Type*} [Fintype E] (s t : E → V) (w : E → ℝ) (pos : ∀ e, 0 < w e)
    (cover : ∀ i j, R i j ↔ ∃ e, s e=i ∧ t e=j) :
    (∃ a : V → ℂ, (∑ e, w e * ‖a (s e) + a (t e)‖ ^ 2) = 0 ∧ ∃ x, a x ≠ 0) ↔
      colours R := by
  simp_rw [zero (R:=R) s t w pos cover]
  exact criterion g

theorem reversal (x y : ℂ) :
    ‖x+y‖^2 + ‖x-y‖^2 = 2*(‖x‖^2 + ‖y‖^2) := by
  simp only [← Complex.normSq_eq_norm_sq, Complex.normSq_apply, Complex.add_re,
    Complex.add_im, Complex.sub_re, Complex.sub_im]
  ring

theorem two {E : Type*} [Fintype E] (s t : E → V) (w : E → ℝ) (a : V → ℂ) :
    (∑ e, w e * ‖a (s e) + a (t e)‖ ^ 2) +
    (∑ e, w e * ‖a (s e) - a (t e)‖ ^ 2) =
    2 * ∑ e, w e * (‖a (s e)‖ ^ 2 + ‖a (t e)‖ ^ 2) := by
  rw [← Finset.sum_add_distrib, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro e _
  rw [← mul_add,reversal,mul_left_comm]

end Phase

#print axioms Phase.along
#print axioms Phase.unique
#print axioms Phase.criterion
#print axioms Phase.zero
#print axioms Phase.born
#print axioms Phase.reversal
#print axioms Phase.two
