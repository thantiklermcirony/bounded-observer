import Mathlib.Analysis.Convex.SpecificFunctions.Pow
import Mathlib.Analysis.Convex.Slope
import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Cube
open Set Real
noncomputable section

def response (r A x : ℝ) := A * (1 - x ^ (-r))
def base (r D x : ℝ) := 1-D + D*x^(-r)
def change (r s D x : ℝ) := (base r D x)^(-1/s)
def scale (r s : ℝ) := (r+1)*s/(s+1)
def bell (r s D x : ℝ) := x^(scale r s) * base r D x
def rate (r s D x : ℝ) := (r*D/s) * (bell r s D x)^(-1/s-1)

theorem direct {r s A B x y : ℝ} (hs : 0 < s) (hb : 0 < B) (hy : 0 < y)
    (e : response r A x = response s B y) :
    0 < base r (A/B) x ∧ change r s (A/B) x = y := by
  have h : base r (A/B) x = y^(-s) := by
    unfold response at e
    unfold base
    field_simp
    linarith
  unfold change
  rw [h, ← Real.rpow_mul hy.le, show -s * (-1/s) = 1 by field_simp, Real.rpow_one]
  exact ⟨Real.rpow_pos_of_pos hy _,rfl⟩

theorem good {r D x z : ℝ} (hr : 0 < r) (hd : 0 < D) (hx : 0 < x) (hxz : x ≤ z)
    (hz : 0 < base r D z) : 0 < base r D x := by
  unfold base at *
  exact hz.trans_le (add_le_add_right
    (mul_le_mul_of_nonneg_left (Real.rpow_le_rpow_of_nonpos hx hxz (by linarith)) hd.le) _)

theorem deriv_change {r s D x : ℝ} (hs : 0 < s) (hx : 0 < x) (hz : 0 < base r D x) :
    HasDerivAt (change r s D) (rate r s D x) x := by
  have h : HasDerivAt (base r D) (D*(1*(-r)*x^(-r-1))) x := by
    exact (((hasDerivAt_id' x).rpow_const (p := -r) (.inl hx.ne')).const_mul D).const_add (1-D)
  have k := h.rpow_const (p := -1/s) (.inl hz.ne')
  have v : scale r s * (-1/s-1) = -r-1 := by unfold scale; field_simp; ring
  unfold rate bell change
  rw [Real.mul_rpow (Real.rpow_nonneg hx.le _) hz.le, ← Real.rpow_mul hx.le, v]
  convert k using 1
  ring

theorem same_bell {r s D x y : ℝ}
    (hr : 0 < r) (hs : 0 < s) (hd : 0 < D) (hx : 0 < x) (hy : 0 < y)
    (h1 : 0 < base r D x) (h2 : 0 < base r D y)
    (e : rate r s D x = rate r s D y) :
    bell r s D x = bell r s D y := by
  have k : -1/s-1 ≠ 0 := by linarith [div_neg_of_neg_of_pos (by norm_num : (-1:ℝ) < 0) hs]
  unfold rate at e
  exact (Real.rpow_left_inj (mul_nonneg (Real.rpow_nonneg hx.le _) h1.le)
    (mul_nonneg (Real.rpow_nonneg hy.le _) h2.le) k).mp
    (mul_left_cancel₀ (div_pos (mul_pos hr hd) hs).ne' e)

theorem secant_gap {x y u v p : ℝ} (hx : 0 ≤ x) (xu : x < u) (xy : x < y)
    (uv : u < v) (yv : y < v) (hp : 0 < p) (hp' : p < 1) :
    (v^p-y^p)/(v-y) < (u^p-x^p)/(u-x) := by
  have f := Real.strictConcaveOn_rpow hp hp'
  have hu := hx.trans xu.le
  have hy := hx.trans xy.le
  have hv := hu.trans uv.le
  have p1 := f.secant_strict_mono hx hu hv xu.ne' (xu.trans uv).ne' uv
  have p2 := f.secant_strict_mono hv hx hy (xu.trans uv).ne yv.ne xy
  apply lt_trans _ p1
  rw [← neg_div_neg_eq (v^p-y^p), ← neg_div_neg_eq (v^p-x^p), neg_sub, neg_sub, neg_sub, neg_sub]
  exact p2

theorem secant_value {x y D r s : ℝ} (hx : 0 < x) (xy : x < y) (hd : 0 < D)
    (ha : 0 < scale r s) (e : bell r s D x = bell r s D y) :
    let A := scale r s
    let p := (A-r)/A
    ((y^A)^p-(x^A)^p)/(y^A-x^A) = (D-1)/D := by
  have hy := hx.trans xy
  have lt := Real.rpow_lt_rpow hx.le xy ha
  dsimp
  rw [← Real.rpow_mul hx.le, ← Real.rpow_mul hy.le, mul_div_cancel₀ _ ha.ne',
     sub_eq_add_neg (scale r s) r, Real.rpow_add hx, Real.rpow_add hy]
  rw [div_eq_div_iff (sub_ne_zero.mpr lt.ne') hd.ne']
  unfold bell base at e
  linarith

theorem no_ordered_pair {r s D x y a : ℝ} (hr : 0 < r) (rs : r < s) (hd : 0 < D)
    (hx : 0 < x) (hxy : x < y) (ha : 0 < a)
    (e : bell r s D x = bell r s D (x+a))
    (f : bell r s D y = bell r s D (y+a)) : False := by
  have hs := hr.trans rs
  have ha' : r < scale r s := by
    unfold scale
    rw [lt_div_iff₀ (by linarith : 0 < s+1)]
    linarith
  have ha0 := hr.trans ha'
  have hy := hx.trans hxy
  have xu : x < x+a := by linarith
  have yv : y < y+a := by linarith
  have p0 := div_pos (sub_pos.mpr ha') ha0
  have p1 : (scale r s-r)/scale r s < 1 := by rw [div_lt_one ha0]; linarith
  have gap := secant_gap (Real.rpow_nonneg hx.le _)
    (Real.rpow_lt_rpow hx.le xu ha0) (Real.rpow_lt_rpow hx.le hxy ha0)
    (Real.rpow_lt_rpow (hx.trans xu).le (show x+a < y+a by linarith) ha0)
    (Real.rpow_lt_rpow hy.le yv ha0) p0 p1
  rw [secant_value hx xu hd ha0 e,secant_value hy yv hd ha0 f] at gap
  exact (lt_irrefl _) gap

theorem step_level {r s D x y a : ℝ} (hr : 0 < r) (hs : 0 < s) (hd : 0 < D)
    (hx : 0 < x) (xy : x < y) (ha : 0 < a) (h : 0 < base r D (y+a))
    (e : change r s D (x+a)-change r s D x = change r s D (y+a)-change r s D y) :
    ∃ t ∈ Ioo x y, bell r s D t = bell r s D (t+a) := by
  have der : ∀ t ∈ Icc x y, HasDerivAt (fun w => change r s D (w+a)-change r s D w)
      (rate r s D (t+a)-rate r s D t) t := by
    intro t ht
    have ht0 := hx.trans_le ht.1
    have ht1 : 0 < t+a := by linarith
    have d1 := deriv_change hs ht1 (good hr hd ht1 (add_le_add_left ht.2 a) h)
    have d2 := deriv_change hs ht0 (good hr hd ht0 (by linarith [ht.2]) h)
    have p := d1.comp t ((hasDerivAt_id' t).add_const a)
    rw [mul_one] at p
    exact p.sub d2
  obtain ⟨t,ht,et⟩ := exists_hasDerivAt_eq_zero (f' := fun w =>
    rate r s D (w+a)-rate r s D w) xy
    (fun w hw => (der w hw).continuousAt.continuousWithinAt) e
    (fun w hw => der w (Ioo_subset_Icc_self hw))
  have ht0 := hx.trans ht.1
  have ht1 : 0 < t+a := by linarith
  exact ⟨t,ht,same_bell hr hs hd ht0 ht1
    (good hr hd ht0 (by linarith [ht.2]) h) (good hr hd ht1 (by linarith [ht.2]) h)
    (sub_eq_zero.mp et).symm⟩

def pair (r A a x s B b y : ℝ) : Prop :=
    response r A x = response s B y ∧ response r A (x+a) = response s B (y+b)

theorem match_step {r A a x s B b y : ℝ} (hs : 0 < s) (hb : 0 < B)
    (hy : 0 < y) (h : 0 < b) (e : pair r A a x s B b y) :
    0 < base r (A/B) (x+a) ∧ change r s (A/B) (x+a)-change r s (A/B) x = b := by
  have et := direct hs hb hy e.1
  have ef := direct hs hb (add_pos hy h) e.2
  exact ⟨ef.1,by rw [et.2,ef.2];ring⟩

theorem two_steps {r A a x y s B b X Y : ℝ}
    (hr : 0 < r) (hA : 0 < A) (ha : 0 < a) (hx : 0 < x) (xy : x < y)
    (hs : 0 < s) (hB : 0 < B) (hb : 0 < b) (hX : 0 < X) (hY : 0 < Y)
    (f : pair r A a x s B b X) (g : pair r A a y s B b Y) :
    ∃ t ∈ Ioo x y, bell r s (A/B) t = bell r s (A/B) (t+a) := by
  have e := match_step hs hB hX hb f
  have h := match_step hs hB hY hb g
  exact step_level hr hs (div_pos hA hB) hx xy ha h.1 (e.2.trans h.2.symm)

theorem scale_identified {r A a x y B b X Y : ℝ}
    (hr : 0 < r) (hA : 0 < A) (ha : 0 < a) (hx : 0 < x) (xy : x < y)
    (hB : 0 < B) (hb : 0 < b) (hX : 0 < X) (hY : 0 < Y)
    (f : pair r A a x r B b X) (g : pair r A a y r B b Y) :
    A = B := by
  obtain ⟨t,ht,et⟩ := two_steps hr hA ha hx xy hr hB hb hX hY f g
  have pos := hx.trans ht.1
  have lt : t < t+a := by linarith
  have sr : scale r r = r := by unfold scale; field_simp
  have h := secant_value pos lt (div_pos hA hB) (sr.symm ▸ hr) et
  dsimp at h
  rw [sr,sub_self,zero_div,Real.rpow_zero,Real.rpow_zero,sub_self,zero_div] at h
  have u := (eq_div_iff (div_pos hA hB).ne').mp h
  have d : A/B = 1 := by linarith
  exact (div_eq_one_iff_eq hB.ne').mp d

theorem three_steps {r A a x y z s B b X Y Z : ℝ}
    (hr : 0 < r) (hA : 0 < A) (ha : 0 < a) (hx : 0 < x) (xy : x < y) (yz : y < z)
    (hs : 0 < s) (hB : 0 < B) (hb : 0 < b) (hX : 0 < X) (hY : 0 < Y) (hZ : 0 < Z)
    (f : pair r A a x s B b X) (g : pair r A a y s B b Y) (h : pair r A a z s B b Z) :
    s ≤ r := by
  obtain ⟨u,hu,eu⟩ := two_steps hr hA ha hx xy hs hB hb hX hY f g
  obtain ⟨v,hv,ev⟩ := two_steps hr hA ha (hx.trans xy) yz hs hB hb hY hZ g h
  exact le_of_not_gt (fun rs => no_ordered_pair hr rs (div_pos hA hB)
    (hx.trans hu.1) (hu.2.trans hv.1) ha eu ev)

theorem recover {r A x y : ℝ} (hr : 0 < r) (hA : 0 < A) (hx : 0 < x) (hy : 0 < y)
    (e : response r A x = response r A y) : x = y := by
  unfold response at e
  have eq := mul_left_cancel₀ hA.ne' e
  exact (Real.rpow_left_inj hx.le hy.le (neg_ne_zero.mpr hr.ne')).mp (by linarith)

/-- Three paired readings identify the positive inverse-power exponent and normalized
    parameters, even if the rival posits different backgrounds and switch strength. -/
theorem six_readings {r A a x y z s B b X Y Z : ℝ}
    (hr : 0 < r) (hA : 0 < A) (ha : 0 < a) (hx : 0 < x) (xy : x < y) (yz : y < z)
    (hs : 0 < s) (hB : 0 < B) (hb : 0 < b) (hX : 0 < X) (XY : X < Y) (YZ : Y < Z)
    (f : pair r A a x s B b X) (g : pair r A a y s B b Y) (h : pair r A a z s B b Z) :
    r = s ∧ A = B ∧ x = X ∧ y = Y ∧ z = Z ∧ a = b := by
  have hy := hx.trans xy
  have hz := hy.trans yz
  have hY := hX.trans XY
  have hZ := hY.trans YZ
  have e := three_steps hr hA ha hx xy yz hs hB hb hX hY hZ f g h
  have d := three_steps hs hB hb hX XY YZ hr hA ha hx hy hz
    ⟨f.1.symm,f.2.symm⟩ ⟨g.1.symm,g.2.symm⟩ ⟨h.1.symm,h.2.symm⟩
  have := le_antisymm d e
  subst s
  have := scale_identified hr hA ha hx xy hB hb hX hY f g
  subst B
  have ux := recover hr hA hx hX f.1
  have va := recover hr hA (add_pos hx ha) (add_pos hX hb) f.2
  exact ⟨rfl,rfl,ux,recover hr hA hy hY g.1,recover hr hA hz hZ h.1,by linarith⟩

/-- The cube uses only {}, A, B, AB, BC and ABC. -/
theorem cube_identification {r A a b c s B d f g : ℝ}
    (hr : 0 < r) (hA : 0 < A) (ha : 0 < a) (hb : 0 < b) (hc : 0 < c)
    (hs : 0 < s) (hB : 0 < B) (hd : 0 < d) (hf : 0 < f) (hg : 0 < g)
    (p : pair r A a 1 s B d 1) (q : pair r A a (1+b) s B d (1+f))
    (t : pair r A a (1+b+c) s B d (1+f+g)) :
    r = s ∧ A = B ∧ a = d ∧ b = f ∧ c = g := by
  obtain ⟨i,j,_,l,m,n⟩ := six_readings hr hA ha zero_lt_one
    (by linarith : 1 < 1+b) (by linarith : 1+b < 1+b+c) hs hB hd zero_lt_one
    (by linarith : 1 < 1+f) (by linarith : 1+f < 1+f+g) p q t
  exact ⟨i,j,n,by linarith,by linarith⟩

def gap (p u v : ℝ) := (v-u) / ((p-u)*(p-v))

theorem pole_order {p q u v w t : ℝ} (hp : t < p) (pq : p ≤ q)
    (uv : u < v) (wt : w < t) (uw : u < w) (vt : v < t) :
    gap p u v * gap q w t ≤ gap q u v * gap p w t := by
  have e (x y : ℝ) (xy : x < y) :
      (q-x)*(p-y) ≤ (p-x)*(q-y) := by
    linarith [mul_nonneg (sub_nonneg.mpr pq) (sub_nonneg.mpr xy.le)]
  have z := mul_le_mul (e u w uw) (e v t vt)
    (mul_nonneg (by linarith) (by linarith)) (mul_nonneg (by linarith) (by linarith))
  unfold gap
  rw [div_mul_div_comm, div_mul_div_comm]
  apply div_le_div_of_nonneg_left (mul_nonneg (by linarith) (by linarith))
    (mul_pos (mul_pos (by linarith) (by linarith)) (mul_pos (by linarith) (by linarith)))
  linarith

theorem log_separator {q p a b c d e f : ℝ} (hq : f < q) (hp : f < p)
    (ab : a < b) (cd : c < d) (ef : e < f)
    (ac : a < c) (bd : b < d) (ce : c < e) (df : d < f)
    (lo : gap q c d < gap q a b) (hi : gap q c d < gap q e f)
    (fit : gap p a b = gap p c d) (fit' : gap p c d = gap p e f) : False := by
  have pos : 0 < gap p c d :=
    div_pos (sub_pos.mpr cd) (mul_pos (by linarith) (by linarith))
  rcases le_total q p with h|h
  · have h1 := pole_order (df.trans hq) h ab cd ac bd
    rw [fit] at h1
    linarith [mul_lt_mul_of_pos_right lo pos]
  · have h1 := pole_order hp h cd ef ce df
    rw [← fit'] at h1
    linarith [mul_lt_mul_of_pos_left hi pos]

theorem log_gap {p x a : ℝ} (hp : 0 < p) (hx : 0 < x) (ha : 0 < a) :
    gap p (response 1 p x) (response 1 p (x+a)) = a/p := by
  have hz := add_pos hx ha
  unfold gap response
  rw [Real.rpow_neg_one,Real.rpow_neg_one]
  have id (w : ℝ) : p-p*(1-w⁻¹) = p*w⁻¹ := by ring
  rw [id _, id _]
  field_simp
  ring


end
end Cube

#print axioms Cube.direct
#print axioms Cube.good
#print axioms Cube.deriv_change
#print axioms Cube.same_bell
#print axioms Cube.secant_gap
#print axioms Cube.secant_value
#print axioms Cube.no_ordered_pair
#print axioms Cube.step_level
#print axioms Cube.match_step
#print axioms Cube.two_steps
#print axioms Cube.scale_identified
#print axioms Cube.three_steps
#print axioms Cube.recover
#print axioms Cube.six_readings
#print axioms Cube.cube_identification
#print axioms Cube.pole_order
#print axioms Cube.log_separator
#print axioms Cube.log_gap
