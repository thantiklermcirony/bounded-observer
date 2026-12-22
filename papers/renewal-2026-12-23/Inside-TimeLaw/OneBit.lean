import Mathlib
namespace OneBit

/-- Prefix masses after moving up to e from the tail to the first slot. -/
theorem dominates {x y e : ℝ} (hx : x≤1) (loss : x-y≤e) : x ≤ min 1 (y+e) :=
  le_min hx (by linarith)

theorem interval {x y a b e : ℝ} (px : x≤a+e) (py : b≤y) :
    x-y ≤ (a-b)+e := by linarith

theorem matched {x y : ℝ} :
    2 * min x y = x+y-|x-y| := by
  rcases le_total x y with h|h
  · rw [min_eq_left h,abs_of_nonpos (by linarith : x-y≤0)]; ring
  · rw [min_eq_right h,abs_of_nonneg (by linarith : 0≤x-y)]; ring

theorem overlap {I : Type} [Fintype I] (p q : I → ℝ) (m : ℝ)
    (a : ∑ i, p i=1) (b : ∑ i, q i=1) (variation : ∑ i, |p i-q i|=2*m) :
    ∑ i, min (p i) (q i) = 1-m := by
  have z : 2*(∑ i, min (p i) (q i)) = ∑ i, (p i+q i-|p i-q i|) := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => matched
  rw [Finset.sum_sub_distrib,Finset.sum_add_distrib,a,b,variation] at z
  linarith

/-- The two local filters are complete and either outcome has
the same normalized amplitudes after conditional exchange. -/
theorem dilute {p q : ℝ} (h : p+q=1) (hp : 0≤p) (hq : 0≤q) :
    (Real.sqrt p)^2+(Real.sqrt q)^2=1 ∧
    ((Real.sqrt p)^2/2+(Real.sqrt q)^2/2)=1/2 ∧
    Prod.swap (Real.sqrt q,Real.sqrt p) = (Real.sqrt p,Real.sqrt q) := by
  rw [Real.sq_sqrt hp,Real.sq_sqrt hq]
  exact ⟨h,by linarith,rfl⟩

theorem loss {m : ℝ} :
    1-(1-m)^2≤2*m := by nlinarith [sq_nonneg m]

theorem separates {m d e : ℝ} (upper : m≤1/200)
    (approx : e^2≤1-(1-m)^2) (tri : Real.sqrt (8/9) ≤ d+e) : 84/100<d := by
  have z : 94/100 < Real.sqrt (8/9) :=
    (Real.lt_sqrt (by norm_num)).mpr (by norm_num)
  have u : e≤1/10 := by nlinarith [loss (m:=m)]
  linarith

end OneBit

#print axioms OneBit.dominates
#print axioms OneBit.interval
#print axioms OneBit.matched
#print axioms OneBit.overlap
#print axioms OneBit.dilute
#print axioms OneBit.loss
#print axioms OneBit.separates
