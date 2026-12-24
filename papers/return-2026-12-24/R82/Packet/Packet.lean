import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Scalar identities and finite, calibration-constrained inference for Inside R82.
The Hilbert-space reduction, wave packet integrals and free-tail estimate are
mathematical arguments in README.md. Here each cell score is an input.
-/
namespace Packet
noncomputable section

/-- Squared return amplitude for z = x + y after cancelling the x phase. -/
theorem return_score (x y : ℝ) :
    ((2*y*(x+y)+1)^2 + (x+2*y)^2)/(4*(1+y^2)*(1+(x+y)^2)) =
      1-3*(1+x^2)/(4*(1+y^2)*(1+(x+y)^2)) := by
  have hy : 0 < 1 + y^2 := by positivity
  have hz : 0 < 1 + (x+y)^2 := by positivity
  field_simp
  ring

/-- Squared transfer amplitude after cancelling the x,y phases. -/
theorem transfer_score (z : ℝ) :
    (z^2+4)/(4*(1+z^2)) = (1+3*(1/(1+z^2)))/4 := by
  have hz : 0 < 1 + z^2 := by positivity
  field_simp
  ring

/-- Transfer under the two controlled exchange phases in the three-mode run. -/
def dressed (x y : ℝ) : ℝ :=
  (16 * (x+y)^2 * (1+x*y)^2 + (x^2+y^2+2)^2) /
    (16 * (1+x^2) * (1+y^2) * (1+(x+y)^2))

theorem dressed_residual (x y : ℝ) :
    dressed x y - ((x+y)^2 + 4) / (4 * (1 + (x+y)^2)) =
    3 * ((2 * (x+y) * (1+x*y))^2 - (x^2+y^2+2)^2) /
        (16 * (1+x^2) * (1+y^2) * (1+(x+y)^2)) := by
  unfold dressed
  have hx : 0 < 1 + x^2 := by positivity
  have hy : 0 < 1 + y^2 := by positivity
  have hz : 0 < 1 + (x+y)^2 := by positivity
  field_simp
  ring

theorem equal_gaps (d : ℝ) :
    dressed d d - ((d+d)^2 + 4) / (4 * (1 + (d+d)^2)) =
    3 * (4*d^2-1) / (4 * (1 + 4*d^2)) := by
  rw [dressed_residual, ← two_mul]
  have hd : 0 < 1 + d^2 := by positivity
  have hz : 0 < 1 + (2*d)^2 := by positivity
  have hu : 0 < 1 + 4*d^2 := by positivity
  field_simp
  ring

/-- Sum over arbitrary fine-grained outcomes with a common normalized packet. -/
theorem inclusive {α : Type*} (s : Finset α) (w flip transfer : α → ℝ)
    (hw : ∑ i ∈ s, w i = 1)
    (hg : ∀ i ∈ s, 4 * transfer i = 1 + 3 * flip i) :
    4 * ∑ i ∈ s, w i * transfer i = 1 + 3 * ∑ i ∈ s, w i * flip i := by
  calc
    _ = ∑ i ∈ s, (w i + 3 * (w i * flip i)) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl ?_
      intro i hi
      rw [mul_left_comm, hg i hi]
      ring
    _ = _ := by rw [Finset.sum_add_distrib, hw, Finset.mul_sum]

abbrev Cube := Bool → Bool → Bool → ℝ

/-- q is four times the cell mass. Each two-slot marginal is uniform. -/
structure Calibrated (q : Cube) : Prop where
  nn : ∀ i j k, 0 ≤ q i j k
  fst : ∀ j k, q false j k + q true j k = 1
  snd : ∀ i k, q i false k + q i true k = 1
  trd : ∀ i j, q i j false + q i j true = 1

def mix (t : ℝ) (i j k : Bool) : ℝ := if (i ^^ j ^^ k) then 1-t else t

/-- The exact remaining freedom after calibration is the even parity mass. -/
theorem parity_segment (q : Cube) (hq : Calibrated q) :
    ∃ t ∈ Set.Icc (0 : ℝ) 1, q = mix t := by
  refine ⟨q false false false, ⟨hq.nn _ _ _, ?_⟩, ?_⟩
  · linarith only [hq.nn true false false, hq.fst false false]
  · funext i j k
    cases i <;> cases j <;> cases k <;> simp [mix] <;>
      linarith only [hq.fst false false, hq.snd false false, hq.trd false false,
        hq.fst false true, hq.fst true false, hq.snd false true, hq.fst true true]

theorem attainable (t : ℝ) (ht : t ∈ Set.Icc (0 : ℝ) 1) :
    Calibrated (mix t) := by
  constructor
  · intro i j k
    unfold mix
    split
    · exact sub_nonneg.mpr ht.2
    · exact ht.1
  · intro j k
    cases j <;> cases k <;> simp [mix]
  · intro i k
    cases i <;> cases k <;> simp [mix]
  · intro i j
    cases i <;> cases j <;> simp [mix]

def even (h : Cube) : ℝ :=
  (h false false false + h false true true + h true false true + h true true false)/4

def odd (h : Cube) : ℝ :=
  (h false false true + h false true false + h true false false + h true true true)/4

def score (q h : Cube) : ℝ := even (fun i j k => q i j k * h i j k) +
    odd (fun i j k => q i j k * h i j k)

theorem score_mix (t : ℝ) (h : Cube) :
    score (mix t) h = t * even h + (1-t) * odd h := by
  simp [score, even, odd, mix]
  ring

/-- A sharp equality of sets, with no positivity restriction on the scores. -/
theorem sharp_range (h : Cube) :
    {r : ℝ | ∃ q, Calibrated q ∧ score q h = r} =
    {r : ℝ | ∃ t ∈ Set.Icc (0 : ℝ) 1, t * even h + (1-t) * odd h = r} := by
  ext r
  constructor
  · rintro ⟨q, hq, rfl⟩
    obtain ⟨t, ht, rfl⟩ := parity_segment q hq
    exact ⟨t, ht, (score_mix t h).symm⟩
  · rintro ⟨t, ht, rfl⟩
    exact ⟨mix t, attainable t ht, score_mix t h⟩

theorem blind_to_middle (q : Cube) (hq : Calibrated q) (g : Bool → Bool → ℝ) :
    score q (fun i _ k => g i k) =
    (g false false + g false true + g true false + g true true)/4 := by
  obtain ⟨t, _, rfl⟩ := parity_segment q hq
  rw [score_mix]
  unfold even odd
  ring

def ret (x y : ℝ) := 1 - 3*(1+x^2)/(4*(1+y^2)*(1+(x+y)^2))

def imag (x y : ℝ) := -(3*(x+y)*(1+x*y))/(4*(1+y^2)*(1+(x+y)^2))

/-- Limit of ordered grids a=(2,M), b=(1,2), c=(0,1).
    The positions with coincident centers are used only by continuity. -/
def grid (M : ℝ) (h : ℝ → ℝ → ℝ) : Cube :=
  fun i j k =>
    let b : ℝ := if j then 2 else 1
    h ((if i then M else 2) - b) (b - (if k then 1 else 0))

def contrast (M : ℝ) (h : ℝ → ℝ → ℝ) := even (grid M h) - odd (grid M h)

theorem grid_values : contrast 3 ret = 0 ∧ contrast 3 imag = 3/80 ∧
    contrast 4 ret = 6/425 ∧ contrast 4 imag = 201/3400 := by
  norm_num [contrast, even, odd, grid, ret, imag]

/-- If a linear combination of the remaining two spin coordinates has zero
    contrast on both grids, both coefficients must vanish. -/
theorem unique_readout (u v : ℝ)
    (h3 : u * contrast 3 ret + v * contrast 3 imag = 0)
    (h4 : u * contrast 4 ret + v * contrast 4 imag = 0) :
    u = 0 ∧ v = 0 := by
  obtain ⟨a,b,c,d⟩ := grid_values
  rw [a,b] at h3
  rw [c,d] at h4
  constructor <;> linarith

/-- Transfer residual after deterministic bounds on the two observed rates. -/
theorem error_budget (g k g' k' eg ek : ℝ) (h : 4*g = 1 + 3*k)
    (hg : |g'-g| ≤ eg) (hk : |k'-k| ≤ ek) :
    |g'-(1+3*k')/4| ≤ eg + 3*ek/4 := by
  rw [abs_le] at hg hk ⊢
  constructor <;> linarith

end
end Packet

#print axioms Packet.return_score
#print axioms Packet.transfer_score
#print axioms Packet.dressed_residual
#print axioms Packet.equal_gaps
#print axioms Packet.inclusive
#print axioms Packet.parity_segment
#print axioms Packet.attainable
#print axioms Packet.score_mix
#print axioms Packet.sharp_range
#print axioms Packet.blind_to_middle
#print axioms Packet.grid_values
#print axioms Packet.unique_readout
#print axioms Packet.error_budget
