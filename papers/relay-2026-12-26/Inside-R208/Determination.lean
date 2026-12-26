import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Normed.Group.Tannery
import Mathlib.Analysis.SpecificLimits.Normed
import Mathlib.Topology.Algebra.InfiniteSum.Ring
import Mathlib.Data.Nat.Factorization.Basic
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Determination
open Filter Topology
noncomputable section

variable {ι : Type*}

def sample (w : ι → ℕ) (a : ι → ℂ) (k : ℕ) : ℂ :=
  ∑' j, a j * ((1:ℂ) / w j)^k

theorem smaller {m n : ℕ} (lt : m < n) :
    ‖(m:ℂ) / n‖ < 1 := by
  rw [norm_div,Complex.norm_natCast,Complex.norm_natCast]
  exact (div_lt_one (by exact_mod_cast (show 0 < n by omega))).mpr (by exact_mod_cast lt)

-- If lower coefficients vanish, normalization extracts exactly one coefficient.
theorem leading {w : ι → ℕ} {a : ι → ℂ} (inj : Function.Injective w)
    (hs : Summable (fun j => ‖a j‖)) {i : ι} (hi : 0 < w i)
    (lower : ∀ j, w j < w i → a j = 0) :
    Tendsto (fun k : ℕ => sample w a k * (w i : ℂ)^k) atTop (𝓝 (a i)) := by
  classical
  let f : ℕ → ι → ℂ := fun k j => a j * ((w i:ℂ) / w j)^k
  let g : ι → ℂ := fun j => if j = i then a i else 0
  have norm : ∀ k j, ‖f k j‖ ≤ ‖a j‖ := by
    intro k j
    rcases lt_or_ge (w j) (w i) with lt|le
    · simp [f,lower j lt]
    · have ratio : ‖(w i:ℂ) / w j‖ ≤ 1 := by
        rw [norm_div,Complex.norm_natCast,Complex.norm_natCast]
        exact (div_le_one (by exact_mod_cast (hi.trans_le le))).mpr (by exact_mod_cast le)
      dsimp [f]
      rw [norm_mul,norm_pow]
      exact mul_le_of_le_one_right (norm_nonneg _) (pow_le_one₀ (norm_nonneg _) ratio)
  have points : ∀ j, Tendsto (fun k => f k j) atTop (𝓝 (g j)) := by
    intro j
    rcases lt_trichotomy (w j) (w i) with lt | eq | gt
    · have ne : j ≠ i := fun e => lt.ne (congrArg w e)
      simp [f,g,ne,lower j lt]
    · have nz : (w i:ℂ) ≠ 0 := by exact_mod_cast hi.ne'
      rw [inj eq]
      simp [f,g,nz]
    · have ne : j ≠ i := fun e => gt.ne' (congrArg w e)
      simpa [f,g,ne] using
        (tendsto_pow_atTop_nhds_zero_of_norm_lt_one (smaller gt)).const_mul (a j)
  have limit := tendsto_tsum_of_dominated_convergence hs points
    (Eventually.of_forall norm)
  have mass : (∑' j, g j) = a i := by simp [g]
  rw [mass] at limit
  refine limit.congr' (Eventually.of_forall fun k => ?_)
  dsimp only [sample]
  rw [← tsum_mul_right]
  refine tsum_congr fun j => ?_
  dsimp [f]
  rw [mul_assoc,← mul_pow]
  ring

theorem uniqueness {w : ι → ℕ} {a : ι → ℂ}
    (inj : Function.Injective w) (zero : ∀ i, w i = 0 → a i = 0)
    (hs : Summable (fun j => ‖a j‖))
    (obs : ∀ᶠ k : ℕ in atTop, sample w a k = 0) : a = 0 := by
  have result : ∀ n : ℕ, ∀ i, w i = n → a i = 0 := by
    intro n
    induction n using Nat.strong_induction_on with
    | ind n ih =>
      intro i eq
      by_cases h : w i = 0
      · exact zero i h
      have first := leading inj hs (Nat.pos_of_ne_zero h)
        (fun j lt => ih (w j) (lt.trans_eq eq) j rfl)
      have last : Tendsto (fun k : ℕ => sample w a k * (w i : ℂ)^k) atTop (𝓝 0) := by
        refine tendsto_const_nhds.congr' ?_
        filter_upwards [obs] with k hk
        simp [hk]
      exact tendsto_nhds_unique first last
  exact funext fun i => result (w i) i rfl

theorem natural {a : ℕ → ℂ} (h0 : a 0 = 0)
    (hs : Summable (fun j => ‖a j‖))
    (obs : ∀ᶠ k : ℕ in atTop, (∑' n, a n * ((1:ℂ)/n)^k) = 0) : a = 0 :=
  uniqueness (w := id) Function.injective_id
    (fun i hi => by change i = 0 at hi; rw [hi,h0]) hs obs

def code (x : ℕ × ℕ) : ℕ := 2^x.1 * 3^x.2

theorem code_positive (x : ℕ × ℕ) : 0 < code x := by
  unfold code
  positivity

theorem digit2 (x : ℕ × ℕ) : (code x).factorization 2 = x.1 := by
  unfold code
  rw [Nat.factorization_mul (by positivity) (by positivity),
    Nat.prime_two.factorization_pow,Nat.prime_three.factorization_pow]
  simp

theorem digit3 (x : ℕ × ℕ) : (code x).factorization 3 = x.2 := by
  unfold code
  rw [Nat.factorization_mul (by positivity) (by positivity),
    Nat.prime_two.factorization_pow,Nat.prime_three.factorization_pow]
  simp

theorem code_injective : Function.Injective code := by
  intro x y h
  exact Prod.ext (by rw [← digit2 x,h,digit2]) (by rw [← digit3 x,h,digit3])

-- A coefficient array need only converge absolutely at one sampled scale.
def attenuate (w : ι → ℕ) (a : ι → ℂ) (K : ℕ) (i : ι) : ℂ :=
  a i * ((1:ℂ)/w i)^K

theorem shift (w : ι → ℕ) (a : ι → ℂ) (K k : ℕ) :
    sample w (attenuate w a K) k = sample w a (K+k) := by
  exact tsum_congr (fun i => by dsimp [attenuate]; rw [pow_add,mul_assoc])

theorem shifted {w : ι → ℕ} {a : ι → ℂ} {K : ℕ}
    (inj : Function.Injective w) (positive : ∀ i, 0 < w i)
    (hs : Summable (fun j => ‖attenuate w a K j‖))
    (obs : ∀ᶠ k : ℕ in atTop, sample w a k = 0) : a = 0 := by
  have h : ∀ᶠ k : ℕ in atTop, sample w (attenuate w a K) k = 0 := by
    obtain ⟨n,hn⟩ := eventually_atTop.1 obs
    filter_upwards [eventually_ge_atTop n] with k hk
    rw [shift]
    exact hn _ (by omega)
  have z := uniqueness inj (fun i hi => ((positive i).ne' hi).elim) hs h
  funext i
  have u : a i * ((1:ℂ)/w i)^K = 0 := congrFun z i
  have ne : (w i:ℂ) ≠ 0 := by exact_mod_cast (positive i).ne'
  exact (mul_eq_zero.mp u).resolve_right (pow_ne_zero _ (div_ne_zero one_ne_zero ne))

def term (a : ℕ × ℕ → ℂ) (k : ℕ) (i : ℕ × ℕ) :=
  a i * (((1:ℂ)/2)^k)^i.1 * (((1:ℂ)/3)^k)^i.2

theorem substitution (a : ℕ × ℕ → ℂ) (k : ℕ) (i : ℕ × ℕ) :
    term a k i = attenuate code a k i := by
  unfold term attenuate code
  push_cast
  rw [mul_assoc, ← pow_mul, ← pow_mul, Nat.mul_comm k i.1, Nat.mul_comm k i.2,
    pow_mul,pow_mul,← mul_pow,div_pow,div_pow,one_pow,one_pow,div_mul_div_comm,one_mul]

theorem paired {a : ℕ × ℕ → ℂ} {K : ℕ}
    (hs : Summable (fun j => ‖term a K j‖))
    (obs : ∀ᶠ k : ℕ in atTop, (∑' j, term a k j) = 0) : a = 0 := by
  simp_rw [substitution] at hs obs
  exact shifted code_injective code_positive hs obs

theorem tail_summable {w : ι → ℕ} {a : ι → ℂ} {K k : ℕ}
    (positive : ∀ i, 0 < w i) (hs : Summable (fun j => ‖attenuate w a K j‖))
    (later : K ≤ k) : Summable (attenuate w a k) := by
  apply Summable.of_norm_bounded hs
  intro i
  unfold attenuate
  rw [norm_mul,norm_mul,norm_pow,norm_pow]
  have le : ‖(1:ℂ)/w i‖ ≤ 1 := by
    rw [norm_div,norm_one,Complex.norm_natCast]
    have p : 1 ≤ (w i:ℝ) := by exact_mod_cast positive i
    exact (div_le_one (by linarith)).mpr p
  exact mul_le_mul_of_nonneg_left
    (pow_le_pow_of_le_one (norm_nonneg _) le later) (norm_nonneg _)

theorem comparison {a b : ℕ × ℕ → ℂ} {K : ℕ}
    (ha : Summable (fun i => ‖term a K i‖))
    (hb : Summable (fun i => ‖term b K i‖))
    (obs : ∀ᶠ k : ℕ in atTop, (∑' j, term a k j) = (∑' j, term b k j)) :
    a = b := by
  have diff : ∀ k i, term (a-b) k i = term a k i - term b k i := by
    intro k i
    simp only [term,Pi.sub_apply,sub_mul]
  have hs : Summable (fun i => ‖term (a-b) K i‖) := by
    apply Summable.of_nonneg_of_le (fun _ => norm_nonneg _) _ (ha.add hb)
    intro i
    rw [diff]
    exact norm_sub_le _ _
  have later {c : ℕ × ℕ → ℂ} (hc : Summable (fun i => ‖term c K i‖))
      {k : ℕ} (hk : K ≤ k) : Summable (term c k) := by
    have h1 : term c K = attenuate code c K := funext (substitution _ _)
    rw [h1] at hc
    rw [show term c k = attenuate code c k from funext (substitution _ _)]
    exact tail_summable code_positive hc hk
  apply sub_eq_zero.mp
  apply paired hs
  filter_upwards [eventually_ge_atTop K,obs] with k hk eq
  simp_rw [diff]
  rw [(later ha hk).tsum_sub (later hb hk),eq,sub_self]

-- Finite-scale accuracy after subtraction of the lower terms.
-- The data error is multiplied by the k-th power of the target index.
theorem ratio {m n : ℕ} (lt : m < n) :
    ‖(m:ℂ)/n‖ ≤ (m:ℝ)/(m+1) := by
  rw [norm_div,Complex.norm_natCast,Complex.norm_natCast]
  have b : (m:ℝ)+1 ≤ n := by exact_mod_cast lt
  exact div_le_div_of_nonneg_left (by positivity) (by positivity) b

theorem remainder {w : ι → ℕ} {a : ι → ℂ}
    (inj : Function.Injective w) (positive : ∀ j, 0 < w j)
    (hs : Summable (fun j => ‖a j‖)) (i : ι)
    (lower : ∀ j, w j < w i → a j = 0) (k : ℕ) :
    ‖sample w a k * (w i:ℂ)^k - a i‖ ≤
      (∑' j, ‖a j‖) * ((w i:ℝ)/(w i+1))^k := by
  classical
  let f := fun j => attenuate w a k j * (w i:ℂ)^k
  let g := fun j => if j = i then a i else 0
  have sf : Summable f := by
    have base : Summable (fun j => ‖attenuate w a 0 j‖) := by simpa [attenuate]
    exact (tail_summable positive base (Nat.zero_le k)).mul_right _
  have sg : Summable g := summable_of_ne_finset_zero (s := {i})
    (fun j hj => by simp [g,show j ≠ i by simpa using hj])
  have one : ∑' j, g j = a i := by simp [g]
  have rep : ∀ j, f j = a j * ((w i:ℂ)/w j)^k := by
    intro j
    dsimp [f,attenuate]
    rw [mul_assoc,← mul_pow]
    ring
  have back : (∑' j, f j) = sample w a k * (w i:ℂ)^k := by
    dsimp [f,attenuate,sample]
    rw [tsum_mul_right]
  rw [← back,← one,← sf.tsum_sub sg]
  apply tsum_of_norm_bounded (hs.hasSum.mul_right _)
  intro j
  rcases lt_trichotomy (w j) (w i) with lt | eq | gt
  · have ne : j ≠ i := fun e => lt.ne (congrArg w e)
    simp [rep,g,ne,lower j lt]
  · have nz : (w i:ℂ) ≠ 0 := by exact_mod_cast (positive i).ne'
    rw [inj eq,rep]
    simp [g,nz]
    positivity
  · have ne : j ≠ i := fun e => gt.ne' (congrArg w e)
    rw [rep,show g j = 0 by simp [g,ne],sub_zero,norm_mul,norm_pow]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (norm_nonneg _) (ratio gt) k)
      (norm_nonneg _)

theorem noisy {w : ι → ℕ} {a : ι → ℂ}
    (inj : Function.Injective w) (positive : ∀ j, 0 < w j)
    (hs : Summable (fun j => ‖a j‖)) (i : ι)
    (lower : ∀ j, w j < w i → a j = 0) (k : ℕ)
    {z : ℂ} {e : ℝ} (err : ‖z-sample w a k‖ ≤ e) :
    ‖z * (w i:ℂ)^k - a i‖ ≤ e*(w i:ℝ)^k +
      (∑' j, ‖a j‖)*((w i:ℝ)/(w i+1))^k := by
  apply (norm_sub_le_norm_sub_add_norm_sub _ (sample w a k * (w i:ℂ)^k) _).trans
  apply add_le_add _ (remainder inj positive hs i lower k)
  rw [← sub_mul,norm_mul,norm_pow,Complex.norm_natCast]
  exact mul_le_mul_of_nonneg_right err (by positivity)

end
end Determination

#print axioms Determination.smaller
#print axioms Determination.leading
#print axioms Determination.uniqueness
#print axioms Determination.natural
#print axioms Determination.code_positive
#print axioms Determination.digit2
#print axioms Determination.digit3
#print axioms Determination.code_injective
#print axioms Determination.shift
#print axioms Determination.shifted
#print axioms Determination.substitution
#print axioms Determination.paired
#print axioms Determination.tail_summable
#print axioms Determination.comparison
#print axioms Determination.ratio
#print axioms Determination.remainder
#print axioms Determination.noisy
