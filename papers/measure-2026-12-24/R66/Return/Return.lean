import Mathlib.MeasureTheory.Integral.IntervalIntegral.Periodic
import Mathlib.Topology.Instances.AddCircle.DenseSubgroup
import Mathlib.Analysis.SpecialFunctions.Exp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FunProp
open Function Set
namespace LocalReturn
noncomputable section

theorem translated {A : ℝ → ℝ} {h k q r d : ℝ}
    (hp : 0 < h) (hi : Irrational (k/h)) (ha : Continuous A)
    (per : Periodic A h) (neq : q ≠ r)
    (step : ∀ s, q*A (s+k)+r*A (s-k)=2*d*A s) (x : ℝ) :
    A x = A 0 := by
  let G (s : ℝ) := (q-r)*((q+r)*((A (s+k))^2+(A s)^2)-4*d*A (s+k)*A s)
  have gc : Continuous G := by unfold G; fun_prop
  have gp : Periodic G h := by
    intro s
    unfold G
    rw [add_right_comm s h k, per s, per (s+k)]
  have diff (s : ℝ) : G (s-k) - G s = ((q-r)*(A (s+k)-A (s-k)))^2 := by
    unfold G
    rw [sub_add_cancel]
    linear_combination (-2*(q-r)*(A (s+k)-A (s-k))) * step s
  have eq (s : ℝ) : A (s+k) = A (s-k) := by
    by_contra ne
    have lt : G s < G (s-k) := by
      rw [← sub_pos, diff]
      exact sq_pos_of_ne_zero (mul_ne_zero (sub_ne_zero.mpr neq) (sub_ne_zero.mpr ne))
    have le (u : ℝ) : G u ≤ G (u-k) := by
      rw [← sub_nonneg, diff]
      exact sq_nonneg _
    have gt := intervalIntegral.integral_lt_integral_of_continuousOn_of_le_of_exists_lt
      (f:=G) (g:=fun t => G (t-k)) (lt_add_of_pos_right s hp) gc.continuousOn
      (gc.comp (continuous_id.sub continuous_const)).continuousOn (fun t _ => le t)
      ⟨s, ⟨le_rfl,le_add_of_nonneg_right hp.le⟩, lt⟩
    rw [intervalIntegral.integral_comp_sub_right, show s+h-k = s-k+h by ring,
        gp.intervalIntegral_add_eq (s-k) s] at gt
    exact lt_irrefl _ gt
  have p2 : Periodic A (2*k) := by
    intro s
    rw [show s+2*k=s+k+k by ring, eq (s+k),add_sub_cancel_right]
  have irr : Irrational ((2*k)/h) := by
    rw [mul_div_assoc]
    simpa using hi.natCast_mul (m:=2) (by norm_num)
  have hd : Dense (AddSubgroup.closure ({2*k,h} : Set ℝ) : Set ℝ) :=
    dense_addSubgroupClosure_pair_iff.mpr irr
  have ss : (AddSubgroup.closure ({2*k,h} : Set ℝ) : Set ℝ) ⊆ {s | A s=A 0} := by
    intro y hy
    have py : Periodic A y := by
      refine AddSubgroup.closure_induction (p:=fun z _ => Periodic A z) ?_ ?_ ?_ ?_ hy
      · intro z hz
        simp only [mem_insert_iff,mem_singleton_iff] at hz
        rcases hz with rfl|rfl
        · exact p2
        · exact per
      · intro s
        rw [add_zero]
      · exact fun _ _ _ _ a b => a.add_period b
      · exact fun _ _ a => a.neg
    simpa using py 0
  exact closure_minimal ss (isClosed_eq ha continuous_const) (hd x)

theorem component {f : ℝ → ℝ} {h k t d : ℝ}
    (hp : 0 < h) (kp : 0 < k) (hi : Irrational (k/h)) (ha : Continuous f)
    (ht : t ≠ 0)
    (step : ∀ s, f (s+h)+f (s-h)=(Real.exp (t*h)+Real.exp (-t*h))*f s)
    (other : ∀ s, f (s+k)+f (s-k)=2*d*f s) (x : ℝ) :
    f (x+h)-Real.exp (-t*h)*f x = Real.exp (t*x)*(f h-Real.exp (-t*h)*f 0) := by
  let A (s : ℝ) := Real.exp (-t*s)*(f (s+h)-Real.exp (-t*h)*f s)
  have ct : Continuous A := by unfold A; fun_prop
  have per : Periodic A h := by
    intro s
    have e := step (s+h)
    rw [add_sub_cancel_right] at e
    unfold A
    rw [mul_add, Real.exp_add, neg_mul t h,Real.exp_neg]
    rw [neg_mul t h,Real.exp_neg] at e
    rw [show f (s+h+h)=(Real.exp (t*h)+(Real.exp (t*h))⁻¹)*f (s+h)-f s by linarith]
    have p := Real.exp_pos (t*h)
    field_simp
    ring
  have ne : Real.exp (t*k) ≠ Real.exp (-t*k) := by
    rw [Ne, Real.exp_eq_exp, neg_mul]
    exact fun he => (mul_ne_zero ht kp.ne') (by linarith)
  have law (s : ℝ) : Real.exp (t*k)*A (s+k)+Real.exp (-t*k)*A (s-k)=2*d*A s := by
    unfold A
    rw [← mul_assoc,← Real.exp_add,← mul_assoc (Real.exp (-t*k)),← Real.exp_add,
        show t*k+ -t*(s+k) = -t*s by ring, show -t*k+ -t*(s-k) = -t*s by ring,
        add_right_comm s k h, show s-k+h=s+h-k by ring]
    linear_combination Real.exp (-t*s)*other (s+h) - Real.exp (-t*s)*Real.exp (-t*h)*other s
  have hr := translated hp hi ct per ne law x
  unfold A at hr
  rw [mul_zero,Real.exp_zero,one_mul,zero_add,neg_mul t x,Real.exp_neg] at hr
  rw [← hr,← mul_assoc,mul_inv_cancel₀ (Real.exp_pos (t*x)).ne', one_mul]

theorem two_readings {f : ℝ → ℝ} {h k t d : ℝ}
    (hp : 0 < h) (kp : 0 < k) (hi : Irrational (k/h)) (ha : Continuous f)
    (ht : 0 < t)
    (step : ∀ s, f (s+h)+f (s-h)=(Real.exp (t*h)+Real.exp (-t*h))*f s)
    (other : ∀ s, f (s+k)+f (s-k)=2*d*f s) :
    ∃ a b : ℝ, ∀ x, f x = a * Real.exp (t*x) + b * Real.exp (-t*x) := by
  let p := Real.exp (t*h)
  let r := Real.exp (-t*h)
  have pos : 0 < p-r := by
    unfold p r
    rw [sub_pos, Real.exp_lt_exp, neg_mul]
    linarith [mul_pos ht hp]
  refine ⟨(f h-r*f 0)/(p-r), (p*f 0-f h)/(p-r), ?_⟩
  intro x
  have ea := component hp kp hi ha ht.ne' step other x
  have rev : ∀ s, f (s+h)+f (s-h)=(Real.exp (-t*h)+Real.exp (- -t*h))*f s := by
    intro s
    rw [neg_neg,add_comm (Real.exp (-t*h)), step]
  have eb := component hp kp hi ha (neg_ne_zero.mpr ht.ne') rev other x
  rw [neg_neg] at eb
  change f (x+h)-r*f x = _*(f h-r*f 0) at ea
  change f (x+h)-p*f x = _*(f h-p*f 0) at eb
  rw [neg_mul t x] at eb
  field_simp
  linear_combination ea - eb

theorem composition (x y : ℝ) (hx : 0 < x) (hy : 0 < y) :
    (x*y-1)/(x*y+1) =
    ((x-1)/(x+1)+(y-1)/(y+1))/(1+(x-1)/(x+1)*((y-1)/(y+1))) := by
  have hn : 1+(x-1)/(x+1)*((y-1)/(y+1)) ≠ 0 := by
    have hp : 0 < (x+1)*(y+1) := by positivity
    have h : 0 < 1+(x-1)/(x+1)*((y-1)/(y+1)) := by
      apply pos_of_mul_pos_right _ hp.le
      field_simp
      nlinarith [mul_pos hx hy]
    exact h.ne'
  rw [eq_div_iff hn]
  field_simp
  ring

theorem scale_cancel (a b c g : ℝ) (hg : g ≠ 0) :
    (g*a+g*c)/(2*(g*b))=(a+c)/(2*b) := by
  rw [← mul_add,← mul_assoc, mul_comm 2 g, mul_assoc,
    mul_div_mul_left _ _ hg]

theorem held_out (l x c y r d : ℝ) (a : l+c=2*d*x)
    (b : x+y=2*d*c) (e : c+r=2*d*y) :
    l+r=2*(2*d^2-1)*c := by
  linear_combination a + 2*d*b + e

theorem shorter {l u m v r c d a : ℝ} (hc : 1/2 < c)
    (ratio : (2*c-1)*a=d)
    (left : l+v=2*c*u) (right : u+r=2*c*v) (long : l+r=2*d*m) :
    u+v=2*a*m := by
  apply mul_left_cancel₀ (show 2*c-1 ≠ 0 by linarith)
  linear_combination - left - right + long - 2*m*ratio

theorem extend_left {l x m y r a : ℝ} (wide : l+r=2*(2*a^2-1)*m)
    (mid : x+y=2*a*m) (right : m+r=2*a*y) :
    l+m=2*a*x := by
  linear_combination wide - 2*a*mid - right

theorem nine_samples {x₀ x₁ x₂ x₃ x₄ x₅ x₆ x₇ x₈ c d : ℝ}
    (hc : 1/2 < c) (hd : 0 < d) (hx : 0 < x₄)
    (e₂ : x₀+x₄=2*c*x₂) (e₃ : x₁+x₅=2*c*x₃)
    (e₄ : x₂+x₆=2*c*x₄) (e₅ : x₃+x₇=2*c*x₅) (e₆ : x₄+x₈=2*c*x₆)
    (t₃ : x₀+x₆=2*d*x₃) (t₄ : x₁+x₇=2*d*x₄) (t₅ : x₂+x₈=2*d*x₅) :
    ∃ a : ℝ, (1 < c → 1 < a) ∧ a=d/(2*c-1) ∧ c=2*a^2-1 ∧ d=4*a^3-3*a ∧
    x₀+x₂=2*a*x₁ ∧ x₁+x₃=2*a*x₂ ∧ x₂+x₄=2*a*x₃ ∧
    x₃+x₅=2*a*x₄ ∧ x₄+x₆=2*a*x₅ ∧ x₅+x₇=2*a*x₆ ∧ x₆+x₈=2*a*x₇ := by
  let a := d/(2*c-1)
  have hp : 0 < 2*c-1 := by linarith
  have pos : 0 < a := div_pos hd hp
  have ratio : (2*c-1)*a=d := mul_div_cancel₀ d hp.ne'
  have b₃ := shorter hc ratio e₂ e₄ t₃
  have b₄ := shorter hc ratio e₃ e₅ t₄
  have b₅ := shorter hc ratio e₄ e₆ t₅
  have h := held_out x₂ x₃ x₄ x₅ x₆ a b₃ b₄ b₅
  have eq : c=2*a^2-1 := by
    apply mul_right_cancel₀ hx.ne'
    linear_combination (h - e₄)/2
  have one : 1 < c → 1 < a := by
    intro hlt
    by_contra! he
    nlinarith
  have triple : d=4*a^3-3*a := by
    linear_combination -ratio + 2*a*eq
  rw [eq] at e₂ e₃ e₅ e₆
  have b₂ := extend_left e₃ b₃ b₄
  have b₁ := extend_left e₂ b₂ b₃
  have b₆ : x₅+x₇=2*a*x₆ := by linear_combination e₅ - 2*a*b₅ - b₄
  have b₇ : x₆+x₈=2*a*x₇ := by linear_combination e₆ - 2*a*b₆ - b₅
  exact ⟨a,one,rfl,eq,triple,b₁,b₂,b₃,b₄,b₅,b₆,b₇⟩

theorem eight_samples :
    ∃ x₀ x₁ x₂ x₃ x₄ x₅ x₆ x₇ c d : ℝ, 1 < c ∧ 1 < d ∧
    0 < x₀ ∧ 0 < x₁ ∧ 0 < x₂ ∧ 0 < x₃ ∧ 0 < x₄ ∧ 0 < x₅ ∧ 0 < x₆ ∧ 0 < x₇ ∧
    x₀+x₄=2*c*x₂ ∧ x₁+x₅=2*c*x₃ ∧ x₂+x₆=2*c*x₄ ∧ x₃+x₇=2*c*x₅ ∧
    x₀+x₆=2*d*x₃ ∧ x₁+x₇=2*d*x₄ ∧
    ¬∃ a : ℝ, x₀+x₂=2*a*x₁ ∧ x₂+x₄=2*a*x₃ := by
  refine ⟨3,3,2,2,2,2,3,3,5/4,3/2,?_⟩
  norm_num
  intro a h
  linarith

theorem weighted {l u m v r b c d : ℝ}
    (left : l+v=2*b*u) (right : u+r=2*c*v) (long : l+r=2*d*m) :
    (2*b-1)*u+(2*c-1)*v=2*d*m := by
  linear_combination -left - right + long

end
end LocalReturn
#print axioms LocalReturn.translated
#print axioms LocalReturn.component
#print axioms LocalReturn.two_readings
#print axioms LocalReturn.composition
#print axioms LocalReturn.scale_cancel
#print axioms LocalReturn.held_out
#print axioms LocalReturn.shorter
#print axioms LocalReturn.extend_left
#print axioms LocalReturn.nine_samples
#print axioms LocalReturn.eight_samples
#print axioms LocalReturn.weighted
