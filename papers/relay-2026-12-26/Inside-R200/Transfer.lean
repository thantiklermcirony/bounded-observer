import Record
open Filter Topology Motion Record
noncomputable section

namespace Transfer

-- Squared distinguishability divided by the common energy excess.
def Shared (a b : ℝ) : Prop :=
  ∃ X Y e : ℕ → ℝ, Tendsto X atTop (𝓝 a) ∧ Tendsto Y atTop (𝓝 b) ∧
    Tendsto e atTop (𝓝 0) ∧
    (∀ᶠ n in atTop, X n ≤ Y n+e n) ∧ (∀ᶠ n in atTop, Y n ≤ X n+e n)

theorem same {a b : ℝ} (h : Shared a b) : a = b := by
  obtain ⟨X,Y,e,hx,hy,he,xy,yx⟩ := h
  have one : a ≤ b+0 := le_of_tendsto_of_tendsto hx (hy.add he) xy
  have two : b ≤ a+0 := le_of_tendsto_of_tendsto hy (hx.add he) yx
  linarith

theorem sqError {a b e : ℝ} (x : 0 ≤ a) (plus : a ≤ b+e) :
    a^2 ≤ b^2 + e*(2*b+e) := by
  nlinarith [mul_self_le_mul_self x plus]

theorem transferCost {X Y A B a b z : ℝ}
    (source : Y^2 = 1-B) (target : X^2 = 1-A)
    (posX : 0 ≤ X) (posY : 0 ≤ Y)
    (hi : A < 0.35862) (lo : 0.42910 < B)
    (channel : z ≤ Y) (triangle : X ≤ z+a+b) :
    0.0225 < a ∨ 0.0225 < b := by
  have h1 : 0.80086 < X := by
    by_contra! bad
    nlinarith
  have h2 : Y < 0.75559 := by
    by_contra! bad
    nlinarith
  by_contra! bad
  linarith [bad.1,bad.2]

variable {U : Set V} {v : V → V} {g : V → ℝ}

theorem fromPairs {E l : V → ℝ} {H : V → Form}
    (ho : IsOpen U) (hc : IsPreconnected U)
    (dv : ∀ p ∈ U, DifferentiableAt ℝ v p)
    (dg : ∀ p ∈ U, DifferentiableAt ℝ g p)
    (de : ∀ p ∈ U, DifferentiableAt ℝ E p)
    (dl : ∀ p ∈ U, DifferentiableAt ℝ l p)
    (scale : ∀ p ∈ U, 0 < l p)
    (time : ∀ p ∈ U, 0 < g p)
    (unit : ∀ p ∈ U, (g p)^2*(1-eu (v p) (v p))=1)
    (group : ∀ p ∈ U, ∀ z : V, fderiv ℝ E p z = eu (v p) z)
    (hes : ∀ p ∈ U, ∀ x y, H p x y = eu (fderiv ℝ v p x) y)
    (pos : ∀ p ∈ U, ∀ x, x ≠ 0 → 0 < H p x x)
    (sym : ∀ p ∈ U, ∀ x y, H p x y = H p y x)
    (cal : V → ℝ) (hc0 : ∀ p ∈ U, 0 < cal p)
    (tests : ∀ p ∈ U, ∀ x : V, x ≠ 0 →
      Shared (cal p * contrast (v p) (fderiv ℝ v p x) (g p) / H p x x)
        (cal p * (g p*l p)))
    (r : V) (hr : r ∈ U) :
    ∃ (m b : ℝ) (a : V), 0 < m ∧ ∀ p ∈ U, p-a=m • (g p • v p) ∧ E p-b=m*g p ∧
      0 < E p-b ∧ (E p-b)^2 = m^2+eu (p-a) (p-a) := by
  refine toMass ho hc dv dg de dl scale time unit group hes pos sym ?_ r hr
  intro p hp x
  by_cases hx : x = 0
  · subst x
    simp [contrast,eu]
  have eq := (div_eq_iff (pos p hp x hx).ne').mp (same (tests p hp x hx))
  rw [mul_assoc (cal p)] at eq
  exact mul_left_cancel₀ (hc0 p hp).ne' eq

#print axioms same
#print axioms sqError
#print axioms transferCost
#print axioms fromPairs
end Transfer
