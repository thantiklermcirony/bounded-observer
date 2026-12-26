import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Velocity

-- Lower support and an upper quadratic at one preparation, M=1.
theorem slope {E D b w slack : ℝ}
    (gap : E ≤ D + slack/2)
    (both : ∀ t : ℝ, D+t*b ≤ E+t*w+t^2/2) :
    (w-b)^2 ≤ slack := by
  linarith [both (b-w)]

theorem precision {w b miss h : ℝ}
    (bound : (w-b)^2 ≤ miss^2 + 0.00000001*h)
    (low : 0 ≤ miss) (high : miss ≤ 0.000002) (hh : h ≤ 1.13) :
    b-0.00011 < w ∧ w < b+0.00011 := by
  have hm := mul_self_le_mul_self low high
  have sq : (w-b)^2 < (0.00011:ℝ)^2 := by linarith
  constructor
  · by_contra! h1
    nlinarith [sq_nonneg (w-b+0.00011)]
  · by_contra! h1
    nlinarith [sq_nonneg (w-b-0.00011)]

-- A fixed drift drops out of the signed pair.
theorem removeDrift {d s v w b : ℝ}
    (v1 : b-0.00011 < v) (v2 : v < b+0.00011)
    (w1 : -b-0.00011 < w) (w2 : w < -b+0.00011)
    (a : v-0.00009 ≤ d+s) (c : d+s ≤ v+0.00009)
    (f : w-0.00009 ≤ d-s) (g : d-s ≤ w+0.00009) :
    b-0.0002 < s ∧ s < b+0.0002 := by
  constructor <;> linarith

theorem affine {m p q s r : ℝ} (q0 : q ≠ 0) (s0 : s ≠ 0)
    (energy : r^2=m^2+q*p^2) (deriv : s*r=q*p) :
    p^2/s^2 = (m/q)^2 + (1/q)*p^2 := by
  have h := congrArg (fun x : ℝ => x^2) deriv
  change (s*r)^2=(q*p)^2 at h
  rw [mul_pow, energy, mul_pow] at h
  field_simp
  linarith

theorem noLine {A B X Y Z : ℝ} (b : 0 ≤ B)
    (x : X ≤ 0.14954) (y : 0.54877 ≤ Y) (z : Z ≤ 0.94522)
    (l : 2.8217 ≤ A+B*X) (m : A+B*Y ≤ 2.9708) (h : 3.1223 ≤ A+B*Z) :
    False := by
  linarith only [l, m, h, mul_le_mul_of_nonneg_left x b,
    mul_le_mul_of_nonneg_left y b, mul_le_mul_of_nonneg_left z b]

-- Six signed readings, with a common projected drift and quadratic coefficient.
def Compatible (m q d p b : ℝ) : Prop :=
  ∃ v w r s : ℝ, b-0.00011 < v ∧ v < b+0.00011 ∧
    -b-0.00011 < w ∧ w < -b+0.00011 ∧
    v-0.00009 ≤ d+s ∧ d+s ≤ v+0.00009 ∧
    w-0.00009 ≤ d-s ∧ d-s ≤ w+0.00009 ∧
    r^2=m^2+q*p^2 ∧ s*r=q*p

theorem interval {m q d p b : ℝ} (hq : 0 < q) (hb : 0.0002 < b)
    (hit : Compatible m q d p b) :
    ∃ s : ℝ, b-0.0002 < s ∧ s < b+0.0002 ∧
      p^2/s^2 = (m/q)^2+(1/q)*p^2 := by
  obtain ⟨v,w,r,s,a,c,f,g,i,j,k,l,h,e⟩ := hit
  obtain ⟨left,right⟩ := removeDrift a c f g i j k l
  exact ⟨s,left,right,affine hq.ne' (by linarith) h e⟩

theorem reject {m q d p t u : ℝ} (hq : 0 < q)
    (i : 0.386692 ≤ p ∧ p ≤ 0.386694)
    (j : 0.740793 ≤ t ∧ t ≤ 0.740795)
    (k : 0.972217 ≤ u ∧ u ≤ 0.972219)
    (a : Compatible m q d p 0.23) (b : Compatible m q d t 0.43)
    (c : Compatible m q d u 0.55) : False := by
  obtain ⟨s,ls,hs,es⟩ := interval hq (by norm_num) a
  obtain ⟨y,ly,hy,ey⟩ := interval hq (by norm_num) b
  obtain ⟨z,lz,hz,ez⟩ := interval hq (by norm_num) c
  apply noLine (A:=(m/q)^2) (X:=p^2) (Y:=t^2) (Z:=u^2) (one_div_pos.mpr hq).le
  · nlinarith [i.1,i.2]
  · nlinarith [j.1]
  · nlinarith [k.1,k.2]
  · rw [← es, le_div_iff₀ (pow_pos (by linarith : 0 < s) 2)]
    nlinarith [i.1]
  · rw [← ey, div_le_iff₀ (pow_pos (by linarith : 0 < y) 2)]
    nlinarith [j.1,j.2]
  · rw [← ez, le_div_iff₀ (pow_pos (by linarith : 0 < z) 2)]
    nlinarith [k.1]

#print axioms slope
#print axioms precision
#print axioms removeDrift
#print axioms affine
#print axioms noLine
#print axioms interval
#print axioms reject
end Velocity
