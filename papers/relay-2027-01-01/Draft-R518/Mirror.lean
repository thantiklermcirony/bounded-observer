import Settings

namespace Inside518.Mirror

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

theorem pairSum (M : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (w x y : V) :
    paired M w x y = M w w - M x y := by
  simp only [paired, map_add, map_sub, LinearMap.add_apply, LinearMap.sub_apply]
  ring

/-- Four nonnegative experiments remove all cross terms. -/
theorem frameSum (M : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (C : Set V)
    (pos : ∀ x ∈ C, ∀ y ∈ C, 0 ≤ M x y)
    (w a b c p q r : V) (l : Frame C w a b c) (h : Frame C w p q r) :
    0 ≤ M w w + M a p + M b q + M c r := by
  obtain ⟨l1,l2,l3,l4⟩ := l
  obtain ⟨h1,h2,h3,h4⟩ := h
  have s := add_nonneg (add_nonneg (pos _ l1 _ h1) (pos _ l2 _ h2))
    (add_nonneg (pos _ l3 _ h3) (pos _ l4 _ h4))
  simp only [map_add, map_sub, LinearMap.add_apply, LinearMap.sub_apply] at s
  linarith only [s]

/-- Keep three reference axes, flip just the middle system axis.
The last frame has the four joint directions. -/
theorem lower (M : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (C : Set V)
    (pos : ∀ x ∈ C, ∀ y ∈ C, 0 ≤ M x y)
    (w a b c d f g u v z : V)
    (hx : Frame C w a d u) (hy : Frame C w b f v)
    (hz : Frame C w c g z) (h : Frame C w u v z) :
    M w w / 3 ≤ game M w a b c d f g := by
  have flip (r s t : V) (hh : Frame C w r s t) : Frame C w (-r) (-s) t := by
    simp only [Frame, sub_eq_add_neg, neg_neg] at hh ⊢
    exact ⟨hh.2.2.2, hh.2.2.1, hh.2.1, hh.1⟩
  have one (r s t : V) (hh : Frame C w r s t) : Frame C w (-r) s (-t) := by
    simp only [Frame, sub_eq_add_neg, neg_neg] at hh ⊢
    exact ⟨hh.2.2.1, hh.2.2.2, hh.1, hh.2.1⟩
  have x := frameSum M C pos _ _ _ _ _ _ _ hx (flip _ _ _ hx)
  have y := frameSum M C pos _ _ _ _ _ _ _ hy (one _ _ _ hy)
  have zz := frameSum M C pos _ _ _ _ _ _ _ hz (flip _ _ _ hz)
  have j := frameSum M C pos _ _ _ _ _ _ _ h (one _ _ _ h)
  simp only [game, pairSum, map_neg] at *
  linarith only [x,y,zz,j]

section Device
variable {W : Type*} [NormedAddCommGroup W] [NormedSpace ℝ W]
    [FiniteDimensional ℝ W] (D : Inside514.Device W)

/-- R514 nonnegative overlaps suffice for the game. -/
theorem device (T : W →ₗ[ℝ] W) (step : ∀ x ∈ D.C, T x ∈ D.C)
    (w a b c d f g u v z : W)
    (hx : Frame D.C w a d u) (hy : Frame D.C w b f v)
    (hz : Frame D.C w c g z) (h : Frame D.C w u v z) :
    D.t (D.j (T w) w) / 3 ≤ game (afterStep D T) w a b c d f g := by
  have pos : ∀ x ∈ D.C, ∀ y ∈ D.C, 0 ≤ afterStep D T x y := by
    intro x lx y ly
    exact D.recordLaw.2.2.2.1 _ (step _ lx) _ ly
  exact lower (afterStep D T) D.C pos _ _ _ _ _ _ _ _ _ _ hx hy hz h

theorem plusRate (T : W →ₗ[ℝ] W) (step : ∀ x ∈ D.C, T x ∈ D.C)
    (w a b c d f g u v z : W)
    (hx : Frame D.C w a d u) (hy : Frame D.C w b f v)
    (hz : Frame D.C w c g z) (h : Frame D.C w u v z)
    (control : D.t (D.j (T w) w) = 1/4) :
    13/24 ≤ (1 + game (afterStep D T) w a b c d f g)/2 := by
  linarith only [device D T step _ _ _ _ _ _ _ _ _ _ hx hy hz h, control]

end Device
end Inside518.Mirror

#print axioms Inside518.Mirror.pairSum
#print axioms Inside518.Mirror.frameSum
#print axioms Inside518.Mirror.lower
#print axioms Inside518.Mirror.device
#print axioms Inside518.Mirror.plusRate
