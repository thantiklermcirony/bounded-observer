import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Power
open Real
noncomputable section

def P (r a x : ℝ) := a * (x/a)^(r+1)
def D (r x y : ℝ) := x - P r (x+y) x

theorem scale (r a x : ℝ) :
    P r (2*a) (2*x) = 2 * P r a x := by
  unfold P
  rw [show 2*x/(2*a)=x/a by rw [mul_div_mul_left _ _ (by norm_num : (2:ℝ) ≠ 0)]]
  ring

theorem strict (r a b x y : ℝ) (hr : 0 < r) (ha : 0 < a) (hb : 0 < b)
    (hx : 0 < x) (hy : 0 < y) (hne : x/a ≠ y/b) :
    P r (a+b) (x+y) < P r a x + P r b y := by
  have hab : 0 < a+b := by positivity
  have h := (strictConvexOn_rpow (p:=r+1) (by linarith)).2
    (show x/a ∈ Set.Ici (0:ℝ) from (div_pos hx ha).le)
    (show y/b ∈ Set.Ici (0:ℝ) from (div_pos hy hb).le) hne
    (show 0 < a/(a+b) by positivity) (show 0 < b/(a+b) by positivity)
    (by rw [← add_div, div_self hab.ne'])
  simp only [smul_eq_mul] at h
  rw [show a/(a+b)*(x/a)+b/(a+b)*(y/b)=(x+y)/(a+b) by field_simp] at h
  unfold P
  convert mul_lt_mul_of_pos_left h hab using 1
  field_simp

theorem subadd (r a b x y : ℝ) (hr : 0 < r) (ha : 0 < a) (hb : 0 < b)
    (hx : 0 < x) (hy : 0 < y) : P r (a+b) (x+y) ≤ P r a x + P r b y := by
  by_cases h : x/a=y/b
  · have h1 : x=a*(y/b) := by rw [← h]; field_simp
    have h2 : y=b*(y/b) := by field_simp
    have h3 : (x+y)/(a+b)=y/b := by
      rw [div_eq_iff (by positivity : a+b ≠ 0)]
      linarith
    unfold P
    rw [h3,h,add_mul]
  exact (strict r a b x y hr ha hb hx hy h).le

theorem value (r a x : ℝ) (ha : 0 < a) (hx : 0 < x) :
    P r a x = x^(r+1)/a^r := by
  unfold P
  rw [Real.div_rpow hx.le ha.le,rpow_add_one ha.ne' r]
  field_simp

theorem localBound (r d e v h : ℝ) (hr : 0 < r) (he : 0 < e)
    (hv : 0 ≤ v) (hh : 0 ≤ h) (hd : 2*d=1+e) :
    D r 1 v + D r e ((1+2*h)*v) ≤ 2*D r d ((1+h)*v) := by
  have p := subadd r (1+v) (e+(1+2*h)*v) 1 e hr
    (by positivity) (by positivity) (by norm_num) he
  rw [show 1+v+(e+(1+2*h)*v)=2*(d+(1+h)*v) by linarith,← hd,scale] at p
  unfold D
  linarith

theorem powerBound (r d e A B C : ℝ) (hr : 0 < r) (hd : 0 < d) (he : 0 < e)
    (h : 2*d=1+e) (ha : 0 < A) (hb : 0 < B) (hc : 0 < C)
    (matchData : A+e^(r+1)*C ≤ 2*d^(r+1)*B) :
    2 ≤ (B/A)^r⁻¹ + (B/C)^r⁻¹ := by
  let x := (B/A)^r⁻¹
  let y := (B/C)^r⁻¹
  have hx : 0 < x := by unfold x; positivity
  have hy : 0 < y := by unfold y; positivity
  have fx : x^r = B/A := rpow_inv_rpow (by positivity) hr.ne'
  have fy : y^r = B/C := rpow_inv_rpow (by positivity) hr.ne'
  have z := subadd r x y 1 e hr hx hy (by norm_num) he
  rw [value r x _ hx (by norm_num),value r y _ hy he,fx,fy,one_rpow] at z
  have w : P r (x+y) (1+e) ≤ P r 2 (1+e) := by
    apply z.trans
    rw [← h,show (2:ℝ) = 2*1 by ring] 
    rw [show (2:ℝ)*1*d=2*d by ring,scale,value r 1 d (by norm_num) hd,one_rpow]
    field_simp
    linarith
  rw [value _ _ _ (by positivity) (by positivity),value _ _ _ (by norm_num) (by positivity)] at w
  by_contra! hn
  exact (not_lt.mpr w) (div_lt_div_of_pos_left (by positivity)
    (by positivity) (Real.rpow_lt_rpow (by positivity) hn hr))

theorem below (x y p q : ℝ) (hx : 0 < x) (hy : 0 < y) (hne : x ≠ y)
    (hp : 0 < p) (hlt : p < q) (matchAt : x^q+y^q=2) : x^p+y^p<2 := by
  have hu : 1 < q/p := (one_lt_div hp).mpr hlt
  have hn : x^p ≠ y^p := by
    rcases lt_or_gt_of_ne hne with h|h
    · exact (Real.rpow_lt_rpow hx.le h hp).ne
    · exact (Real.rpow_lt_rpow hy.le h hp).ne'
  have hj := (strictConvexOn_rpow hu).2
    (show x^p ∈ Set.Ici (0:ℝ) from (Real.rpow_pos_of_pos hx _).le)
    (show y^p ∈ Set.Ici (0:ℝ) from (Real.rpow_pos_of_pos hy _).le) hn
    (by norm_num : (0:ℝ) < 1/2) (by norm_num : (0:ℝ) < 1/2) (by norm_num)
  simp only [smul_eq_mul] at hj
  rw [← Real.rpow_mul hx.le,← Real.rpow_mul hy.le,show p*(q/p)=q by field_simp,
      ← mul_add (1/2:ℝ) (x^q) (y^q),matchAt] at hj
  by_contra! h
  have he := Real.rpow_le_rpow (by norm_num : (0:ℝ) ≤ 1)
    (by linarith : (1:ℝ) ≤ 1/2*x^p+1/2*y^p) (by linarith : 0 ≤ q/p)
  rw [one_rpow] at he
  linarith

theorem identify (I : Set ℝ) (r d e a : ℝ) (b c : ℝ → ℝ) (hr : 0 < r)
    (hd : 0 < d) (he : 0 < e) (h : 2*d=1+e) (ha : 0 < a)
    (hb : ∀ t ∈ I, 0 < b t) (hc : ∀ t ∈ I, 0 < c t)
    (profile : ∀ t ∈ I, a+e^(r+1)*c t ≤ 2*d^(r+1)*b t)
    (u : ℝ) (hu : u ∈ I) (hne : b u/a ≠ b u/c u)
    (matched : (b u/a)^r⁻¹+(b u/c u)^r⁻¹=2) :
    IsLeast {p : ℝ | 0 < p ∧ ∀ t ∈ I, 2 ≤ (b t/a)^p+(b t/c t)^p} r⁻¹ := by
  constructor
  · exact ⟨inv_pos.mpr hr,fun t ht =>
      powerBound r d e a (b t) (c t) hr hd he h ha (hb t ht) (hc t ht) (profile t ht)⟩
  · intro p hp
    exact le_of_not_gt fun hlt => (below _ _ _ _ (div_pos (hb u hu) ha)
      (div_pos (hb u hu) (hc u hu)) hne hp.1 hlt matched).not_ge (hp.2 u hu)

end
end Power

#print axioms Power.scale
#print axioms Power.strict
#print axioms Power.subadd
#print axioms Power.value
#print axioms Power.localBound
#print axioms Power.powerBound
#print axioms Power.below
#print axioms Power.identify
