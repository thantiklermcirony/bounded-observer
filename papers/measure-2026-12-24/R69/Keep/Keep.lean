import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic
import Mathlib.Topology.Instances.Real.Lemmas

namespace StoredBit

theorem massShell (m n p q r h j : ℝ)
    (hx : h^2=m^2+r*q^2) (hy : j^2=n^2+r*p^2) :
    (h*j-(m*n+r*q*p))*(h*j+(m*n+r*q*p)) = r*(n*q-m*p)^2 := by
  linear_combination j^2*hx+(m^2+r*q^2)*hy

theorem positiveDenominator (a b c : ℝ) (h : a≥|b-c|) : 2*c≤a+b+c := by
  linarith [neg_le_abs (b-c)]

theorem translation (m n p q : ℝ) :
    n*q-m*p=n*(q-p)-(m-n)*p := by ring

theorem shiftedSquare (x y : ℝ) : (x-y)^2 ≤ 2*(x^2+y^2) := by
  nlinarith [sq_nonneg (x+y)]

theorem onePass (x range tail w : ℝ)
    (ha : 147/100 < range) (hb : range < 148/100)
    (ht : 0 ≤ tail) (hu : tail ≤ 414/1000)
    (he : x + tail=range) (hw : w≤1/100) :
    1+w<x ∧ x<2-w := by constructor <;> linarith

theorem noPass (x range tail w : ℝ)
    (ha : 735/1000 < range) (hb : range < 74/100)
    (ht : 0 ≤ tail) (hu : tail ≤ 414/1000)
    (he : x + tail=range) (hw : w≤1/100) :
    w<x ∧ x<1-w := by constructor <;> linarith

theorem uniformError (loss err : ℝ)
    (hp : 0 ≤ err) (he : err ≤ 1951/1000000)
    (hl : loss ≤ err^2) : loss<4/1000000 := by nlinarith

theorem persistentBit (x limit tail loss err : ℝ)
    (ha : 147/100 < limit) (hb : limit < 148/100)
    (ht : 0 ≤ tail) (hu : tail ≤ 414/1000)
    (he : x+tail=limit) (hp : 0 ≤ err) (hc : err ≤ 1951/1000000)
    (compare : 1+3/8192 < x → x < 2-3/8192 → loss ≤ err^2) :
    loss<4/1000000 := by
  obtain ⟨a,b⟩ := onePass x limit tail (3/8192) ha hb ht hu he (by norm_num)
  exact uniformError loss err hp hc (compare a b)

theorem flip (p q d : ℝ) (h : |p+q-1|≤d) :
    p≤(1+d)/2 ∨ q≤(1+d)/2 := by
  rw [abs_le] at h
  by_contra! hbad
  linarith

open Filter Topology

theorem noStableRead (p : ℝ → ℝ) (h t : ℝ)
    (half : 1/2<t) (lim : Tendsto (fun s => p s + p (s+h)) atTop (𝓝 1)) :
    ¬ (∀ᶠ s in atTop, t ≤ p s) := by
  intro bound
  have late : ∀ᶠ s in atTop, t ≤ p (s+h) := by
    obtain ⟨b,hb⟩ := eventually_atTop.1 bound
    filter_upwards [eventually_ge_atTop (b-h)] with s hs
    exact hb _ (by linarith)
  have upper := lim.eventually (gt_mem_nhds (show (1:ℝ)<t+t by linarith))
  obtain ⟨s,⟨a,b⟩,c⟩ := ((bound.and late).and upper).exists
  exact (not_lt_of_ge (add_le_add a b)) c

end StoredBit

#print axioms StoredBit.massShell
#print axioms StoredBit.positiveDenominator
#print axioms StoredBit.translation
#print axioms StoredBit.shiftedSquare
#print axioms StoredBit.onePass
#print axioms StoredBit.noPass
#print axioms StoredBit.uniformError
#print axioms StoredBit.persistentBit
#print axioms StoredBit.flip
#print axioms StoredBit.noStableRead
