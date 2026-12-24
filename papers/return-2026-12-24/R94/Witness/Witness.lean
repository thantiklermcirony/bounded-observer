import Mathlib

/-! R94. Three admissible events, two disjoint ways to pair six photons. -/
namespace BO94.Witness
noncomputable section

def valid (x y : ℝ) : Prop :=
  0 < x ∧ 0 < y ∧ x+y ≤ 3/4 ∧
    ∃ c : ℝ, -1 < c ∧ c < 1 ∧ (1/4:ℝ)^2 = 1 - 2*(x+y) + 2*x*y*(1-c)

theorem inside {x y : ℝ} (a : 6/25 ≤ x) (b : x ≤ 9/25)
    (d : 6/25 ≤ y) (e : y ≤ 9/25) : valid x y := by
  have hx : 0 < x := by linarith
  have hy : 0 < y := by linarith
  have hh : 0 < x*y := by positivity
  have hs : x+y-15/32 < 2*(x*y) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr b) (sub_nonneg.mpr e)]
  refine ⟨hx,hy,by linarith,1 - (x+y-15/32)/(x*y),?_,?_,?_⟩
  · linarith [(div_lt_iff₀ hh).mpr hs]
  · linarith [div_pos (show 0 < x+y-15/32 by linarith) hh]
  · field_simp
    ring

def pairs₁ (f : ℝ → ℝ → ℝ) (b h : ℝ) :=
  f b (b+2*h) + f (b+h) (b+2*h) + f (b+h) (b+3*h)

def pairs₂ (f : ℝ → ℝ → ℝ) (b h : ℝ) :=
  f b (b+3*h) + f (b+h) (b+h) + f (b+2*h) (b+2*h)

theorem indistinguishable (a s : ℝ → ℝ) (b h : ℝ) :
    pairs₁ (fun x y => a x + a y + s (x+y)) b h =
    pairs₂ (fun x y => a x + a y + s (x+y)) b h := by
  unfold pairs₁ pairs₂
  ring_nf

theorem separated (b h : ℝ) :
    pairs₂ (fun x y => x^2*y^2) b h -
    pairs₁ (fun x y => x^2*y^2) b h = 4*h^4 := by
  unfold pairs₁ pairs₂
  ring

def redEnergy (t s : ℝ) :=
  t*s + Real.sqrt ((1/4:ℝ)^2 + t^2*((1-s)^2-(1/4:ℝ)^2))

theorem histories (t : ℝ) :
    pairs₁ (fun x y => redEnergy t (x+y)) (6/25) (1/25) =
    pairs₂ (fun x y => redEnergy t (x+y)) (6/25) (1/25) := by
  simpa only [zero_add] using
    indistinguishable (fun _ => 0) (redEnergy t) (6/25) (1/25)

theorem twoEvents {x y z w : ℝ} (f : ℝ → ℝ → ℝ)
    (hf : ∀ a b, f a b = f b a)
    (hs : (x+y)*(z+w) = (x+z)*(y+w)) :
    f x y + f z w = f x z + f y w := by
  have h : (x-w)*(z-y) = 0 := by linarith
  rcases mul_eq_zero.mp h with ha | ha
  · have h' := sub_eq_zero.mp ha
    subst w
    rw [hf z x, hf y x, add_comm]
  · have h' := sub_eq_zero.mp ha
    subst z
    rfl

#print axioms inside
#print axioms indistinguishable
#print axioms separated
#print axioms histories
#print axioms twoEvents
end
end BO94.Witness
