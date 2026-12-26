import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases
import Mathlib.Algebra.BigOperators.Fin

namespace Record233
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

theorem integrate {f g : ℝ → ℝ} (hzero : f 0 = 0)
    (hd : ∀ x, HasDerivAt f (g x) x)
    (hp : ∀ x, 0 ≤ x → 0 ≤ g x)
    (x : ℝ) (hx : 0 ≤ x) : 0 ≤ f x := by
  have h := monotoneOn_of_deriv_nonneg (f:=f) (convex_Ici (0:ℝ))
    (fun t _ => (hd t).continuousAt.continuousWithinAt)
    (fun t _ => (hd t).differentiableAt.differentiableWithinAt)
    (fun t ht => by rw [(hd t).deriv]; exact hp t (interior_subset ht))
  have hh := h (show (0:ℝ) ∈ Set.Ici 0 by simp) (Set.mem_Ici.mpr hx) hx
  rwa [hzero] at hh

theorem upper_cos (x : ℝ) (h : 0 ≤ x) :
    0 ≤ 1 - x^2/2 + x^4/24 - Real.cos x := by
  refine integrate (f:=fun y => 1-y^2/2+y^4/24-Real.cos y)
    (g:=fun y => Real.sin y-(y-y^3/6))
    (by simp) ?_ (fun t ht => sub_nonneg.mpr (Real.sin_ge_sub_cube ht)) x h
  intro y
  convert ((((hasDerivAt_const y (1:ℝ)).sub
    (((hasDerivAt_id' y).pow 2).div_const 2)).add
      (((hasDerivAt_id' y).pow 4).div_const 24)).sub (Real.hasDerivAt_cos y)) using 1
  ring

theorem upper_sin (x : ℝ) (h : 0 ≤ x) :
    0 ≤ x-x^3/6+x^5/120-Real.sin x := by
  refine integrate (f:=fun y => y-y^3/6+y^5/120-Real.sin y)
    (g:=fun y => 1-y^2/2+y^4/24-Real.cos y) (by simp) ?_ upper_cos x h
  intro y
  convert ((((hasDerivAt_id' y).sub (((hasDerivAt_id' y).pow 3).div_const 6)).add
    (((hasDerivAt_id' y).pow 5).div_const 120)).sub (Real.hasDerivAt_sin y)) using 1
  ring

theorem lower_cos (x : ℝ) (h : 0 ≤ x) :
    0 ≤ Real.cos x - (1-x^2/2+x^4/24-x^6/720) := by
  refine integrate (f:=fun y => Real.cos y - (1-y^2/2+y^4/24-y^6/720))
    (g:=fun y => y-y^3/6+y^5/120-Real.sin y) (by simp) ?_ upper_sin x h
  intro y
  convert (Real.hasDerivAt_cos y).sub (((((hasDerivAt_const y (1:ℝ)).sub
    (((hasDerivAt_id' y).pow 2).div_const 2)).add
      (((hasDerivAt_id' y).pow 4).div_const 24)).sub
      (((hasDerivAt_id' y).pow 6).div_const 720))) using 1
  ring

theorem curved_gap (q s : ℝ) (h : 0 < q) (hs : 0 ≤ s) (he : s^2 = 2*q^2) :
    q^4*(1/6 - 2*q^2/45) ≤ Real.cos q^2 - Real.cos s := by
  have u := upper_cos s hs
  rw [show s^4 = (s^2)^2 by ring, he] at u
  have l := lower_cos (2*q) (by positivity)
  rw [Real.cos_two_mul] at l
  linarith

theorem sphere_certificate (q s e : ℝ) (hq : 0 < q) (hu : q^2 ≤ 5/2)
    (hs : 0 ≤ s) (he : s^2 = 2*q^2) (he' : e ≤ 1/200000)
    (hf : Real.cos q^2 - Real.cos s ≤ 7*e*q^2) :
    q^2 ≤ 43*e := by
  have pp : 0 < q^2 := by positivity
  have p := (curved_gap q s hq hs he).trans hf
  have mid : q^2*(1/6-2*q^2/45) ≤ 7*e := by
    apply le_of_mul_le_mul_right _ pp
    linarith
  have first : q^2 ≤ 126*e := by nlinarith
  nlinarith

theorem hyperbolic_certificate (u q e : ℝ)
    (hq : 0 < q) (hl : 0 ≤ e) (he : e ≤ 1/200000)
    (hu : u = q*(1-e/2))
    (hf : -(5*e/2)*u^2 + u^4/7 ≤ 0) :
    q^2 ≤ 18*e := by
  have hp : 0 < u := by rw [hu]; exact mul_pos hq (by linarith)
  have f : u^2 ≤ 35*e/2 := by
    apply le_of_mul_le_mul_right _ (show 0 < u^2 by positivity)
    linarith
  have h : 99/100*q ≤ u := by nlinarith
  nlinarith [pow_le_pow_left₀ (by positivity) h 2]

theorem geometric_input (K : ℝ) (hm : -18/200000 ≤ K*(2/5)^2)
    (hp : K*(2/5)^2 ≤ 43/200000) : |K| ≤ 27/20000 := by
  rw [abs_le]
  constructor <;> linarith

theorem mixed_cancel (d a b : ℝ) (eq : a = b) (first : a + d = 0) (other : b = 0) :
    d = 0 := by linarith

abbrev V := Fin 6 → ℝ
def sq (a b c : ℝ) : V := ![a^2,b^2,c^2,a*b,a*c,b*c]
def gen : Fin 6 → V :=
  ![sq 1 0 0,sq 0 1 0,sq 0 0 1,sq 1 1 0,sq 1 0 1,sq 0 1 1]

theorem resolve (x : V) :
    x = (x 0 - x 3 - x 4) • gen 0 + (x 1 - x 3 - x 5) • gen 1 +
      (x 2 - x 4 - x 5) • gen 2 + x 3 • gen 3 + x 4 • gen 4 + x 5 • gen 5 := by
  ext i
  fin_cases i <;> simp [gen,sq] <;> ring

theorem no_hessian (B : V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (h : ∀ i j, B (gen i) (gen j) = 0) (x y : V) : B x y = 0 := by
  have hb (i : Fin 6) : B (gen i) y = 0 := by
    rw [resolve y]
    simp only [map_add, map_smul, h, smul_zero, add_zero]
  rw [resolve x]
  simp only [map_add, map_smul, LinearMap.add_apply, LinearMap.smul_apply, hb, smul_zero, add_zero]

def amp (t : ℝ) : ℕ → ℝ
  | 0 => 1
  | n+1 => amp t n * Real.cos (2^n*t)

theorem doubling (n : ℕ) (t : ℝ) :
    2^n * Real.sin t * amp t n = Real.sin (2^n*t) := by
  induction n with
  | zero => simp [amp]
  | succ n ih =>
    rw [amp, pow_succ, show (2:ℝ)^n*2*t = 2*(2^n*t) by ring, Real.sin_two_mul, ← ih]
    ring

theorem rate (t b : ℝ) (hs : 3/4 * (19/10000000) ≤ Real.sin t)
    (hb : |b| ≤ |amp t 21| + 21/2000) : b^2 ≤ 12/100 := by
  have pair := Real.abs_sin_le_one (2^21*t)
  rw [← doubling, abs_mul, abs_of_pos (show 0 < 2^21*Real.sin t by
    exact mul_pos (by norm_num) (by linarith))] at pair
  have a : |b| ≤ 346/1000 := by
    linarith [mul_le_mul_of_nonneg_right hs (abs_nonneg (amp t 21))]
  have sq := pow_le_pow_left₀ (abs_nonneg _) a 2
  rw [sq_abs] at sq
  exact sq.trans (by norm_num)

theorem paired_readings (b A M slack pref : ℝ)
    (hA : 72*b*A ≤ 2*pref*(1-M))
    (hb : pref*(1-M) ≤ slack) : 36*b*A ≤ slack := by
  linarith

theorem chord (F : ℝ → ℝ) (L x y z : ℝ) (I : Set ℝ)
    (hf : ConvexOn ℝ I (fun t => L*t^2/2-F t))
    (hx : x ∈ I) (hz : z ∈ I) (hxy : x ≤ y) (hyz : y ≤ z) :
    (z-y)*F x + (y-x)*F z - (z-x)*F y ≤ L/2*(y-x)*(z-y)*(z-x) := by
  rcases eq_or_lt_of_le hxy with e|l
  · subst y; simp
  rcases eq_or_lt_of_le hyz with e|r
  · subst z; simp
  have h := hf.slope_mono_adjacent hx hz l r
  rw [div_le_div_iff₀ (sub_pos.mpr l) (sub_pos.mpr r)] at h
  linarith

theorem gap_control (F : ℝ → ℝ) (a b d t E L h : ℝ)
    (cv : ConvexOn ℝ (Set.Icc a d) (fun u => L*u^2/2-F u))
    (hab : a < b) (hbd : b < d) (ht : t ∈ Set.Icc b d)
    (hl : 0 ≤ L) (he : 0 ≤ E) (hh : 0 < h)
    (h1 : 7*h/8 ≤ b-a) (h2 : d-a ≤ 25*h/8) (h3 : d-b ≤ 17*h/8)
    (fa : |F a| ≤ E) (fb : |F b| ≤ E) (fd : |F d| ≤ E) :
    |F t| ≤ 7*E+4*L*h^2 := by
  obtain ⟨la,_⟩ := abs_le.mp fa
  obtain ⟨lb,ub⟩ := abs_le.mp fb
  obtain ⟨ld,_⟩ := abs_le.mp fd
  obtain ⟨bt,td⟩ := ht
  have ad := (hab.trans hbd).le
  have hba := sub_pos.mpr hab
  have hdb := sub_pos.mpr hbd
  have tba := sub_nonneg.mpr bt
  have dt := sub_nonneg.mpr td
  have ta := sub_nonneg.mpr (hab.le.trans bt)
  have q1 := chord F L b t d _ cv ⟨hab.le,hbd.le⟩ ⟨ad,le_rfl⟩ bt td
  have q2 := chord F L a b t _ cv ⟨le_rfl,ad⟩ ⟨hab.le.trans bt,td⟩ hab.le bt
  have p1 : (t-b)*(d-t) ≤ 8*h^2 := by
    have p := mul_le_mul (show t-b ≤ 17*h/8 by linarith) (show d-t ≤ 17*h/8 by linarith)
      dt (by positivity)
    nlinarith [sq_nonneg h]
  have p2 : (t-b)*(t-a) ≤ 8*h^2 := by
    have p := mul_le_mul (show t-b ≤ 17*h/8 by linarith) (show t-a ≤ 25*h/8 by linarith)
      ta (by positivity)
    nlinarith [sq_nonneg h]
  rw [abs_le]
  constructor
  · apply le_of_mul_le_mul_right _ hdb
    linarith [mul_le_mul_of_nonneg_right p1 (show 0 ≤ L*(d-b) from mul_nonneg hl hdb.le),
      mul_le_mul_of_nonneg_right lb dt, mul_le_mul_of_nonneg_right ld tba,
      mul_nonneg he hdb.le]
  · apply le_of_mul_le_mul_right _ hba
    linarith [mul_le_mul_of_nonneg_right p2 (show 0 ≤ L*(b-a) from mul_nonneg hl hba.le),
      mul_le_mul_of_nonneg_right la tba, mul_le_mul_of_nonneg_right ub ta,
      mul_le_mul_of_nonneg_right (show (t-a)+(t-b) ≤ 7*(b-a) by linarith) he]

theorem density_separation (F : ℝ → ℝ) (a b c d E L h μ : ℝ)
    (cv : ConvexOn ℝ (Set.Icc a d) (fun u => L*u^2/2-F u))
    (local_cv : (∀ t ∈ Set.Icc b d, |F t| ≤ μ) →
      ConvexOn ℝ (Set.Icc b d) (fun u => (-1/16)*u^2/2-F u))
    (hl : 0 ≤ L) (he : E = h^2/128) (hh : 0 < h)
    (hm : 7*E+4*L*h^2 < μ)
    (h1 : 7*h/8 ≤ b-a) (h2 : d-a ≤ 25*h/8) (h3 : d-b ≤ 17*h/8)
    (h4 : 7*h/8 ≤ c-b) (h5 : 7*h/8 ≤ d-c)
    (fa : |F a| ≤ E) (fb : |F b| ≤ E) (fd : |F d| ≤ E) : E < F c := by
  have hab : a < b := by linarith
  have hbc : b < c := by linarith
  have hcd : c < d := by linarith
  have bd := hbc.trans hcd
  have ep : 0 ≤ E := by rw [he]; positivity
  have sharp := local_cv fun t ht => (gap_control F a b d t E L h cv hab bd ht
    hl ep hh h1 h2 h3 fa fb fd).trans hm.le
  have cut := chord F (-1/16) b c d _ sharp ⟨le_rfl,bd.le⟩ ⟨bd.le,le_rfl⟩ hbc.le hcd.le
  have gap : 2*E*32 < (c-b)*(d-c) := by
    have p := mul_le_mul h4 h5 (by positivity) (sub_nonneg.mpr hbc.le)
    nlinarith [sq_pos_of_pos hh]
  apply lt_of_mul_lt_mul_right _ (sub_nonneg.mpr bd.le)
  linarith [mul_lt_mul_of_pos_right gap (sub_pos.mpr bd),
    mul_le_mul_of_nonneg_right (abs_le.mp fb).1 (sub_nonneg.mpr hcd.le),
    mul_le_mul_of_nonneg_right (abs_le.mp fd).1 (sub_nonneg.mpr hbc.le)]

theorem scales (a A B K E : ℝ) (eps : 0 ≤ E) (lo : 0 ≤ A) (hi : A ≤ 5/2)
    (gap : 5 ≤ B)
    (l : |a*A-K| ≤ 16/5*E) (r : |a*B-K| ≤ 34/5*E) :
    |a| ≤ 4*E ∧ |K| ≤ 14*E := by
  obtain ⟨ll,lr⟩ := abs_le.mp l
  obtain ⟨rl,rr⟩ := abs_le.mp r
  have bound : |a| ≤ 4*E := by
    rw [abs_le]
    constructor
    · by_contra! bad
      have neg : a ≤ 0 := by linarith
      linarith [mul_le_mul_of_nonpos_left hi neg,mul_le_mul_of_nonpos_left gap neg]
    · by_contra! bad
      have pos : 0 ≤ a := by linarith
      linarith [mul_le_mul_of_nonneg_left hi pos,mul_le_mul_of_nonneg_left gap pos]
  refine ⟨bound,?_⟩
  obtain ⟨l₁,l₂⟩ := abs_le.mp bound
  rw [abs_le]
  constructor <;> linarith [mul_le_mul_of_nonneg_right l₁ lo,
    mul_le_mul_of_nonneg_right l₂ lo, mul_le_mul_of_nonneg_left hi eps]

theorem inventory (a E d s : ℝ) (hs : 0 ≤ s) (ht : s < 1/4)
    (ha : |a| ≤ 4*E) (h : E = 201/100*d + |1+a| * s) :
    E ≤ (201/100*d+s)/(1-4*s) := by
  rw [le_div_iff₀ (by linarith)]
  have bound : |1+a| ≤ 1+4*E := by
    have t := abs_add_le (1:ℝ) a
    rw [abs_one] at t
    linarith
  linarith [mul_le_mul_of_nonneg_right bound hs]

theorem pressure_directions (a b c d e f : ℝ) :
    let x := a+b-c
    let y := a+c-b
    let z := b+c-a
    (x+y)/2 = a ∧ (x+z)/2 = b ∧ (y+z)/2 = c ∧
    (x/2+d-(x/2-d))/2 = d ∧ (y/2+e-(y/2-e))/2 = e ∧
    (z/2+f-(z/2-f))/2 = f ∧ x+y+z = a+b+c := by
  dsimp
  refine ⟨?_,?_,?_,?_,?_,?_,?_⟩ <;> ring

end

#print axioms integrate
#print axioms upper_cos
#print axioms upper_sin
#print axioms lower_cos
#print axioms curved_gap
#print axioms sphere_certificate
#print axioms hyperbolic_certificate
#print axioms geometric_input
#print axioms mixed_cancel
#print axioms resolve
#print axioms no_hessian
#print axioms doubling
#print axioms rate
#print axioms paired_readings
#print axioms chord
#print axioms gap_control
#print axioms density_separation
#print axioms scales
#print axioms inventory
#print axioms pressure_directions
end Record233
