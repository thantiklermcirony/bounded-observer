import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Mathlib.Data.Finset.Card

/-! Selection by a second observation. Masks are two-element sets.
An arbitrary real additive functional represents the signed trace. -/
noncomputable section
namespace Visits472
section Words
variable {ι R : Type*} [Fintype ι] [DecidableEq ι] [Ring R]

theorem joint_sign (u x y : R) (a : u*u=1) :
    u*(x*y)*u = (u*x*u)*(u*y*u) := by
  calc
    _ = u*x*(u*u)*y*u := by rw [a,mul_one,mul_assoc u x y]
    _ = _ := by noncomm_ring

theorem balanced (u : R) (t : R →+ ℝ) (a : u*u=1)
    (ht : ∀ x, t (u*x*u) = -t x) : t 1 = 0 := by
  have h := ht 1
  rw [mul_one,a] at h
  linarith

theorem trace_flip (u m : R) (a : u*u=1) (b : u*m = -(m*u))
    (t : R →+ ℝ) (cyclic : ∀ x y, t (x*y) = t (y*x)) (z : R) :
    t (m*(u*z*u)) = -t (m*z) := by
  calc
    _ = t ((m*u*z)*u) := by simp only [mul_assoc]
    _ = t (u*(m*u*z)) := cyclic _ _
    _ = t ((u*m)*u*z) := by simp only [mul_assoc]
    _ = _ := by rw [b,neg_mul,mul_assoc m u u,a,mul_one,neg_mul,map_neg]

theorem single_vanish (u : ι → R) (t : R →+ ℝ)
    (ht : ∀ i x, t (u i*x*u i) = -t x)
    (s : Finset ι) (x : R) (hs : s.card = 2)
    (hx : ∀ i, u i*x*u i = if i ∈ s then -x else x)
    (hn : Fintype.card ι ≠ 2) : t x = 0 := by
  by_contra bad
  apply hn
  have allmem : s = Finset.univ := by
    apply Finset.eq_univ_iff_forall.mpr
    intro i
    by_contra hi
    have h := ht i x
    rw [hx,ite_eq_right hi] at h
    exact bad (by linarith)
  rw [allmem, Finset.card_univ] at hs
  exact hs

theorem two_vanish (u : ι → R) (t : R →+ ℝ)
    (hu : ∀ i, u i*u i=1)
    (ht : ∀ i x, t (u i*x*u i) = -t x)
    (s r : Finset ι) (x y : R) (hs : s.card = 2) (hr : r.card = 2)
    (hx : ∀ i, u i*x*u i = if i ∈ s then -x else x)
    (hy : ∀ i, u i*y*u i = if i ∈ r then -y else y)
    (hn : Fintype.card ι ≠ 4) : t (x*y) = 0 := by
  by_contra bad
  have dis : Disjoint s r := by
    apply Finset.disjoint_left.mpr
    intro i hi hj
    have h := ht i (x*y)
    rw [joint_sign _ _ _ (hu i),hx,hy,ite_eq_left hi,ite_eq_left hj,neg_mul_neg] at h
    exact bad (by linarith)
  have cov : s ∪ r = Finset.univ := by
    apply Finset.eq_univ_iff_forall.mpr
    intro i
    by_contra hi
    have h := ht i (x*y)
    rw [joint_sign _ _ _ (hu i),hx,hy,ite_eq_right (fun h => hi (Finset.mem_union_left _ h)),
      ite_eq_right (fun h => hi (Finset.mem_union_right _ h))] at h
    exact bad (by linarith)
  have h := Finset.card_union_of_disjoint dis
  rw [cov,Finset.card_univ,hs,hr] at h
  exact hn h

theorem weighted_square (t : R →+ ℝ) (base : t 1=0) (a : ℕ) (x : R) :
    t ((↑a+x)^2) = 2*(a:ℝ)*t x + t (x^2) := by
  have c : t ((a:R)^2) = 0 := by
    rw [← Nat.cast_pow, ← mul_one ((↑(a^2)):R), ← nsmul_eq_mul, map_nsmul, base,
      smul_zero]
  rw [show ((a:R)+x)^2 = (a:R)^2 + ((a:R)*x + (a:R)*x) + x^2 by
        rw [pow_two,add_mul,mul_add,mul_add,Nat.cast_commute a x |>.eq.symm]; noncomm_ring,
      map_add,map_add,map_add,c,← nsmul_eq_mul,map_nsmul,nsmul_eq_mul]
  ring

theorem selects_four (u : ι → R) (t : R →+ ℝ)
    (hu : ∀ i, u i*u i=1)
    (ht : ∀ i x, t (u i*x*u i) = -t x) (base : t 1=0)
    (masks : Finset (Finset ι)) (x : Finset ι → R)
    (size : ∀ s ∈ masks, s.card=2)
    (rule : ∀ s ∈ masks, ∀ i, u i*x s*u i = if i ∈ s then -(x s) else x s)
    (a z : ℕ) (atTwo : Fintype.card ι = 2 → a=3 ∧ z=9)
    (signal : R) (shape : signal=(a:R) + ∑ s ∈ masks, x s)
    (b₁ b₂ : ℝ) (v₁ : t signal = z*b₁) (v₂ : t (signal^2) = (z:ℝ)^2*b₂)
    (positive : 0 < (z:ℝ)) (witness : b₂ - 2/3*b₁ ≠ 0) :
    Fintype.card ι = 4 := by
  by_contra hn
  let X := ∑ s ∈ masks, x s
  have vanish : t (X^2) = 0 := by
    dsimp [X]
    rw [pow_two, Finset.sum_mul, map_sum]
    apply Finset.sum_eq_zero
    intro s hs
    rw [Finset.mul_sum, map_sum]
    apply Finset.sum_eq_zero
    intro r hr
    exact two_vanish u t hu ht s r _ _ (size _ hs) (size _ hr) (rule _ hs) (rule _ hr) hn
  have h₁ : t X = (z:ℝ)*b₁ := by
    have ta : t (a:R) = 0 := by
      rw [← mul_one (a:R), ← nsmul_eq_mul, map_nsmul, base, smul_zero]
    rw [shape,map_add,ta,zero_add] at v₁
    exact v₁
  rw [shape,weighted_square t base] at v₂
  change 2*(a:ℝ)*t X + t (X^2) = (z:ℝ)^2*b₂ at v₂
  rw [vanish,add_zero] at v₂
  apply witness
  by_cases count : Fintype.card ι = 2
  · obtain ⟨ha,hz⟩ := atTwo count
    rw [h₁,ha,hz] at v₂
    norm_num at v₂
    linarith
  · have hx : t X = 0 := by
      dsimp [X]
      rw [map_sum]
      apply Finset.sum_eq_zero
      intro s hs
      exact single_vanish u t ht s _ (size _ hs) (rule _ hs) count
    rw [hx,mul_zero] at v₂
    rw [hx] at h₁
    have e1 := (mul_eq_zero.mp h₁.symm).resolve_left (ne_of_gt positive)
    have e2 := (mul_eq_zero.mp v₂.symm).resolve_left (ne_of_gt (sq_pos_of_pos positive))
    rw [e1,e2,mul_zero,sub_zero]

end Words

theorem history_nonnegative (x y : ℝ) :
    0 ≤ (|x-y| + |y| - |x|)/2 := by
  have b := abs_sub_le x y 0
  rw [sub_zero,sub_zero] at b
  linarith

theorem history_contrast (x y : ℝ) :
    (|x-y| + |y| - |x|)/2 ≤ |y-2/3*x| := by
  have a := abs_sub_le x (2/3*x) y
  have b := abs_sub_le y (2/3*x) 0
  rw [sub_zero, sub_zero] at b
  rw [show x-2/3*x = 1/3*x by ring, abs_mul,
      abs_of_nonneg (by norm_num : (0:ℝ) ≤ 1/3), abs_sub_comm (2/3*x) y] at a
  rw [abs_mul,abs_of_nonneg (by norm_num : (0:ℝ) ≤ 2/3)] at b
  linarith

theorem mixture_fraction (w z : ℝ) (h : |z| ≤ 24/2401*w) :
    2401*|z|/24 ≤ w := by linarith

theorem score (x y : ℝ) :
    (-2/3)*(x-y)+(1/3)*y = y - 2/3*x := by ring

theorem saturation (a b : ℝ) (ha : |a| ≤ 1) (hb : |b| ≤ 1)
    (h : |a*b| = 1) : |a| = 1 ∧ |b| = 1 := by
  rw [abs_mul] at h
  constructor
  · nlinarith [mul_le_mul_of_nonneg_left hb (abs_nonneg a)]
  · nlinarith [mul_le_mul_of_nonneg_left ha (abs_nonneg b)]

theorem visit_probabilities :
    ((13:ℝ)/49 = 169/2401+468/2401) ∧
    ((31:ℝ)/343 - 169/2401 = 48/2401) ∧
    ((1:ℝ)/2 + 24/2401 = 2449/4802) := by norm_num
end Visits472

#print axioms Visits472.joint_sign
#print axioms Visits472.balanced
#print axioms Visits472.trace_flip
#print axioms Visits472.single_vanish
#print axioms Visits472.two_vanish
#print axioms Visits472.weighted_square
#print axioms Visits472.selects_four
#print axioms Visits472.history_nonnegative
#print axioms Visits472.history_contrast
#print axioms Visits472.mixture_fraction
#print axioms Visits472.score
#print axioms Visits472.saturation
#print axioms Visits472.visit_probabilities
