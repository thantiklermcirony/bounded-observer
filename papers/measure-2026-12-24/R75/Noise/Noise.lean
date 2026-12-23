import Mathlib.Data.Fintype.BigOperators
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

open Finset
namespace MetricNoise
noncomputable section

theorem sheet (s l r n b : ℝ) :
    (b+l-s)+(b+n-l)=(b+r-s)+(b+n-r) := by ring

theorem positive (p b : ℝ) (h : |p|≤b) :
    0≤b+p ∧ 0≤b-p ∧ b+p+(b-p)=2*b := by
  rw [abs_le] at h
  exact ⟨by linarith, by linarith, by ring⟩

theorem splitContrast (r l u v b : ℝ) :
    (r+b+u)-(l+b+v)=(r-l)+(u-v) := by ring

theorem pilotResidual (t m z n : ℝ) :
    t*(m+z+n)-t*m-t*z=t*n := by ring

theorem normalizedPilot (r l p : ℝ) (hr : 0<r) (hl : 0<l) (hp : 0<p) :
    (r/p-l)/(r/p+l)=(r-p*l)/(r+p*l) := by
  field_simp

theorem additiveError (n s u : ℝ) (hs : 0<s)
    (hn : |n|≤8) (hu : |u|≤4/10^9*s) :
    |(s/400000000*n+u)/s|≤24/10^9 := by
  rw [abs_div,abs_of_pos hs,div_le_iff₀ hs]
  have h := abs_add_le (s/400000000*n) u
  rw [abs_mul,abs_of_pos (show 0<s/400000000 by positivity)] at h
  nlinarith [mul_le_mul_of_nonneg_left hn hs.le]

theorem commonInput (z n t : ℝ) :
    -t*z+t*(z+n)=t*n := by ring

theorem disjoint (g h z e : ℝ) (sep : 2*e< |g-h|) (a : |z-g|≤e) : e < |z-h| := by
  have f := abs_add_le (g-z) (z-h)
  rw [sub_add_sub_cancel,abs_sub_comm g z] at f
  linarith

theorem averageError (A B tail common : ℝ)
    (ha : A≤common+tail) (hb : common≤B) :
    (1-tail)/2≤((1-A)+B)/2 := by linarith

/-- For a single common raw input, effect traces bound all correct reports. -/
theorem memory {I K : Type} [Fintype I] [Fintype K]
    (p : I → K → ℝ) (eps : ℝ)
    (complete : ∀ k, ∑ i, p i k ≤ 1)
    (success : ∀ i, 1-eps ≤ ∑ k, p i k) :
    (Fintype.card I : ℝ)*(1-eps) ≤ Fintype.card K := by
  calc
    _ = ∑ _ : I, (1-eps) := by simp; ring
    _ ≤ ∑ i, ∑ k, p i k := sum_le_sum fun i _ => success i
    _ = ∑ k, ∑ i, p i k := sum_comm
    _ ≤ ∑ _ : K, (1:ℝ) := sum_le_sum fun k _ => complete k
    _ = _ := by simp

theorem exactMemory (d : ℕ) (e : ℝ) (h : e<1/128)
    (hd : 128*(1-e)≤(d:ℝ)) : 128≤d := by
  by_contra! hn
  have hh : d≤127 := Nat.le_of_lt_succ hn
  have hk : (d:ℝ)≤127 := by exact_mod_cast hh
  linarith

theorem linkSquare (a b x y : ℝ) (ha : 0<a) (hb : 0<b) :
    2*x*y ≤ x^2/a*b + y^2/b*a := by
  field_simp
  nlinarith [sq_nonneg (b*x-a*y)]

/-- Perron bound on a finite symmetric graph, applied in the paper to the path of
allowed excess-scale differences. No spectral completeness assumption. -/
theorem pathBound {I : Type} [Fintype I]
    (A : I → I → ℝ) (v x : I → ℝ) (r : ℝ)
    (symm : ∀ i j, A i j=A j i)
    (pos : ∀ i j, 0≤A i j) (hv : ∀ i, 0<v i)
    (eig : ∀ i, ∑ j, A i j*v j=r*v i) :
    (∑ i, ∑ j, A i j*x i*x j) ≤ r*(∑ i, x i ^2) := by
  let f : I → I → ℝ := fun i j => x i ^2/v i*(A i j*v j)
  have row (i : I) : (∑ j, f i j) = r*x i^2 := by
    unfold f
    rw [← Finset.mul_sum, eig]
    have vi := hv i
    field_simp
  have both : (∑ i, ∑ j, (f i j+f j i))=2*(r*(∑ i,x i^2)) := by
    simp only [sum_add_distrib]
    rw [show (∑ i, ∑ j, f j i)=(∑ i, ∑ j, f i j) by rw [sum_comm]]
    simp_rw [row]
    rw [← Finset.mul_sum]
    ring
  have bound : (∑ i, ∑ j, 2*(A i j*x i*x j)) ≤ ∑ i, ∑ j, (f i j+f j i) := by
    apply sum_le_sum
    intro i _
    apply sum_le_sum
    intro j _
    unfold f
    rw [symm j i]
    linarith [mul_le_mul_of_nonneg_left (linkSquare _ _ (x i) (x j) (hv i) (hv j)) (pos i j)]
  simp only [← Finset.mul_sum] at bound
  linarith

theorem pairConservation (p q t v : ℝ) :
    (p+t)-(q+t)-v=p-q-v := by ring

theorem kick (m a b x y : ℝ) :
    (m+a*(b+x))-(m+a*(b+y))=a*(x-y) := by ring

theorem coherenceLoss (p e v : ℝ)
    (he : e≤1/2) (h : 1-2*e≤p) (hu : p^2+v≤1) :
    v≤4*e*(1-e) := by
  nlinarith [mul_self_le_mul_self (by linarith : 0≤1-2*e) h]

theorem varianceFloor (p e d v : ℝ)
    (he : e≤1/2) (h : 1-2*e≤p) (hu : p^2≤d^2*v) :
    (1-2*e)^2≤d^2*v :=
  by nlinarith [mul_self_le_mul_self (by linarith : 0≤1-2*e) h]

theorem recoilWeight (x : ℝ) (h : |x|≤13/100) :
    499/1000*x^2 ≤ x^2/2-x^4/24 := by
  rw [abs_le] at h
  have t : x^2≤(13/100:ℝ)^2 := by nlinarith
  nlinarith [mul_le_mul_of_nonneg_right t (sq_nonneg x)]

theorem storedPrice (x b : ℝ) (hb : 0≤b) (h : |x|≤1) :
    0≤b*(1-x) ∧ 0≤b*(1+x) ∧ b*(1-x)+b*(1+x)=2*b := by
  rw [abs_le] at h
  exact ⟨mul_nonneg hb (by linarith),mul_nonneg hb (by linarith),by ring⟩

theorem frameSuccess (d N p : ℝ) (hd : 0<d) (hn : 0<N)
    (hyp : p=d/N) : N*p=d ∧ 0<p := by
  rw [hyp]
  exact ⟨by field_simp, by positivity⟩

theorem noLateOffset (a c x : ℝ) (hx : x≠0) (ha : a≠0)
    (h₀ : c=a) (h₁ : c*(1+x*a)=a*(1-x^2)) :
    x= -a := by
  rw [h₀] at h₁
  have h : a*x*(x+a)=0 := by linarith
  exact eq_neg_of_add_eq_zero_left (mul_eq_zero.mp h |>.resolve_left (mul_ne_zero ha hx))

/-- Count the disjoint Schmidt basis slots after the linear algebra reduction. -/
theorem tagCapacity {I K : Type} [Fintype I] [Fintype K]
    (Schmidt : I → Type) [∀ j, Fintype (Schmidt j)]
    (code : (Σ j, Schmidt j) → K) (distinct : Function.Injective code) :
    (∑ j, Fintype.card (Schmidt j)) ≤ Fintype.card K := by
  simpa using Fintype.card_le_of_injective code distinct

theorem hiddenCopy (n : ℕ) (a b : Fin n → ℝ)
    (h : ∀ i j, i ≠ j → a i*b j=0) :
    (∑ i, ∑ j, a i*b j) = ∑ i, a i*b i := by
  apply sum_congr rfl
  intro i _
  rw [sum_eq_single i]
  · intro j _ hji
    exact h i j (Ne.symm hji)
  · simp

end
end MetricNoise

#print axioms MetricNoise.sheet
#print axioms MetricNoise.positive
#print axioms MetricNoise.splitContrast
#print axioms MetricNoise.pilotResidual
#print axioms MetricNoise.normalizedPilot
#print axioms MetricNoise.additiveError
#print axioms MetricNoise.commonInput
#print axioms MetricNoise.disjoint
#print axioms MetricNoise.averageError
#print axioms MetricNoise.memory
#print axioms MetricNoise.exactMemory
#print axioms MetricNoise.linkSquare
#print axioms MetricNoise.pathBound
#print axioms MetricNoise.pairConservation
#print axioms MetricNoise.kick
#print axioms MetricNoise.coherenceLoss
#print axioms MetricNoise.varianceFloor
#print axioms MetricNoise.recoilWeight
#print axioms MetricNoise.storedPrice
#print axioms MetricNoise.frameSuccess
#print axioms MetricNoise.noLateOffset
#print axioms MetricNoise.tagCapacity
#print axioms MetricNoise.hiddenCopy
