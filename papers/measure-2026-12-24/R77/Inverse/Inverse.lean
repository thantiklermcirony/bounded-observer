import Frequency
import Mathlib.Tactic.FieldSimp
open Complex
namespace Boundary

-- G i j is the Gram matrix of the opposite-sign projections of the
-- successive weighted boundary superpositions. R is measured independently.
structure Record (g : ℝ) (R : ℕ → ℂ) where
  G : ℕ → ℕ → ℂ
  initial : G 0 0 = 0
  vanish : ∀ i, G i i = 0 → ∀ n, G n i = 0
  realGram : ∀ i, (G i i).im = 0
  nonneg : ∀ i, 0 ≤ (G i i).re
  read : ∀ i, R i = (1-I*g)*G (i+1) (i+1)+(1+I*g)*G (i+2) i

variable {g h : ℝ} {R : ℕ → ℂ}

theorem step (r : Record g R) (i : ℕ) (zero : r.G i i=0) :
    (R i).re = (r.G (i+1) (i+1)).re ∧ (R i).im = -g*(R i).re := by
  rw [r.read i, r.vanish i zero _, mul_zero, add_zero]
  simp [Complex.mul_re,Complex.mul_im, r.realGram]

theorem propagate (r : Record g R) (i : ℕ) (prior : ∀ k<i, (R k).re=0) :
    r.G i i=0 := by
  induction i with
  | zero => exact r.initial
  | succ i ih =>
    have v := (step r i (ih (fun k hk => prior k (by omega)))).1
    apply Complex.ext
    · exact (v.symm.trans (prior i (by omega)))
    · exact r.realGram _

theorem readGain (r : Record g R) (i : ℕ)
    (prior : ∀ k<i, (R k).re=0) (signal : (R i).re≠0) :
    0 < (R i).re ∧ g= -(R i).im / (R i).re := by
  obtain ⟨eq,im⟩ := step r i (propagate r i prior)
  constructor
  · exact lt_of_le_of_ne (eq.symm ▸ r.nonneg (i+1)) (Ne.symm signal)
  · apply (eq_div_iff signal).mpr
    rw [im]
    ring

theorem uniqueGain (r : Record g R) (s : Record h R) (N : ℕ)
    (detected : ∃ i<N, (R i).re≠0) : g=h := by
  classical
  obtain ⟨_,q⟩ := Nat.find_spec detected
  have prior : ∀ k<Nat.find detected, (R k).re=0 := by
    intro k hk
    by_contra ne
    exact Nat.find_min detected hk ⟨lt_trans hk (Nat.find_spec detected).1,ne⟩
  exact (readGain r _ prior q).2.trans (readGain s _ prior q).2.symm

theorem blind (r : Record g R) (N : ℕ)
    (undetected : ∀ i<N,(R i).re=0) :
    (∀ i≤N, ∀ j, r.G j i=0) ∧ (∀ i<N,R i=0) := by
  have h0 : ∀ i≤N, r.G i i=0 :=
    fun i hi => propagate r i (fun k hk => undetected k (by omega))
  constructor
  · exact fun i hi => r.vanish i (h0 i hi)
  · intro i hi
    rw [r.read,h0 (i+1) (by omega),r.vanish i (h0 i hi.le) _,mul_zero,mul_zero,add_zero]

theorem kernelAt (x y l : ℝ) (p q : ℂ) (hx : 0<x) (hy : 0<y)
    (same : ((x:ℂ)+y+I*l*(x-y))*p=((x:ℂ)+y+I*l*(x-y))*q) : p=q := by
  apply mul_left_cancel₀ _ same
  intro bad
  have hh := congrArg Complex.re bad
  simp [Complex.mul_re] at hh
  linarith

theorem momentStep {A : Type} [Ring A] (K D X W : A)
    (eq : K*X=D*K+W) (n : ℕ) :
    K*X^(n+1)=D*(K*X^n)+W*X^n := by
  rw [pow_succ',← mul_assoc,eq,add_mul,mul_assoc]

theorem masked (u v p q g x : ℂ)
    (r : u = p+q) (s : v=p-q) :
    ((1-I*g)*u+(1+I*g)*v)*x=2*(p-I*g*q)*x := by
  rw [r,s]
  ring

theorem stable (s t a b e f g : ℝ)
    (tpos : 0<t)
    (realErr : |s-t| ≤ e) (imagErr : |a-b| ≤ f) (exactLaw : a = -g*s) :
    |(-b)/t-g| ≤ (f+|g| * e)/t := by
  have h : -b/t-g=((a-b)+g*(s-t))/t := by
    rw [exactLaw]
    field_simp
    ring
  rw [h,abs_div,abs_of_pos tpos]
  apply (div_le_div_iff_of_pos_right tpos).mpr
  refine le_trans (abs_add_le _ _) ?_
  rw [abs_mul]
  exact add_le_add imagErr (mul_le_mul_of_nonneg_left realErr (abs_nonneg g))


-- Tangency of the two measured Gram disks. Work with their real and
-- imaginary components. d and q are the independently known radii.
theorem tangent (n d q a b : ℝ) (nd : 0 ≤ d) (nq : 0 ≤ q)
    (touch : n=d+q) (p : a^2+b^2 ≤ d^2)
    (r : (n-a)^2+b^2 ≤ q^2) : a=d ∧ b=0 := by
  have upper : a ≤ d := by
    by_contra! h
    nlinarith [sq_nonneg b, mul_pos (sub_pos.mpr h) (show 0 < a+d by linarith)]
  have lower : n-a ≤ q := by
    by_contra! h
    nlinarith [sq_nonneg b, mul_pos (sub_pos.mpr h) (show 0 < n-a+q by linarith)]
  have ha : a=d := by linarith
  exact ⟨ha, by rw [ha] at p; nlinarith [sq_nonneg b]⟩

theorem tangentGain (n d q a b x y g im : ℝ) (nd : 0 < d) (nq : 0 ≤ q)
    (touch : n=d+q) (p : a^2+b^2 ≤ d^2)
    (r : (n-a)^2+b^2 ≤ q^2) (apart : x≠y)
    (read : im=(x+y)*b+g*(x-y)*a) : im/((x-y)*d)=g := by
  obtain ⟨ha,hb⟩ := tangent n d q a b nd.le nq touch p r
  rw [read, ha, hb]
  apply (div_eq_iff (mul_ne_zero (sub_ne_zero.mpr apart) nd.ne')).mpr
  ring

#print axioms tangent
#print axioms tangentGain
#print axioms step
#print axioms propagate
#print axioms readGain
#print axioms uniqueGain
#print axioms blind
#print axioms kernelAt
#print axioms momentStep
#print axioms masked
#print axioms stable
end Boundary
