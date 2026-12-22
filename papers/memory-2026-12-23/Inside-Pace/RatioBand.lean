import WindowLaw
import Mathlib.NumberTheory.DiophantineApproximation.Basic
noncomputable section
open Real
namespace RatioBand

/-- The first coefficient can be as large as requested, even for rational x/y. -/
theorem repeated {x y ε : ℝ} (hy : 0 < y) (hε : 0 < ε) (M : ℕ) :
    ∃ k l : ℤ, (M : ℝ) ≤ k ∧ |k*x - l*y| ≤ ε := by
  obtain ⟨n, hn⟩ := exists_nat_gt (y / ε)
  have h : 0 < n := by exact_mod_cast (div_pos hy hε).trans hn
  obtain ⟨j,q,hq,_,hd⟩ := Real.exists_int_int_abs_mul_sub_le ((M:ℝ)*x/y) h
  refine ⟨q*M,j,?_,?_⟩
  · push_cast
    exact le_mul_of_one_le_left (Nat.cast_nonneg M) (by exact_mod_cast (show 1 ≤ q by omega))
  · push_cast
    rw [show (q:ℝ)*M*x-j*y=(q*((M:ℝ)*x/y)-j)*y by field_simp,abs_mul,abs_of_pos hy]
    refine (mul_le_mul_of_nonneg_right hd hy.le).trans ?_
    rw [one_div,inv_mul_eq_div]
    have m := (div_lt_iff₀ hε).mp hn
    apply (div_le_iff₀ (by positivity : 0 < (n:ℝ)+1)).mpr
    nlinarith

theorem linear {x y X Y ε B : ℝ} (hy : 0 < y) (hε : 0 < ε)
    (limit : ∀ k l : ℤ, |k*x-l*y| ≤ ε → |k*X-l*Y| ≤ B) :
    X = (Y/y)*x := by
  by_contra h
  have d := abs_pos.mpr (sub_ne_zero.mpr h)
  obtain ⟨M,hM⟩ := exists_nat_gt ((B+|Y/y| *ε)/|X-Y/y*x|)
  obtain ⟨k,l,hk,hkl⟩ := repeated (x:=x) hy hε M
  have k0 : 0 ≤ (k:ℝ) := (Nat.cast_nonneg M).trans hk
  have huge := (div_lt_iff₀ d).mp (hM.trans_le hk)
  apply huge.not_ge
  rw [← abs_of_nonneg k0,← abs_mul]
  have e : (k:ℝ)*(X-Y/y*x) = (k*X-l*Y) - (Y/y)*(k*x-l*y) := by field_simp; ring
  rw [e]
  rw [sub_eq_add_neg]
  apply (abs_add_le _ _).trans
  rw [abs_neg]
  rw [abs_mul]
  exact add_le_add (limit k l hkl) (mul_le_mul_of_nonneg_left hkl (abs_nonneg _))

variable {ι : Type*}

/-- No bound on the total number of copies is assumed. -/
def band (L E : ι → ℝ) : Prop :=
  ∃ ε B : ℝ, 0 < ε ∧ ∀ (i j a b : ι) (k l : ℤ),
    |k*(L i - L j) - l*(L a - L b)| ≤ ε →
    |k*(E i - E j) - l*(E a - E b)| ≤ B

theorem select {L E : ι → ℝ} {a b : ι} (ha : L b < L a) :
    band L E ↔ ∃ c d : ℝ, ∀ i, E i = d - c*L i := by
  constructor
  · rintro ⟨ε,B,hε,u⟩
    let c := (E a-E b)/(L a-L b)
    refine ⟨-c,E b-c*L b,fun i => ?_⟩
    have m : E i - E b = c*(L i-L b) := linear (sub_pos.mpr ha) hε (u i b a b)
    linarith
  · rintro ⟨c,d,v⟩
    refine ⟨1,|c|,one_pos,fun i j u w k l r => ?_⟩
    rw [v i,v j,v u,v w,show (k:ℝ)*(d-c*L i-(d-c*L j))-l*(d-c*L u-(d-c*L w)) =
         -c*(k*(L i-L j)-l*(L u-L w)) by ring,abs_mul,abs_neg]
    exact mul_le_of_le_one_right (abs_nonneg _) r

end RatioBand

#print axioms RatioBand.repeated
#print axioms RatioBand.linear
#print axioms RatioBand.select
