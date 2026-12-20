import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/- An integer pair stores real and imaginary numerators. Each layer doubles
   the denominator. The two passes in tick act first on (0,1), then (1,2). -/
namespace Balance
open Filter
open scoped Topology
abbrev ZI := ℤ × ℤ
def twice (a : ZI) : ZI := (2*a.1,2*a.2)
def gate (a b : ZI) : ZI :=
  (a.1+b.1-a.2+b.2, a.2+b.2+a.1-b.1)
def sq (a : ZI) : ℤ := a.1^2+a.2^2

/-- A gate preserves the two input powers after the denominator doubles. -/
theorem pair_norm (a b : ZI) : sq (gate a b) + sq (gate b a) = 4 * (sq a + sq b) := by
  unfold gate sq
  dsimp
  ring

/-- A uniform pair remains uniform. -/
theorem pair_flat (a : ZI) : gate a a = twice a := by
  apply Prod.ext <;> simp [gate, twice] <;> ring

def pairs : List ZI → List ZI
  | [] => []
  | [a] => [twice a]
  | a :: b :: l => gate a b :: gate b a :: pairs l
def offset : List ZI → List ZI
  | [] => []
  | a :: l => twice a :: pairs l
def tick (l : List ZI) := offset (pairs l)
def start : List ZI := List.replicate 17 (0,0) ++ [(1,0)] ++ List.replicate 8 (0,0)
def finish := tick (tick (tick start))
def displayRow : List ZI :=
  List.replicate 11 (0,0) ++
  [(0,8),(-8,0),(0,-40),(24,0),(0,16),(16,0),(0,16),(16,0),(0,8),(24,0),(0,-8),(-8,0)]
  ++ List.replicate 3 (0,0)

set_option maxRecDepth 20000 in
set_option maxHeartbeats 2000000 in
/-- All 26 complex numerators after six alternating layers, starting at site 17. -/
theorem three_ticks : finish = displayRow := by decide +kernel

/- At the output of six layers, amplitudes have common denominator 320√26.
   s=+1 uses the phase (3-4i)/5 and s=-1 its conjugate. -/
def mass (s : ℤ) (a : ZI) : ℤ :=
  sq (320-2*a.1+4*s*a.2, -2*a.2-4*s*a.1)
def total (s : ℤ) (l : List ZI) : ℤ := (l.map (mass s)).sum
def counts (s : ℤ) (l : List ZI) :=
  (total s (l.take 12), total s ((l.drop 12).take 2), total s (l.drop 14))

set_option maxRecDepth 20000 in
/-- Exact regional masses with phase (3−4i)/5. -/
theorem plus_counts : counts 1 finish = (977*1280,114*1280,989*1280) := by
  rw [three_ticks]
  decide +kernel

set_option maxRecDepth 20000 in
/-- Exact regional masses with phase (3+4i)/5. -/
theorem minus_counts : counts (-1) finish = (945*1280,274*1280,861*1280) := by
  rw [three_ticks]
  decide +kernel

/-- Normalization of the integer table. -/
theorem normalizer : (26:ℤ)*320^2=2080*1280 := by decide

/- Any complex linear reading that vanishes on the flat background.
   x,y are the real and imaginary parts of the evolved column reading. -/
def outputPower (c s x y : ℝ) := ((c-1)*x+s*y)^2 + ((c-1)*y-s*x)^2

/-- Conjugating the phase preserves the power in every linear channel that kills the background. -/
theorem matched (c s x y : ℝ) : outputPower c s x y = outputPower c (-s) x y := by
  unfold outputPower
  ring

/-- The two minimum binary entropies lie on opposite sides of the reference. -/
theorem opposite_changes :
    Real.binEntropy (min (861/2080) (945/2080)) < Real.binEntropy (12/26) ∧
    Real.binEntropy (12/26) < Real.binEntropy (min (977/2080) (989/2080)) := by
  rw [min_eq_left (by norm_num : (861:ℝ)/2080 ≤ 945/2080),
      min_eq_left (by norm_num : (977:ℝ)/2080 ≤ 989/2080)]
  constructor <;> apply Real.binEntropy_strictMonoOn <;> norm_num [Set.mem_Icc]

/-- No one-valued prediction distinguishes equal inputs. -/
theorem incompatible {X : Type} (h : X → ℝ) (x y : X) (p q : ℝ)
    (hs : x = y) (hp : h x = p) (hq : h y = q) (hlt : q < p) : False := by
  subst y
  exact hlt.ne (hq.symm.trans hp)

/-- Smooth functions ordered near a contact point have the same derivative there. -/
theorem contact {a b : ℝ} {u v : ℝ → ℝ}
    (hu : HasDerivAt u a 0) (hv : HasDerivAt v b 0)
    (heq : u 0 = v 0) (hle : ∀ᶠ t in 𝓝 (0:ℝ), u t ≤ v t) : a = b := by
  have hm : IsLocalMin (fun t => v t - u t) 0 := by
    filter_upwards [hle] with t ht
    simpa only [heq,sub_self] using sub_nonneg.mpr ht
  have hz := hm.hasDerivAt_eq_zero (hv.sub hu)
  linarith only [hz]

/-- Two touching upper bounds with different slopes obstruct a smooth minimum. -/
theorem no_smooth_min {a b : ℝ} {u v e : ℝ → ℝ}
    (hu : HasDerivAt u a 0) (hv : HasDerivAt v b 0) (hab : a ≠ b)
    (heq : e 0 = u 0) (hez : e 0 = v 0)
    (hle : ∀ᶠ t in 𝓝 (0:ℝ), e t ≤ u t) (hlv : ∀ᶠ t in 𝓝 (0:ℝ), e t ≤ v t) :
    ¬ DifferentiableAt ℝ e 0 := by
  intro h
  exact hab ((contact h.hasDerivAt hu heq hle).symm.trans (contact h.hasDerivAt hv hez hlv))

/-- Reflection and contact fix the two components of a feasible smooth response. -/
theorem only_symmetric_differential (a b x y : ℝ) (hs : x=y)
    (he : x+y=a+b) : x=(a+b)/2 ∧ y=(a+b)/2 := by
  constructor <;> linarith only [hs,he]

/-- A common pair of upper bounds gives a lower bound on the response defect. -/
theorem defect (u v x y p : ℝ) (h1 : x ≤ u) (h2 : x ≤ v)
    (h3 : y ≤ u) (h4 : y ≤ v) : |u-v| ≤ (u+v-2*p) - (x-p) - (y-p) := by
  exact abs_le.mpr ⟨by linarith,by linarith⟩

/-- An additive model must absorb the defect across its three errors. -/
theorem error_budget (x y z a b d ε : ℝ) (hd : d ≤ z-x-y)
    (h1 : |x-a| ≤ ε) (h2 : |y-b| ≤ ε) (h3 : |z-(a+b)| ≤ ε) : d ≤ 3*ε := by
  linarith only [hd,(abs_le.mp h1).1,(abs_le.mp h2).1,(abs_le.mp h3).2]

end Balance
