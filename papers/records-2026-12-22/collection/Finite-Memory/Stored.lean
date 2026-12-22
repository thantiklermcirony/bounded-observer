import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NormNum

import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.MeasureTheory.Integral.Bochner.Basic

import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

import Mathlib.Analysis.Calculus.Deriv.Mul

namespace Stored
open MeasureTheory

noncomputable def defect (y z a f F : ℝ) := z/y * (f-a*y/z)^2 + z*F

theorem pointwise (y z a f F : ℝ) (hy : 0 < y) (hz : 0 < z) :
    (a^2/z)*y-z*(-(f^2/y)-F) = 2*a*f+defect y z a f F := by
  unfold defect
  field_simp
  ring

theorem cost (y z a f F : ℝ) (hy : 0 < y) (hz : 0 < z) (hF : 0 ≤ F) :
    0 ≤ defect y z a f F := by
  unfold defect
  positivity

theorem saturated (y z a f F : ℝ) (hy : 0 < y) (hz : 0 < z) (hF : 0 ≤ F)
    (he : defect y z a f F = 0) : f = a*y/z ∧ F = 0 := by
  unfold defect at he
  have ht : z/y * (f-a*y/z)^2 = 0 := by
    linarith [show 0 ≤ z/y * (f-a*y/z)^2 by positivity, mul_nonneg hz.le hF]
  have hu := (mul_eq_zero.mp ht).resolve_left (ne_of_gt (div_pos hz hy))
  have hv : z*F = 0 := by linarith
  exact ⟨sub_eq_zero.mp (sq_eq_zero_iff.mp hu), (mul_eq_zero.mp hv).resolve_left hz.ne'⟩

def flux (y u z v : ℝ → ℝ) (s : ℝ) := v s*y s - z s*u s

theorem fluxDerivative (y u z v a f F : ℝ → ℝ) (s : ℝ)
    (hy : 0 < y s) (hz : 0 < z s)
    (dy : HasDerivAt y (u s) s) (dz : HasDerivAt z (v s) s)
    (du : HasDerivAt u (-((f s)^2/y s)-F s) s)
    (dv : HasDerivAt v ((a s)^2/z s) s) :
    HasDerivAt (flux y u z v)
      (2*a s*f s + defect (y s) (z s) (a s) (f s) (F s)) s := by
  have h := (dv.mul dy).sub (dz.mul du)
  rw [← pointwise _ _ _ _ _ hy hz]
  convert h using 1
  · rfl
  · ring

theorem segment (y u z v a f F : ℝ → ℝ) (l r : ℝ) (hl : l ≤ r)
    (hc : ContinuousOn (flux y u z v) (Set.Icc l r))
    (hd : ∀ s ∈ Set.Ioo l r, 0 < y s ∧ 0 < z s ∧
      HasDerivAt y (u s) s ∧ HasDerivAt z (v s) s ∧
      HasDerivAt u (-((f s)^2/y s)-F s) s ∧ HasDerivAt v ((a s)^2/z s) s)
    (hi : IntervalIntegrable (fun s => 2*a s*f s+
      defect (y s) (z s) (a s) (f s) (F s)) volume l r) :
    (∫ s in l..r, 2*a s*f s + defect (y s) (z s) (a s) (f s) (F s))
      = flux y u z v r - flux y u z v l := by
  apply intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le hl hc _ hi
  intro s hs
  obtain ⟨hy,hz,dy,dz,du,dv⟩ := hd s hs
  exact fluxDerivative y u z v a f F s hy hz dy dz du dv

theorem dualBound (X b y η v D : ℝ) (hb : 0 < b) (hy : η ≤ y)
    (hd : 0 ≤ D) (he : 2*X+D = -b*y-v) : 2*X ≤ -v-b*η := by
  nlinarith

theorem exactGap (X b y η v D : ℝ) (hb : 0 < b) (hy : η ≤ y)
    (hd : 0 ≤ D) (he : 2*X+D = -b*y-v) (hx : 2*X = -v-b*η) :
    D = 0 ∧ y = η := by
  have h := mul_nonneg hb.le (sub_nonneg.mpr hy)
  have hz : D = 0 := by nlinarith
  exact ⟨hz, by nlinarith⟩

theorem areaNecessity (A q e θ G B t : ℝ)
    (hG : 0 ≤ G) (hA : 0 ≤ A) 
    (hw : θ^2 ≤ A*q^2*e^2) (hn : e^2*G ≤ B*t) :
    G*θ^2 ≤ B*t*A*q^2 := by
  calc
    _ ≤ G*(A*q^2*e^2) := mul_le_mul_of_nonneg_left hw hG
    _ = e^2*G*(A*q^2) := by ring
    _ ≤ B*t*(A*q^2) := mul_le_mul_of_nonneg_right hn (by positivity)
    _ = _ := by ring

theorem simultaneousPenalty (e X A B : ℝ) :
    (A*e/4)^2+(B*X)^2 - A*B*(e*X)/2 = (A*e/4-B*X)^2 := by
  ring


theorem gaugePath (r t : ℝ) (hr : 0 < r)
    (hd : 1/4 ≤ t*(t/r)) : r ≤ 4*t^2 := by
  rw [← mul_div_assoc] at hd
  have := (le_div_iff₀ hr).mp hd
  linarith

theorem timelikePath (r t : ℝ) (ht : 0 < t) :
    0 < 1-r/(4*t^2) ↔ r < 4*t^2 := by
  rw [sub_pos, div_lt_one (by positivity)]

theorem squeezeArea (L H R : ℕ → ℝ) (c : ℝ)
    (hl : Filter.Tendsto L Filter.atTop (nhds c))
    (hh : Filter.Tendsto H Filter.atTop (nhds c))
    (hlr : ∀ n, L n ≤ R n) (hrh : ∀ n, R n ≤ H n) :
    Filter.Tendsto R Filter.atTop (nhds c) :=
  tendsto_of_tendsto_of_tendsto_of_le_of_le hl hh hlr hrh


theorem allReaders (A I N W p : ℝ) (hp : 0 < p)
    (survival : 2*I ≤ A) (duration : p*N ≤ 3*I)
    (overlap : W ≤ 4*N) : p*W ≤ 6*A := by
  nlinarith [mul_le_mul_of_nonneg_left overlap hp.le]

theorem gaussianLimit (A q G z D S : ℝ)
    (hg : 0 ≤ z) (hs : 0 ≤ S) (noise : G ≤ S^2)
    (decision : S*z ≤ D) (optics : D^2 ≤ A*q^2) :
    G*z^2 ≤ A*q^2 := by
  have h : 0 ≤ S*z := mul_nonneg hs hg
  calc
    _ ≤ S^2*z^2 := mul_le_mul_of_nonneg_right noise (sq_nonneg z)
    _ = (S*z)^2 := by ring
    _ ≤ D^2 := by nlinarith
    _ ≤ _ := optics

theorem sameOutgoing (c w e : ℝ) (h : c*w = 0) :
    (c + e*w/4)^2 = c^2 + e^2*w^2/16 ∧
    (-c + e*w/4)^2 = c^2 + e^2*w^2/16 := by
  constructor
  · linear_combination e/2*h
  · linear_combination -e/2*h

theorem recoilBound (gain probability expectation : ℝ)
    (gainBound : expectation ≤ gain^2*probability)
    (target error : ℝ) (h : probability ≤ error)
    (hcost : gain^2*error ≤ target) : expectation ≤ target :=
  gainBound.trans ((mul_le_mul_of_nonneg_left h (sq_nonneg gain)).trans hcost)

end Stored

#print axioms Stored.pointwise
#print axioms Stored.cost
#print axioms Stored.saturated
#print axioms Stored.fluxDerivative
#print axioms Stored.segment
#print axioms Stored.dualBound
#print axioms Stored.exactGap
#print axioms Stored.areaNecessity
#print axioms Stored.simultaneousPenalty
#print axioms Stored.gaugePath
#print axioms Stored.timelikePath
#print axioms Stored.squeezeArea
#print axioms Stored.allReaders
#print axioms Stored.gaussianLimit
#print axioms Stored.sameOutgoing
#print axioms Stored.recoilBound
