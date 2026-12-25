import InsideKernel.Law
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open InsideKernel.Reconstruction Matrix

open scoped ComplexOrder
namespace LoadLaw

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}

theorem scalarGram {n : ℕ} {R : Matrix (Fin n) (Fin n) ℂ} {c : ℂ}
    (s : Rᴴ = R) (u : R.trace = c * (n : ℂ))
    (v : (R*R).trace = c * (c * (n : ℂ))) : R = c • (1 : Matrix (Fin n) (Fin n) ℂ) := by
  apply sub_eq_zero.mp
  rw [← trace_conjTranspose_mul_self_eq_zero_iff]
  rw [conjTranspose_sub,s,conjTranspose_smul,conjTranspose_one,sub_mul,mul_sub,mul_sub,
    trace_sub,trace_sub,trace_sub,Matrix.mul_smul,Matrix.smul_mul,Matrix.smul_mul,
    one_mul,one_mul,mul_one,trace_smul,trace_smul,trace_smul,trace_smul,trace_one,
    Fintype.card_fin,u,v]
  simp only [smul_eq_mul]
  ring

theorem measuredAdvance (law : Law W) (a : M) (c : ℂ)
    (u : W (a * star a) = c * W 1)
    (v : W ((a * star a)*(a * star a)) = c * (c * W 1)) :
    ∃ (n : ℕ) (Q : QuantumWeb M n), (∀ b, (Q.act b).trace = W b) ∧
    Q.act a * (Q.act a)ᴴ = c • (1 : Matrix (Fin n) (Fin n) ℂ) := by
  obtain ⟨n,Q,h⟩ := (one_law_iff_quantum W).mp law
  refine ⟨n,Q,h,?_⟩
  have hn : W 1 = (n : ℂ) := by rw [← h, map_one, trace_one, Fintype.card_fin]
  apply scalarGram
  · rw [conjTranspose_mul,conjTranspose_conjTranspose]
  · rw [← Q.echo, ← map_mul, h, u, hn]
  · rw [← Q.echo, ← map_mul, ← map_mul, h, v, hn]

theorem noBias (law : Law W) (a : M) (c : ℂ)
    (u : W (a * star a) = c * W 1)
    (v : W ((a * star a)*(a * star a)) = c * (c * W 1)) (x : M) :
    W (star a * x * a) = c * W x := by
  obtain ⟨n,Q,h,p⟩ := measuredAdvance law a c u v
  rw [mul_assoc, law.start (star a), mul_assoc, ← h, map_mul, map_mul, Q.echo, p,
      Matrix.mul_smul,mul_one,trace_smul,h,smul_eq_mul]


def rebased (W : M → ℂ) (a : M) (k : ℂ) (x : M) := k * W (star a * x * a)

theorem originIdentity (law : Law W) (a : M) (k : ℂ) (x : M) :
    rebased W a k x = k * W ((a * star a) * x) := by
  unfold rebased
  rw [law.start (star a * x), ← mul_assoc]

theorem rotated (law : Law W) (a : M) (k : ℂ) (hk : k ≠ 0)
    (fresh : Law (rebased W a k)) (x y : M) :
    W ((a * star a * x) * y) = W ((x * (a * star a)) * y) := by
  have h := fresh.start x y
  rw [originIdentity law,originIdentity law] at h
  rw [mul_assoc, mul_assoc x, law.start x]
  exact (mul_left_cancel₀ hk h).trans (by simp only [mul_assoc])

theorem centralOrigin (law : Law W) (a : M) (k : ℂ) (hk : k ≠ 0)
    (fresh : Law (rebased W a k)) {n : ℕ} (Q : QuantumWeb M n)
    (h : ∀ b, (Q.act b).trace = W b) (x : M) :
    (Q.act a * (Q.act a)ᴴ) * Q.act x = Q.act x * (Q.act a * (Q.act a)ᴴ) := by
  let u := a * star a * x
  let v := x * (a * star a)
  have eq : ∀ y, (Q.act u * (Q.act y)ᴴ).trace = (Q.act v * (Q.act y)ᴴ).trace := by
    intro y
    rw [← Q.echo,← map_mul,← map_mul,h,h]
    exact rotated law a k hk fresh (x) (star y)
  rw [← Q.echo,← map_mul,← map_mul,← map_mul]
  change Q.act u = Q.act v
  apply sub_eq_zero.mp
  rw [← trace_conjTranspose_mul_self_eq_zero_iff,trace_mul_comm,conjTranspose_sub,mul_sub,
    sub_mul,sub_mul,trace_sub,trace_sub,trace_sub,eq,eq,sub_self,sub_self,sub_self]

theorem gainOnly (law : Law W) (a : M) (c : ℂ) (hc : c ≠ 0)
    (u : W (a * star a) = c * W 1)
    (v : W ((a * star a)*(a * star a)) = c * (c * W 1)) :
    Law (rebased W a c⁻¹) := by
  have e : rebased W a c⁻¹ = W := by
    funext x
    unfold rebased
    rw [noBias law a c u v x,inv_mul_cancel_left₀ hc]
  rw [e]
  exact law


theorem spectrum {n : ℕ} {R : Matrix (Fin n) (Fin n) ℂ} (hr : R.IsHermitian) :
    ∃ f : Fin n → ℂ, ∀ j : ℕ, (R^j).trace = ∑ i, (f i)^j := by
  refine ⟨RCLike.ofReal ∘ hr.eigenvalues, fun j => ?_⟩
  conv_lhs => rw [hr.spectral_theorem, ← map_pow, Unitary.conjStarAlgAut_apply,trace_mul_cycle,
    (hr.eigenvectorUnitary).property.1,one_mul,diagonal_pow,trace_diagonal]
  simp only [Pi.pow_apply,Function.comp_apply]

theorem removeLevels {ι κ : Type*} [Fintype ι] [Fintype κ]
    (x : ι → ℂ) (y : κ → ℂ) (u : ι → ℂ) (v : κ → ℂ)
    (mom : ∀ j : ℕ, ∑ i, u i * x i ^ j = ∑ i, v i * y i ^ j) (s : Finset ℂ) (j : ℕ) :
    ∑ i, (u i * x i ^ j) * ∏ a ∈ s, (x i - a) =
    ∑ i, (v i * y i ^ j) * ∏ a ∈ s, (y i - a) := by
  classical
  induction s using Finset.induction_on generalizing j with
  | empty => simpa using mom j
  | @insert a s ha ih =>
    simp only [Finset.prod_insert ha]
    have aux (b z p : ℂ) :
        b * z ^ j * ((z - a) * p) = b * z ^ (j+1) * p - b * z ^ j * p * a := by ring
    simp only [aux, Finset.sum_sub_distrib, ← Finset.sum_mul, ih]

open scoped Classical in
theorem separateLevels {ι κ : Type*} [Fintype ι] [Fintype κ]
    (x : ι → ℂ) (y : κ → ℂ) (u : ι → ℂ) (v : κ → ℂ)
    (mom : ∀ j : ℕ, ∑ i, u i * x i ^ j = ∑ i, v i * y i ^ j) (z : ℂ) :
    ∑ i, (if x i = z then u i else 0) = ∑ i, (if y i = z then v i else 0) := by
  let t := Finset.univ.image x ∪ Finset.univ.image y
  let s := t.erase z
  let p := fun w : ℂ => ∏ a ∈ s, (w - a)
  have nz : p z ≠ 0 := Finset.prod_ne_zero_iff.mpr fun a ha =>
    sub_ne_zero.mpr (Finset.mem_erase.mp ha).1.symm
  have split (w b : ℂ) (h : w ∈ t) : b * (w^0) * p w = (if w = z then b else 0) * p z := by
    split
    · next hw => simp [hw]
    · next hw =>
        have hz : p w = 0 := Finset.prod_eq_zero (Finset.mem_erase.mpr ⟨hw,h⟩) (sub_self w)
        simp [hz]
  have ex (i : ι) := split (x i) (u i) (by simp [t])
  have ey (i : κ) := split (y i) (v i) (by simp [t])
  have h := removeLevels x y u v mom s 0
  change ∑ i, (u i * x i ^ 0) * p (x i) = ∑ i, (v i * y i ^ 0) * p (y i) at h
  simp only [ex, ey, ← Finset.sum_mul] at h
  exact mul_right_cancel₀ nz h

open scoped Classical in
theorem integerOrigin (law : Law W) (a : M) (k : ℂ) (fresh : Law (rebased W a k)) :
    ∃ (n : ℕ) (x : Fin n → ℂ), (∀ j : ℕ, W ((a * star a)^j) = ∑ i, x i ^ j) ∧
    ∀ z : ℂ, ∃ q : ℕ, k * z * ((Finset.univ.filter fun i => x i = z).card : ℂ) = q := by
  obtain ⟨n,Q,h⟩ := (one_law_iff_quantum W).mp law
  obtain ⟨m,P,g⟩ := (one_law_iff_quantum _).mp fresh
  let r := a * star a
  have herm {l : ℕ} (B : QuantumWeb M l) : (B.act r).IsHermitian := by
    change (B.act (a * star a))ᴴ = B.act (a * star a)
    rw [map_mul,B.echo,conjTranspose_mul,conjTranspose_conjTranspose]
  obtain ⟨x,hx⟩ := spectrum (herm Q)
  obtain ⟨y,hy⟩ := spectrum (herm P)
  have wx (j : ℕ) : W (r^j) = ∑ i, x i ^ j := by rw [← h,map_pow,hx]
  refine ⟨n,x,wx,?_⟩
  have mom (j : ℕ) : ∑ i, k * x i * x i ^ j = ∑ i, (1 : ℂ) * y i ^ j := by
    simp only [one_mul]
    rw [← hy,← map_pow,g,originIdentity law]
    change _ = k * W (r * r ^ j)
    rw [← pow_succ',wx,Finset.mul_sum]
    simp only [pow_succ',mul_assoc]
  intro z
  refine ⟨(Finset.univ.filter fun i => y i = z).card,?_⟩
  have he := separateLevels x y (fun i => k * x i) (fun _ => 1) mom z
  have each (i : Fin n) : (if x i = z then k * x i else 0) =
      k * z * (if x i = z then 1 else 0) := by
    by_cases hz : x i = z <;> simp [hz]
  simp only [each,← Finset.mul_sum,Finset.sum_boole] at he
  exact he

theorem subsetBound {n : ℕ} (hn : 0 < (n : ℝ)) (f d : Fin n → ℝ) (m D : ℝ)
    (hf : ∀ i, f i ^ 2 = f i) (hm : ∑ i, f i = m)
    (hd : ∑ i, d i = 0) (he : ∑ i, d i ^ 2 = n * D) :
    (∑ i, f i * d i)^2 ≤ m * (n - m) * D := by
  have h := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i => (n:ℝ)*f i-m) d
  have id (i : Fin n) : ((n:ℝ) * f i - m) ^ 2 =
      ((n:ℝ)^2 - 2*n*m)*f i + m^2 := by
    rw [sub_sq,mul_pow,hf]
    ring
  simp only [id,sub_mul,mul_assoc,Finset.sum_sub_distrib,Finset.sum_add_distrib,
    ← Finset.mul_sum,hd,hm,he,Finset.sum_const,Finset.card_univ,Fintype.card_fin,
    nsmul_eq_mul,mul_zero,sub_zero,mul_pow] at h
  apply le_of_mul_le_mul_left _ (show 0 < (n:ℝ)^2 from pow_pos hn _)
  convert h using 1
  ring

theorem nearInteger {m q : ℕ} (h : ((q:ℝ)-(m:ℝ))^2 < 1) : m = q := by
  rcases lt_trichotomy m q with hq|hq|hq
  · have g : (m:ℝ)+1 ≤ q := by exact_mod_cast hq
    nlinarith [sq_nonneg ((q:ℝ)-m-1)]
  · exact hq
  · have g : (q:ℝ)+1 ≤ m := by exact_mod_cast hq
    nlinarith [sq_nonneg ((m:ℝ)-q-1)]

open scoped Classical in
theorem spectralGap {n : ℕ} (hn : 0 < (n:ℝ)) (x : Fin n → ℂ) (k : ℂ) (D : ℝ)
    (whole : ∀ z : ℂ, ∃ q : ℕ, k * z * ((Finset.univ.filter fun i => x i = z).card : ℂ) = q)
    (first : k * ∑ i, x i = (n:ℂ))
    (second : k^2 * ∑ i, x i ^ 2 = (n:ℂ) * (1 + D))
    (small : ∀ m : ℕ, m ≤ n → (m:ℝ) * (n - (m:ℝ)) * D < 1) :
    D = 0 := by
  let d := fun i => (k * x i).re - 1
  have pos (i : Fin n) :
      0 < (Finset.univ.filter fun j => x j = x i).card :=
    Finset.card_pos.mpr ⟨i,Finset.mem_filter.mpr ⟨Finset.mem_univ _, rfl⟩⟩
  have realD (i : Fin n) : (d i : ℂ) = k * x i - 1 := by
    obtain ⟨q,hq⟩ := whole (x i)
    have him := congrArg Complex.im hq
    rw [Complex.mul_im,Complex.natCast_im,Complex.natCast_re,mul_zero,zero_add,Complex.natCast_im] at him
    have him0 := (mul_eq_zero.mp him).resolve_right (Nat.cast_ne_zero.mpr (pos i).ne')
    apply Complex.ext <;> simp only [Complex.ofReal_re,Complex.ofReal_im,Complex.sub_re,Complex.one_re,Complex.sub_im,Complex.one_im,him0,sub_zero,d]
  have hd : ∑ i, d i = 0 := by
    apply Complex.ofReal_injective
    simp only [Complex.ofReal_sum,realD,Finset.sum_sub_distrib,← Finset.mul_sum,first,
      Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul,mul_one,sub_self,
      Complex.ofReal_zero]
  have he : ∑ i, d i ^ 2 = n * D := by
    apply Complex.ofReal_injective
    have expand (i : Fin n) : (k * x i - 1)^2 = k^2 * x i^2 - 2 * (k * x i) + 1 := by ring
    simp only [Complex.ofReal_sum,Complex.ofReal_pow,realD,expand,Finset.sum_add_distrib,
      Finset.sum_sub_distrib,← Finset.mul_sum,first,second,Finset.sum_const,Finset.card_univ,
      Fintype.card_fin,nsmul_eq_mul,Complex.ofReal_mul,Complex.ofReal_natCast]
    ring

  have vanish (i : Fin n) : d i = 0 := by
    let f := fun j => if x j = x i then (1:ℝ) else 0
    let m := (Finset.univ.filter fun j => x j = x i).card
    have hm : ∑ j, f j = m := Finset.sum_boole _ _
    have hf (j : Fin n) : f j ^ 2 = f j := by unfold f; split <;> norm_num
    have eq (j : Fin n) : f j * d j = f j * d i := by
      by_cases hj : x j = x i <;> simp [f,d,hj]
    have le : m ≤ n := (Finset.card_filter_le _ _).trans (by simp)
    have h := lt_of_le_of_lt (subsetBound hn f d m D hf hm hd he) (small m le)
    simp only [eq,← Finset.sum_mul,hm] at h
    obtain ⟨q,hq⟩ := whole (x i)
    change k * x i * (m:ℂ) = q at hq
    have realQ := congrArg Complex.re hq
    rw [Complex.mul_re,Complex.natCast_im,Complex.natCast_re,mul_zero,sub_zero,Complex.natCast_re] at realQ
    have md : (m:ℝ) * d i = (q:ℝ) - (m:ℝ) := by unfold d; rw [mul_sub,mul_comm _ (k*x i).re,realQ,mul_one]
    have mq : m = q := nearInteger (md ▸ h)
    rw [← mq,sub_self] at md
    exact (mul_eq_zero.mp md).resolve_left (Nat.cast_ne_zero.mpr (pos i).ne')
  have final : (n:ℝ) * D = 0 := by rw [← he]; simp [vanish]
  exact (mul_eq_zero.mp final).resolve_left hn.ne'

theorem originThreshold (law : Law W) (a : M) {N : ℕ} (hN : 0 < N) (size : W 1 = N)
    (c : ℂ) (hc : c ≠ 0) (D : ℝ) (fresh : Law (rebased W a c⁻¹))
    (u : W (a * star a) = c * W 1)
    (v : W ((a * star a)*(a * star a)) = c^2 * W 1 * (1 + D))
    (small : ∀ m : ℕ, m ≤ N → (m:ℝ) * (N - (m:ℝ)) * D < 1) :
    D = 0 ∧ (∀ x, W (star a * x * a) = c * W x) ∧
    ∃ (n : ℕ) (Q : QuantumWeb M n), (∀ b, (Q.act b).trace = W b) ∧
    Q.act a * (Q.act a)ᴴ = c • (1 : Matrix (Fin n) (Fin n) ℂ) := by
  obtain ⟨n,x,w,h⟩ := integerOrigin law a c⁻¹ fresh
  have hn := w 0
  simp [size] at hn
  subst n
  have e : D = 0 := by
    apply spectralGap (by exact_mod_cast hN) x c⁻¹ D h _ _ small
    · simpa only [pow_one] using
        (show c⁻¹ * (∑ i, x i ^ 1) = N by rw [← w,pow_one,u,size,inv_mul_cancel_left₀ hc])
    · rw [← w,pow_two (a * star a),v,size]
      field_simp
  rw [e,Complex.ofReal_zero,add_zero,mul_one,pow_two,mul_assoc c c] at v
  exact ⟨e,noBias law a c u v,measuredAdvance law a c u v⟩

theorem noIntermediate {N : ℕ} (hN : 0 < N) (law : Law W) (size : W 1 = N)
    (a : M) (c : ℂ) (hc : c ≠ 0) (D : ℝ)
    (u : W (a * star a) = c * W 1)
    (v : W ((a * star a)*(a * star a)) = c^2 * W 1 * (1 + D))
    (pos : 0 < D) (small : (N:ℝ)^2 * D < 4) :
    ¬ Law (rebased W a c⁻¹) := by
  intro fresh
  have b (m : ℕ) (_ : m ≤ N) : (m:ℝ) * (N - (m:ℝ)) * D < 1 := by
    nlinarith [mul_nonneg (sq_nonneg ((N:ℝ)-2*m)) pos.le]
  exact pos.ne' (originThreshold law a hN size c hc D fresh u v b).1

theorem signedSetting (t r s : ℝ) (a : r = t^2) (b : s = (t-1)^2) :
    (1+r-s)/2 = t := by rw [a,b]; ring

theorem complexSetting (t y r s : ℝ) (a : r = t^2+y^2) (b : s = (t-1)^2+y^2) :
    r - ((1+r-s)/2)^2 = y^2 := by rw [a,b]; ring

theorem orderedBound (a b : ℝ)
    (h : a^2 + b^2 ≤ 1) : 0 ≤ 1/2 + a*b ∧ 1/2 + a*b ≤ 1 := by
  constructor <;> nlinarith [sq_nonneg (a+b),sq_nonneg (a-b)]

end LoadLaw

#print axioms LoadLaw.scalarGram
#print axioms LoadLaw.measuredAdvance
#print axioms LoadLaw.noBias
#print axioms LoadLaw.originIdentity
#print axioms LoadLaw.rotated
#print axioms LoadLaw.centralOrigin
#print axioms LoadLaw.gainOnly
#print axioms LoadLaw.spectrum
#print axioms LoadLaw.removeLevels
#print axioms LoadLaw.separateLevels
#print axioms LoadLaw.integerOrigin
#print axioms LoadLaw.subsetBound
#print axioms LoadLaw.nearInteger
#print axioms LoadLaw.spectralGap
#print axioms LoadLaw.originThreshold
#print axioms LoadLaw.noIntermediate
#print axioms LoadLaw.signedSetting
#print axioms LoadLaw.complexSetting
#print axioms LoadLaw.orderedBound
