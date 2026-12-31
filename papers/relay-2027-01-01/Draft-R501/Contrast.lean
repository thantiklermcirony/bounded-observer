import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum


namespace Contrast501

theorem average (ff bb fb o : ℝ) (he : 4*o = ff + 2*fb + bb)
    (hs : 0 ≤ ff - 2*fb + bb) : fb ≤ o := by
  linarith

theorem rank (k o z l : ℝ) (hk : k ≤ o) (ho : o ≤ z)
    (hs : z ≤ 1-l) : k+l ≤ 1 := by
  linarith

theorem distance (k z m f b dist : ℝ) (hk : k ≤ z)
    (hf : f ≤ 1) (hb : b ≤ 1) (hm : m ≤ 1)
    (hd : dist = f+b+2*m-4*z) : dist ≤ 4*(1-k) := by
  linarith

theorem reported (mean score err bias drift : ℝ)
    (h : score-mean ≤ err) (hb : mean ≤ 1-bias+drift) :
    bias ≤ 1-score+err+drift := by
  linarith

end Contrast501

#print axioms Contrast501.average
#print axioms Contrast501.rank
#print axioms Contrast501.distance
#print axioms Contrast501.reported
