import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NormNum

import Mathlib.Algebra.BigOperators.Ring.Finset


namespace Meeting

theorem stressBalance (U V H F b w B Q J DQ DJ : ℝ) :
    (b*J*(B+Q)+V*(-(H+2*w*U)*B-DJ-2*(H+w*U)*Q-2*w*V*J)
      +(-F-b*Q)*J+U*(-DQ-2*(H+w*U)*J-2*w*V*Q))
    +(2*w*U+H)*(V*(B+Q)+U*J) + (H*V+b*J)*Q+U*DQ
    +(H*U+F-b*(B+Q))*J+V*DJ+2*w*V*(U*Q+V*J) = 0 := by ring

theorem energyTime (U V F b Q J : ℝ) :
    2*U*(-F-b*Q)-2*V*(b*J) = -2*U*F-2*b*(U*Q+V*J) := by ring

theorem energySpace (U V H F b B Q J : ℝ) :
    2*U*(H*V+b*J)-2*V*(H*U+F-b*(B+Q)) =
      -2*V*F+2*b*(V*(B+Q)+U*J) := by ring

theorem integrability (r b F br bk fk : ℝ) (hr : 0 < r) (hb : 0 < b)
    (hc : r/b-r^2*br/(2*b^2)=r^2*fk/b-r^2*F*bk/b^2) :
    br-2*F*bk+2*b*fk=2*b/r := by
  field_simp at hc ⊢
  linarith

theorem scaledCompatibility (x h hp f fp : ℝ)
    (hc : (h-2*x*hp)-2*f*hp+2*h*fp=2*h) :
    2*h*fp-2*(x+f)*hp=h := by linarith

theorem massDerivative (x h hp f fp : ℝ) (hh : 0 < h)
    (hc : 2*h*fp-2*(x+f)*hp=h) :
    ((1+fp)*h-(x+f)*hp)/(3*h^2) = 1/(2*h) := by
  field_simp
  linarith

def tide (F b Fr Fk bk B Q J : ℝ) :=
   -Fr+2*F*Fk-2*b*Fk*B-2*b*bk*((B+Q)*Q-J^2)

theorem momentum (U V H F b w B Q J DQ Fr Fk bk : ℝ) :
    let br := 2*w*b+2*F*bk-2*b*Fk
    let G := tide F b Fr Fk bk B Q J
    let Kt := -2*U*F-2*b*(U*Q+V*J)
    let Kz := -2*V*F+2*b*(V*(B+Q)+U*J)
    let Jt := -DQ-2*(H+w*U)*J-2*w*V*Q
    (-(Fr*V+Fk*Kz)-(br*V+bk*Kz)*Q-b*DQ-H*(H*V+b*J)
      -(G-H^2)*V-H*b*J-(br*U+bk*Kt)*J-b*Jt) = 0 := by
  dsimp [tide]
  ring

theorem spatial (U V H F b w B Q J DJ Fr Fk bk : ℝ) :
    let br := 2*w*b+2*F*bk-2*b*Fk
    let G := tide F b Fr Fk bk B Q J
    let Kt := -2*U*F-2*b*(U*Q+V*J)
    let Kz := -2*V*F+2*b*(V*(B+Q)+U*J)
    let Qt := -DJ-2*(H+w*U)*Q-2*w*V*J
    let Bt := -(H+2*w*U)*B
    (br*V+bk*Kz)*J+b*DJ-H*(H*U+F-b*(B+Q))
     -(G-H^2)*U-H*(-F-b*Q)-(Fr*U+Fk*Kt)+(br*U+bk*Kt)*(B+Q)+b*(Bt+Qt)=0 := by
  dsimp [tide]
  ring

def accel (x h hp f fp B p q : ℝ) :=
  -f+2*(x+f)*fp-2*h*fp*B-2*h*hp*((B+p+q)*(p+q)-(p-q)^2)

theorem twoBeams (x h hp f fp B p q : ℝ) :
    accel x h hp f fp B p q - accel x h hp f fp B p 0 -
    accel x h hp f fp B 0 q + accel x h hp f fp B 0 0 = -8*h*hp*p*q := by
  unfold accel
  ring

theorem selection (x h hp f fp B p q : ℝ) (hh : 0 < h) (hl : 0 < p) (hr : 0 < q)
    (ha : accel x h hp f fp B p q - accel x h hp f fp B p 0 -
       accel x h hp f fp B 0 q + accel x h hp f fp B 0 0 = 0) : hp = 0 := by
  rw [twoBeams] at ha
  rcases mul_eq_zero.mp ha with h1|h1
  · rcases mul_eq_zero.mp h1 with h2|h2
    · exact (mul_eq_zero.mp h2).resolve_left (by nlinarith)
    · exact (hl.ne' h2).elim
  · exact (hr.ne' h1).elim

theorem direction (x y rx bx byy : ℝ) (hxy : x ≠ y)
    (hi : x*rx+x*bx=0) (ht : x*rx+y*(bx-byy)+x*byy=0) :
    byy=bx := by
  have hp : (x-y)*(byy-bx)=0 := by nlinarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp hp).resolve_left (sub_ne_zero.mpr hxy))

theorem fixedResponse (x f h q p c R : ℝ) (hne : p ≠ q)
    (ha : q= -R-c*x+2*c*(f+h*q)) (hb : p= -R-c*x+2*c*(f+h*p)) :
    2*c*h=1 ∧ 2*c*f=R+c*x := by
  have hz : (p-q)*(2*c*h-1)=0 := by
    linear_combination ha - hb
  have hd := sub_eq_zero.mp ((mul_eq_zero.mp hz).resolve_left (sub_ne_zero.mpr hne))
  exact ⟨hd,by nlinarith [congrArg (fun t : ℝ => t*q) hd]⟩

theorem beamPrice (x a p q : ℝ) (ht : 0 < 1+2*a*x) :
    -8*(1/(2*(1+2*a*x)))*(-a/(1+2*a*x)^2)*p*q=4*a*p*q/(1+2*a*x)^3 := by
  field_simp
  ring

theorem einsteinTide (x k l B p q : ℝ) :
    accel x (k/2) 0 ((x-l)/2) (1/2) B p q=x-k*B/2 := by
  unfold accel
  ring


theorem dyad (a b c d e f g h k : ℝ)
    (h1 : ∀ t : ℝ, d+e*t+f*t^2 = t*(a+b*t+c*t^2))
    (h2 : ∀ t : ℝ, g+h*t+k*t^2 = t^2*(a+b*t+c*t^2)) :
    b=0 ∧ c=0 ∧ d=0 ∧ e=a ∧ f=0 ∧ g=0 ∧ h=0 ∧ k=a := by
  have e1 := h1 0
  have e2 := h1 1
  have e3 := h1 (-1)
  have e4 := h1 2
  have e5 := h2 0
  have e6 := h2 1
  have e7 := h2 (-1)
  have e8 := h2 2
  norm_num at e1 e2 e3 e4 e5 e6 e7 e8
  constructor
  · linarith
  repeat' apply And.intro
  all_goals linarith

theorem recordThreshold (light heavy : ℝ)
    (hl : light ≤ 7766/1000) (hh : 7985/1000 ≤ heavy) :
    light+1/10 < 7875/1000 ∧ 7875/1000 < heavy-1/10 := by
  constructor <;> linarith

theorem replyThreshold (light heavy : ℝ)
    (hl : light ≤ 28769/1000000) (hh : 35632/1000000 ≤ heavy) :
    light < 31/1000 ∧ 31/1000 < heavy := by
  constructor <;> linarith

theorem delayControl (light heavy : ℝ)
    (hl : 5218/1000 ≤ light) (hh : heavy ≤ 3475/1000) :
    heavy+1/10 < 4 ∧ 4+1/10 < light := by
  constructor <;> linarith

theorem transverse (x y f h g B Q : ℝ) (hy : y+f=h*(B+Q)) :
    let fp := 1/2+g*(x+f)
    let G := -f+2*(x+f)*fp-2*h*fp*B-2*h^2*g*(B+Q)*Q
    y-G = 2*(y+f)-(1-2*g*(y-x))*(x+f+h*Q) := by
  dsimp
  have hy' : y=h*(B+Q)-f := by linarith
  rw [hy']
  ring

theorem boostedRead (x y f h k s t rho : ℝ) (hr : y+f=h*rho) :
    let u := x+s*t
    let v := y+s*(2*(y+f)-k*t)
    2*h*((1+s)*rho-rho)=(v-y)+k*(u-x) := by
  dsimp
  linear_combination -2*s*hr

theorem inversePair (x y f k u v : ℝ) (hd : 0 < y+f)
    (hn : v-y+k*(u-x) ≠ 0) :
    let s := (v-y+k*(u-x))/(2*(y+f))
    let t := (u-x)/s
    u=x+s*t ∧ v=y+s*(2*(y+f)-k*t) := by
  let s := (v-y+k*(u-x))/(2*(y+f))
  have hs : s ≠ 0 := div_ne_zero hn (by positivity)
  have e : s*((u-x)/s)=u-x := by field_simp
  have es : s*(2*(y+f))=v-y+k*(u-x) := by unfold s; field_simp
  change u=x+s*((u-x)/s) ∧ v=y+s*(2*(y+f)-k*((u-x)/s))
  constructor
  · linarith
  · linear_combination k*e - es

theorem overlap (h j a b u v : ℝ) (hne : u ≠ v)
    (h1 : 2*h*(a-b)=u-v) (h2 : 2*j*(a-b)=u-v) : h=j := by
  have hz : (h-j)*(a-b)=0 := by linear_combination h1/2-h2/2
  rcases mul_eq_zero.mp hz with ht|ht
  · exact sub_eq_zero.mp ht
  · rw [ht,mul_zero] at h1
    exact (hne (sub_eq_zero.mp h1.symm)).elim

/-- A window in physical data suffices. The readout R need not be continuous. -/
theorem localSlope (I : Set ℝ) (h k d : ℝ → ℝ) (R : ℝ → ℝ → ℝ)
    (x u y v : ℝ) (hx : x ∈ I) (W : Set (ℝ × ℝ)) (hw : IsOpen W)
    (hm : (x,v) ∈ W)
    (rule : ∀ z w : ℝ, z ∈ I → (z,w) ∈ W →
      2*h z*R u w = 2*d z + w-y + k z*(u-z)) :
    ∃ e : ℝ, 0 < e ∧ ∀ z ∈ I, dist z x < e → h z = h x := by
  obtain ⟨e,he,hs⟩ := Metric.isOpen_iff.mp hw (x,v) hm
  have ins : ∀ z : ℝ, dist z x < e → ∀ w : ℝ, dist w v < e → (z,w) ∈ W := by
    intro z hz w hw'
    apply hs
    rw [Metric.mem_ball, Prod.dist_eq]
    exact max_lt hz hw'
  have hv : dist v v < e := by simpa using he
  have hp : dist (v+e/2) v < e := by
    rw [Real.dist_eq, add_sub_cancel_left, abs_of_pos (by positivity)]
    linarith
  have slope : ∀ z ∈ I, dist z x < e →
      2*h z*(R u (v+e/2)-R u v)=(v+e/2)-v := by
    intro z hz ha
    linear_combination rule z (v+e/2) hz (ins z ha _ hp) - rule z v hz (ins z ha _ hv)
  refine ⟨e,he,?_⟩
  intro z hz ha
  exact overlap _ _ _ _ _ _ (by linarith : v+e/2 ≠ v)
    (slope z hz ha) (slope x hx (by simpa using he))

def window (c d k : ℝ → ℝ) (u y L : ℝ) : Set (ℝ × ℝ) :=
    {p | let n := p.2-y+k p.1*(u-p.1)
         0 < d p.1 ∧ 0 < n ∧ n < 2*d p.1*L ∧
         c p.1*n < 2*d p.1*(u-p.1) ∧ 2*d p.1*(u-p.1) < (c p.1+d p.1)*n}

theorem openWindow (c d k : ℝ → ℝ) (u y L : ℝ)
    (hc : Continuous c) (hd : Continuous d) (hk : Continuous k) :
    IsOpen (window c d k u y L) := by
  unfold window
  simp only [Set.ofPred_and]
  repeat' apply IsOpen.inter
  all_goals apply isOpen_lt <;> fun_prop

theorem windowPoint (c d k : ℝ → ℝ) (x y L : ℝ) (hd : 0 < d x) (hL : 0 < L) :
    ∃ u v : ℝ, (x,v) ∈ window c d k u y L := by
  let u := x+(L/2)*(c x+d x/2)
  let v := y+L*d x-k x*(u-x)
  refine ⟨u,v,?_⟩
  change 0 < d x ∧ 0 < v-y+k x*(u-x) ∧ _
  have hn : v-y+k x*(u-x)=L*d x := by unfold v; ring
  simp only [hn]
  have hp : 0 < L*d x := by positivity
  have hp2 : 0 < L*d x^2 := by positivity
  unfold u
  refine ⟨hd,hp,by linarith,?_,?_⟩ <;> linarith

theorem windowReads (c d k : ℝ → ℝ) (x u v y L h : ℝ) (R : ℝ → ℝ → ℝ)
    (hw : (x,v) ∈ window c d k u y L)
    (readout : ∀ s t : ℝ, 0 < s → s < L → c x < t → t < c x + d x →
        h * R (x+s*t) (y+s*(2*d x-k x*t)) = (1+s)*d x) :
    2*h*R u v = 2*d x + v-y + k x*(u-x) := by
  let n := v-y+k x*(u-x)
  let s := n/(2*d x)
  let t := (u-x)/s
  change 0 < d x ∧ 0 < n ∧ n < 2*d x*L ∧
         c x*n < 2*d x*(u-x) ∧ 2*d x*(u-x) < (c x+d x)*n at hw
  obtain ⟨hd,hn,hL,hl,hh⟩ := hw
  have hs : 0 < s := div_pos hn (by positivity)
  have hs' : s < L := (div_lt_iff₀ (by positivity : 0 < 2*d x)).mpr (by linarith)
  have ht : t = (2*d x*(u-x))/n := by unfold t s; field_simp
  have hl' : c x < t := by rw [ht]; exact (lt_div_iff₀ hn).mpr hl
  have hh' : t < c x+d x := by rw [ht]; exact (div_lt_iff₀ hn).mpr hh
  have eq : s*t=u-x := by unfold t; field_simp
  have es : s*(2*d x)=n := by unfold s; field_simp
  have eu : x+s*t=u := by linarith
  have ev : y+s*(2*d x-k x*t)=v := by
    unfold n at es
    linear_combination es - k x*eq
  have hr := readout s t hs hs' hl' hh'
  rw [eu,ev] at hr
  unfold n at es
  linear_combination 2*hr + es

theorem sideways (I : Set ℝ) (c d k h : ℝ → ℝ) (y L : ℝ)
    (hc : Continuous c) (hd : Continuous d) (hk : Continuous k)
    (R : ℝ → ℝ → ℝ) (x : ℝ) (hx : x ∈ I) (hp : 0 < d x) (hL : 0 < L)
    (readout : ∀ z ∈ I, ∀ s t : ℝ, 0 < s → s < L → c z < t → t < c z+d z →
       h z * R (z+s*t) (y+s*(2*d z-k z*t)) = (1+s)*d z) :
    ∃ e : ℝ, 0 < e ∧ ∀ z ∈ I, dist z x < e → h z = h x := by
  obtain ⟨u,v,hm⟩ := windowPoint c d k x y L hp hL
  apply localSlope I h k d R x u y v hx _ (openWindow c d k u y L hc hd hk) hm
  intro z w hz hw
  exact windowReads c d k z u w y L (h z) R hw (readout z hz)

theorem limitedRead (a b r j e : ℝ) (ha : |r-a| ≤ e) (hb : |j-b| ≤ e) :
    |a-b| ≤ 2*e + |r-j| := by
  obtain ⟨a1,a2⟩ := abs_le.mp ha
  obtain ⟨b1,b2⟩ := abs_le.mp hb
  apply abs_le.mpr
  constructor <;> linarith [le_abs_self (r-j),neg_le_abs (r-j)]

theorem finiteFloor (r e : ℝ) (ha : |r-2711/240000| ≤ e)
    (hb : |r-9/800| ≤ e) : 11/480000 ≤ e := by
  have h := limitedRead _ _ _ _ _ ha hb
  norm_num at h
  linarith

end Meeting

#print axioms Meeting.stressBalance
#print axioms Meeting.energyTime
#print axioms Meeting.energySpace
#print axioms Meeting.integrability
#print axioms Meeting.scaledCompatibility
#print axioms Meeting.massDerivative
#print axioms Meeting.momentum
#print axioms Meeting.spatial
#print axioms Meeting.twoBeams
#print axioms Meeting.selection
#print axioms Meeting.direction
#print axioms Meeting.fixedResponse
#print axioms Meeting.beamPrice
#print axioms Meeting.einsteinTide
#print axioms Meeting.dyad
#print axioms Meeting.recordThreshold
#print axioms Meeting.replyThreshold
#print axioms Meeting.delayControl
#print axioms Meeting.transverse
#print axioms Meeting.boostedRead
#print axioms Meeting.inversePair
#print axioms Meeting.overlap
#print axioms Meeting.localSlope
#print axioms Meeting.openWindow
#print axioms Meeting.windowPoint
#print axioms Meeting.windowReads
#print axioms Meeting.sideways
#print axioms Meeting.limitedRead
#print axioms Meeting.finiteFloor
