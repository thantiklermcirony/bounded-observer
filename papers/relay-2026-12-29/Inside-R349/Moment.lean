import Counts
import Phases

/-! Return probabilities to one common time phase, including zeros.
    Degree is the number of tick applications, so a word of length N has degree N+1. -/
namespace Moment349
noncomputable section
open Counts349 Complex
open scoped ComplexConjugate

variable {F G : List Tag → ℂ} {a b c d : ℂ} {i j H : ℕ}

/-- Every linear relation between the tables at degree i also holds for a and b. -/
def derived (F G : List Tag → ℂ) (i : ℕ) (a b : ℂ) : Prop :=
  ∀ x y : ℂ, (∀ p : List Tag, p.length + 1 = i → x * F p = y * G p) → x * a = y * b

def bare (F : List Tag → ℂ) (i : ℕ) := F (List.replicate (i-1) Tag.idle)

theorem plain (F G : List Tag → ℂ) (hi : 0 < i) :
    derived F G i (bare F i) (bare G i) := by
  intro x y h
  exact h _ (by rw [List.length_replicate];omega)

theorem multiply (hf : cuts F) (hg : cuts G)
    (ha : derived F G i a b) (hc : derived F G j c d) :
    derived F G (i+j) (a*c) (b*d) := by
  intro x y h
  rw [← mul_assoc,← mul_assoc]
  apply hc
  intro q hq
  rw [mul_right_comm x, mul_right_comm y]
  apply ha
  intro p hp
  obtain ⟨s,hs⟩ := hf p q
  obtain ⟨t,ht⟩ := hg p q
  have eq (u : Tag) := h (p ++ u :: q) (by simp; omega)
  have u := eq Tag.idle
  have v := eq Tag.flip
  rw [hs,ht] at u v
  simp only [amp,phase] at u v
  linear_combination (u-v) / 2

theorem raised (hf : cuts F) (hg : cuts G) (ha : derived F G i a b)
    {k : ℕ} (hk : 0 < k) : derived F G (i*k) (a^k) (b^k) := by
  induction k with
  | zero => omega
  | succ k ih =>
    by_cases h : k = 0
    · simpa [h] using ha
    rw [Nat.mul_succ,pow_succ,pow_succ]
    exact multiply hf hg (ih (by omega)) ha

theorem products (hf : cuts F) (hg : cuts G) (data : same F G H)
    (ha : derived F G i a b) (hc : derived F G i c d) (hi : i ≤ H+1) :
    a * conj c = b * conj d := by
  rw [mul_comm a, mul_comm b]
  apply ha
  intro p hp
  have key : conj (F p) * c = conj (G p) * d := by
    apply hc
    intro q hq
    rw [mul_comm _ (F q), mul_comm _ (G q)]
    exact connected hf hg data [] q p (by omega) (by simp; omega)
  have step := congrArg (fun z => conj z) key
  simpa only [map_mul,starRingEnd_self_apply,mul_comm] using step

theorem equal_norm (hf : cuts F) (hg : cuts G) (data : same F G H)
    (ha : derived F G i a b) (hi : i ≤ H+1) : ‖a‖ = ‖b‖ := by
  have eq := products hf hg data ha ha hi
  have he := congrArg norm eq
  simp only [norm_mul,Complex.norm_conj,← sq] at he
  exact (sq_eq_sq₀ (norm_nonneg a) (norm_nonneg b)).mp he

theorem ratio (hf : cuts F) (hg : cuts G) (data : same F G H)
    (ha : derived F G i a b) (hc : derived F G i c d) (hi : i ≤ H+1)
    (nb : b ≠ 0) (nd : d ≠ 0) : a/b = c/d := by
  have nc := norm_ne_zero_iff.mp ((equal_norm hf hg data hc hi).symm ▸
    (norm_ne_zero_iff.mpr nd))
  apply (div_eq_div_iff nb nd).mpr
  apply mul_right_cancel₀ (show conj c ≠ 0 by simpa)
  calc
    _ = a * conj c * d := mul_right_comm _ _ _
    _ = c * conj c * b := by rw [products hf hg data ha hc hi,products hf hg data hc hc hi];ring
    _ = _ := by ring

theorem pair (hf : cuts F) (hg : cuts G) (data : same F G H)
    (hi : 0 < i) (hj : 0 < j)
    (bound : i * (j / i.gcd j) ≤ H+1)
    (ni : bare G i ≠ 0) (nj : bare G j ≠ 0) :
    (bare F i / bare G i) ^ (j / i.gcd j) =
      (bare F j / bare G j) ^ (i / i.gcd j) := by
  have gi := Nat.gcd_dvd_left i j
  have gj := Nat.gcd_dvd_right i j
  have hgcd := Nat.gcd_pos_of_pos_left j hi
  have pi : 0 < i / i.gcd j := Nat.div_pos (Nat.le_of_dvd hi gi) hgcd
  have pj : 0 < j / i.gcd j := Nat.div_pos (Nat.le_of_dvd hj gj) hgcd
  have eq : i * (j / i.gcd j) = j * (i / i.gcd j) := by
    let g := i.gcd j
    calc
      _ = (g * (i/g)) * (j/g) := by rw [Nat.mul_div_cancel' gi]
      _ = (g * (j/g)) * (i/g) := mul_right_comm _ _ _
      _ = _ := by rw [Nat.mul_div_cancel' gj]
  have x := raised hf hg (plain F G hi) pj
  have y := raised hf hg (plain F G hj) pi
  rw [← eq] at y
  rw [div_pow,div_pow]
  exact ratio hf hg data x y bound (pow_ne_zero _ ni) (pow_ne_zero _ nj)

theorem align (hf : cuts F) (hg : cuts G) (data : same F G H)
    {N : ℕ} (hn : N ≤ H+1)
    (bound : ∀ i, 0 < i → i ≤ N → bare G i ≠ 0 →
             ∀ j, 0 < j → j ≤ N → bare G j ≠ 0 → i * (j / i.gcd j) ≤ H+1) :
    ∃ z : ℂ, ‖z‖ = 1 ∧ ∀ k, 0 < k → k ≤ N → bare F k = z ^ k * bare G k := by
  classical
  let S := (Finset.Icc 1 N).filter fun k => bare G k ≠ 0
  have mem (k : ℕ) : k ∈ S ↔ (0 < k ∧ k ≤ N) ∧ bare G k ≠ 0 := by
    simp [S,Nat.one_le_iff_ne_zero,Nat.pos_iff_ne_zero]
  have valid : ∀ k ∈ S, 0 < k := fun k hk => ((mem k).mp hk).1.1
  let r (k : ℕ) := bare F k / bare G k
  have units : ∀ k ∈ S, ‖r k‖ = 1 := by
    intro k hk
    obtain ⟨⟨hp,hle⟩,h⟩ := (mem k).mp hk
    unfold r
    rw [norm_div,equal_norm hf hg data (plain F G hp) (hle.trans hn),
        div_self (norm_ne_zero_iff.mpr h)]
  have comp : Phases349.compatible S r := by
    intro k hk l hl
    obtain ⟨⟨x,y⟩,a⟩ := (mem k).mp hk
    obtain ⟨⟨u,v⟩,b⟩ := (mem l).mp hl
    exact pair hf hg data x u (bound k x y a l u v b) a b
  have choice : ∃ z : ℂ, ‖z‖ = 1 ∧ ∀ k ∈ S, z ^ k = r k := by
    by_cases he : S.Nonempty
    · exact Phases349.match_phases he valid units comp
    · exact ⟨1,norm_one,fun k h => (he ⟨k,h⟩).elim⟩
  obtain ⟨z,hz,h⟩ := choice
  refine ⟨z,hz,?_⟩
  intro k hp hle
  by_cases nz : bare G k = 0
  · have eq := equal_norm hf hg data (plain F G hp) (hle.trans hn)
    rw [nz,norm_zero,norm_eq_zero] at eq
    rw [nz,eq,mul_zero]
  rw [h k ((mem k).mpr ⟨⟨hp,hle⟩,nz⟩)]
  exact (div_mul_cancel₀ _ nz).symm

theorem budget {N : ℕ} (hn : N ≤ H+1) (hq : N*(N-1) ≤ H+1)
    (hi : 0 < i) (xi : i ≤ N) (xj : j ≤ N) : i * (j / i.gcd j) ≤ H+1 := by
  by_cases eq : i = j
  · subst j
    rw [Nat.gcd_self,Nat.div_self hi,mul_one]
    exact xi.trans hn
  apply le_trans (Nat.mul_le_mul_left i (Nat.div_le_self j _))
  apply le_trans _ hq
  by_cases m : j = N
  · rw [Nat.mul_comm i]
    exact Nat.mul_le_mul xj (by omega)
  exact Nat.mul_le_mul xi (by omega)

theorem common_phase (hf : cuts F) (hg : cuts G) (data : same F G H)
    {N : ℕ} (hn : N ≤ H+1) (hq : N*(N-1) ≤ H+1) :
    ∃ z : ℂ, ‖z‖ = 1 ∧ ∀ k, 0 < k → k ≤ N → bare F k = z ^ k * bare G k :=
  align hf hg data hn (fun _ hi xi _ _ _ xj _ => budget hn hq hi xi xj)

end
end Moment349
#print axioms Moment349.plain
#print axioms Moment349.multiply
#print axioms Moment349.raised
#print axioms Moment349.products
#print axioms Moment349.equal_norm
#print axioms Moment349.ratio
#print axioms Moment349.pair
#print axioms Moment349.align
#print axioms Moment349.budget
#print axioms Moment349.common_phase
