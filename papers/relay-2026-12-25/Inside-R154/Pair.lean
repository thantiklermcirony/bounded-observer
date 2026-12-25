import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

import Mathlib.Tactic.Module

namespace Pair

/-- A check on each adjacent pair. No regularity of D or G. -/
def Cost (D G : ℝ → ℝ) : Prop :=
  ∀ x y : ℝ, 0 ≤ x → x ≤ y →
    |D y - D x| ≤ (y-x)*(G y-G x)

theorem grid (D G : ℝ → ℝ) (rule : Cost D G) (h : ℝ) (hp : 0 ≤ h) (n : ℕ) :
    |D (n*h)-D 0| ≤ h*(G (n*h)-G 0) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have j := rule (n*h) (n*h+h) (by positivity) (by linarith)
    rw [add_sub_cancel_left] at j
    rw [Nat.cast_succ,add_mul,one_mul]
    calc
      _ ≤ |D (n*h+h)-D (n*h)| + |D (n*h)-D 0| := abs_sub_le _ _ _
      _ ≤ h*(G (n*h+h)-G (n*h)) + h*(G (n*h)-G 0) := add_le_add j ih
      _ = _ := by ring

theorem flat (D G : ℝ → ℝ) (rule : Cost D G) (t : ℝ) (ht : 0 ≤ t) :
    D t=D 0 := by
  by_contra neq
  have hp := abs_pos.mpr (sub_ne_zero.mpr neq)
  obtain ⟨n,hn⟩ := exists_nat_gt (max (t*(G t-G 0)/|D t-D 0|) 0)
  have np : 0 < (n:ℝ) := lt_of_le_of_lt (le_max_right _ _) hn
  have hs := (div_lt_iff₀ hp).mp (lt_of_le_of_lt (le_max_left _ _) hn)
  have z := grid D G rule (t/n) (by positivity) n
  rw [mul_div_cancel₀ _ np.ne', div_mul_eq_mul_div] at z
  have k := (le_div_iff₀ np).mp z
  nlinarith

def excess (F : ℝ → ℝ) (w t : ℝ) : ℝ := F t-w*t
def massSq (F : ℝ → ℝ) (w c t : ℝ) : ℝ := (excess F w t)^2 - c^2*t^2
def supports (F v : ℝ → ℝ) : Prop :=
  ∀ x y : ℝ, 0 ≤ x → 0 ≤ y → v x*(y-x) ≤ F y-F x

theorem rays (F w c t p q : ℝ) (energy : F=(w+c)*p-(w-c)*q) (momentum : t=p-q) :
    F-w*t=c*(p+q) ∧ (F-w*t)^2-c^2*t^2=4*c^2*p*q := by
  rw [energy,momentum]
  constructor <;> ring

theorem exchange (w c v p q F t : ℝ) (energy : F=(w+c)*p-(w-c)*q)
    (momentum : t=p-q) (speed : v*(p+q)=(w+c)*p+(w-c)*q) :
    (F-w*t)*(v-w)=c^2*t := by
  rw [(rays _ _ _ _ _ _ energy momentum).1, momentum]
  linear_combination c*speed

theorem ledger (F : ℝ → ℝ) (w c x y v : ℝ)
    (speed : excess F w x*(v-w)=c^2*x) :
    massSq F w c y-massSq F w c x =
      2*excess F w x*(F y-F x-v*(y-x)) +
      (excess F w y-excess F w x)^2-c^2*(y-x)^2 := by
  unfold massSq excess
  unfold excess at speed
  linear_combination 2*(y-x)*speed

theorem shellCost (F v : ℝ → ℝ) (w c : ℝ)
    (pos : ∀ x, 0 ≤ x → 0 ≤ excess F w x)
    (speed : ∀ x, 0 ≤ x → excess F w x*(v x-w)=c^2*x)
    (money : supports F v) : Cost (massSq F w c) (fun x => c^2*x) := by
  intro x y hx h
  have hy := hx.trans h
  have f := mul_nonneg (pos x hx) (sub_nonneg.mpr (money x y hx hy))
  have b := mul_nonneg (pos y hy) (sub_nonneg.mpr (money y x hy hx))
  have l := ledger F w c x y (v x) (speed x hx)
  have r := ledger F w c y x (v y) (speed y hy)
  apply abs_le.mpr
  constructor <;> nlinarith only [f,b,l,r,sq_nonneg (excess F w y - excess F w x)]

theorem wholeRay (F v : ℝ → ℝ) (w c : ℝ)
    (pos : ∀ x, 0 ≤ x → 0 ≤ excess F w x)
    (speed : ∀ x, 0 ≤ x → excess F w x*(v x-w)=c^2*x)
    (money : supports F v) (t : ℝ) (ht : 0 ≤ t) :
    (F t-w*t)^2=(F 0)^2+c^2*t^2 := by
  have j := flat _ _ (shellCost F v w c pos speed money) t ht
  unfold massSq excess at j
  linarith

def Lower (A B F : ℝ → ℝ) : Prop :=
  ∀ t p : ℝ, 0 ≤ t → F t ≤ A p+B (t-p)

/-- Two experiments with total momenta a*t and (1-a)*t. -/
def crossed (A B : ℝ → ℝ) (a t x : ℝ) : ℝ :=
  (A (x+a*t)+B (-x))+(A x+B ((1-a)*t-x))

theorem shuffle (A B F : ℝ → ℝ) (below : Lower A B F) (a t x : ℝ)
    (ht : 0 ≤ t) : F t+F 0 ≤ crossed A B a t x := by
  have k := below t (x+a*t) ht
  have j := below 0 x le_rfl
  rw [show t-(x+a*t)=(1-a)*t-x by ring] at k
  rw [zero_sub] at j
  unfold crossed
  linarith

theorem costsZero (A B F : ℝ → ℝ) (below : Lower A B F) (a t x : ℝ)
    (ht : 0 ≤ t) (sat : crossed A B a t x=F t+F 0) :
    A x+B (-x)=F 0 ∧ A (x+a*t)+B ((1-a)*t-x)=F t := by
  have k := below t (x+a*t) ht
  have j := below 0 x le_rfl
  rw [show t-(x+a*t)=(1-a)*t-x by ring] at k
  rw [zero_sub] at j
  unfold crossed at sat
  constructor <;> linarith

def tracks (A B F : ℝ → ℝ) (a x : ℝ) : Prop :=
  ∀ t, 0 ≤ t → A (x+a*t)+B ((1-a)*t-x)=F t

theorem anchor (A B F : ℝ → ℝ) (a x : ℝ) (below : Lower A B F)
    (unique : ∀ b, A b+B (-b)=F 0 → b=x)
    (trials : ∀ t, 0 ≤ t → ∃ b, crossed A B a t b=F t+F 0) :
    tracks A B F a x := by
  intro t ht
  obtain ⟨b,h⟩ := trials t ht
  obtain ⟨e,f⟩ := costsZero A B F below a t b ht h
  rwa [unique b e] at f

theorem lowerStep (A B F v : ℝ → ℝ) (a x : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1)
    (below : Lower A B F) (atEdge : tracks A B F a x) (money : supports F v)
    (s t : ℝ) (hs : 0 ≤ s) (ht : 0 ≤ t) :
    a*(v s*(t-s)) ≤ A (x+a*t)-A (x+a*s) := by
  have u := sub_nonneg.mpr hb
  have z : 0 ≤ a*t+(1-a)*s := by positivity
  have k := below _ (x+a*t) z
  rw [show a*t+(1-a)*s-(x+a*t)=(1-a)*s-x by ring] at k
  linarith only [k, money _ _ hs z, atEdge s hs]

theorem partCost (A B F v : ℝ → ℝ) (a x : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1)
    (below : Lower A B F) (atEdge : tracks A B F a x) (money : supports F v) :
    Cost (fun t => A (x+a*t)-a*F t) (fun t => a*v t) := by
  intro s t hs h
  have ht := hs.trans h
  have k := lowerStep A B F v a x ha hb below atEdge money
  have m := mul_le_mul_of_nonneg_left (money s t hs ht) ha
  have n := mul_le_mul_of_nonneg_left (money t s ht hs) ha
  apply abs_le.mpr
  constructor <;> linarith only [m,n,k s t hs ht,k t s ht hs]

theorem increments (A B F v : ℝ → ℝ) (a x : ℝ) (ha : 0 ≤ a) (hb : a ≤ 1)
    (below : Lower A B F) (atEdge : tracks A B F a x) (money : supports F v)
    (t : ℝ) (ht : 0 ≤ t) :
    A (x+a*t)-A x=a*(F t-F 0) ∧ B ((1-a)*t-x)-B (-x)=(1-a)*(F t-F 0) := by
  have k : A (x+a*t)-a*F t=A (x+a*0)-a*F 0 :=
    flat _ _ (partCost A B F v a x ha hb below atEdge money) t ht
  have j := atEdge 0 le_rfl
  simp only [mul_zero,add_zero,zero_sub] at k j
  constructor <;> linarith only [k,j,atEdge t ht]

/-- The two operational assumptions on one ray. -/
theorem twoBodies (A B F p q v : ℝ → ℝ) (a x w c : ℝ)
    (ha : 0 ≤ a) (hb : a ≤ 1) (hc : 0 < c)
    (channels : ∀ t, 0 ≤ t → 0 < p t ∧ 0 < q t ∧
      F t=(w+c)*p t-(w-c)*q t ∧ t=p t-q t ∧
      v t*(p t+q t)=(w+c)*p t+(w-c)*q t)
    (money : supports F v) (below : Lower A B F)
    (unique : ∀ b, A b+B (-b)=F 0 → b=x)
    (trials : ∀ t, 0 ≤ t → ∃ b, crossed A B a t b=F t+F 0)
    (t : ℝ) (ht : 0 ≤ t) :
    (F t-w*t)^2=(F 0)^2+c^2*t^2 ∧
    (A (x+a*t)-A x+a*F 0-w*(a*t))^2=(a*F 0)^2+c^2*(a*t)^2 ∧
    (B ((1-a)*t-x)-B (-x)+(1-a)*F 0-w*((1-a)*t))^2=
      ((1-a)*F 0)^2+c^2*((1-a)*t)^2 := by
  have pos : ∀ z, 0 ≤ z → 0 ≤ excess F w z := by
    intro z hz
    obtain ⟨u,d,e,k,_⟩ := channels z hz
    unfold excess
    rw [(rays _ _ _ _ _ _ e k).1]
    positivity
  have speed : ∀ z, 0 ≤ z → excess F w z*(v z-w)=c^2*z := by
    intro z hz
    obtain ⟨_,_,e,k,g⟩ := channels z hz
    exact exchange _ _ _ _ _ _ _ e k g
  have tot := wholeRay F v w c pos speed money t ht
  have edge := anchor A B F a x below unique trials
  obtain ⟨f,g⟩ := increments A B F v a x ha hb below edge money t ht
  refine ⟨tot, ?_, ?_⟩
  · rw [f]
    linear_combination a^2*tot
  · rw [g]
    linear_combination (1-a)^2*tot

theorem workError (F : ℝ → ℝ) (w c x y v u e : ℝ)
    (mx : excess F w x*(v-w)=c^2*x)
    (my : excess F w y*(u-w)=c^2*y)
    (ex : -e ≤ excess F w x*(F y-F x-v*(y-x)))
    (ey : -e ≤ excess F w y*(F x-F y-u*(x-y))) :
    |massSq F w c y-massSq F w c x| ≤
      c^2*(y-x)^2-(excess F w y-excess F w x)^2+2*e := by
  have l := ledger F w c x y v mx
  have r := ledger F w c y x u my
  apply abs_le.mpr
  constructor <;> linarith

theorem splitError (x z e d k : ℝ)
    (a : k*x^2 ≤ e) (b : k*(x-z)^2 ≤ d) (hk : 0 ≤ k) :
    k*z^2 ≤ 2*(e+d) := by
  nlinarith only [a,b,mul_nonneg hk (sq_nonneg (2*x-z))]

/-- Balanced exchange transfers the same fraction of opposite ray amounts. -/
theorem scaledThreshold (a b Ka Kb : ℝ) (ha : 0<a) (hb : 0<b)
    (support : (2*a/(a+b))^2*Kb ≤ Ka) :
    4*a*b*(Kb/b) ≤ (a+b)^2*(Ka/a) := by
  have h := mul_le_mul_of_nonneg_right support ((sq_nonneg (a+b)))
  have k : (2*a/(a+b))^2*Kb*(a+b)^2 = 4*a^2*Kb := by
    field_simp
    ring
  rw [k] at h
  apply le_of_mul_le_mul_left _ ha
  calc
    _ = 4*a^2*Kb := by field_simp
    _ ≤ Ka*(a+b)^2 := h
    _ = _ := by field_simp

def Balanced (J : ℝ → ℝ) : Prop :=
  ∀ a b : ℝ, 1 ≤ a → 1 ≤ b → b ≤ 2*a → a ≤ 2*b →
    4*a*b*J b ≤ (a+b)^2*J a

theorem balancedCost (J : ℝ → ℝ) (M : ℝ)
    (nonneg : 0 ≤ M) (bounded : ∀ a, 1 ≤ a → J a ≤ 4*M)
    (bal : Balanced J) (a b : ℝ) (ha : 1 ≤ a) (hb : 1 ≤ b)
    (ba : b ≤ 2*a) (ab : a ≤ 2*b) :
    |J b-J a| ≤ M*(b-a)^2 := by
  have u := bal a b ha hb ba ab
  have v := bal b a hb ha ab ba
  have z := mul_le_mul_of_nonneg_left (bounded a ha) (sq_nonneg (b-a))
  have w := mul_le_mul_of_nonneg_left (bounded b hb) (sq_nonneg (b-a))
  have h : 0 < a := by linarith
  have k : 0 < b := by linarith
  have j : 1 ≤ a*b := one_le_mul_of_one_le_of_one_le ha hb
  have r := mul_le_mul_of_nonneg_right j (mul_nonneg nonneg (sq_nonneg (b-a)))
  apply abs_le.mpr
  constructor <;> apply le_of_mul_le_mul_left _ (show 0<4*a*b by positivity) <;> linarith

theorem doubling (J : ℝ → ℝ) (M : ℝ)
    (nonneg : 0 ≤ M) (bounded : ∀ a, 1 ≤ a → J a ≤ 4*M)
    (bal : Balanced J) : J 2=J 1 := by
  let r := fun t : ℝ => min (1+t) 2
  have L : ∀ t : ℝ, 0 ≤ t → 1 ≤ r t := by
    intro t ht
    exact le_min (by linarith) (by linarith)
  have R : ∀ t : ℝ, r t ≤ 2 := fun _ => min_le_right _ _
  have rule : Cost (fun t => J (r t)) (fun t => M*t) := by
    intro x y hx h
    have hy := hx.trans h
    have l := L x hx
    have k := L y hy
    have cmp := balancedCost J M nonneg bounded bal (r x) (r y) l k
      (by linarith [R y]) (by linarith [R x])
    have i : 0 ≤ r y-r x := sub_nonneg.mpr (min_le_min (by linarith) le_rfl)
    have j : r y-r x ≤ y-x := by
      unfold r
      rcases le_total (1+x) 2 with u|u
      · rw [min_eq_left u]
        linarith [min_le_left (1+y) (2:ℝ)]
      · rw [min_eq_right u]
        linarith [min_le_right (1+y) (2:ℝ)]
    calc
      _ ≤ M*(r y-r x)^2 := cmp
      _ ≤ M*(y-x)^2 := mul_le_mul_of_nonneg_left (by nlinarith) nonneg
      _ = _ := by ring
  have f : J (r 1)=J (r 0) := flat _ _ rule 1 (by linarith)
  have l : r 1=2 := by unfold r; rw [min_eq_right (by linarith)]
  have k : r 0=1 := by unfold r; rw [min_eq_left (by linarith)]; ring
  rwa [l,k] at f

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

noncomputable def gap (c : V → ℝ) (x y : V) (a : ℝ) : ℝ :=
  ((c x+a*c y)^2-(c (x+a • y))^2)/a

theorem parallelogram (c : V → ℝ) (pos : ∀ x, 0 ≤ c x)
    (upper : ∀ x y : V, ∀ a, 1 ≤ a → gap c x y a ≤ 4*(c x*c y))
    (exchangeRule : ∀ x y : V, Balanced (gap c x y)) (x y : V) :
    (c (x+y))^2+(c (x-y))^2=2*((c x)^2+(c y)^2) := by
  have e := doubling _ _ (mul_nonneg (pos (x-y)) (pos y))
    (upper (x-y) y) (exchangeRule (x-y) y)
  unfold gap at e
  rw [show x-y+(2:ℝ) • y=x+y by module,one_smul,sub_add_cancel] at e
  linarith

/-- Reformulation in unscaled squared energy units. The zero-gap case
    also follows from the triangle equality on a flat face. -/
def noSurplus (c : V → ℝ) : Prop :=
  ∀ x y : V, ∀ a b : ℝ, 1 ≤ a → 1 ≤ b → b ≤ 2*a → a ≤ 2*b →
    (2*a/(a+b))^2*((c x+b*c y)^2-(c (x+b • y))^2) ≤
      (c x+a*c y)^2-(c (x+a • y))^2

theorem cone (c : V → ℝ) (pos : ∀ x, 0 ≤ c x)
    (tri : ∀ x y, c (x+y) ≤ c x+c y) (even : ∀ x, c (-x)=c x)
    (scale : ∀ a : ℝ, 0 ≤ a → ∀ x, c (a • x)=a*c x)
    (test : noSurplus c) (x y : V) :
    (c (x+y))^2+(c (x-y))^2=2*((c x)^2+(c y)^2) := by
  apply parallelogram c pos
  · intro u v a ha
    have ap : 0 < a := by linarith
    have l := tri (u+a • v) (-(a • v))
    rw [add_neg_cancel_right,even,scale _ ap.le] at l
    have r := tri (u+a • v) (-u)
    rw [show u+a • v + -u=a • v by abel,even,scale _ ap.le] at r
    have d := mul_nonneg (sub_nonneg.mpr l) (sub_nonneg.mpr r)
    unfold gap
    apply (div_le_iff₀ ap).mpr
    linarith only [d]
  · intro u v a b ha hb ba ab
    exact scaledThreshold _ _ _ _ (by linarith) (by linarith) (test u v a b ha hb ba ab)

noncomputable def form (c : V → ℝ) (x y : V) : ℝ :=
  ((c (x+y))^2-(c (x-y))^2)/4

theorem polarAdd (c : V → ℝ)
    (rule : ∀ x y, (c (x+y))^2+(c (x-y))^2=2*((c x)^2+(c y)^2))
    (x y z : V) : form c (x+y) z=form c x z+form c y z := by
  have j : ∀ u v, form c (u+v) z+form c (u-v) z=2*form c u z := by
    intro u v
    have l := rule (u+z) v
    have r := rule (u-z) v
    rw [show u+z+v=u+v+z by abel,show u+z-v=u-v+z by abel] at l
    rw [show u-z+v=u+v-z by abel,show u-z-v=u-v-z by abel] at r
    unfold form
    linarith
  have k := j ((1/2:ℝ) • (x+y)) ((1/2:ℝ) • (x-y))
  have t := j ((1/2:ℝ) • (x+y)) ((1/2:ℝ) • (x+y))
  rw [show (1/2:ℝ) • (x+y)+(1/2:ℝ) • (x-y)=x by module,
      show (1/2:ℝ) • (x+y)-(1/2:ℝ) • (x-y)=y by module] at k
  rw [show (1/2:ℝ) • (x+y)+(1/2:ℝ) • (x+y)=x+y by module,sub_self] at t
  have zero : form c 0 z=0 := by
    have e := rule 0 z
    have h := rule 0 0
    simp only [zero_add, sub_self, zero_sub] at e h
    unfold form
    rw [zero_add,zero_sub]
    linarith
  rw [zero] at t
  linarith

/-- A two-dimensional transverse plane after the first two reference rays. -/
abbrev Plane := ℝ × ℝ
def ip (u v : Plane) : ℝ := u.1*v.1+u.2*v.2
def det (a b d : ℝ) := a*d-b^2
def mix (a b d m n r s : ℝ) := d*m*r-b*(m*s+n*r)+a*n*s

theorem gram (u v : Plane) :
    det (ip u u) (ip u v) (ip v v)=(u.1*v.2-u.2*v.1)^2 := by
  unfold det ip
  ring

theorem omitted (u v x y : Plane) :
    det (ip u u) (ip u v) (ip v v)*ip x y =
    mix (ip u u) (ip u v) (ip v v) (ip u x) (ip v x) (ip u y) (ip v y) := by
  unfold det ip mix
  ring

theorem fifteenth (u v x y : Plane) (base entry : ℝ)
    (line : ip x y=base-entry)
    (nz : det (ip u u) (ip u v) (ip v v)≠0) :
    entry=base-mix (ip u u) (ip u v) (ip v v) (ip u x) (ip v x)
      (ip u y) (ip v y)/det (ip u u) (ip u v) (ip v v) := by
  rw [← omitted u v x y, mul_div_cancel_left₀ _ nz,line]
  ring

theorem sixExample (entry : ℝ)
    (e : det 1 0 1*(17/8-entry)=mix 1 0 1 (3/5) (4/5) (-3/5) (4/5)) :
    entry=369/200 := by
  unfold det mix at e
  linarith

end Pair
#print axioms Pair.grid
#print axioms Pair.flat
#print axioms Pair.rays
#print axioms Pair.exchange
#print axioms Pair.ledger
#print axioms Pair.shellCost
#print axioms Pair.wholeRay
#print axioms Pair.shuffle
#print axioms Pair.costsZero
#print axioms Pair.anchor
#print axioms Pair.lowerStep
#print axioms Pair.partCost
#print axioms Pair.increments
#print axioms Pair.twoBodies
#print axioms Pair.workError
#print axioms Pair.splitError
#print axioms Pair.scaledThreshold
#print axioms Pair.balancedCost
#print axioms Pair.doubling
#print axioms Pair.parallelogram
#print axioms Pair.cone
#print axioms Pair.polarAdd
#print axioms Pair.gram
#print axioms Pair.omitted
#print axioms Pair.fifteenth
#print axioms Pair.sixExample
