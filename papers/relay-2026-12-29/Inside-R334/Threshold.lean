import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
R334. A shared random branch and one transmitted bit for two binary queries.
The ranges on the four response rows and any convergence of the scores
are inputs. The shared branch is independent of the row.
-/

namespace Threshold334
noncomputable section
open Filter

/-- The first two entries below are the masses of 11 and 00.
The other branch uses masses b and d-b for 10 and 01. -/
def Decomposition (d p r a b : ℝ) : Prop :=
  0 ≤ a ∧ 0 ≤ 1-d-a ∧ 0 ≤ b ∧ 0 ≤ d-b ∧
  p = a+b ∧ r = a+d-b

def Sim (d p r : ℝ) : Prop := ∃ a b, Decomposition d p r a b

def Band (d p r : ℝ) : Prop :=
  |p-r| ≤ d ∧ d ≤ p+r ∧ p+r ≤ 2-d

theorem masses {d p r : ℝ} (h : Band d p r) :
    Decomposition d p r ((p+r-d)/2) ((d+p-r)/2) := by
  obtain ⟨h₁,h₂,h₃⟩ := h
  rw [abs_le] at h₁
  obtain ⟨hl,hr⟩ := h₁
  unfold Decomposition
  refine ⟨?_,?_,?_,?_,?_,?_⟩ <;> linarith

theorem characterisation (d p r : ℝ) : Sim d p r ↔ Band d p r := by
  constructor
  · rintro ⟨a,b,h₁,h₂,h₃,h₄,h₅,h₆⟩
    unfold Band
    rw [abs_le]
    refine ⟨⟨?_,?_⟩,?_,?_⟩ <;> linarith
  · exact fun h => ⟨_,_,masses h⟩

theorem branchWeights {d p r : ℝ} (h : Sim d p r) :
    0 ≤ d ∧ d ≤ 1 := by
  obtain ⟨a,b,h₁,h₂,h₃,h₄,_,_⟩ := h
  constructor <;> linarith

/-- One d works for every row. A receiver uses the same four possible
answer strings regardless of the input. -/
theorem shared {ι : Type*} {d : ℝ} {p r : ι → ℝ}
    (h : ∀ i, Band d (p i) (r i)) :
    ∃ a b : ι → ℝ, ∀ i, Decomposition d (p i) (r i) (a i) (b i) :=
  ⟨fun i => (p i+r i-d)/2, fun i => (d+p i-r i)/2, fun i => masses (h i)⟩

theorem diagonal {d x : ℝ} (hd : 0 ≤ d) (hb : d ≤ 2/3)
    (hx : 1/3 ≤ x) (hy : x ≤ 2/3) : Band d x x := by
  unfold Band
  rw [sub_self,abs_zero]
  exact ⟨hd,by linarith,by linarith⟩

theorem cross {v w : ℝ} (hv : 0 ≤ v) (hv' : v ≤ 2/3)
    (hw : 0 ≤ w) (hw' : w ≤ 2/3) :
    |w-v| ≤ 2/3 ∧ Band |w-v| v w ∧ Band |w-v| w v := by
  unfold Band
  rw [abs_sub_comm v w]
  rcases le_total v w with h | h
  · rw [abs_of_nonneg (sub_nonneg.mpr h)]
    refine ⟨?_,⟨?_,?_,?_⟩,?_,?_,?_⟩ <;> linarith
  · rw [abs_of_nonpos (sub_nonpos.mpr h)]
    refine ⟨?_,⟨?_,?_,?_⟩,?_,?_,?_⟩ <;> linarith

def FourRows (d u v w z : ℝ) : Prop :=
  Sim d u u ∧ Sim d v w ∧ Sim d w v ∧ Sim d z z

theorem simulate {u v w z : ℝ}
    (hu : 1/3 ≤ u) (hu' : u ≤ 2/3)
    (hv : 0 ≤ v) (hv' : v ≤ 2/3)
    (hw : 0 ≤ w) (hw' : w ≤ 2/3)
    (hz : 1/3 ≤ z) (hz' : z ≤ 2/3) :
    FourRows |w-v| u v w z := by
  obtain ⟨hd,h₁,h₂⟩ := cross hv hv' hw hw'
  unfold FourRows
  simp only [characterisation]
  exact ⟨diagonal (abs_nonneg _) hd hu hu',h₁,h₂,diagonal (abs_nonneg _) hd hz hz'⟩

/-- The rows are ordered 00, 01, 10, 11 and entries are probabilities of one. -/
def score (u v w z : ℝ) : ℝ := (2-u-v+w+z)/4

theorem average (u v w z : ℝ) :
    ((1-u)+(1-u)+(1-v)+w+w+(1-v)+z+z)/8 = score u v w z := by
  unfold score
  ring

/-- The classical bound applies whenever the same branch split works,
even outside the original parameter ranges. -/
theorem ceiling {d u v w z : ℝ} (h : FourRows d u v w z) :
    score u v w z ≤ 3/4 := by
  unfold FourRows at h
  simp only [characterisation,Band,abs_le] at h
  obtain ⟨⟨_,h₁,_⟩,⟨⟨h₂,_⟩,_,_⟩,_,⟨_,_,h₃⟩⟩ := h
  unfold score
  linarith

theorem below {u v w z : ℝ}
    (hu : 1/3 ≤ u) (hu' : u ≤ 2/3)
    (hv : 0 ≤ v) (hv' : v ≤ 2/3)
    (hw : 0 ≤ w) (hw' : w ≤ 2/3)
    (hz : 1/3 ≤ z) (hz' : z ≤ 2/3) :
    score u v w z ≤ 3/4 :=
  ceiling (simulate hu hu' hv hv' hw hw' hz hz')

theorem threshold (α : ℝ) :
    3/4 < (1+3*α)/4 ↔ 2 < 3*α := by
  constructor <;> intro h <;> linarith

theorem finite {s : ℕ → ℝ} {α : ℝ}
    (h : Tendsto s atTop (nhds ((1+3*α)/4))) (ha : 2 < 3*α) :
    ∃ n, 3/4 < s n :=
  (h.eventually (lt_mem_nhds ((threshold α).mpr ha))).exists

/-- For any positive headroom the test can be placed beyond an arbitrary
finite cutoff. Errors up to ε in the mean do not remove the separation. -/
theorem robust {s : ℕ → ℝ} {α ε : ℝ}
    (h : Tendsto s atTop (nhds ((1+3*α)/4))) (ha : 2+4*ε < 3*α) (T : ℕ) :
    ∃ n ≥ T, ∀ y : ℝ, |s n-y| ≤ ε → 3/4 < y := by
  have hg : 3/4 + ε < (1+3*α)/4 := by linarith
  obtain ⟨n,hn,hs⟩ := ((eventually_ge_atTop T).and (h.eventually (lt_mem_nhds hg))).exists
  refine ⟨n, hn, ?_⟩
  intro y hy
  change 3/4 + ε < s n at hs
  linarith [(abs_le.mp hy).2]

theorem obstruction {u v w z : ℕ → ℝ} {α : ℝ}
    (h : Tendsto (fun i => score (u i) (v i) (w i) (z i)) atTop (nhds ((1+3*α)/4)))
    (ha : 2 < 3*α) :
    ∃ n, ∀ d, ¬ FourRows d (u n) (v n) (w n) (z n) := by
  obtain ⟨n,hs⟩ := finite h ha
  exact ⟨n,fun _ hsim => (not_le_of_gt hs) (ceiling hsim)⟩

#print axioms masses
#print axioms characterisation
#print axioms branchWeights
#print axioms shared
#print axioms diagonal
#print axioms cross
#print axioms simulate
#print axioms average
#print axioms ceiling
#print axioms below
#print axioms threshold
#print axioms finite
#print axioms robust
#print axioms obstruction

end
end Threshold334
