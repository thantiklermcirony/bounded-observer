import Derive

/-! Dense and discrete replay clocks, without an order-density premise. -/
namespace All389
open Time389 Derive389
variable {X : Type*} [LinearOrder X] {e : X} {p : X → X → X}
    {E : ℕ → X → X → Prop}

variable (r : Replay e p E)
include r

theorem firstStep (gap : ¬ DenselyOrdered X) :
    ∃ v, e < v ∧ ∀ y, e < y → v ≤ y := by
  by_contra noStep
  apply gap
  constructor
  intro a b ab
  obtain ⟨v,hv⟩ := r.onto a b ab.le
  have pos : e < v := (r.order a).lt_iff_lt.mp (by rw [r.start,hv]; exact ab)
  by_contra noMiddle
  apply noStep
  refine ⟨v,pos,?_⟩
  intro y hy
  by_contra! yv
  apply noMiddle
  exact ⟨p a y,by simpa only [r.start] using r.order a hy,
    by simpa only [hv] using r.order a yv⟩

theorem steps (gap : ¬ DenselyOrdered X) :
    ∃ f : X → ℕ, StrictMono f ∧ f e = 0 ∧ Function.Surjective f ∧
      ∀ x y, f (p x y) = f x + f y := by
  obtain ⟨v,pos,least⟩ := firstStep r gap
  have inc (a : X) : a < p a v := by simpa only [r.start] using r.order a pos
  have next (a b : X) (ab : a < b) : p a v ≤ b := by
    obtain ⟨y,hy⟩ := r.onto a b ab.le
    have ep : e < y := (r.order a).lt_iff_lt.mp (by rw [r.start,hy]; exact ab)
    exact (r.order a).monotone (least y ep) |>.trans hy.le
  have commute (x y : X) : p x (p y v) = p (p x y) v := by
    apply le_antisymm
    · have h := inc (p x y)
      have l := (r.order x).monotone (r.first y)
      rw [r.start] at l
      obtain ⟨z,hz⟩ := r.onto x _ (l.trans h.le)
      rw [← hz] at h ⊢
      exact (r.order x).monotone (next _ _ ((r.order x).lt_iff_lt.mp h))
    · exact next _ _ (r.order x (inc y))
  let a := rep e p v
  have step (n : ℕ) : a (n+1) = p (a n) v := by rw [show a = rep e p v from rfl,rep]
  have mono : StrictMono a := strictMono_nat_of_lt_succ fun n => by
    rw [step]
    exact inc _
  have addSteps (k n : ℕ) : p (a k) (a n) = a (k+n) := by
    induction n with
    | zero => exact r.start (a k)
    | succ n ih => rw [step n,commute,ih,← step,Nat.add_assoc k n 1]
  choose N cap using r.finite
  have c := packing r cap
  obtain ⟨j,hj⟩ := c.visible v pos
  have cover (x : X) : ∃ n, x ≤ a n := by
    let n := N j x + 1
    refine ⟨n,?_⟩
    by_contra! h
    have le : n ≤ N j x :=
      (Nat.le_mul_of_pos_right n hj).trans ((repeats c j v n).1.trans (c.ordered j h.le))
    exact (Nat.not_succ_le_self _) le
  have onto : Function.Surjective a := by
    intro x
    obtain ⟨n,h⟩ := cover x
    induction n with
    | zero => exact ⟨0,le_antisymm (r.first x) h⟩
    | succ n ih =>
      rcases le_or_gt x (a n) with l | l
      · exact ih l
      · exact ⟨n+1,le_antisymm (by rw [step]; exact next _ _ l) h⟩
  choose f hf using onto
  have inv (n : ℕ) : f (a n) = n := mono.injective (hf _)
  refine ⟨f,?_,inv 0,fun n => ⟨a n,inv n⟩,?_⟩
  · intro x y h
    exact mono.lt_iff_lt.mp (by rw [hf,hf]; exact h)
  · intro x y
    apply mono.injective
    rw [hf,← addSteps,hf,hf]

theorem clock (u : X) (hu : e < u) :
    ∃! t : X → ℝ, StrictMono t ∧ t e = 0 ∧ t u = 1 ∧
      ∀ x y, t (p x y) = t x + t y := by
  by_cases dense : DenselyOrdered X
  · exact Derive389.clock r u hu
  obtain ⟨f,mono,start,_,plus⟩ := steps r dense
  have pos : (0 : ℝ) < f u := Nat.cast_pos.mpr (start ▸ mono hu)
  let t := fun x => (f x : ℝ) / f u
  have order : StrictMono t := fun _ _ h =>
    div_lt_div_of_pos_right (Nat.cast_lt.mpr (mono h)) pos
  have empty : t e = 0 := by simp [t,start]
  have unit : t u = 1 := div_self pos.ne'
  have law (x y : X) : t (p x y) = t x + t y := by simp only [t,plus,Nat.cast_add,add_div]
  refine ⟨t,⟨order,empty,unit,law⟩,?_⟩
  rintro s ⟨sm,s0,s1,sa⟩
  funext x
  exact (Time389.unique r.first u s sm s0 s1 sa x).trans
    (Time389.unique r.first u t order empty unit law x).symm

end All389
#print axioms All389.firstStep
#print axioms All389.steps
#print axioms All389.clock
