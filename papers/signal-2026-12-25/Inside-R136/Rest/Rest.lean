import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Rest
noncomputable section

abbrev Point := ℝ × ℝ

def act (a b u v : ℝ) (z : Point) : Point := (a*z.1+u, b*z.2+v)
def E (z : Point) : ℝ := z.1 + z.2
def W (a b u v : ℝ) (z : Point) := act a b u v (act b a v u z)
def V (a b u v : ℝ) (z : Point) := act a b u v (W a b u v (act b a v u z))
def L (a b u v : ℝ) := (1+b)*u+(1+a)*v
def Q (a b u v : ℝ) := (1+a)*(1+b^2)*u+(1+b)*(1+a^2)*v

-- A physical witness for the reverse launch is a preimage of rest.
def Safe (f : Point → Point) : Prop :=
  0 ≤ E (f (0,0)) ∧ ∃ y, f y = (0,0) ∧ 0 ≤ E y

variable {a b c d u v m n : ℝ}

theorem first (z : Point) : E (W a b u v z) = a*b*E z + L a b u v := by
  simp only [E, W, act, L]
  ring

theorem fourth (z : Point) : E (V a b u v z) = (a*b)^2*E z + Q a b u v := by
  simp only [E, V, W, act, Q]
  ring

theorem sandwiched {f : Point → Point} {s delta : ℝ} (hs : 0 ≤ s)
    (eq : ∀ z, E (f z) = s*E z + delta) (h : Safe f) : delta = 0 := by
  obtain ⟨h0,y,hy,he⟩ := h
  have t := eq y
  rw [hy] at t
  rw [eq] at h0
  have e : E (0,0) = 0 := by simp [E]
  rw [e,mul_zero] at h0
  linarith [mul_nonneg hs he]

theorem link : Q a b u v = (a*b+a+b-1)*L a b u v + 2*(1-a*b)*(u+v) := by
  unfold Q L
  ring

theorem select (ha : 0 < a) (hb : 0 < b) (hk : 0 < u+v)
    (h : Safe (W a b u v)) (j : Safe (V a b u v)) :
    a*b = 1 ∧ u+a*v = 0 ∧ v+b*u = 0 := by
  have l := sandwiched (mul_pos ha hb).le (first (a:=a) (b:=b) (u:=u) (v:=v)) h
  have q := sandwiched (sq_nonneg _) (fourth (a:=a) (b:=b) (u:=u) (v:=v)) j
  rw [link,l,mul_zero,zero_add] at q
  have t := (mul_eq_zero.mp q).resolve_right hk.ne'
  have s : a*b = 1 := by linarith
  unfold L at l
  have p : u+a*v = 0 := by
    apply (mul_eq_zero.mp (show (1+b)*(u+a*v) = 0 by
      linear_combination l + v*s)).resolve_left
    positivity
  exact ⟨s,p,by linarith⟩

theorem mirrored (hs : a*b = 1) (hp : u+a*v = 0) (hq : v+b*u = 0)
    (z : Point) : W a b u v z = z ∧ W b a v u z = z := by
  constructor <;> apply Prod.ext <;> simp only [W,act]
  · linear_combination z.1*hs + hp
  · linear_combination z.2*hs + hq
  · linear_combination z.1*hs + hq
  · linear_combination z.2*hs + hp

def Fit (a b u v m : ℝ) : Prop :=
  0 < a ∧ 0 < b ∧ a*b = 1 ∧ a ≠ 1 ∧ 0 < m ∧ u=m*(a-1) ∧ v=m*(b-1)

theorem recover (ha : 0 < a) (hb : 0 < b) (hk : 0 < u+v)
    (h : Safe (W a b u v)) (j : Safe (V a b u v)) : ∃ m, Fit a b u v m := by
  obtain ⟨s,p,q⟩ := select ha hb hk h j
  have h1 : a ≠ 1 := by intro e; rw [e] at p; linarith
  have d1 : 0 < a+b-2 := by
    apply pos_of_mul_pos_right _ ha.le
    nlinarith [sq_pos_of_ne_zero (sub_ne_zero.mpr h1)]
  refine ⟨(u+v)/(a+b-2),ha,hb,s,h1,div_pos hk d1,?_,?_⟩
  · field_simp
    linarith
  · field_simp
    linarith

theorem shell (h : Fit a b u v m) :
    ((a+b)/2)^2-((a-b)/2)^2=1 ∧
    u+v=2*m*((a+b)/2-1) ∧ u-v=2*m*((a-b)/2) ∧
    (2*m+(u+v))^2-(u-v)^2=(2*m)^2 := by
  obtain ⟨_,_,s,_,_,rfl,rfl⟩ := h
  refine ⟨?_,by ring,by ring,?_⟩
  · linear_combination s
  · linear_combination 4*m^2*s

-- Compare two orders of two different launches, preceded by the inverse of the other.
def Cross (f g : Point → Point) : Prop :=
  (∃ z, g z = (0,0) ∧ 0 ≤ E (f z)) ∧ (∃ y, f y = (0,0) ∧ 0 ≤ E (g y))

def pair (a b u v c d r t : ℝ) := fun z => act a b u v (act c d r t z)

variable {r t : ℝ}

theorem difference (hm : Fit a b u v m) (hn : Fit c d r t n) (z : Point) :
    E (pair a b u v c d r t z) - E (pair c d r t a b u v z)
    = ((a-1)*(c-1)+(b-1)*(d-1))*(n-m) := by
  obtain ⟨_,_,_,_,_,rfl,rfl⟩ := hm
  obtain ⟨_,_,_,_,_,rfl,rfl⟩ := hn
  simp only [E,pair,act]
  ring

theorem coefficient (hm : Fit a b u v m) (hn : Fit c d r t n) :
    (a-1)*(c-1)+(b-1)*(d-1) ≠ 0 := by
  obtain ⟨ha,hb,h,h1,_⟩ := hm
  obtain ⟨hc,hd,j,j1,_⟩ := hn
  intro hz
  have nz : (a-1)*(c-1)*(1+b*d) ≠ 0 :=
    mul_ne_zero (mul_ne_zero (sub_ne_zero.mpr h1) (sub_ne_zero.mpr j1)) (by positivity)
  apply nz
  linear_combination hz + d*(c-1)*h + (1-b)*j

theorem equalScale (hm : Fit a b u v m) (hn : Fit c d r t n)
    (h : Cross (pair a b u v c d r t) (pair c d r t a b u v)) : n=m := by
  obtain ⟨⟨z,hz,hf⟩,y,hy,hg⟩ := h
  have pos := difference hm hn z
  have neg := difference hm hn y
  rw [hz] at pos
  rw [hy] at neg
  have e : E (0,0) = 0 := by simp [E]
  apply sub_eq_zero.mp
  apply (mul_eq_zero.mp (show ((a-1)*(c-1)+(b-1)*(d-1))*(n-m) = 0 by
    linarith)).resolve_left (coefficient hm hn)

-- Inverse directional action on the two differences, justified separately for a moving readout.
def cost (a b u v r t : ℝ) := b*(r-u) + a*(t-v)

theorem reciprocal (hm : Fit a b u v m) (hn : Fit c d r t m) :
    cost a b u v r t = m*(b*c+a*d-2) ∧ cost a b u v r t = cost c d r t u v := by
  obtain ⟨_,_,s,_,_,rfl,rfl⟩ := hm
  obtain ⟨_,_,j,_,_,rfl,rfl⟩ := hn
  unfold cost
  constructor
  · linear_combination -2*m*s
  · linear_combination -2*m*s + 2*m*j

theorem twoSettings (ha : 0 < a) (hb : 0 < b) (hk : 0 < u+v)
    (h : Safe (W a b u v)) (j : Safe (V a b u v))
    (hc : 0 < c) (hd : 0 < d) (hk' : 0 < r+t)
    (h' : Safe (W c d r t)) (j' : Safe (V c d r t))
    (k : Cross (pair a b u v c d r t) (pair c d r t a b u v)) :
    ∃ M, 0 < M ∧ a*b = 1 ∧ c*d = 1 ∧
      (M+(u+v))^2-(u-v)^2=M^2 ∧ (M+(r+t))^2-(r-t)^2=M^2 ∧
      cost a b u v r t = cost c d r t u v := by
  obtain ⟨m,hm⟩ := recover ha hb hk h j
  obtain ⟨n,hn⟩ := recover hc hd hk' h' j'
  have e := equalScale hm hn k
  subst n
  exact ⟨2*m,mul_pos (by norm_num) hm.2.2.2.2.1,hm.2.2.1,hn.2.2.1,
    (shell hm).2.2.2,(shell hn).2.2.2,(reciprocal hm hn).2⟩

-- Tolerances are lower bounds on endpoints in a model with exact maps.
def Near (f : Point → Point) (e : ℝ) : Prop :=
  -e ≤ E (f (0,0)) ∧ ∃ y, f y = (0,0) ∧ -e ≤ E y

theorem bracket {f : Point → Point} {s delta e : ℝ} (hs : 0 ≤ s)
    (eq : ∀ z, E (f z) = s*E z + delta) (h : Near f e) :
    -e ≤ delta ∧ delta ≤ s*e := by
  obtain ⟨h0,y,hy,he⟩ := h
  have t := eq y
  rw [hy] at t
  rw [eq] at h0
  have z : E (0,0) = 0 := by simp [E]
  rw [z,mul_zero] at h0
  constructor <;> linarith [mul_le_mul_of_nonneg_left he hs]

theorem sensitivity {e : ℝ} (hs : 0 < a*b) (hc : 0 ≤ a*b+a+b-1)
    (h : Near (W a b u v) e) (j : Near (V a b u v) e) :
    2*(a*b-1)*(u+v) ≤ (1+(a*b+a+b-1)*(a*b))*e ∧
    2*(1-a*b)*(u+v) ≤ ((a*b)^2+(a*b+a+b-1))*e := by
  obtain ⟨lo,hi⟩ := bracket hs.le (first (a:=a) (b:=b) (u:=u) (v:=v)) h
  obtain ⟨lo',hi'⟩ := bracket (sq_nonneg _) (fourth (a:=a) (b:=b) (u:=u) (v:=v)) j
  rw [link] at lo' hi'
  constructor
  · linarith [mul_le_mul_of_nonneg_left hi hc]
  · linarith [mul_le_mul_of_nonneg_left lo hc]

end
end Rest

#print axioms Rest.first
#print axioms Rest.fourth
#print axioms Rest.sandwiched
#print axioms Rest.link
#print axioms Rest.select
#print axioms Rest.mirrored
#print axioms Rest.recover
#print axioms Rest.shell
#print axioms Rest.difference
#print axioms Rest.coefficient
#print axioms Rest.equalScale
#print axioms Rest.reciprocal
#print axioms Rest.twoSettings
#print axioms Rest.bracket
#print axioms Rest.sensitivity
