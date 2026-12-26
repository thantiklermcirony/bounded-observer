import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.Convex.Slope
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Record232
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 8000

theorem field_projection (x y p q u R T : ℝ)
    (hR : R = 9*x*p - 12*y - 6*u)
    (hT : T = 9*x^2*q - 3*x*p - 4*u) :
    (6*R*(y+u) + R^2/2 - 18*y*T)/3 =
    12*u*y - 6*u^2 - 72*x^2*(3*y*q/4 - 3*p^2/16) := by
  rw [hR,hT]
  ring

theorem slow_passage (a d y b A C : ℝ)
    (ha : 0 < a) (hb : 0 < b) (hb' : b ≤ 1)
    (hy : 0 ≤ y) (hy' : y ≤ a/25)
    (hc : 72*b*d^2*A*C ≤ (1+8*b)*y - 4*a/5) :
    180*d^2*A*C ≤ -a := by
  have h₁ : 72*b*d^2*A*C ≤ -(2*a/5) := by
    nlinarith [mul_le_mul_of_nonneg_right hb' hy]
  have h₂ : b * (180*d^2*A*C + a) ≤ 0 := by
    linarith [mul_le_mul_of_nonneg_right hb' ha.le]
  linarith [nonpos_of_mul_nonpos_right h₂ hb]

def W : Set ℝ := Set.Icc (31/32) (4125/2)

theorem line_test {v : ℝ → ℝ} {x y z m t : ℝ}
    (hx : x ∈ W) (hz : z ∈ W) (hxy : x < y) (hyz : y < z)
    (hl : v x ≤ m*x+t) (hm : m*y+t < v y) (hr : v z ≤ m*z+t) :
    ¬ ConvexOn ℝ W v := by
  intro h
  have h₁ : m < (v y - v x)/(y-x) := by
    rw [lt_div_iff₀ (sub_pos.mpr hxy)]
    linarith
  have h₂ : (v z - v y)/(z-y) < m := by
    rw [div_lt_iff₀ (sub_pos.mpr hyz)]
    linarith
  exact (not_lt_of_ge (h.slope_mono_adjacent hx hz hxy hyz)) (h₂.trans h₁)

def gate (j x M z f : ℝ) : Prop :=
  31*j/32 ≤ x ∧ x ≤ 33*j/32 ∧ 31/32 ≤ M ∧ M ≤ 33/32 ∧ 0 < z ∧ 0 < f ∧
  z^4*M^6 = (x + x^2/576)^3 ∧ f^4*x = (4/3)^4

theorem enclose (j x M z f l r g h : ℝ) (hj : 0 < j)
    (_hl : 0 ≤ l) (_hg : 0 ≤ g)
    (hL : l^4*(33/32)^6 < (31*j/32+(31*j/32)^2/576)^3)
    (hR : (33*j/32+(33*j/32)^2/576)^3 < r^4*(31/32)^6)
    (hG : g^4*(33*j/32) < (4/3)^4) (hH : (4/3)^4 < h^4*(31*j/32))
    (hr : 0 ≤ r) (hh : 0 ≤ h)
    (q : gate j x M z f) : l ≤ z ∧ z ≤ r ∧ g ≤ f ∧ f ≤ h := by
  obtain ⟨xl,xr,ml,mr,zp,fp,ze,fe⟩ := q
  have xp : 0 < x := by linarith
  have mp : 0 < M := by linarith
  have yl : (31*j/32+(31*j/32)^2/576)^3 ≤ (x+x^2/576)^3 := by
    apply pow_le_pow_left₀ (by positivity)
    nlinarith [pow_le_pow_left₀ (by positivity) xl 2]
  have yr : (x+x^2/576)^3 ≤ (33*j/32+(33*j/32)^2/576)^3 := by
    apply pow_le_pow_left₀ (by positivity)
    nlinarith [pow_le_pow_left₀ xp.le xr 2]
  rw [← ze] at yl yr
  refine ⟨?_,?_,?_,?_⟩
  · by_contra! hn
    exact (not_le_of_gt (hL.trans_le yl)) (mul_le_mul (pow_le_pow_left₀ zp.le hn.le 4)
      (pow_le_pow_left₀ mp.le mr 6) (by positivity) (by positivity))
  · by_contra! hn
    exact (not_le_of_gt (yr.trans_lt hR)) (mul_le_mul (pow_le_pow_left₀ hr hn.le 4)
      (pow_le_pow_left₀ (by norm_num) ml 6) (by positivity) (by positivity))
  · by_contra! hn
    rw [← fe] at hG
    exact (not_le_of_gt hG) (mul_le_mul (pow_le_pow_left₀ fp.le hn.le 4)
      xr xp.le (by positivity))
  · by_contra! hn
    rw [← fe] at hH
    exact (not_le_of_gt hH) (mul_le_mul (pow_le_pow_left₀ hh hn.le 4)
      xl (by positivity) (by positivity))

def up (v : ℝ → ℝ) : Prop :=
  DifferentiableOn ℝ v W ∧ DifferentiableOn ℝ (deriv v) W ∧
  ∀ x ∈ W, 0 ≤ deriv^[2] v x

theorem bend {v : ℝ → ℝ} (hv : up v) : ConvexOn ℝ W v :=
  convexOn_of_deriv2_nonneg' (convex_Icc _ _) hv.1 hv.2.1 hv.2.2

theorem four_windows (z f : ℝ → ℝ) (a b c d A B C D : ℝ)
    (ha : gate 1 a A (z a) (f a))
    (hb : gate 10 b B (z b) (f b))
    (hc : gate 100 c C (z c) (f c))
    (hd : gate 2000 d D (z d) (f d)) :
    ¬ (up (fun x => z x + f x) ∨ up (fun x => f x - z x)) := by
  obtain ⟨azl,azr,afl,afr⟩ := enclose _ _ _ _ _ (1867/2000) (2687/2500) (13231/10000) (168/125)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) ha
  obtain ⟨bzl,bzr,bfl,bfr⟩ := enclose _ _ _ _ _ (26547/5000) (61163/10000) (93/125) (3779/5000)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) hb
  obtain ⟨czl,czr,cfl,cfr⟩ := enclose _ _ _ _ _ (331319/10000) (192009/5000) (523/1250) (17/40)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) hc
  obtain ⟨dzl,dzr,dfl,dfr⟩ := enclose _ _ _ _ _ (2104833/2500) (10050297/10000) (989/5000) (201/1000)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
    (by norm_num) (by norm_num) (by norm_num) (by norm_num) hd
  obtain ⟨al,ar,_⟩ := ha
  obtain ⟨bl,br,_⟩ := hb
  obtain ⟨cl,cr,_⟩ := hc
  obtain ⟨dl,dr,_⟩ := hd
  have aa : a ∈ W := ⟨by linarith,by linarith⟩
  have bb : b ∈ W := ⟨by linarith,by linarith⟩
  have cc : c ∈ W := ⟨by linarith,by linarith⟩
  have dd : d ∈ W := ⟨by linarith,by linarith⟩
  have ab : a < b := by linarith
  have bc : b < c := by linarith
  have cd : c < d := by linarith
  rintro (hv | hv)
  · exact line_test (m:=19/50) (t:=103/50) aa cc ab bc
      (by linarith) (by linarith) (by linarith) (bend hv)
  · exact line_test (m:=-407/1000) (t:=0) bb dd bc cd
      (by linarith) (by linarith) (by linarith) (bend hv)

noncomputable def amplitudes (t : ℝ) : ℕ → ℝ
  | 0 => 1
  | n+1 => amplitudes t n * Real.cos (2^n*t)

theorem dyadic (n : ℕ) (t : ℝ) :
    2^n * Real.sin t * amplitudes t n = Real.sin (2^n*t) := by
  induction n with
  | zero => simp [amplitudes]
  | succ n ih =>
    rw [amplitudes, pow_succ, show (2:ℝ)^n*2*t = 2*(2^n*t) by ring, Real.sin_two_mul, ← ih]
    ring

theorem miss (k : ℕ) (d : ℝ) (hl : 1/32 ≤ d) (hr : d ≤ 2^k) :
    amplitudes (Real.pi*d/(2*2^k)) (k+9) ^ 2 ≤ 1/256 := by
  let t := Real.pi*d/(2*2^k)
  have dp : 0 < d := by linarith
  have tp : 0 ≤ t := by unfold t; positivity
  have tu : t ≤ Real.pi/2 := by
    unfold t
    rw [div_le_div_iff₀ (by positivity) (by norm_num)]
    linarith [mul_le_mul_of_nonneg_left hr Real.pi_pos.le]
  have h : 16 ≤ 2^(k+9)*Real.sin t := by
    have id : 2^(k+9)*(2/Real.pi*t) = 512*d := by
      unfold t
      rw [pow_add]
      field_simp
      ring
    calc
      _ ≤ 512*d := by linarith
      _ = _ := id.symm
      _ ≤ _ := mul_le_mul_of_nonneg_left (Real.mul_le_sin tp tu) (by positivity)
  have pair := Real.abs_sin_le_one (2^(k+9)*t)
  rw [← dyadic, abs_mul, abs_of_pos (show 0 < 2^(k+9)*Real.sin t by linarith)] at pair
  have amp : |amplitudes t (k+9)| ≤ 1/16 := by
    linarith [mul_le_mul_of_nonneg_right h (abs_nonneg (amplitudes t (k+9)))]
  have sq := pow_le_pow_left₀ (abs_nonneg _) amp 2
  rw [sq_abs] at sq
  exact sq.trans (by norm_num)

theorem one_way (a b : ℝ) (hp : 0 ≤ b) (hm : 0 ≤ -b)
    (ht : 0 ≤ a - 1 + b) (hs : 0 ≤ -(a - 1)/2 - b) :
    a = 1 ∧ b = 0 := by
  constructor <;> linarith

theorem opposite_traces (b p n slack m : ℝ) (hm : 0 < m) (hp : m ≤ p)
    (hn : n ≤ -m) (lo : -slack ≤ 6*b*p) (hi : -slack ≤ 6*b*n) :
    |b| ≤ slack/(6*m) := by
  rw [le_div_iff₀ (by positivity)]
  rcases le_total 0 b with a | a
  · rw [abs_of_nonneg a]
    nlinarith [mul_le_mul_of_nonneg_left hn a]
  · rw [abs_of_nonpos a]
    nlinarith [mul_le_mul_of_nonpos_left hp a]

theorem function_bound (M c r : ℝ) (hM : 0 ≤ M)
    (hc : r^2/2 < c) (h : c*M ≤ r^2*M/2) :
    M = 0 := by
  by_contra hn
  linarith [mul_lt_mul_of_pos_right hc (lt_of_le_of_ne hM (Ne.symm hn))]

theorem time_weight (s : ℝ) (hs : 0 ≤ s) :
    s*(1-s^4) ≤ 2*(1-s^2) := by
  have hn : 0 ≤ (s-1)^2*(1+s)*(s^2+s+2) := by positivity
  linarith

theorem calibrated (b L H m e : ℝ) (hm : 0 < m)
    (hl : L ≤ -m) (hh : m ≤ H)
    (h₁ : 72*b*L ≤ 2*e) (h₂ : 72*b*H ≤ 2*e) :
    |b| ≤ e/(36*m) := by
  rw [le_div_iff₀ (by positivity)]
  rcases le_total 0 b with a | a
  · rw [abs_of_nonneg a]
    linarith [mul_le_mul_of_nonneg_left hh a]
  · rw [abs_of_nonpos a]
    linarith [mul_le_mul_of_nonpos_left hl a]

theorem hidden_field (u h p : ℝ) (hu : 0 < u) (hs : |h| + |p| ≤ 31*u/100) :
    |-(u/3)+p| < u+h := by
  rw [abs_lt]
  constructor <;> linarith [le_abs_self p, neg_le_abs p, neg_le_abs h]

end

#print axioms field_projection
#print axioms slow_passage
#print axioms line_test
#print axioms enclose
#print axioms bend
#print axioms four_windows
#print axioms dyadic
#print axioms miss
#print axioms one_way
#print axioms opposite_traces
#print axioms function_bound
#print axioms time_weight
#print axioms calibrated
#print axioms hidden_field
end Record232
