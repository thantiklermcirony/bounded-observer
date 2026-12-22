import Mathlib.Data.ZMod.Basic
import Mathlib.Tactic.Ring

/-!
Two finite models of central phases, one calibration rule.

All phases are in sixths of a turn. We assume the three signal functions,
a fixed additive target offset, and exact calibration samples except
where a single bad residual is allowed. The last two identities check
algebraic consequences of the supplied energy formulas.
-/

namespace Signal

abbrev Phase := ZMod 6
abbrev RivalState := Phase × ZMod 2

structure Channels (H : Type) where
  a : H → Phase
  b : H → Phase
  c : H → Phase

def ordinary : Channels Phase where
  a x := 2 * x
  b x := -3 * x
  c x := x

/-- The two possible torsion phases are zero and a half-turn. -/
def twist (s : ZMod 2) : Phase := if s = 0 then 0 else 3

def rival : Channels RivalState where
  a h := h.1
  b h := h.1 + twist h.2
  c h := -2 * h.1 + twist h.2

variable {H K : Type}

def Balanced (s : Channels H) : Prop :=
  ∀ h, s.a h + s.b h + s.c h = 0

theorem ordinary_sum : Balanced ordinary := by
  intro x
  change 2 * x + -3 * x + x = 0
  ring

theorem rival_sum : Balanced rival := by
  rintro ⟨x,s⟩
  have ht : ∀ t, twist t + twist t = 0 := by decide
  change x + (x + twist s) + (-2 * x + twist s) = 0
  rw [← ht s]
  ring

/-- The pair has an explicit left inverse in each model. -/
theorem ordinary_pair (x : Phase) : -(ordinary.a x + ordinary.b x) = x := by
  change -(2 * x + -3 * x) = x
  ring

def decodeRival (a b : Phase) : RivalState :=
  (a, if a = b then 0 else 1)

theorem rival_pair : ∀ h, decodeRival (rival.a h) (rival.b h) = h := by
  decide

theorem ordinary_c : Function.Injective ordinary.c := fun _ _ h => h

theorem rival_c : ¬ Function.Injective rival.c := by
  intro hi
  exact (by decide : ((0,0) : RivalState) ≠ (3,0)) (hi (by decide))

/-- Two states give the same reading and require different targets. -/
def Ambiguous (p c : H → Phase) : Prop :=
  ∃ x y, p x = p y ∧ c x ≠ c y

theorem ordinary_a : Ambiguous ordinary.a ordinary.c :=
  ⟨0, 3, by decide, by decide⟩

theorem ordinary_b : Ambiguous ordinary.b ordinary.c :=
  ⟨0, 2, by decide, by decide⟩

theorem rival_a : Ambiguous rival.a rival.c :=
  ⟨(0,0), (0,1), by decide, by decide⟩

theorem rival_b : Ambiguous rival.b rival.c :=
  ⟨(0,0), (3,1), by decide, by decide⟩

theorem no_single_rule {p c : H → Phase} (h : Ambiguous p c)
    (d : Phase) : ¬ ∃ f : Phase → Phase, ∀ x, f (p x) = c x + d := by
  obtain ⟨x,y,he,hn⟩ := h
  rintro ⟨f,hf⟩
  apply hn
  exact add_right_cancel ((hf x).symm.trans ((congrArg f he).trans (hf y)))

def residual (a b observed : Phase) := a + b + observed

def forecast (a b d : Phase) := -(a + b) + d

variable {s : Channels H} {t : Channels K}

theorem offset (hs : Balanced s) (x : H) (d : Phase) :
    residual (s.a x) (s.b x) (s.c x + d) = d := by
  unfold residual
  rw [← add_assoc, hs x, zero_add]

theorem predict (hs : Balanced s) (x : H) (d : Phase) :
    forecast (s.a x) (s.b x) d = s.c x + d := by
  unfold forecast
  rw [neg_eq_of_add_eq_zero_right (hs x)]

/-- The fresh state is arbitrary. Even the model can change if the offset stays fixed. -/
theorem transfer (hs : Balanced s) (ht : Balanced t) (x : H) (y : K) (d : Phase) :
    forecast (t.a y) (t.b y) (residual (s.a x) (s.b x) (s.c x + d)) = t.c y + d := by
  rw [offset hs, predict ht]

def vote (r₁ r₂ r₃ : Phase) := if r₁ = r₂ ∨ r₁ = r₃ then r₁ else r₂

def TwoCorrect (r₁ r₂ r₃ d : Phase) : Prop :=
  (r₁ = d ∧ r₂ = d) ∨ (r₁ = d ∧ r₃ = d) ∨ (r₂ = d ∧ r₃ = d)

theorem repair {r₁ r₂ r₃ d : Phase} (h : TwoCorrect r₁ r₂ r₃ d) :
    vote r₁ r₂ r₃ = d := by
  rcases h with ⟨rfl,h₂⟩ | ⟨rfl,h₃⟩ | ⟨rfl,h₃⟩
  · simp [vote,h₂]
  · simp [vote,h₃]
  · by_cases he : r₁ = r₂ <;> simp [vote,h₃,he]

theorem tolerant (hs : Balanced s) (x : H) {r₁ r₂ r₃ d : Phase}
    (h : TwoCorrect r₁ r₂ r₃ d) :
    forecast (s.a x) (s.b x) (vote r₁ r₂ r₃) = s.c x + d := by
  rw [repair h, predict hs]

/-- With this compression the models use opposite signs.
The convention is false for the ordinary model and true for the rival. -/
def compress (a b : Phase) : Phase := a + 3 * b

def response (positive : Bool) (d u : Phase) : Phase :=
  (if positive then u else -u) + d

theorem ordinary_compressed :
    ∀ x, ordinary.c x = -compress (ordinary.a x) (ordinary.b x) := by decide

theorem rival_compressed :
    ∀ h, rival.c h = compress (rival.a h) (rival.b h) := by decide

/-- Changing the sign can be hidden at one input by changing the offset.
This also works at a second input exactly when the doubled inputs match. -/
theorem collision (d u v : Phase) :
    response false (d + 2*u) v = response true d v ↔ 2*u = 2*v := by
  change -v + (d + 2*u) = v + d ↔ _
  rw [← add_assoc, show v + d = -v + d + 2*v by ring, add_right_inj]

/-- Recover both free parameters using two observations with distinct doubles. -/
theorem identify {s₁ s₂ : Bool} {d₁ d₂ u v : Phase} (huv : 2*u ≠ 2*v)
    (hu : response s₁ d₁ u = response s₂ d₂ u)
    (hv : response s₁ d₁ v = response s₂ d₂ v) :
    s₁ = s₂ ∧ d₁ = d₂ := by
  have sign : s₁ = s₂ := by
    cases s₁ <;> cases s₂
    · rfl
    · have hd : d₁ = d₂ + 2*u := by
        apply add_left_cancel (a := -u)
        exact hu.trans (show u + d₂ = -u + (d₂ + 2*u) by ring)
      rw [hd] at hv
      exact (huv ((collision d₂ u v).mp hv)).elim
    · have hd : d₂ = d₁ + 2*u := by
        apply add_left_cancel (a := -u)
        exact hu.symm.trans (show u + d₁ = -u + (d₁ + 2*u) by ring)
      rw [hd] at hv
      exact (huv ((collision d₁ u v).mp hv.symm)).elim
    · rfl
  subst s₂
  exact ⟨rfl, add_left_cancel hu⟩

/-- Any law fitting those two readings predicts the same result on a fresh input. -/
theorem learned_forecast {s₁ s₂ : Bool} {d₁ d₂ u v : Phase} (huv : 2*u ≠ 2*v)
    (hu : response s₁ d₁ u = response s₂ d₂ u)
    (hv : response s₁ d₁ v = response s₂ d₂ v) (w : Phase) :
    response s₁ d₁ w = response s₂ d₂ w := by
  obtain ⟨rfl,rfl⟩ := identify huv hu hv
  rfl

/-- Infer the sign from a difference and recover the offset from the first sample. -/
def learn (u observedU v observedV : Phase) : Bool × Phase :=
  if observedU - observedV = u - v then (true, observedU - u)
  else (false, observedU + u)

theorem learn_exact (s : Bool) (d u v : Phase) (huv : 2*u ≠ 2*v) :
    learn u (response s d u) v (response s d v) = (s,d) := by
  cases s
  · have hne : -u + d - (-v + d) ≠ u - v := by
      intro he
      apply huv
      calc
        2*u = u + v + (u - v) := by ring
        _ = u + v + (-u + d - (-v + d)) := by rw [he]
        _ = 2*v := by ring
    simp only [learn, response, Bool.false_eq_true, ite_false, ite_eq_right hne]
    rw [show -u + d + u = d by ring]
  · simp only [learn, response, ite_true, show u + d - (v + d) = u - v by ring]
    rw [show u + d - u = d by ring]

variable {R : Type} [CommRing R]

theorem ordinary_energy (X Y γ : R) :
    3 * ((X + 4*γ) + (Y + 9*γ) - (X + Y + γ)) = 36*γ := by ring

theorem rival_energy (X Y γ : R) :
    2 * ((X + Y + 4*γ) - ((X + γ) + (Y + γ))) = 4*γ := by ring

end Signal

#print axioms Signal.ordinary_sum
#print axioms Signal.rival_sum
#print axioms Signal.ordinary_pair
#print axioms Signal.rival_pair
#print axioms Signal.ordinary_c
#print axioms Signal.rival_c
#print axioms Signal.ordinary_a
#print axioms Signal.ordinary_b
#print axioms Signal.rival_a
#print axioms Signal.rival_b
#print axioms Signal.no_single_rule
#print axioms Signal.offset
#print axioms Signal.predict
#print axioms Signal.transfer
#print axioms Signal.repair
#print axioms Signal.tolerant
#print axioms Signal.ordinary_compressed
#print axioms Signal.rival_compressed
#print axioms Signal.collision
#print axioms Signal.identify
#print axioms Signal.learned_forecast
#print axioms Signal.learn_exact
#print axioms Signal.ordinary_energy
#print axioms Signal.rival_energy
