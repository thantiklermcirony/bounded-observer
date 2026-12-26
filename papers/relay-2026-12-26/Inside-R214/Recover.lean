import Eliminate

namespace Recover214
noncomputable section
open Eliminate214 Finset

abbrev Coeff := MatrixData (Fin 4)
abbrev Data := Fourth (Fin 4)

-- Only the observed u jets occur in the row operators and their rank tests.
structure Records where
  nodal : Fin 9 → Data
  regular : Fin 10 → Data

def Normal (A : Coeff) : Prop := Symmetric A ∧ A 0 0 = 1

def Direction (D : Coeff) : Prop := Symmetric D ∧ D 0 0 = 0

def FirstRank (x : Records) : Prop :=
  ∀ D : Coeff, Direction D → (∀ i, wave D (x.nodal i).toJet = 0) → D = 0

def row (A B : Coeff) (c : ℝ) (u : Data) : ℝ :=
  cleared B c u.toJet (source A u)

def SecondRank (x : Records) (A : Coeff) : Prop :=
  ∀ (D : Coeff) (d : ℝ), Direction D →
    (∀ i, row A D d (x.regular i) = 0) → D = 0 ∧ d = 0

def Fits (x : Records) (A B : Coeff) (c : ℝ) : Prop :=
  Normal A ∧ Normal B ∧
  (∀ i, wave A (x.nodal i).toJet = 0) ∧
  (∀ i, row A B c (x.regular i) = 0)

-- The hidden data may vary independently between sites and between
-- models. As in Eliminate, the first equation includes its prolongations.
def Coupled (A B : Coeff) (c : ℝ) (u : Data) : Prop :=
  ∃ v : Jet (Fin 4), source A u = product u.toJet (square c v) ∧
    wave B v = -c*u.val^2*v.val

def Realizes (x : Records) (A B : Coeff) (c : ℝ) : Prop :=
  Normal A ∧ Normal B ∧ (∀ i, Coupled A B c (x.nodal i)) ∧
    (∀ i, Coupled A B c (x.regular i))

variable {A A' B B' : Coeff} {c c' : ℝ} {x : Records}

theorem nodal_equation {u : Data} (hu : u.val = 0) (h : Coupled A B c u) :
    wave A u.toJet = 0 := by
  obtain ⟨v, hf, _⟩ := h
  have hz := congrArg Jet.val hf
  change -wave A u.toJet = u.val * (c*v.val^2) at hz
  rw [hu, zero_mul] at hz
  exact neg_eq_zero.mp hz

theorem regular_equation {u : Data} (hb : Normal B) (h : Coupled A B c u) :
    row A B c u = 0 := by
  obtain ⟨v, hf, hv⟩ := h
  exact (eliminate hb.1 hf hv).2

theorem fits_visible (hz : ∀ i, (x.nodal i).val = 0) (h : Realizes x A B c) :
    Fits x A B c := by
  obtain ⟨ha, hb, hn, hr⟩ := h
  exact ⟨ha, hb, fun i => nodal_equation (hz i) (hn i),
    fun i => regular_equation hb (hr i)⟩

theorem difference_direction (ha : Normal A) (ha' : Normal A') :
    Direction (A - A') := by
  constructor
  · intro i j
    change A i j - A' i j = A j i - A' j i
    rw [ha.1 i j, ha'.1 i j]
  · change A 0 0 - A' 0 0 = 0
    rw [ha.2, ha'.2, sub_self]

theorem wave_sub (A A' : Coeff) (u : Jet (Fin 4)) :
    wave (A - A') u = wave A u - wave A' u := by
  simp only [wave, Pi.sub_apply, sub_mul, sum_sub_distrib]

theorem form_sub (B B' : Coeff) (p q : Fin 4 → ℝ) :
    form (B - B') p q = form B p q - form B' p q := by
  simp only [form, Pi.sub_apply, sub_mul, sum_sub_distrib]

theorem row_sub (A B B' : Coeff) (c c' : ℝ) (u : Data) :
    row A (B - B') (c - c') u = row A B c u - row A B' c' u := by
  unfold row cleared
  simp only [wave_sub, form_sub]
  ring

theorem first_unique (rank : FirstRank x) (h : Fits x A B c) (h' : Fits x A' B' c') :
    A = A' := by
  apply sub_eq_zero.mp
  apply rank (A - A') (difference_direction h.1 h'.1)
  intro i
  rw [wave_sub, h.2.2.1 i, h'.2.2.1 i, sub_self]

theorem second_unique (rank : SecondRank x A) (h : Fits x A B c) (h' : Fits x A B' c') :
    B = B' ∧ c = c' := by
  have hr : ∀ i, row A (B - B') (c - c') (x.regular i) = 0 := by
    intro i
    rw [row_sub, h.2.2.2 i, h'.2.2.2 i, sub_self]
  obtain ⟨hb, hc⟩ := rank (B - B') (c - c') (difference_direction h.2.1 h'.2.1) hr
  exact ⟨sub_eq_zero.mp hb, sub_eq_zero.mp hc⟩

theorem visible_unique (r1 : FirstRank x) (r2 : SecondRank x A)
    (h : Fits x A B c) (h' : Fits x A' B' c') :
    A = A' ∧ B = B' ∧ c = c' := by
  have ha := first_unique r1 h h'
  subst A'
  exact ⟨rfl, second_unique r2 h h'⟩

-- Only the first model must be realized by coupled jets. Any fit of the
-- visible equations is already forced to have its three coefficients.
theorem recover (hz : ∀ i, (x.nodal i).val = 0) (r1 : FirstRank x) (r2 : SecondRank x A)
    (h : Realizes x A B c) (h' : Fits x A' B' c') :
    A = A' ∧ B = B' ∧ c = c' :=
  visible_unique r1 r2 (fits_visible hz h) h'

theorem nineteen_sites (hz : ∀ i, (x.nodal i).val = 0)
    (r1 : FirstRank x) (r2 : SecondRank x A)
    (h : Realizes x A B c) (h' : Realizes x A' B' c') :
    A = A' ∧ B = B' ∧ c = c' :=
  recover hz r1 r2 h (fits_visible hz h')

end
end Recover214

#print axioms Recover214.nodal_equation
#print axioms Recover214.regular_equation
#print axioms Recover214.fits_visible
#print axioms Recover214.difference_direction
#print axioms Recover214.wave_sub
#print axioms Recover214.form_sub
#print axioms Recover214.row_sub
#print axioms Recover214.first_unique
#print axioms Recover214.second_unique
#print axioms Recover214.visible_unique
#print axioms Recover214.recover
#print axioms Recover214.nineteen_sites
