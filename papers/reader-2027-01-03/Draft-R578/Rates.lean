import Mathlib

/-! Finite interpolation and spectral rigidity from an aggregate clock test.
F is the monic rate polynomial in inverse tilt. P is its normalized
adjugate response. No Lorentz form is an input to these lemmas. -/
noncomputable section
namespace ClockRates
open Polynomial

theorem multiplicity_pow (F : ℝ[X]) (x : ℝ) (hf : F ≠ 0) (n : ℕ) :
    rootMultiplicity x (F ^ n) = n * rootMultiplicity x F := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, rootMultiplicity_mul (mul_ne_zero (pow_ne_zero n hf) hf),
        ih, Nat.succ_mul]

theorem finite_test {ι : Type*} [Fintype ι] {n : ℕ}
    (F P : ℝ[X]) (f : ι → ℝ) (inj : Function.Injective f)
    (hF : F.natDegree = n) (hP : P.natDegree + 2 ≤ 2*n)
    (many : 2*n*n < Fintype.card ι)
    (test : ∀ i, (P.eval (f i))^n * (F.eval (f i))^2 = (F.eval (f i))^(2*n)) :
    P^n * F^2 = F^(2*n) := by
  apply eq_of_natDegree_lt_card_of_eval_eq _ _ inj
  · intro i
    simpa only [eval_pow, eval_mul] using test i
  apply lt_of_le_of_lt _ many
  refine max_le (le_trans natDegree_mul_le ?_) ?_
  · rw [natDegree_pow, natDegree_pow, hF]
    nlinarith [Nat.mul_le_mul_left n hP]
  · rw [natDegree_pow, hF]

theorem at_least_half {n : ℕ} (F P : ℝ[X]) (x : ℝ) (hf : F ≠ 0)
    (hp : P ≠ 0)
    (same : P^n * F^2 = F^(2*n)) (mem : x ∈ F.roots) :
    n ≤ 2 * F.roots.count x := by
  have h := congrArg (rootMultiplicity x) same
  rw [rootMultiplicity_mul (mul_ne_zero (pow_ne_zero _ hp) (pow_ne_zero _ hf)),
    multiplicity_pow _ _ hp, multiplicity_pow _ _ hf, multiplicity_pow _ _ hf,
    ← count_roots F, ← count_roots P] at h
  have k := Multiset.count_pos.mpr mem
  have hn' : F.roots.count x * 2 > P.roots.count x := by
    by_contra! ha
    nlinarith [Nat.mul_le_mul_left n ha]
  have hle : P.roots.count x + 1 ≤ F.roots.count x * 2 := hn'
  nlinarith [Nat.mul_le_mul_left n hle]

theorem two_speeds {n : ℕ} (F P : ℝ[X]) (x y : ℝ) (hne : x ≠ y)
    (hf : F ≠ 0) (hp : P ≠ 0) (hn : 0 < n) (deg : F.natDegree = n)
    (same : P^n * F^2 = F^(2*n)) (mx : x ∈ F.roots) (my : y ∈ F.roots)
    (center : F.roots.sum = 0) :
    ∃ k : ℕ, n = 2*k ∧ y = -x ∧
      F.roots = Multiset.replicate k x + Multiset.replicate k (-x) := by
  have h := at_least_half F P x hf hp same mx
  have j := at_least_half F P y hf hp same my
  let a := F.roots.count x
  let b := F.roots.count y
  have sub : Multiset.replicate a x + Multiset.replicate b y ≤ F.roots := by
    rw [Multiset.le_iff_count]
    intro u
    by_cases e : x = u
    · subst u
      simp [Multiset.count_replicate, hne.symm,a]
    by_cases f : y = u
    · subst u
      simp [Multiset.count_replicate, hne,b]
    simp [Multiset.count_replicate,e,f]
  have hi := Multiset.card_le_card sub
  rw [Multiset.card_add,Multiset.card_replicate,Multiset.card_replicate] at hi
  have hu := card_roots' F
  rw [deg] at hu
  change n ≤ 2*a at h
  change n ≤ 2*b at j
  have e : a = b := by omega
  have eq := Multiset.eq_of_le_of_card_le sub (by
    rw [Multiset.card_add,Multiset.card_replicate,Multiset.card_replicate]; omega)
  rw [← e] at eq
  rw [← eq,Multiset.sum_add,Multiset.sum_replicate,Multiset.sum_replicate,
    ← smul_add,nsmul_eq_mul] at center
  have apos : 0 < a := by omega
  have nz : (a : ℝ) ≠ 0 := by positivity
  have xy := (mul_eq_zero.mp center).resolve_left nz
  have opp : y = -x := by linarith
  exact ⟨a,by omega,opp,by rw [← eq,opp]⟩

theorem sampled {ι : Type*} [Fintype ι] {n : ℕ}
    (F P : ℝ[X]) (f : ι → ℝ) (inj : Function.Injective f)
    (hF : F.natDegree = n) (hP : P.natDegree + 2 ≤ 2*n)
    (many : 2*n*n < Fintype.card ι)
    (test : ∀ i, (P.eval (f i))^n * (F.eval (f i))^2 = (F.eval (f i))^(2*n))
    (x y : ℝ) (hne : x ≠ y) (mx : x ∈ F.roots) (my : y ∈ F.roots)
    (center : F.roots.sum = 0) :
    ∃ k : ℕ, n = 2*k ∧ y = -x ∧
      F.roots = Multiset.replicate k x + Multiset.replicate k (-x) := by
  have h := finite_test F P f inj hF hP many test
  have hf : F ≠ 0 := by intro hh; simp [hh] at mx
  have hn : 0 < n := by omega
  have hp : P ≠ 0 := by
    intro hh
    rw [hh,zero_pow hn.ne', zero_mul] at h
    exact (pow_ne_zero _ hf) h.symm
  exact two_speeds F P x y hne hf hp hn hF h mx my center

end ClockRates
end

#print axioms ClockRates.multiplicity_pow
#print axioms ClockRates.finite_test
#print axioms ClockRates.at_least_half
#print axioms ClockRates.two_speeds
#print axioms ClockRates.sampled
