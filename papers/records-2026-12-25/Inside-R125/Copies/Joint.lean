import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

/- R125. Joint retrodiction on two perpendicular input axes.
   The probability laws, planar disk and moments are explicit inputs. -/
namespace Joint
open Real
noncomputable section
variable {ι : Type*}

def R (x y : ℝ) : ℝ := √(x^2+y^2)
def E (s : Finset ι) (w f : ι → ℝ) : ℝ := ∑ j ∈ s, w j*f j

theorem radius (x y : ℝ) : R x y ^ 2 = x^2+y^2 :=
  Real.sq_sqrt (by positivity)

theorem disk (x y u v : ℝ) (h : u^2+v^2 ≤ 1) :
    x*u+y*v ≤ R x y := by
  apply le_of_sq_le_sq _ (Real.sqrt_nonneg _)
  rw [Real.sq_sqrt (by positivity)]
  linarith only [mul_le_mul_of_nonneg_left h (show 0 ≤ x^2+y^2 by positivity),
    sq_nonneg (x*v-y*u)]

theorem projection (s : Finset ι) (w S T u v : ι → ℝ)
    (hw : ∀ j ∈ s, 0 ≤ w j) (h : ∀ j ∈ s, u j^2+v j^2 ≤ 1) :
    E s w (fun j => S j*u j+T j*v j) ≤ E s w (fun j => R (S j) (T j)) :=
  Finset.sum_le_sum (fun j hj => mul_le_mul_of_nonneg_left
    (disk _ _ _ _ (h j hj)) (hw j hj))

theorem square_mean (s : Finset ι) (w f : ι → ℝ)
    (hw : ∀ j ∈ s, 0 ≤ w j) (mass : ∑ j ∈ s, w j = 1) :
    (E s w f)^2 ≤ E s w (fun j => f j^2) := by
  have z := Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul s
    (f:=w) (g:=fun j => w j*f j^2) (r:=fun j => w j*f j) hw
    (fun j hj => mul_nonneg (hw j hj) (sq_nonneg _))
    (fun j _ => by exact le_of_eq (by ring))
  rw [mass,one_mul] at z
  exact z

theorem radius_mean (s : Finset ι) (w S T : ι → ℝ)
    (hw : ∀ j ∈ s, 0 ≤ w j) (mass : ∑ j ∈ s, w j = 1) :
    (E s w (fun j => R (S j) (T j)))^2 ≤ E s w (fun j => S j^2+T j^2) := by
  simpa only [radius] using square_mean s w (fun j => R (S j) (T j)) hw mass

theorem rms (s : Finset ι) (w S T u v : ι → ℝ)
    (hw : ∀ j ∈ s, 0 ≤ w j) (mass : ∑ j ∈ s, w j = 1)
    (h : ∀ j ∈ s, u j^2+v j^2 ≤ 1) :
    E s w (fun j => S j*u j+T j*v j) ≤ √(E s w (fun j => S j^2+T j^2)) := by
  apply (projection s w S T u v hw h).trans
  exact (le_abs_self _).trans ((Real.sqrt_sq_eq_abs _).symm.trans_le
    (Real.sqrt_le_sqrt (radius_mean s w S T hw mass)))

def votes (n : ℕ) (X : Fin n → ι → ℝ) (j : ι) : ℝ := ∑ i, X i j

theorem linear_moment (s : Finset ι) (w u : ι → ℝ) (n : ℕ) (X : Fin n → ι → ℝ)
    (d : ℝ) (cal : ∀ i, E s w (fun j => X i j * u j) = d) :
    E s w (fun j => votes n X j * u j) = n*d := by
  unfold votes E
  simp only [Finset.sum_mul,Finset.mul_sum]
  rw [Finset.sum_comm]
  unfold E at cal
  simp_rw [cal]
  simp

theorem second_moment (s : Finset ι) (w : ι → ℝ) (mass : ∑ j ∈ s, w j = 1)
    (n : ℕ) (X : Fin n → ι → ℝ) (c : ℝ)
    (sign : ∀ i, ∀ j ∈ s, X i j^2=1)
    (pair : ∀ i k, i ≠ k → E s w (fun j => X i j * X k j) = c) :
    E s w (fun j => votes n X j ^ 2) = n*(1+(n-1:ℝ)*c) := by
  have row (i : Fin n) :
      E s w (fun j => X i j * votes n X j) = 1+(n-1:ℝ)*c := by
    have p (k : Fin n) : (∑ j ∈ s, w j * (X i j * X k j)) =
        c + if i=k then 1-c else 0 := by
      by_cases z : i=k
      · subst k
        rw [ite_eq_left rfl]
        have e : (∑ j ∈ s, w j * (X i j * X i j)) = ∑ j ∈ s, w j := by
          apply Finset.sum_congr rfl
          intro j hj
          rw [← sq,sign i j hj,mul_one]
        rw [e,mass]
        ring
      rw [ite_eq_right z,add_zero]
      exact pair i k z
    unfold E votes
    simp only [Finset.mul_sum]
    rw [Finset.sum_comm]
    simp_rw [p]
    simp [Finset.sum_add_distrib]
    ring
  calc
    _ = ∑ i, E s w (fun j => X i j * votes n X j) := by
      unfold E
      rw [Finset.sum_comm (s:=Finset.univ) (t:=s)]
      apply Finset.sum_congr rfl
      intro j _
      rw [← Finset.mul_sum,← Finset.sum_mul]
      simp only [votes,sq]
    _ = _ := by simp [row]; ring

theorem two_moments (s : Finset ι) (w S T u v : ι → ℝ) (n d c : ℝ)
    (hn : 0 < n) (hd : 0 ≤ d)
    (hw : ∀ j ∈ s, 0 ≤ w j) (mass : ∑ j ∈ s, w j = 1)
    (h : ∀ j ∈ s, u j^2+v j^2 ≤ 1)
    (cal : E s w (fun j => S j*u j+T j*v j) = 2*n*d)
    (pairs : E s w (fun j => S j^2+T j^2) = 2*n*(1+(n-1)*c)) :
    2*n*d^2 ≤ 1+(n-1)*c := by
  have a := projection s w S T u v hw h
  have b := radius_mean s w S T hw mass
  rw [cal] at a
  rw [pairs] at b
  apply le_of_mul_le_mul_left _ (show 0 < 2*n by positivity)
  linarith only [b,pow_le_pow_left₀ (by positivity) a 2]

theorem independent (n d : ℝ) (hn : 0 < n) (h : 2*n*d^2 ≤ 1+(n-1)*d^2) :
    d^2 ≤ 1/(n+1) := by
  rw [le_div_iff₀ (by positivity)]
  linarith

theorem sixteen (c : ℝ) (h : 2*16*(1/2:ℝ)^2 ≤ 1+(16-1)*c) :
    7/15 ≤ c ∧ 13/60 ≤ c-(1/2)^2 := by constructor <;> linarith

theorem chord (r a b : ℝ) (ha : 0 < a+b) (order : a ≤ b) (gap : r ≤ a ∨ b ≤ r) :
    r ≤ (r^2+a*b)/(a+b) := by
  rw [le_div_iff₀ ha]
  rcases gap with h|h
  · linarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ b-r by linarith)]
  · linarith [mul_nonneg (show 0 ≤ r-a by linarith) (sub_nonneg.mpr h)]

theorem chord_average (s : Finset ι) (w S T : ι → ℝ) (a b : ℝ)
    (hw : ∀ j ∈ s, 0 ≤ w j) (mass : ∑ j ∈ s, w j = 1)
    (ha : 0 < a+b) (order : a ≤ b)
    (gap : ∀ j ∈ s, R (S j) (T j) ≤ a ∨ b ≤ R (S j) (T j)) :
    (a+b)* E s w (fun j => R (S j) (T j)) ≤ E s w (fun j => S j^2+T j^2) + a*b := by
  calc
    _ ≤ ∑ j ∈ s, w j*((S j^2+T j^2)+a*b) := by
      unfold E
      rw [Finset.mul_sum]
      apply Finset.sum_le_sum
      intro j hj
      have z := (le_div_iff₀ ha).mp (chord _ _ _ ha order (gap j hj))
      rw [radius] at z
      rw [mul_left_comm]
      exact mul_le_mul_of_nonneg_left (by linarith) (hw j hj)
    _ = _ := by
      unfold E
      simp only [mul_add, Finset.sum_add_distrib, ← Finset.sum_mul,mass,one_mul]

theorem three_gap (x y : ℝ) (hx : x^2=1 ∨ x^2=9) (hy : y^2=1 ∨ y^2=9) :
    R x y ≤ 17/12 ∨ 79/25 ≤ R x y := by
  by_cases h : x^2+y^2 ≤ 2
  · left
    apply le_of_sq_le_sq _ (by norm_num)
    linarith only [h,radius x y]
  right
  have h' : 10 ≤ x^2+y^2 := by
    rcases hx with hx|hx <;> rcases hy with hy|hy <;> linarith
  apply le_of_sq_le_sq _ (show 0 ≤ R x y from Real.sqrt_nonneg _)
  linarith only [h',radius x y]

theorem three (s : Finset ι) (w S T : ι → ℝ) (c : ℝ)
    (hw : ∀ j ∈ s, 0 ≤ w j) (mass : ∑ j ∈ s, w j = 1)
    (hS : ∀ j ∈ s, S j^2=1 ∨ S j^2=9) (hT : ∀ j ∈ s, T j^2=1 ∨ T j^2=9)
    (cal : 3 ≤ E s w (fun j => R (S j) (T j)))
    (pairs : E s w (fun j => S j^2+T j^2) = 6*(1+2*c)) :
    61/225 ≤ c ∧ 19/900 ≤ c-(1/2)^2 := by
  have z := chord_average s w S T (17/12) (79/25) hw mass (by norm_num) (by norm_num)
    (fun j hj => three_gap _ _ (hS j hj) (hT j hj))
  constructor <;> linarith only [cal,pairs,z]

theorem sign_three (x y z : ℝ) (hx : x^2=1) (hy : y^2=1) (hz : z^2=1) :
    (x+y+z)^2=1 ∨ (x+y+z)^2=9 := by
  have aux (t : ℝ) (h : t^2 = 1) : t=1 ∨ t= -1 := by
    rcases mul_eq_zero.mp (show (t-1)*(t+1)=0 by linarith) with a | a
    · left; linarith
    · right; linarith
  rcases aux x hx with a|a <;> rcases aux y hy with b|b <;>
    rcases aux z hz with c|c <;> norm_num [a,b,c]

theorem total (s : Finset ι) (w u v : ι → ℝ) (n : ℕ) (X Z : Fin n → ι → ℝ) (d c : ℝ)
    (hn : 0 < n) (hd : 0 ≤ d)
    (hw : ∀ j ∈ s, 0 ≤ w j) (mass : ∑ j ∈ s, w j = 1)
    (h : ∀ j ∈ s, u j^2+v j^2 ≤ 1)
    (xsign : ∀ i, ∀ j ∈ s, X i j^2=1) (zsign : ∀ i, ∀ j ∈ s, Z i j^2=1)
    (xcal : ∀ i, E s w (fun j => X i j * u j) = d)
    (zcal : ∀ i, E s w (fun j => Z i j * v j) = d)
    (xpair : ∀ i k, i ≠ k → E s w (fun j => X i j * X k j) = c)
    (zpair : ∀ i k, i ≠ k → E s w (fun j => Z i j * Z k j) = c) :
    2*(n:ℝ)*d^2 ≤ 1+(n-1:ℝ)*c := by
  have add (f g : ι → ℝ) : E s w (fun j => f j+g j) = E s w f + E s w g := by
    simp only [E,mul_add,Finset.sum_add_distrib]
  apply two_moments s w (votes n X) (votes n Z) u v n d c (by positivity) hd hw mass h
  · rw [add (fun j => votes n X j * u j) (fun j => votes n Z j * v j),
      linear_moment s w u n X d xcal, linear_moment s w v n Z d zcal]
    ring
  · rw [add (fun j => votes n X j ^ 2) (fun j => votes n Z j ^ 2),
      second_moment s w mass n X c xsign xpair, second_moment s w mass n Z c zsign zpair]
    ring

theorem independent_chord (n d a b : ℝ) (hn : 0 < n)
    (h : (a+b)*(2*n*d) ≤ 2*n*(1+(n-1)*d^2)+a*b) :
    0 ≤ 2*n*(n-1)*d^2 - 2*n*(a+b)*d + 2*n+a*b ∧ 0 < 2*n := by
  constructor <;> linarith

theorem sixteen_joint_error (c : ℝ) (h : 7/15 ≤ c) :
    7/60 ≤ (1-2*(1/2)+c)/4 ∧ 13/240 ≤ (1-2*(1/2)+c)/4-(1/4)^2 := by
  constructor <;> linarith

theorem orbit_weights (a b M : ℝ) (h : a^2 < b^2) (lo : a^2 ≤ M) (hi : M ≤ b^2) :
    0 ≤ (M-a^2)/(b^2-a^2) ∧ (M-a^2)/(b^2-a^2) ≤ 1 ∧
    (1-(M-a^2)/(b^2-a^2))*a^2 + ((M-a^2)/(b^2-a^2))*b^2 = M := by
  have pos : 0 < b^2-a^2 := sub_pos.mpr h
  refine ⟨div_nonneg (sub_nonneg.mpr lo) pos.le, ?_, ?_⟩
  · rw [div_le_iff₀ pos]
    linarith
  field_simp
  ring

theorem orbit_sharp (a b M p : ℝ) (h : 0 < a+b)
    (mix : (1-p)*a^2+p*b^2=M) :
    (1-p)*a+p*b=(M+a*b)/(a+b) := by
  rw [eq_div_iff h.ne']
  linarith only [mix]

#print axioms radius
#print axioms disk
#print axioms projection
#print axioms square_mean
#print axioms radius_mean
#print axioms rms
#print axioms linear_moment
#print axioms second_moment
#print axioms two_moments
#print axioms independent
#print axioms sixteen
#print axioms chord
#print axioms chord_average
#print axioms three_gap
#print axioms three
#print axioms sign_three
#print axioms total
#print axioms independent_chord
#print axioms sixteen_joint_error
#print axioms orbit_weights
#print axioms orbit_sharp
end
end Joint
