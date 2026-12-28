import InsideKernel.Law
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.GCongr
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

namespace Cut324
open Finset
noncomputable section
variable {ι : Type} [Fintype ι]

def low (u : ι → ℝ) := ∑ i, u i ^ 3
def high (u : ι → ℝ) := ∑ i, u i ^ 5

theorem discrepancy (u : ι → ℝ) (h : ∑ i, u i ^ 4 = 1) :
    ∑ i, u i ^ 3 * (u i - high u)^2 = high u * (low u * high u - 1) := by
  have he (i : ι) : u i ^ 3 * (u i - high u)^2 =
      u i ^ 5 - u i ^ 4 * (2 * high u) + u i ^ 3 * high u ^ 2 := by ring
  simp only [he, sum_add_distrib, sum_sub_distrib, ← sum_mul, h]
  unfold low high
  ring

theorem product_bound (u : ι → ℝ) (hu : ∀ i, 0 < u i)
    (h : ∑ i, u i ^ 4 = 1) (hb : 0 < high u) :
    1 ≤ low u * high u := by
  have ha : 0 ≤ high u * (low u * high u - 1) := by
    rw [← discrepancy u h]
    exact sum_nonneg fun i _ => mul_nonneg (pow_nonneg (hu i).le 3) (sq_nonneg _)
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right ha hb)

theorem flat (u : ι → ℝ) (hu : ∀ i, 0 < u i)
    (h : ∑ i, u i ^ 4 = 1) (he : low u * high u = 1) :
    ∀ i, u i = high u := by
  have z := discrepancy u h
  rw [he, sub_self, mul_zero] at z
  intro i
  have y := (sum_eq_zero_iff_of_nonneg (s:=univ)
    (f:=fun j => u j ^ 3 * (u j - high u)^2)
    (fun j _ => mul_nonneg (pow_nonneg (hu j).le 3) (sq_nonneg _))).mp z i (mem_univ i)
  have hh := (mul_eq_zero.mp y).resolve_left (pow_ne_zero 3 (hu i).ne')
  nlinarith

theorem integer_weight (u : ι → ℝ) (hu : ∀ i, 0 < u i)
    (h : ∑ i, u i ^ 4 = 1) (he : low u * high u = 1) :
    low u ^ 4 = (Fintype.card ι : ℝ) := by
  have hf := flat u hu h he
  have h' : (Fintype.card ι : ℝ) * high u ^ 4 = 1 := by
    have hsum : (∑ _i : ι, high u ^ 4) = 1 := by
      calc
        _ = ∑ i, u i ^ 4 := sum_congr rfl fun i _ => by rw [hf i]
        _ = 1 := h
    simpa using hsum
  calc
    _ = ((Fintype.card ι : ℝ)*high u ^ 4) * low u ^ 4 := by rw [h', one_mul]
    _ = (Fintype.card ι : ℝ) * (low u * high u)^4 := by ring
    _ = _ := by rw [he,one_pow,mul_one]

theorem purity (u : ι → ℝ) (hu : ∀ i, 0 < u i)
    (h : ∑ i, u i ^ 4 = 1) (he : low u * high u = 1) :
    ∑ i, (u i ^ 4)^2 = high u ^ 4 := by
  calc
    _ = ∑ i, u i ^ 4 * high u ^ 4 := sum_congr rfl fun i _ => by
      rw [flat u hu h he i, sq (high u ^ 4)]
    _ = high u ^ 4 := by rw [← sum_mul,h,one_mul]

theorem small (z : ℝ) (hz : 0 < z) (hs : z < 5/6) :
    1 ≤ 36 * ((z-1)^2/z) := by
  rw [← mul_div_assoc,le_div_iff₀ hz]
  nlinarith [sq_nonneg (z-5/6)]

theorem large (z : ℝ) (hz : 5/6 ≤ z) :
    (1 - 1/z^4)^2 ≤ 36 * ((z-1)^2/z) := by
  have hp : 0<z := by linarith
  let w := 1 / z
  have hw : 0 ≤ w := by unfold w; positivity
  have hb : w ≤ 6/5 := by unfold w; rw [div_le_iff₀ hp]; linarith
  have hc : w * (1+w+w^2+w^3)^2 ≤ (6/5:ℝ)*(1+6/5+(6/5)^2+(6/5)^3)^2 := by
    gcongr
  have hd : w * (1+w+w^2+w^3)^2 ≤ 36 := hc.trans (by norm_num)
  calc
    _ = ((z-1)^2/z) * (w * (1+w+w^2+w^3)^2) := by
      unfold w
      field_simp
      ring
    _ ≤ ((z-1)^2/z) * 36 := mul_le_mul_of_nonneg_left hd (by positivity)
    _ = _ := by ring

theorem variance_bound (p e : ι → ℝ) (hp : ∀ i, 0 ≤ p i)
    (ht : ∑ i, p i = 1) :
    (∑ i, p i * e i)^2 ≤ ∑ i, p i * (e i)^2 := by
  let a := ∑ i, p i * e i
  have v : 0 ≤ ∑ i, p i * (e i - a)^2 := by
    exact sum_nonneg fun i _ => mul_nonneg (hp i) (sq_nonneg _)
  have he (i : ι) : p i * (e i - a)^2 =
      p i * e i ^ 2 - p i * e i * (2*a) + p i * a ^ 2 := by ring
  simp only [he,sum_add_distrib,sum_sub_distrib,← sum_mul,ht] at v
  change a^2 ≤ _
  change 0 ≤ _ - a*(2*a) + 1*a^2 at v
  linarith

theorem near_integer (u : ι → ℝ) (hu : ∀ i, 0 < u i)
    (h : ∑ i, u i ^ 4 = 1) (hb : 0 < high u) :
    ∃ N : ℕ, (1 - (N:ℝ) * high u ^ 4)^2 ≤ 36 * (low u * high u - 1) := by
  classical
  let s : Finset ι := univ.filter fun i => 5/6 ≤ u i / high u
  let e : ι → ℝ := fun i => if i ∈ s then 1-1/(u i/high u)^4 else 1
  have he (i : ι) : e i ^ 2 ≤ 36 * ((u i/high u - 1)^2/(u i/high u)) := by
    by_cases hi : i ∈ s
    · simp only [e,ite_eq_left hi]
      exact large _ (mem_filter.mp hi).2
    · have hs : ¬ (5/6 ≤ u i / high u) :=
        fun g => hi (mem_filter.mpr ⟨mem_univ i,g⟩)
      simp only [e,ite_eq_right hi,one_pow]
      exact small _ (div_pos (hu i) hb) (lt_of_not_ge hs)
  have hw (i : ι) : u i ^ 4 * e i =
      u i ^ 4 - (if i ∈ s then high u ^ 4 else 0) := by
    have hp := hu i
    by_cases hi : i ∈ s
    · simp only [e,ite_eq_left hi]
      field_simp
    · simp [e,hi]
  have hs : (∑ i, u i ^ 4 * e i) = 1 - (s.card:ℝ) * high u ^ 4 := by
    simp only [hw,sum_sub_distrib,h,← sum_filter]
    simp
  refine ⟨s.card, ?_⟩
  rw [← hs]
  refine (variance_bound (fun i => u i ^ 4) e (fun i => pow_nonneg (hu i).le 4) h).trans ?_
  calc
    _ ≤ ∑ i, (36 / high u) * (u i ^ 3 * (u i - high u)^2) := by
      refine sum_le_sum fun i _ => ?_
      have hp := hu i
      refine (mul_le_mul_of_nonneg_left (he i) (pow_nonneg hp.le 4)).trans ?_
      exact le_of_eq (by field_simp)
    _ = _ := by rw [← mul_sum,discrepancy u h]; field_simp

theorem swap_floor (D : ℝ) (hD : 2 ≤ D) :
    1/4 ≤ (1 - 1/D) / 2 := by
  have hp : 0 < D := by linarith
  have h : 1/D ≤ 1/2 := by rw [div_le_iff₀ hp]; linarith
  linarith

theorem repeated : ((3:ℚ)/4)^17 < 1/100 := by norm_num

theorem recover_shift (b t r x : ℝ) (hp : b ≠ 0)
    (h : r + t*b + x = 0) : t = -(r+x)/b := by
  rw [eq_div_iff hp]
  linarith

theorem integral_root (D m k : ℕ) (hm : 0 < m)
    (he : D=m^k) (hD : D<2^k) : D=1 := by
  by_cases h : m=1
  · rw [he,h,one_pow]
  · have h2 : 2 ≤ m := by omega
    have hpow : 2^k ≤ m^k := Nat.pow_le_pow_left h2 k
    omega

theorem all_splits (D : ℕ) (h : ∀ k : ℕ, 0 < k → ∃ m : ℕ, 0 < m ∧ D=m^k) :
    D=1 := by
  have hg : ∀ k : ℕ, k < 2^k := by
    intro k
    induction k with
    | zero => norm_num
    | succ k ih =>
      rw [pow_succ]
      omega
  obtain ⟨m,hm,he⟩ := h (D+1) (by omega)
  exact integral_root D m (D+1) hm he (lt_trans (by omega) (hg (D+1)))

theorem close_root (D m k : ℕ) (hm : 0 < m)
    (he : |(D:ℤ) - (m:ℤ)^k| < 1) (hD : D<2^k) : D=1 := by
  rw [abs_lt] at he
  have hi : (D:ℤ) = (m:ℤ)^k := by omega
  apply integral_root D m k hm _ hD
  exact_mod_cast hi

theorem square_excess (s p q : ℤ) :
    s*(p*q) + 2*s*(2*p*q) + (s+2)*(p*q) - 6*(s*p*q) = 2*p*q := by ring

theorem difference (a a' b c x y : ℝ)
    (h : x ≠ y) (ha : a = c+x*b) (hb : a' = c+y*b) :
    b = (a-a')/(x-y) := by
  rw [eq_div_iff (sub_ne_zero.mpr h)]
  linarith

theorem shared_fit (a b c x y : ℝ) (h : x ≠ y)
    (h₁ : a = c+x*b) (h₂ : a = c+y*b) : b=0 := by
  have he : (x-y)*b=0 := by linarith
  exact (mul_eq_zero.mp he).resolve_left (sub_ne_zero.mpr h)

open InsideKernel.Reconstruction Matrix

abbrev Room (n : ℕ) := Matrix (Fin (n+1)) (Fin (n+1)) ℂ

def counted {n : ℕ} (r : Room n) : Prop :=
  Law (fun a : Room n => trace (r*a))

theorem identity_coeff (n : ℕ) (a b : ℂ)
    (h : a • (1 : Room n) = b • (1 : Room n)) : a=b := by
  have h' := congrArg (fun q : Room n => q 0 0) h
  simpa using h'

theorem integer_room {n : ℕ} (r : Room n) :
    counted r ↔ ∃ m : ℕ, r=(m:ℂ) • (1 : Room n) :=
  only_a_whole_can_be_counted r

theorem two_copies (n : ℕ) : counted ((2 : ℂ) • (1 : Room n)) := by
  apply (integer_room _).mpr
  exact ⟨2, by norm_num⟩

theorem power_count (n k m : ℕ) :
    ((m:ℂ) • (1 : Room n))^k = ((m^k:ℕ):ℂ) • (1 : Room n) := by
  rw [smul_pow,one_pow,Nat.cast_pow]

theorem divisible_return {n : ℕ} (r : Room n) (hr : counted r) (hn : r ≠ 0)
    (h : ∀ k : ℕ, 0 < k → ∃ s : Room n, counted s ∧ r=s^k) :
    r=1 := by
  obtain ⟨D,hD⟩ := (integer_room r).mp hr
  have hi : D=1 := by
    apply all_splits
    intro k hk
    obtain ⟨s,hs,he⟩ := h k hk
    obtain ⟨m,hm⟩ := (integer_room s).mp hs
    have hp : 0 < m := by
      by_contra! hz
      have hm0 : m=0 := Nat.eq_zero_of_le_zero hz
      apply hn
      rw [he,hm,hm0,Nat.cast_zero,zero_smul,zero_pow hk.ne']
    refine ⟨m,hp,?_⟩
    rw [hm,power_count] at he
    have hw := identity_coeff n _ _ (hD.symm.trans he)
    exact_mod_cast hw
  rw [hD,hi,Nat.cast_one,one_smul]

theorem unit_divides (n : ℕ) (k : ℕ) :
    ∃ s : Room n, counted s ∧ (1 : Room n)=s^k := by
  refine ⟨1,(integer_room _).mpr ⟨1,?_⟩,?_⟩
  · simp
  · simp

theorem inverse_return {n : ℕ} (r s : Room n)
    (hr : counted r) (hs : counted s) (h : r*s=1) : r=1 ∧ s=1 := by
  obtain ⟨D,hD⟩ := (integer_room r).mp hr
  obtain ⟨m,hm⟩ := (integer_room s).mp hs
  have he : (((D*m:ℕ):ℂ) • (1 : Room n)) = (1:ℂ) • (1 : Room n) := by
    rw [hD,hm,smul_mul_assoc,mul_smul_comm,one_mul,smul_smul] at h
    rw [Nat.cast_mul,one_smul,h]
  have hu : D*m=1 := by
    have he' := identity_coeff n _ _ he
    exact_mod_cast he'
  have e : D=1 := Nat.eq_one_of_dvd_one ⟨m,hu.symm⟩
  have g : m=1 := by simpa [e] using hu
  simp [hD,hm,e,g]

theorem two_is_distinct (n : ℕ) : ((2:ℂ) • (1 : Room n)) ≠ 1 := by
  intro he
  have h' := identity_coeff n 2 1 (by rw [one_smul,he])
  norm_num at h'

end

#print axioms discrepancy
#print axioms product_bound
#print axioms flat
#print axioms integer_weight
#print axioms purity
#print axioms small
#print axioms large
#print axioms variance_bound
#print axioms near_integer
#print axioms swap_floor
#print axioms repeated
#print axioms recover_shift
#print axioms integral_root
#print axioms all_splits
#print axioms close_root
#print axioms square_excess
#print axioms difference
#print axioms shared_fit
#print axioms identity_coeff
#print axioms integer_room
#print axioms two_copies
#print axioms power_count
#print axioms divisible_return
#print axioms unit_divides
#print axioms inverse_return
#print axioms two_is_distinct

end Cut324
