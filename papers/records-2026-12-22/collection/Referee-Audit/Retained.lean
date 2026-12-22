import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- The critical gains and the order comparison for all sign choices.
   The map is on three real moments. The iteration proof is in the paper. -/
namespace Retained

noncomputable section
def d : ℝ := 9 / 20
def lo : ℝ := 58000 / 1574361
def hi : ℝ := 6886000 / 9839223
def yP : ℝ := 3312 / 5465
def zP : ℝ := 34048 / 27325
def yM : ℝ := 12816 / 54455
def zM : ℝ := -238336 / 272275
def value (y z a b c : ℝ) : ℝ := a + y*b + z*c
def raw (y z a b u q : ℝ) : ℝ :=
  let p := a + b + 2*u
  let w := q*(a+u)
  value y z (a+p+2*w) (d^2*p) (d*(p+w))

theorem order : 0 < lo ∧ lo < (1:ℝ)/2 ∧ (1:ℝ)/2 < hi ∧ hi < 1 := by
  unfold lo hi
  norm_num

theorem repeat_identity (a b c u q : ℝ) :
    raw yP zP a b u q - 25/9 * value yP zP a b c =
    (25/9)*zP*(u-c)+(2+d*zP)*(q-lo)*(a+u) := by
  unfold raw value lo yP zP d
  ring

theorem alternate_identity (a b c u q : ℝ) :
    raw yM zM a b u q - 25/9 * value yM zM a b c =
    -(25/9)*zM*(u+c)+(2+d*zM)*(q-hi)*(a+u) := by
  unfold raw value hi yM zM d
  ring

theorem upper (a b c u q : ℝ) (hu : u ≤ c) :
    raw yP zP a b u q - 25/9 * value yP zP a b c ≤
    (2+d*zP)*(q-lo)*(a+u) := by
  rw [repeat_identity]
  unfold zP
  linarith

theorem lower (a b c u q : ℝ) (hu : -c ≤ u) :
    (2+d*zM)*(q-hi)*(a+u) ≤
    raw yM zM a b u q - 25/9 * value yM zM a b c := by
  rw [alternate_identity]
  unfold zM
  linarith

theorem bounds (a b c : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hb' : b ≤ d^2*a) (hc : 0 ≤ c) (hc' : c ≤ d*a) :
    a/2 ≤ value yP zP a b c ∧ value yP zP a b c ≤ 2*a ∧
    a/2 ≤ value yM zM a b c ∧ value yM zM a b c ≤ 2*a := by
  unfold d at hb' hc'
  unfold value yP zP yM zM
  constructor
  · linarith
  constructor
  · linarith
  constructor <;> linarith

theorem coherence_identity (a p c q : ℝ) :
    (a+p+2*q*c)*(d^2*p) - (d*(p+q*c))^2 =
    d^2*((a*p-c^2)+(1-q^2)*c^2) := by
  ring

theorem one_step (a p w : ℝ) (ha : 0 ≤ a) (hp : 0 ≤ p) (hw : 0 ≤ w) :
    d^2*p ≤ d^2*(a+p+2*w) ∧ 0 ≤ d*(p+w) ∧ d*(p+w) ≤ d*(a+p+2*w) := by
  unfold d
  constructor
  · linarith
  constructor <;> linarith

end
#print axioms order
#print axioms repeat_identity
#print axioms alternate_identity
#print axioms upper
#print axioms lower
#print axioms bounds
#print axioms coherence_identity
#print axioms one_step
end Retained
