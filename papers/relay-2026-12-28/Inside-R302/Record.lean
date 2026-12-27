import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Finset
open scoped RealInnerProductSpace
namespace Record302
noncomputable section
set_option maxHeartbeats 1200000

variable {I : Type*} [Fintype I]

theorem slot_deficit (x y z w : ℝ) (hc : 64 ≤ x+y+z+w) :
    64/253 ≤ (x-64*(63/253))+(y-64*(63/253))+
      (z-64*(63/253))+(w-64*(63/253)) := by linarith

theorem room_cut (u v : ℝ) (hs : 64 ≤ u) (ht : u+v = 252) :
    2965/11907 ≤ (u^2/256+v^2/756)/252 := by
  rw [show v=252-u by linarith]
  nlinarith [sq_nonneg (u-64)]

theorem slots (x y : ℝ) (h : 64 ≤ x) (k : x+y = 252)
    (a b : ℝ) (ha : x^2 ≤ 256*a) (hb : y^2 ≤ 756*b) :
    63/253+4/3012471 ≤ (a+b)/252 := by
  linarith [room_cut x y h k]

theorem probe_bound (F X : I → ℝ) (M : ℝ)
    (h : ∑ i, F i ^ 2 = M) (hm : 0 < M) :
    (∑ i, F i * X i)^2 / M ≤ ∑ i, X i^2 := by
  let a := (∑ i, F i * X i)/M
  have ht : 0 ≤ ∑ i, (X i^2 - (2*a)*(F i*X i) + a^2*F i^2) := by
    exact sum_nonneg fun i _ => by nlinarith [sq_nonneg (X i-a*F i)]
  rw [sum_add_distrib,sum_sub_distrib,← mul_sum,← mul_sum,h] at ht
  unfold a at ht
  field_simp at ht
  field_simp
  linarith

theorem spectral_identity (L : I → ℝ) (c : ℝ)
    (h : ∑ i, L i = Fintype.card I*c) :
    ∑ i, (L i-c)^2 = (∑ i, L i^2) - Fintype.card I*c^2 := by
  simp only [sub_sq,sum_add_distrib,sum_sub_distrib,sum_const,card_univ,nsmul_eq_mul]
  simp_rw [mul_assoc]
  rw [← mul_sum,← sum_mul,h]
  ring

theorem top_sum (x w : I → ℝ) (S : Finset I) (cut : ℝ) (hc : 0 ≤ cut)
    (hw : ∀ i, 0 ≤ w i ∧ w i ≤ 1)
    (ht : ∑ i, w i ≤ (S.card:ℝ))
    (hs : ∀ i ∈ S, cut ≤ x i)
    (hl : ∀ i, i ∉ S → x i ≤ cut) :
    ∑ i, x i*w i ≤ ∑ i ∈ S, x i := by
  classical
  have h : ∑ i, ((x i-cut)*w i) ≤ ∑ i ∈ S, (x i-cut) := by
    calc
      _ ≤ ∑ i ∈ S, ((x i-cut)*w i) := by
        apply sum_le_sum_of_subset_of_nonpos (subset_univ S)
        intro i _ hi
        exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (hl i hi)) (hw i).1
      _ ≤ _ := sum_le_sum fun i hi =>
        mul_le_of_le_one_right (sub_nonneg.mpr (hs i hi)) (hw i).2
  simp only [sub_mul,sum_sub_distrib,← mul_sum,sum_const,nsmul_eq_mul] at h
  linarith [mul_le_mul_of_nonneg_left ht hc]

theorem moments (G K : ℝ)
    (hg : G = 64^2/252 + 2*(64^2/210) + 2*(32^2/120) - 256^2/1012)
    (hk : K = 256 - 64^2/252 - 2*(64^2/210) - 2*(32^2/120)) :
    G = 603392/79695 ∧ K = 57856/315 ∧ G+K=256*756/1012 := by
  rw [hg,hk]
  norm_num

theorem weighted_square (a b : ℝ) {g k : ℝ} (hg : 0 < g) (hk : 0 < k) :
    (a+b)^2/(g+k) ≤ a^2/g+b^2/k := by
  field_simp
  nlinarith [sq_nonneg (a*k-b*g)]

theorem measured_line {x y s : ℝ}
    (h : 64/253 ≤ x+y) (hb : s ≥ x^2/(603392/79695) + y^2/(57856/315)) :
    (63/253:ℝ)+4/3012471 ≤ 63/253+s/252 ∧
    (x=0 → 10/7233017 ≤ s/252) ∧ (y=0 → 20/596321 ≤ s/252) := by
  have hh := weighted_square x y (g:=603392/79695) (k:=57856/315)
    (by norm_num) (by norm_num)
  constructor
  · norm_num at hh hb ⊢
    nlinarith [sq_nonneg (x+y-64/253)]
  constructor
  · intro he; subst x; norm_num at *
    nlinarith [sq_nonneg (y-64/253)]
  · intro he; subst y; norm_num at *
    nlinarith [sq_nonneg (x-64/253)]

def extra (t x y u v w : ℝ) : ℝ :=
    x^2+(58-t)*x+y^2+(58-t)*y+u^2+(43-t)*u+v^2+(43-t)*v+w^2+(78-t)*w

def upper (t a b c d e f g : ℝ) : ℝ :=
    a*(42-t+a)+b*(42-t+b)+c*(100-t+c)+d*(100-t+d)+
    e*(143-t+e)+f*(143-t+f)+g*(178-t+g)-t*(188-t)
def lower (t a b c d e f g : ℝ) : ℝ :=
    (146-a)*(t-a)+(146-b)*(t-b)+(88-c)*(t-c)+(88-d)*(t-d)+
    (45-e)*(t-e)+(45-f)*(t-f)+(10-g)*(t-g)-t*(188-t)

theorem expand_upper (t a b c d e f g : ℝ) :
    upper t a b c d e f g = t^2/2-4*t+100*(a+b+c+d+e+f+g-3*t)+
      (c-t/2)^2+(d-t/2)^2+extra t (t-a) (t-b) e f g := by
  unfold upper extra
  ring

theorem expand_lower (t a b c d e f g : ℝ) :
    lower t a b c d e f g = t^2/2-88*(a+b+c+d+e+f+g-3*t)+
      (c-t/2)^2+(d-t/2)^2+extra t (t-a) (t-b) e f g := by
  unfold lower extra
  ring

theorem extra_bound {t a b e f g : ℝ} (ht : t ≤ 94)
    (ha : a ≤ t) (hb : b ≤ t) (he : 0 ≤ e) (hf : 0 ≤ f) (hg : 0 ≤ g) :
    -(t^2/4) ≤ extra t (t-a) (t-b) e f g := by
  have h1 (x : ℝ) (hx : 0 ≤ x) : -(t^2/25) ≤ x^2+(58-t)*x := by
    nlinarith [sq_nonneg (x-t/5),mul_nonneg hx (show 0 ≤ 58-3*t/5 by linarith)]
  have h2 (x : ℝ) (hx : 0 ≤ x) : -(121*t^2/1600) ≤ x^2+(43-t)*x := by
    nlinarith [sq_nonneg (x-11*t/40),mul_nonneg hx (show 0 ≤ 43-9*t/20 by linarith)]
  have h3 : -(t^2/100) ≤ g^2+(78-t)*g := by
    nlinarith [sq_nonneg (g-t/10),mul_nonneg hg (show 0 ≤ 78-4*t/5 by linarith)]
  unfold extra
  linarith [h1 (t-a) (sub_nonneg.mpr ha),h1 (t-b) (sub_nonneg.mpr hb),
    h2 _ he,h2 _ hf,sq_nonneg t]

theorem top_excludes {t a b c d e f g : ℝ} (ht : t ≤ 94)
    (ha : a ≤ t) (hb : b ≤ t) (he : 0 ≤ e) (hf : 0 ≤ f) (hg : 0 ≤ g)
    (hn : 3*t+1 ≤ a+b+c+d+e+f+g) : 0 < upper t a b c d e f g := by
  rw [expand_upper]
  linarith [extra_bound ht ha hb he hf hg,sq_nonneg (c-t/2),
    sq_nonneg (d-t/2),sq_nonneg (t-8)]


theorem bottom_near {t a b c d e f g : ℝ} (ht : t ≤ 94) (ht0 : 0 < t)
    (ha : a ≤ t) (hb : b ≤ t) (he : 0 ≤ e) (hf : 0 ≤ f) (hg : 0 ≤ g)
    (hn : a+b+c+d+e+f+g-3*t ≤ 0 ∨
      (20<t ∧ a+b+c+d+e+f+g-3*t < t/20)) :
    0 < lower t a b c d e f g := by
  rw [expand_lower]
  have h := extra_bound ht ha hb he hf hg
  have hc := sq_nonneg (c-t/2)
  have hd := sq_nonneg (d-t/2)
  rcases hn with hn | ⟨hh,hn⟩
  · linarith [sq_pos_of_pos ht0]
  · nlinarith

theorem bottom_mean {t a b c d e f g : ℝ} (ht : t ≤ 94) (ht0 : 0 < t)
    (ha : a ≤ t) (hb : b ≤ t) (he : 0 ≤ e) (hf : 0 ≤ f) (hg : 0 ≤ g)
    (hn : 197*(a+b)+196*(c+d)+189*(e+f+g) < 590*t) :
    0 < lower t a b c d e f g := by
  rw [expand_lower]
  have h1 (x : ℝ) (hx : 0 ≤ x) : -(t^2/25) ≤ x^2+(58-t-88/196)*x := by
    nlinarith [sq_nonneg (x-t/5),mul_nonneg hx (show 0 ≤ 58-3*t/5-88/196 by linarith)]
  have h2 (x : ℝ) (hx : 0 ≤ x) : -(9*t^2/100) ≤ x^2+(43-t-7*88/196)*x := by
    nlinarith [sq_nonneg (x-3*t/10),mul_nonneg hx (show 0 ≤ 43-2*t/5-7*88/196 by linarith)]
  have h3 : -(t^2/64) ≤ g^2+(78-t-7*88/196)*g := by
    nlinarith [sq_nonneg (g-t/8),mul_nonneg hg (show 0 ≤ 78-3*t/4-7*88/196 by linarith)]
  unfold extra
  linarith [h1 (t-a) (sub_nonneg.mpr ha),h1 (t-b) (sub_nonneg.mpr hb),
    h2 _ he,h2 _ hf,sq_pos_of_pos ht0,sq_nonneg (c-t/2),sq_nonneg (d-t/2)]

theorem clock_flag {A B : ℝ} 
    (h : A ≤ (1012/2048:ℝ)^2) (k : B ≤ (2/2048:ℝ)^2) :
    3/4 ≤ 1-(A+B)/(1-2/2048) := by norm_num at *; linarith

theorem powered_flag {w p : ℝ} (hw : 8/252 ≤ w) (hp : w* (3/4) ≤ p) :
    1/42 ≤ p := by linarith

theorem tail_slope {u v t : ℝ} (ht : 0 < t)
    (hd : v < 61/20*u) (hu : 0 < u) (hm : u*(3*t+1) ≤ v*t) :
    20 < t := by nlinarith

variable {R : Type*} [Ring R]
def flip (P : R) := 2*P-1
def turn (P Q : R) := flip P * flip Q

theorem involution (P : R) (hp : P*P=P) : flip P * flip P=1 := by
  unfold flip
  calc
    _ = 1+4*(P*P-P) := by noncomm_ring
    _ = 1 := by rw [hp]; simp

theorem inverse (P Q : R) (hp : P*P=P) (hq : Q*Q=Q) :
    turn Q P * turn P Q=1 := by
  unfold turn
  rw [mul_assoc,← mul_assoc (flip P),involution P hp,one_mul,involution Q hq]

theorem first (P Q : R) (hp : P*P=P) :
    P*turn P Q*P=2*(P*Q*P)-P := by
  have hf : P*flip P=P := by
    unfold flip
    rw [mul_sub,mul_one, two_mul P,mul_add, hp]
    abel
  unfold turn
  rw [← mul_assoc P,hf]
  unfold flip
  rw [mul_sub,mul_one,sub_mul,hp]
  noncomm_ring

theorem cosine (P Q : R) (hp : P*P=P) :
    P*(turn P Q+turn Q P) = 2*(P*turn P Q*P) := by
  rw [first P Q hp]
  have h : P*flip P=P := by
    unfold flip
    rw [mul_sub,mul_one, two_mul P,mul_add,hp]
    abel
  unfold turn
  rw [mul_add,← mul_assoc P,h]
  unfold flip
  calc
    _ = 2*(2*(P*Q*P)-P)-2*(P*P-P) := by noncomm_ring
    _ = _ := by rw [hp]; simp

theorem projection_recurrence (P Q : R) (hp : P*P=P) (hq : Q*Q=Q) (n : ℕ) :
    P*turn P Q^(n+2)*P =
      2*(P*turn P Q*P)*(P*turn P Q^(n+1)*P)-P*turn P Q^n*P := by
  have hh := congrArg (fun M => M * turn P Q^(n+1)*P) (cosine P Q hp)
  have hin : turn Q P * turn P Q^(n+1) = turn P Q^n := by
    rw [pow_succ',← mul_assoc,inverse P Q hp hq,one_mul]
  have hs : 2*(P*turn P Q*P)*P=2*(P*turn P Q*P) := by
    rw [mul_assoc, mul_assoc (P*turn P Q), hp]
  change P*(turn P Q+turn Q P)*turn P Q^(n+1)*P =
     2*(P*turn P Q*P)*turn P Q^(n+1)*P at hh
  rw [mul_assoc P (turn P Q+_),add_mul,hin,← pow_succ',mul_add,add_mul] at hh
  rw [← mul_assoc (2*_ : R),← mul_assoc (2*_ : R),hs,← hh,add_sub_cancel_right]

def numPair (p q : ℤ) : ℕ → ℤ × ℤ
  | 0 => (1,p)
  | n+1 => let z := numPair p q n
           (z.2,2*p*z.2-q^2*z.1)

set_option maxRecDepth 4000 in
set_option maxHeartbeats 4000000 in
theorem trial_c :
    10000000*(numPair (-127) 253 230).1^2 < 26*(253:ℤ)^460 := by
  decide +kernel

set_option maxRecDepth 4000 in
set_option maxHeartbeats 4000000 in
theorem trial_a :
    749*(253:ℤ)^460 < 1000*(numPair (-125) 253 230).1^2 := by
  decide +kernel

set_option maxRecDepth 4000 in
set_option maxHeartbeats 4000000 in
theorem trial_b :
    432*(11891:ℤ)^460 < 1000*(numPair (-6001) 11891 230).1^2 := by
  decide +kernel

theorem ten_launches :
    ((1:ℚ)-(64*(749/1000)+188*(432/1000))/252)^10 < 1/1000 := by norm_num

theorem thirteen_launches :
    (13:ℚ)*(26/10000000+7/100000)<1/1000 ∧
    ((1:ℚ)-432/1000+7/100000)^13<1/1000 := by norm_num

theorem scaled_recurrence (H : ℕ → ℝ) (p q : ℤ) (hq : (q:ℝ)≠0)
    (h0 : H 0=1) (h1 : H 1=p/(q:ℝ))
    (hh : ∀ n, H (n+2)=2*(p/(q:ℝ))*H (n+1)-H n) (n : ℕ) :
    H n=((numPair p q n).1:ℝ)/(q:ℝ)^n ∧
    H (n+1)=((numPair p q n).2:ℝ)/(q:ℝ)^(n+1) := by
  induction n with
  | zero => simp [numPair,h0,h1]
  | succ n ih =>
    constructor
    · exact ih.2
    · rw [hh n,ih.2,ih.1]
      simp only [numPair]
      push_cast
      rw [pow_succ,pow_succ]
      field_simp
      ring

theorem certificate_radius (f : ℝ) (h : |f| ≤ 1/10^13) :
    |f| + (1/20)*(1/10^10) < 1/10^10 := by linarith

end

#print axioms slot_deficit
#print axioms room_cut
#print axioms slots
#print axioms probe_bound
#print axioms spectral_identity
#print axioms top_sum
#print axioms moments
#print axioms weighted_square
#print axioms measured_line
#print axioms expand_upper
#print axioms expand_lower
#print axioms extra_bound
#print axioms top_excludes
#print axioms bottom_near
#print axioms bottom_mean
#print axioms clock_flag
#print axioms powered_flag
#print axioms tail_slope
#print axioms involution
#print axioms inverse
#print axioms first
#print axioms cosine
#print axioms projection_recurrence
#print axioms trial_c
#print axioms trial_a
#print axioms trial_b
#print axioms ten_launches
#print axioms thirteen_launches
#print axioms scaled_recurrence
#print axioms certificate_radius
end Record302
