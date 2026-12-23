import Mathlib

/- Algebraic core of R46. Hilbert-space and geometric reductions are separate. -/
namespace R46

theorem cubic (x r : ℝ) :
    let a := r*(1+x)/2
    let b := r*(1-x)/2
    4*a*b*(a+b) = (1-x^2)*r^3 := by
  dsimp
  ring

theorem partialTag (p v : ℝ) :
    p/4 + p/4 + 2*v*(p/4) = (1+v)*p/2 := by ring

theorem scoreBound (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : a+b ≤ 1) :
    0 ≤ 4*a*b*(a+b) ∧ 4*a*b*(a+b) ≤ 1 := by
  constructor
  · positivity
  · have h : 4*a*b ≤ (a+b)^2 := by nlinarith [sq_nonneg (a-b)]
    calc 4*a*b*(a+b) ≤ 4*a*b*1 := by gcongr
         _ ≤ 1 := by nlinarith [mul_nonneg (show 0 ≤ a+b by positivity) (sub_nonneg.mpr hs)]

theorem bias (r h v : ℝ) (r0 : 0 ≤ r) (r1 : r ≤ 1)
    (h0 : 0 ≤ h) (h1 : h ≤ 1) (v0 : 0 ≤ v) (v1 : v ≤ 1) :
    |v*r^2*((1-h)*((1-2*h)*r + 2*h)-r)| ≤ h := by
  have h2 : (1-h)*((1-2*h)*r+2*h)-r = h*(2*(1-h)*(1-r)-r) := by ring
  rw [h2, ← mul_assoc, mul_comm (v*r^2) h, mul_assoc, abs_mul, abs_of_nonneg h0]
  have h3 : r^2 ≤ 1 := by nlinarith
  have h4 : 0 ≤ 1-h := by linarith
  have h5 : 0 ≤ 1-r := by linarith
  have h6 : 2*r^2*(1-r) ≤ 1 := by
    nlinarith [mul_nonneg (show 0 ≤ r-r^2 by nlinarith) h5, sq_nonneg (2*r-1)]
  have hl : 0 ≤ v*r^2 := by positivity
  have hu : v*r^2 ≤ 1 := by nlinarith
  have hi : v*r^2*(2*(1-h)*(1-r)-r) ≤ 1 := by
    calc _ ≤ r^2*(2*1*(1-r)) := by
           have a : v*r^2 ≤ r^2 := by nlinarith
           have b : 2*(1-h)*(1-r)-r ≤ 2*1*(1-r) := by nlinarith
           exact (mul_le_mul_of_nonneg_left b hl).trans (mul_le_mul_of_nonneg_right a (by positivity))
         _ ≤ 1 := by nlinarith
  have lo : -1 ≤ v*r^2*(2*(1-h)*(1-r)-r) := by
    nlinarith [mul_nonneg hl (mul_nonneg h4 h5), mul_nonneg hl h5]
  simpa using mul_le_mul_of_nonneg_left (abs_le.mpr ⟨lo, hi⟩) h0

noncomputable def weight (x : ℝ) : List Bool → ℝ
  | [] => 1
  | b :: bs => (if b then 1+x else 1-x)*weight x bs

theorem tilt (x y : ℝ) (hy : (1+x^2)*y = 2*x) (bs : List Bool) :
    weight x bs ^ 2 = (1+x^2)^bs.length * weight y bs := by
  induction bs with
  | nil => simp [weight]
  | cons b bs ih =>
    have h : (if b then 1+x else 1-x)^2 = (1+x^2)*(if b then 1+y else 1-y) := by
      cases b <;> simp <;> nlinarith
    rw [weight,weight,List.length_cons,pow_succ (1+x^2) bs.length,mul_pow,ih,h]
    ring

theorem tiltSum {ι : Type} (s : Finset ι) (loss u v : ι → ℝ)
    (h : ∀ i ∈ s, 0 ≤ loss i) (h2 : ∀ i ∈ s, u i ^ 2 ≤ 3*v i) :
    28 * (∑ i ∈ s, loss i*u i) ≤
      196 * (∑ i ∈ s, loss i) + 3 * (∑ i ∈ s, loss i*v i) := by
  rw [Finset.mul_sum, Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro i hi
  have h3 : 28*u i ≤ 196+3*v i := by nlinarith [h2 i hi, sq_nonneg (u i-14)]
  nlinarith [mul_le_mul_of_nonneg_left h3 (h i hi)]

theorem ceiling (n : ℕ) (hn : 0 < n) :
    (1 + (n:ℝ)⁻¹)^n ≤ 3 := by
  have ht : 0 < (n:ℝ) := by exact_mod_cast hn
  calc _ ≤ (Real.exp ((n:ℝ)⁻¹))^n := by
          apply pow_le_pow_left₀ (by positivity)
          simpa [add_comm] using Real.add_one_le_exp ((n:ℝ)⁻¹)
       _ = Real.exp 1 := by rw [← Real.exp_natCast_mul, mul_inv_cancel₀ ht.ne']
       _ ≤ 3 := by linarith [Real.exp_one_lt_d9]

theorem errorLower (w e h0 h1 h2 : ℝ) (p : 28*h1 ≤ 196*h0+3*h2)
    (a : h0 ≤ e) (b : w-e ≤ h1) (c : h2 ≤ 4*w+e) :
    16*w/227 ≤ e := by linarith

def bitUpdate (x error repair : Bool) : Bool × Bool × Bool :=
  let stored := (x != error)
  let miss := (x != stored)
  let answer := if repair then (stored != miss) else stored
  (answer != x, answer, miss)

theorem recover (x e : Bool) :
    bitUpdate x e true = (false,x,e) ∧
    bitUpdate x e false = (e,(x != e),e) := by decide +revert

theorem matched :
    let avg (x y a b c d : ℚ) := (x*(a+b)+y*(c+d))/2
    (avg (2/5) (3/5) 4 16 11 19 = 13) ∧ (avg (7/8) (1/8) 7 17 17 23 = 13) ∧
    (avg (2/5) (3/5) (4^2) (16^2) (11^2) (19^2) = 199) ∧
    (avg (7/8) (1/8) (7^2) (17^2) (17^2) (23^2) = 199) := by norm_num

theorem factory (n : ℕ) (hn : 0 < n) (x y e : ℝ) (hy : (1+x^2)*y = 2*x)
    (hx : x^2 = (n:ℝ)⁻¹)
    (s : Finset (List Bool)) (len : ∀ b ∈ s, b.length = n)
    (loss : List Bool → ℝ) (hl : ∀ b ∈ s, 0 ≤ loss b)
    (pos : ∀ b ∈ s, 0 ≤ weight y b)
    (e0 : (∑ b ∈ s, loss b) ≤ e)
    (e1 : x^2-e ≤ ∑ b ∈ s, loss b * weight x b)
    (e2 : (∑ b ∈ s, loss b * weight y b) ≤ y^2+e) :
    16*(n:ℝ)⁻¹/227 ≤ e := by
  have hy2 : y^2 ≤ 4*x^2 := by
    have hys := congrArg (fun z : ℝ => z^2) hy
    change ((1+x^2)*y)^2 = (2*x)^2 at hys
    rw [mul_pow] at hys
    have h3 : 1 ≤ (1+x^2)^2 := by nlinarith [sq_nonneg x]
    nlinarith [mul_le_mul_of_nonneg_right h3 (sq_nonneg y)]
  have ht : ∀ b ∈ s, weight x b ^ 2 ≤ 3 * weight y b := by
    intro b hb
    rw [tilt x y hy b, len b hb, hx]
    exact mul_le_mul_of_nonneg_right (ceiling n hn) (pos b hb)
  rw [← hx]
  exact errorLower _ _ _ _ _ (tiltSum s loss (weight x) (weight y) hl ht)
    e0 e1 (by linarith)
#print axioms factory
#print axioms cubic
#print axioms partialTag
#print axioms scoreBound
#print axioms bias
#print axioms tilt
#print axioms tiltSum
#print axioms ceiling
#print axioms errorLower
#print axioms recover
#print axioms matched
end R46
