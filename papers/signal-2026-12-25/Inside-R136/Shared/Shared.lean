import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Shared
noncomputable section

abbrev Pt := ℝ × ℝ
def go (t x y d k p : ℝ) (z : Pt) : Pt :=
  (t*z.1 + x*z.2+k, y*z.1+d*z.2+p)
def J (z : Pt) : Pt := (z.1,-z.2)
def flip (f : Pt → Pt) : Pt → Pt := fun z => J (f (J z))
def two (f : Pt → Pt) : Pt → Pt := fun z => f (flip f z)
def four (f : Pt → Pt) : Pt → Pt := fun z => f (two f (flip f z))
def Safe (f : Pt → Pt) : Prop :=
  0 ≤ (f (0,0)).1 ∧ ∃ z, f z = (0,0) ∧ 0 ≤ z.1
def EvenTest (f : Pt → Pt) : Prop :=
  (two f (f (0,0))).1 = (two f (flip f (0,0))).1
def L (t x k p : ℝ) := (1+t)*k-x*p

variable {t x y d k p : ℝ}

theorem squeeze {f : Pt → Pt} {s l : ℝ} (hs : 0 ≤ s)
    (e : ∀ z : Pt, (f z).1 = s*z.1+l) (h : Safe f) : l=0 := by
  obtain ⟨h0,z,hz,hp⟩ := h
  have w := e z
  rw [hz] at w
  rw [e] at h0
  simp only [mul_zero,zero_add] at h0
  linarith [mul_nonneg hs hp]

theorem step (z : Pt) :
    (two (go t x y d k p) z).1 =
    (t^2-x*y)*z.1+x*(d-t)*z.2+L t x k p := by
  simp only [two,go,flip,J,L]
  ring

theorem double (z : Pt) :
    (four (go t x y t k p) z).1 =
    (t^2-x*y)^2*z.1+(t^2-x*y+2*t-1)*L t x k p+2*(1-(t^2-x*y))*k := by
  simp only [four,two,go,flip,J,L]
  ring

-- Test AB on both mirror inputs. No assumption of a preferred pair of rays.
theorem equalDiagonal (ht : 0 < t) (hk : 0 < k) (hp : p ≠ 0)
    (hs : 0 < t^2-x*y) (h : Safe (two (go t x y d k p)))
    (ev : EvenTest (go t x y d k p)) :
    L t x k p=0 ∧ x ≠ 0 ∧ d=t := by
  unfold EvenTest at ev
  rw [step,step] at ev
  simp only [go,flip,J,mul_zero,zero_add] at ev
  have c : x*(d-t) = 0 := by
    apply (mul_eq_zero.mp (show x*(d-t)*p=0 by linarith)).resolve_right hp
  have w : L t x k p=0 := by
    apply squeeze hs.le _ h
    intro z
    rw [step,c,zero_mul,add_zero]
  have nx : x ≠ 0 := by
    intro e
    unfold L at w
    rw [e,zero_mul,sub_zero] at w
    exact (mul_pos (by positivity) hk).ne' w
  exact ⟨w,nx,sub_eq_zero.mp ((mul_eq_zero.mp c).resolve_left nx)⟩

theorem unit (ht : 0 < t) (hk : 0 < k) (hp : p ≠ 0)
    (hs : 0 < t^2-x*y) (h : Safe (two (go t x y d k p)))
    (ev : EvenTest (go t x y d k p)) (j : Safe (four (go t x y d k p))) :
    d=t ∧ x ≠ 0 ∧ (1+t)*k=x*p ∧ t^2-x*y=1 := by
  obtain ⟨l,nx,rfl⟩ := equalDiagonal ht hk hp hs h ev
  have e : 2*(1-(d^2-x*y))*k = 0 := by
    apply squeeze (sq_nonneg (d^2-x*y)) _ j
    intro z
    rw [double,l,mul_zero,add_zero]
  have e' := (mul_eq_zero.mp e).resolve_right hk.ne'
  exact ⟨rfl,nx,sub_eq_zero.mp l,by linarith⟩

-- kappa and the scale are inferred, not fixed by the minimum.
theorem conic (ht : 0 < t) (hk : 0 < k) (nx : x ≠ 0)
    (l : (1+t)*k=x*p) (s : t^2-x*y=1) :
    0 < p/x ∧ t^2-(y/x)*x^2=1 ∧
    p^2=2*(p/x)*k+(y/x)*k^2 ∧
    (go t x y t k p (go t x y t k p (0,0))).1=2*(1+t)*k := by
  have tp : 0 < x*p := by rw [← l]; positivity
  have a : y*k=(t-1)*p := by
    apply mul_left_cancel₀ nx
    linear_combination -k*s + (t-1)*l
  refine ⟨?_,?_,?_,?_⟩
  · rw [show p/x=x*p/x^2 by field_simp]
    exact div_pos tp (sq_pos_of_ne_zero nx)
  · field_simp
    linarith
  · field_simp
    linear_combination -p*l - k*a
  · simp only [go,mul_zero,zero_add]
    linarith

def Ray (t x y d j : ℝ) : Prop := y+d*j=j*(t+x*j)

theorem channel {j : ℝ} (hr : Ray t x y t j) (s : t^2-x*y=1) :
    y=x*j^2 ∧ Ray t x y t (-j) ∧ (t+x*j)*(t-x*j)=1 := by
  unfold Ray at *
  refine ⟨by linarith, by linarith, ?_⟩
  linear_combination s + x*hr

theorem slope (hk : 0 < k) (ev : EvenTest (go t x y d k p))
    (rise : (two (go t x y d k p) (0,0)).1 <
      (two (go t x y d k p) (go t x y d k p (0,0))).1) :
    0 < t^2-x*y := by
  unfold EvenTest at ev
  rw [step,step] at ev rise
  simp only [go,flip,J,mul_zero,add_zero,zero_add] at ev rise
  apply pos_of_mul_pos_left _ hk.le
  linarith

theorem oneSignal (ht : 0 < t) (hk : 0 < k) (hp : p ≠ 0)
    (ev : EvenTest (go t x y d k p))
    (rise : (two (go t x y d k p) (0,0)).1 <
      (two (go t x y d k p) (go t x y d k p (0,0))).1)
    (h : Safe (two (go t x y d k p))) (j : Safe (four (go t x y d k p)))
    (ray : Ray t x y d 1) :
    d=t ∧ y=x ∧ (t+x)*(t-x)=1 ∧ 1<t ∧
    (go t x y d k p (go t x y d k p (0,0))).1>4*k ∧
    ∃ M, 0 < M ∧ p=M*x ∧ k=M*(t-1) ∧ (M+k)^2-p^2=M^2 := by
  obtain ⟨hd,nx,l,s⟩ := unit ht hk hp (slope hk ev rise) h ev j
  subst d
  obtain ⟨eq,_,pr⟩ := channel ray s
  simp only [one_pow,mul_one] at pr eq
  subst y
  have big : 1 < t := by nlinarith [sq_pos_of_ne_zero nx]
  obtain ⟨pm,_,shell,aa⟩ := conic ht hk nx l s
  rw [div_self nx] at shell
  refine ⟨rfl,rfl,pr,big,by nlinarith, p/x,pm,?_,?_,?_⟩
  · field_simp
  · field_simp
    apply mul_left_cancel₀ nx
    linear_combination -k*s + (t-1)*l
  · linarith

end
end Shared

#print axioms Shared.squeeze
#print axioms Shared.step
#print axioms Shared.double
#print axioms Shared.equalDiagonal
#print axioms Shared.unit
#print axioms Shared.conic
#print axioms Shared.channel
#print axioms Shared.slope
#print axioms Shared.oneSignal
