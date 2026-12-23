import Bridge
open BoundedObserver
namespace ScalePort

noncomputable def twice (a : ℝ) := eadd a a
noncomputable def four (a : ℝ) := twice (twice a)

theorem oddsDouble (a : ℝ) :
    (1+twice a)*(1-a)^2=(1-twice a)*(1+a)^2 := by
  unfold twice eadd
  have h : 1+a*a ≠ 0 := by nlinarith [sq_nonneg a]
  field_simp
  ring

theorem inRange (a : ℝ) (lo : -1<a) (hi : a<1) : -1<twice a ∧ twice a<1 :=
  ⟨neg_one_lt_eadd lo hi lo hi,eadd_lt_one lo hi lo hi⟩

theorem fourRap (a : ℝ) (lo : -1<a) (hi : a<1) :
    rap (four a)=4*rap a := by
  obtain ⟨u,v⟩ := inRange a lo hi
  unfold twice at u v
  unfold four twice
  rw [rap_eadd u v u v,rap_eadd lo hi lo hi]
  ring

theorem fourEq (a : ℝ) :
    (1+four a)*(1-a)^4=(1-four a)*(1+a)^4 := by
  unfold four twice eadd
  have ha : 0 < 1+a*a := by nlinarith [sq_nonneg a]
  have hb : 0 < 1+((a+a)/(1+a*a))*((a+a)/(1+a*a)) :=
    by nlinarith [sq_nonneg ((a+a)/(1+a*a))]
  field_simp
  ring

theorem fitted (a p q d : ℝ)
    (pos : 0<d)
    (hm : p*(1-a)^4*(1-q)=q*(1+a)^4*(1-p))
    (base : d=p+q-2*p*q) :
    (p-q)/d=four a := by
  have eq := fourEq a
  have k : 0 < (1+a)^4+(1-a)^4 := by
    rw [show (1+a)^4+(1-a)^4 = 2+12*a^2+2*a^4 by ring]
    positivity
  apply (div_eq_iff pos.ne').mpr
  apply mul_right_cancel₀ k.ne'
  rw [base]
  linear_combination 2*hm - (p+q-2*p*q)*eq

theorem commonOdds (p q k g a : ℝ) (h : g≠0)
    (pm : p*k=g*(1+a)^4*(1-p))
    (pp : q*k=g*(1-a)^4*(1-q)) :
    p*(1-a)^4*(1-q)=q*(1+a)^4*(1-p) := by
  apply mul_left_cancel₀ h
  linear_combination q*pm - p*pp

theorem commonShift (p q k g a : ℝ) (lo : -1<a) (hi : a<1) (h : g≠0)
    (pm : p*k=g*(1+a)^4*(1-p))
    (pp : q*k=g*(1-a)^4*(1-q))
    (base : 0<p+q-2*p*q) :
    rap ((p-q)/(p+q-2*p*q))=4*rap a := by
  rw [fitted a p q _ base (commonOdds p q k g a h pm pp) rfl,fourRap a lo hi]

theorem oneSetting (a b p q : ℝ) (a₀ : -1<a) (a₁ : a<1)
    (b₀ : -1<b) (b₁ : b<1)
    (ha : rap ((p-q)/(p+q-2*p*q))=4*rap a)
    (hb : rap ((p-q)/(p+q-2*p*q))=4*rap b) : a=b :=
  rap_injOn a₀ a₁ b₀ b₁ (by linarith)

theorem affine (A B e f r t : ℝ) (de : e≠f)
    (h : r=A-B*e) (k : t=A-B*f) :
    (r-t)/(f-e)=B ∧ (r*f-t*e)/(f-e)=A := by
  have hf := sub_ne_zero.mpr (Ne.symm de)
  rw [h,k]
  constructor <;> apply (div_eq_iff hf).mpr <;> ring

theorem third (A B e f x : ℝ) :
    (f-e)*(A-B*x)=(f-x)*(A-B*e)+(x-e)*(A-B*f) := by ring

theorem complexParts (s h b w y : ℝ) (hi : b = -2*s*h)
    (hr : w=s*(1-h^2)) (radius : y=s*(1+h^2)) :
    w^2+b^2=y^2 ∧ -b=h*(w+y) := by
  rw [hi,hr,radius]
  constructor <;> ring

theorem recover (s a g b w y : ℝ) (hs : 0<s) (ha : 0<a)
    (hi : b = -2*s*(a*g)) (hr : w=s*(1-(a*g)^2))
    (radius : y=s*(1+(a*g)^2)) :
    -b/((y+w)*a)=g := by
  have hp : 0<y+w := by rw [hr,radius];linarith
  apply (div_eq_iff (mul_pos hp ha).ne').mpr
  rw [hi,hr,radius]
  ring

theorem balancedDegeneracy (a g : ℝ) :
    (a/2)*(2*g) = a*g := by ring

theorem gap (s a f : ℝ) (h : s*(1-a^2)=1) (v : f=1-a^2)
    (lo : 0<a) (hi : a<1) : f<1 ∧ 1<s := by
  have hp : 0<1-a^2 := by nlinarith
  constructor
  · nlinarith
  · apply lt_of_mul_lt_mul_right _ hp.le
    rw [h];nlinarith

structure Model (p q r i y : ℝ) where
  a : ℝ
  gain : ℝ
  factor : ℝ
  k : ℝ
  g : ℝ
  a₀ : 0<a
  a₁ : a<1
  nonzero : g≠0
  pm : p*k=g*(1+a)^4*(1-p)
  pp : q*k=g*(1-a)^4*(1-q)
  hs : 0<factor
  hr : r=factor*(1-(a*gain)^2)
  hi : i = -2*factor*(a*gain)
  radius : y=factor*(1+(a*gain)^2)

theorem identified {p q r i y : ℝ} (m n : Model p q r i y)
    (denom : 0<p+q-2*p*q) : m.a=n.a ∧ m.gain=n.gain := by
  have lo : -1 < m.a := by linarith [m.a₀]
  have ln : -1 < n.a := by linarith [n.a₀]
  have equal := oneSetting _ _ p q lo m.a₁ ln n.a₁
    (commonShift _ _ _ _ _ lo m.a₁ m.nonzero m.pm m.pp denom)
    (commonShift _ _ _ _ _ ln n.a₁ n.nonzero n.pm n.pp denom)
  have hm := recover _ _ _ _ _ _ m.hs m.a₀ m.hi m.hr m.radius
  have hn := recover _ _ _ _ _ _ n.hs n.a₀ n.hi n.hr n.radius
  rw [equal] at hm
  exact ⟨equal,hm.symm.trans hn⟩

#print axioms oddsDouble
#print axioms inRange
#print axioms fourRap
#print axioms fourEq
#print axioms fitted
#print axioms commonOdds
#print axioms commonShift
#print axioms oneSetting
#print axioms affine
#print axioms third
#print axioms complexParts
#print axioms recover
#print axioms balancedDegeneracy
#print axioms gap
#print axioms identified
end ScalePort
