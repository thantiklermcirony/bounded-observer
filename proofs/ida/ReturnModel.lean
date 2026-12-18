import Std

/-!
# The two-rate return model over exact rationals

All the algebra is conditional on additive components and the specified
action rule. The examples are mathematical witnesses with invented values.
No interpretation of an observed signal or causal effect is inferred.
-/

namespace ReturnModel

def now (F S : Rat) := F + S
def previous (f s F S : Rat) := F / f + S / s
def quiet (f s F S : Rat) := f * F + s * S
def sound (q c γ S : Rat) := q + c - γ * S
def effect (q c γ S : Rat) := q - sound q c γ S

variable {f s F S p x q c γ : Rat}

/-- Clearing requires nonzero rates. -/
theorem clear_previous (hf : 0 < f) (hs : 0 < s) (hp : p = previous f s F S) :
    f * s * p = s * F + f * S := by
  unfold previous at hp
  grind

/-- The cleared identities are still valid at equal rates. -/
theorem inversion_cleared (hx : x = now F S) (hp : f * s * p = s * F + f * S) :
    (s - f) * S = s * (x - f * p) ∧ (s - f) * F = f * (s * p - x) := by
  unfold now at hx
  grind

theorem inversion (hf : 0 < f) (hfs : f < s) (hx : x = now F S)
    (hp : p = previous f s F S) :
    S = s * (x - f * p) / (s - f) ∧ F = f * (s * p - x) / (s - f) := by
  have hc := clear_previous hf (by grind : 0 < s) hp
  have := inversion_cleared hx hc
  grind

theorem forecast (hx : x = now F S) (hp : f * s * p = s * F + f * S) :
    quiet f s F S = (f + s) * x - f * s * p := by
  unfold quiet
  unfold now at hx
  grind

theorem admissible (hf : 0 < f) (hfs : f < s) (hF : 0 ≤ F) (hS : 0 ≤ S)
    (hx : x = now F S) (hp : p = previous f s F S) : f * p ≤ x ∧ x ≤ s * p := by
  have hs : 0 < s := by grind
  have h := inversion_cleared hx (clear_previous hf hs hp)
  have h1 := Rat.mul_nonneg (by grind : 0 ≤ s - f) hF
  have h2 := Rat.mul_nonneg (by grind : 0 ≤ s - f) hS
  exact ⟨Rat.le_of_mul_le_mul_left (by grind) hs, Rat.le_of_mul_le_mul_left (by grind) hf⟩

theorem elimination_cleared (hx : x = now F S) (hq : q = quiet f s F S) :
    (s - f) * (effect q c γ S + c) = γ * (q - f * x) := by
  unfold now at hx
  unfold quiet at hq
  unfold effect sound
  grind

theorem elimination (hfs : f < s) (hx : x = now F S) (hq : q = quiet f s F S) :
    effect q c γ S = γ * (q - f * x) / (s - f) - c := by
  have := elimination_cleared (γ := γ) (c := c) hx hq
  grind

/-- Compare histories at the same present with the same action parameters. -/
theorem history_contrast {F' S' p' : Rat} (hf : 0 < f) (hs : 0 < s)
    (hx : x = now F S) (hx' : x = now F' S')
    (hp : p = previous f s F S) (hp' : p' = previous f s F' S') :
    (s - f) * (effect (quiet f s F S) c γ S - effect (quiet f s F' S') c γ S') =
      -γ * s * f * (p - p') := by
  have h := inversion_cleared hx (clear_previous hf hs hp)
  have h' := inversion_cleared hx' (clear_previous hf hs hp')
  unfold effect sound
  grind

/-- Both candidate models have positive components and distinct rates in (0,1).
The same two observations permit different quiet predictions. -/
theorem unknown_rates :
    ∃ f s F S f' s' F' S' : Rat,
    (0 < f ∧ f < s ∧ s < 1 ∧ 0 < F ∧ 0 < S) ∧
    (0 < f' ∧ f' < s' ∧ s' < 1 ∧ 0 < F' ∧ 0 < S') ∧
    f ≠ f' ∧ s ≠ s' ∧
    previous f s F S = 10 ∧ previous f' s' F' S' = 10 ∧
    now F S = 6 ∧ now F' S' = 6 ∧ quiet f s F S ≠ quiet f' s' F' S' := by
  exact ⟨2/5, 4/5, 2, 4, 1/2, 7/10, 5/2, 7/2, by decide +kernel⟩

/-- With coincident rates, even adding the quiet forecast need not identify
the effect. The two decompositions give opposite signs for one action rule. -/
theorem equal_rates :
    ∃ r F S F' S' c γ : Rat,
    (0 < r ∧ r < 1 ∧ 0 < F ∧ 0 < S ∧ 0 < F' ∧ 0 < S') ∧
    (0 ≤ c ∧ 0 ≤ γ ∧ γ ≤ r) ∧ S ≠ S' ∧
    previous r r F S = previous r r F' S' ∧ now F S = now F' S' ∧
    quiet r r F S = quiet r r F' S' ∧
    0 < effect (quiet r r F S) c γ S ∧ effect (quiet r r F' S') c γ S' < 0 := by
  exact ⟨3/5, 1, 5, 5, 1, 1, 2/5, by decide +kernel⟩

/-- Exact reproduction of the two invented rows in the accompanying note. -/
theorem two_rows :
    let f : Rat := 1/2
    let s : Rat := 9/10
    let c : Rat := 12
    let γ : Rat := 2/3
    let row := fun (F S p q y t : Rat) =>
      previous f s F S = p ∧ now F S = 36 ∧ quiet f s F S = q ∧
      sound q c γ S = y ∧ effect q c γ S = t
    row (9/2) (63/2) 44 (306/10) (216/10) 9 ∧
    row (63/2) (9/2) 68 (198/10) (288/10) (-9) := by
  decide +kernel

#print axioms two_rows
#print axioms clear_previous
#print axioms inversion_cleared
#print axioms inversion
#print axioms forecast
#print axioms admissible
#print axioms elimination_cleared
#print axioms elimination
#print axioms history_contrast
#print axioms unknown_rates
#print axioms equal_rates

end ReturnModel
