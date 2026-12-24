import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Abel
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- R108, selected exact algebra. Analytic estimates and dynamics are in the text. -/
namespace BO108
noncomputable section

section Transport
variable {G : Type*} [Group G]

theorem tree_path (frame : ℕ → G) (k : ℕ) :
    (List.range k).foldl (fun g j => (frame (j+1) * (frame j)⁻¹) * g) 1 =
    frame k * (frame 0)⁻¹ := by
  induction k with
  | zero => simp
  | succ n ih => rw [List.range_succ,List.foldl_append,ih]; simp [mul_assoc]

theorem loop_return (frame : ℕ → G) (k : ℕ) (h : frame k = frame 0) :
    (List.range k).foldl (fun g j => (frame (j+1) * (frame j)⁻¹) * g) 1 = 1 := by
  rw [tree_path, h, mul_inv_cancel]

theorem mirrored (a b w : G) (hw : w*w=1) :
    (w*a⁻¹*w)*(w*b⁻¹*w) = w*(b*a)⁻¹*w := by
  simp only [mul_inv_rev,mul_assoc]
  rw [← mul_assoc w w (b⁻¹*w), hw, one_mul]

theorem write (go back w : G) (hw : w*w=1) :
    w*((w*back⁻¹*w)*go) = back⁻¹*w*go := by
  rw [← mul_assoc,← mul_assoc,← mul_assoc, hw,one_mul]

theorem survives (go w : G) (h : w ≠ 1) : go⁻¹*w*go ≠ 1 := by
  intro he
  have hh := congrArg (fun x => go*x*go⁻¹) he
  exact h (by simpa [mul_assoc] using hh)

theorem cross (past varied frozen : G) :
    (varied*past)⁻¹*(varied*frozen) = past⁻¹*frozen := by
  simp [mul_assoc]

end Transport

section Algebra
variable {D : Type*} [Ring D]

theorem tip (w : D) (h : w*w=1) :
    (1+w)*(1-w) = 0 ∧ (1+w)*(1+w) = 2*(1+w) := by
  rw [two_mul]
  constructor <;> simp only [mul_sub,add_mul,mul_add,h,one_mul,mul_one] <;> abel

theorem flip (u o : D) (hu : u*u=1) (ho : u*o= -(o*u)) :
    u*o*u = -o := by rw [ho,neg_mul,mul_assoc,hu,mul_one]

theorem unchanged (u o : D) (hu : u*u=1) (ho : u*o=o*u) :
    u*o*u = o := by rw [ho,mul_assoc,hu,mul_one]

theorem parity (u a b : D) (hu : u*u=1) (ha : u*a= -(a*u))
    (hb : u*b= -(b*u)) : u*(a*b)*u = a*b := by
  rw [← mul_assoc u a b, ha, neg_mul, mul_assoc a u b, hb, mul_neg, neg_neg,
    mul_assoc, mul_assoc b u u,hu,mul_one]

end Algebra

theorem no_gain (p q : ℝ) (h : p=q) : (p+(1-q))/2 = 1/2 := by linarith

theorem echo_test (a b c g : ℝ) (hg : g ≠ 0) (hb : b ≠ 0) :
    (( (g*a)^3+(g*c)^3)/(2*(g*b)^3))^2 =
      ((a^3+c^3)/(2*b^3))^2 := by
  congr 1
  field_simp

theorem score_gap (e b : ℝ) (he : e ≤ ((1001:ℝ)/999)^6)
    (hb : 1.06 ≤ b*((1001:ℝ)/999)^6) : e < 1.03 ∧ 1.03 < b := by
  constructor <;> linarith

theorem relief (rho k s : ℝ) (hs : 0 ≤ s) (hk : 0 ≤ k)
    (h : k/2+s ≤ rho) : 0 ≤ k/3 ∧ k/3 ≤ 2*rho/3 := by
  constructor <;> linarith

theorem stiff (r a p : ℝ) (hr : 0 < r+a) (hp : |p| ≤ a) :
    0 ≤ 1-((r+a)+(r+p))/(2*(r+a)) ∧
    1-((r+a)+(r+p))/(2*(r+a)) ≤ a/(r+a) := by
  obtain ⟨l,u⟩ := abs_le.mp hp
  constructor <;> field_simp <;> linarith

theorem pressure_recovery (k v g r : ℝ) (hc : r+(k+v)=g) :
    k/3 = (g-r-v)/3 := by linarith

theorem work (k v h r dr dk dv dh : ℝ)
    (hh : h=k/r+v) (hr : r ≠ 0) (hd : dh = -k*dr/r^2)
    (hd2 : dh = dk/r-k*dr/r^2+dv) :
    dr*h+r*dh=dr*v ∧ dk+r*dv=0 := by
  constructor
  · rw [hh,hd]; field_simp; ring
  · rw [hd] at hd2
    field_simp at hd2
    apply mul_left_cancel₀ hr
    linarith

theorem log_error (d b : ℝ) (hd : |d| ≤ 0.0000192)
    (hb : |b| ≤ 0.000001) : |(b-d)/6| < 0.00001 := by
  obtain ⟨l,u⟩ := abs_le.mp hd
  obtain ⟨l',u'⟩ := abs_le.mp hb
  rw [abs_lt]
  constructor <;> linarith

theorem journey_error (p a : ℝ) (hp : 0 ≤ p) (hu : p ≤ 0.01432)
    (ha : 0 ≤ a) (hb : a ≤ 1.415*(0.0000151+0.00000001+0.000027)) :
    (p+a)^2 < 0.00021 := by
  have h : p+a < 0.0144 := by linarith
  nlinarith [mul_pos (show 0 < 0.0144-(p+a) by linarith)
                     (show 0 < 0.0144+(p+a) by linarith)]

theorem joint_error (p q a : ℝ) (hp : p ≤ 9.34/10^9)
    (hq : q ≤ 5.2/10^11) (ha : a ≤ 1/10^13) :
    p+q+a < 1/10^8 := by linarith

theorem light_tail (d t m s : ℝ) (ht : 0 ≤ t) (hm : 0 ≤ m)
    (hs : s ≤ 202) (hf : m*t ≤ 3*d/1000) :
    -6*d+2*m*s*t ≤ -4.78*d := by
  nlinarith only [hf, mul_nonneg hm ht,mul_le_mul_of_nonneg_right hs (mul_nonneg hm ht)]

theorem cutoff_cost (x y L : ℝ) (h : 0 ≤ L) :
    2*x*y*L ≤ (x^2+y^2)*L := by
  exact mul_le_mul_of_nonneg_right (by nlinarith [sq_nonneg (x-y)]) h

/- A clock with a bounded ratio, and the order-only obstruction. -/
def gap (x y z r : ℝ) := (r*x+z)/(1+r)-y

theorem ratio_mono (x y z r s : ℝ) (hr : 0 < r) (hs : 0 < s) :
    gap x y z s ≤ gap x y z r ↔ (s-r)*(x-z) ≤ 0 := by
  unfold gap
  rw [sub_le_sub_iff_right]
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  constructor <;> intro h <;> linarith

theorem exact_fit (x y z r e : ℝ) (hr : 0 < r) (he : 0 ≤ e) :
    (∃ a b c : ℝ, |x-a| ≤ e ∧ |y-b| ≤ e ∧ |z-c| ≤ e ∧ gap a b c r ≤ 0)
    ↔ gap x y z r ≤ 2*e := by
  unfold gap
  constructor
  · rintro ⟨a,b,c,hx,hy,hz,h⟩
    have m := mul_le_mul_of_nonneg_left (abs_le.mp hx).2 (le_of_lt hr)
    have n := mul_le_mul_of_nonneg_left (abs_le.mp hy).1 (le_of_lt hr)
    have b1 := (abs_le.mp hy).1
    have c1 := (abs_le.mp hz).2
    field_simp at h ⊢
    linarith
  · intro h
    refine ⟨x-e,y+e,z-e,?_,?_,?_,?_⟩
    · simp [abs_of_nonneg he]
    · simp [abs_of_nonneg he]
    · simp [abs_of_nonneg he]
    · field_simp at h ⊢
      linarith

theorem critical_ratio (x y z k e : ℝ) (hk : 0 < k) (h : 0 < y-x+2*e) :
    gap x y z k ≤ 2*e ↔ (z-y-2*e)/(y-x+2*e) ≤ k := by
  rw [div_le_iff₀ h]
  unfold gap
  field_simp
  constructor <;> intro h' <;> linarith

theorem valley (a b c x y z e : ℝ) (h : min a c ≤ b)
    (ha : |x-a| ≤ e) (hb : |y-b| ≤ e) (hc : |z-c| ≤ e) :
    min x z - y ≤ 2*e := by
  rcases le_total a c with h1|h1
  · rw [min_eq_left h1] at h
    linarith [(abs_le.mp ha).2,(abs_le.mp hb).1,min_le_left x z]
  · rw [min_eq_right h1] at h
    linarith [(abs_le.mp hc).2,(abs_le.mp hb).1,min_le_right x z]

theorem valley_witness (x l r e : ℝ) (hl : x ≤ l) (hr : x ≤ r)
    (hv : min l r - x ≤ 2*e) : |x-(min l r-e)| ≤ e := by
  have h := le_min hl hr
  rw [abs_le]
  constructor <;> linarith

theorem peak_shape (a b c d f g : ℝ) (ha : a ≤ b)
    (hf : g ≤ f) :
    min (min a d) (min c g) ≤ min b f := by
  exact le_min (le_trans (min_le_left _ _) (le_trans (min_le_left _ _) ha))
    (le_trans (min_le_right _ _) (le_trans (min_le_right _ _) hf))

end
end BO108

#print axioms BO108.tree_path
#print axioms BO108.loop_return
#print axioms BO108.mirrored
#print axioms BO108.write
#print axioms BO108.survives
#print axioms BO108.cross
#print axioms BO108.tip
#print axioms BO108.flip
#print axioms BO108.unchanged
#print axioms BO108.parity
#print axioms BO108.no_gain
#print axioms BO108.echo_test
#print axioms BO108.score_gap
#print axioms BO108.relief
#print axioms BO108.stiff
#print axioms BO108.pressure_recovery
#print axioms BO108.work
#print axioms BO108.log_error
#print axioms BO108.journey_error
#print axioms BO108.joint_error
#print axioms BO108.light_tail
#print axioms BO108.cutoff_cost
#print axioms BO108.ratio_mono
#print axioms BO108.exact_fit
#print axioms BO108.critical_ratio
#print axioms BO108.valley
#print axioms BO108.valley_witness
#print axioms BO108.peak_shape
