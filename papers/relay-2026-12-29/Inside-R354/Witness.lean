import Back

/-! R354. A test of an additive conservation rule using two sampled layers.
All sums have finite support. The score is unnormalized. -/
open InsideKernel.Reconstruction Matrix Back354
namespace Witness354
noncomputable section

variable {I J : Type*} [Fintype I] [Fintype J]
variable {M : Type*} [Monoid M] [StarMul M] {F : M → ℂ} {d : ℕ}

def amount (m : J → I → ℝ) (n : I → ℝ) (b : ℝ) (i : I) :=
  (∑ l, m l i) - b * n i

def contrast (m : J → I → ℝ) (n : I → ℝ) (b : ℝ) (i j : I) (l : J) :=
  (Fintype.card J : ℝ) * (m l j - m l i) - b * (n j - n i)

def loss (F : M → ℂ) (p : I → M) (u : M) (g : I → ℝ) :=
  ∑ i, ∑ j, weight F (once (p i) (p j) u) * (g j - g i)^2

def score (F : M → ℂ) (p : I → M) (u : M)
    (m : J → I → ℝ) (n : I → ℝ) (b : ℝ) :=
  ∑ i, ∑ j, weight F (once (p i) (p j) u) *
    (∑ l, ∑ k, contrast m n b i j l * contrast m n b i j k)

omit [Fintype I] in
theorem first (m : J → I → ℝ) (n : I → ℝ) (b : ℝ) (i j : I) :
    ∑ l, contrast m n b i j l =
      (Fintype.card J : ℝ) * (amount m n b j - amount m n b i) := by
  simp only [contrast,amount,Finset.sum_sub_distrib,← Finset.mul_sum,
    Finset.sum_const,Finset.card_univ,nsmul_eq_mul]
  ring

omit [Fintype I] in
theorem two (m : J → I → ℝ) (n : I → ℝ) (b : ℝ) (i j : I) :
    (∑ l, ∑ k, contrast m n b i j l * contrast m n b i j k) =
      (Fintype.card J : ℝ)^2 * (amount m n b j - amount m n b i)^2 := by
  simp only [← Finset.mul_sum,← Finset.sum_mul,first,mul_pow,← sq]

theorem sampled (F : M → ℂ) (p : I → M) (u : M)
    (m : J → I → ℝ) (n : I → ℝ) (b : ℝ) :
    score F p u m n b = (Fintype.card J : ℝ)^2 * loss F p u (amount m n b) := by
  unfold score loss
  simp only [two,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  ring

variable {R : QuantumWeb M d}
theorem nonnegative (h : ∀ a, (R.act a).trace = F a) (a : M) :
    0 ≤ weight F a := by rw [weight_ok h]; exact mass_nonneg _

theorem loss_zero (h : ∀ a, (R.act a).trace = F a) (p : I → M) (u : M) (g : I → ℝ) :
    loss F p u g = 0 ↔
    ∀ i j, R.act (p j) * R.act u * R.act (p i) ≠ 0 → g j = g i := by
  unfold loss
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun i _ =>
    Finset.sum_nonneg fun j _ => mul_nonneg (nonnegative h _) (sq_nonneg _))]
  simp only [Finset.mem_univ,forall_true_left]
  apply forall_congr'
  intro i
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun j _ =>
     mul_nonneg (nonnegative h _) (sq_nonneg _))]
  simp only [Finset.mem_univ,forall_true_left,weight_ok h,mul_eq_zero,mass_zero,once,
    map_mul,sq_eq_zero_iff,sub_eq_zero]
  exact forall_congr' (fun j => or_iff_not_imp_left)

def value (P : I → Mat d) (g : I → ℝ) := ∑ i, (g i : ℂ) • P i

structure Partition (P : I → Mat d) : Prop where
  sharp : ∀ i, Sharp (P i)
  apart : ∀ i j, i ≠ j → P i * P j = 0
  total : ∑ i, P i = 1

variable {P : I → Mat d}

theorem right (h : Partition P) (g : I → ℝ) (i : I) :
    value P g * P i = (g i : ℂ) • P i := by
  unfold value
  rw [Finset.sum_mul,Finset.sum_eq_single i]
  · rw [smul_mul_assoc,(h.sharp i).idem]
  · intro j _ ne
    rw [smul_mul_assoc,h.apart j i ne,smul_zero]
  · simp

theorem left (h : Partition P) (g : I → ℝ) (i : I) :
    P i * value P g = (g i : ℂ) • P i := by
  unfold value
  rw [Finset.mul_sum,Finset.sum_eq_single i]
  · rw [mul_smul_comm,(h.sharp i).idem]
  · intro j _ ne
    rw [mul_smul_comm,h.apart i j ne.symm,smul_zero]
  · simp

theorem block (h : Partition P) (g : I → ℝ) (U : Mat d) (i j : I) :
    P j * (value P g * U - U * value P g) * P i =
      ((g j : ℂ) - (g i : ℂ)) • (P j * U * P i) := by
  rw [mul_sub,sub_mul,← mul_assoc, left h,smul_mul_assoc,smul_mul_assoc,
    ← mul_assoc, mul_assoc (P j * U),right h,mul_smul_comm,sub_smul]

theorem split (h : Partition P) (K : Mat d) (zero : ∀ i j, P j * K * P i = 0) :
    K = 0 := by
  calc
    _ = (∑ j, P j) * K * (∑ i, P i) := by rw [h.total,one_mul,mul_one]
    _ = 0 := by simp only [Finset.sum_mul,Finset.mul_sum,zero,Finset.sum_const_zero]

theorem compatible (h : Partition P) (g : I → ℝ) (U : Mat d) :
    (∀ i j, P j * U * P i ≠ 0 → g j = g i) ↔ Commute (value P g) U := by
  constructor
  · intro eq
    apply sub_eq_zero.mp
    apply split h
    intro i j
    rw [block h]
    by_cases hz : P j * U * P i = 0
    · rw [hz,smul_zero]
    · rw [eq i j hz,sub_self,zero_smul]
  · intro comm i j ne
    have hx := block h g U i j
    rw [comm.eq,sub_self,mul_zero,zero_mul] at hx
    have c := sub_eq_zero.mp ((smul_eq_zero.mp hx.symm).resolve_right ne)
    exact Complex.ofReal_injective c

structure Reading (F : M → ℂ) (p : I → M) : Prop where
  adj : ∀ i, defect F (star (p i)) (p i) = 0
  proj : ∀ i, defect F (p i * p i) (p i) = 0
  apart : ∀ i j, i ≠ j → weight F (p i * p j) = 0
  total : ∑ i, F (p i) = F 1

theorem coverage (h : ∀ a, (R.act a).trace = F a) {p : I → M}
    (t : Reading F p) : Partition (fun i => R.act (p i)) := by
  have sharp : ∀ i, Sharp (R.act (p i)) := by
    intro i
    have a := (detect h _ _).mp (t.adj i)
    have b := (detect h _ _).mp (t.proj i)
    rw [R.echo] at a
    rw [map_mul] at b
    exact ⟨a,b⟩
  have apart : ∀ i j, i ≠ j → R.act (p i) * R.act (p j) = 0 := by
    intro i j ne
    have z := t.apart i j ne
    rwa [weight_ok h, map_mul,mass_zero] at z
  refine ⟨sharp,apart,?_⟩
  let S := ∑ i, R.act (p i)
  have a : Sᴴ = S := by
    unfold S
    rw [conjTranspose_sum]
    simp only [fun i => (sharp i).adj]
  have b : S*S=S := by
    unfold S
    rw [Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro i _
    rw [Finset.mul_sum,Finset.sum_eq_single i]
    · exact (sharp i).idem
    · intro j _ ne
      exact apart i j ne.symm
    · simp
  have c : S.trace = (1 : Mat d).trace := by
    unfold S
    rw [trace_sum,← map_one R.act]
    simpa only [h] using t.total
  apply sub_eq_zero.mp
  apply (mass_zero _).mp
  change mass (S-1) = 0
  rw [mass,Back354.gram,conjTranspose_sub,a,conjTranspose_one,sub_mul,mul_sub,b,mul_one,
    sub_self,one_mul,trace_sub,trace_zero,trace_sub,c,sub_self,sub_self,Complex.zero_re]

theorem test [Nonempty J] (h : ∀ a, (R.act a).trace = F a) {p : I → M}
    (t : Reading F p) (u : M) (m : J → I → ℝ) (n : I → ℝ) (b : ℝ) :
    score F p u m n b = 0 ↔
    Commute (value (fun i => R.act (p i)) (amount m n b)) (R.act u) := by
  have pos : 0 < (Fintype.card J : ℝ) := by exact_mod_cast Fintype.card_pos
  rw [sampled,mul_eq_zero,or_iff_right (pow_ne_zero 2 pos.ne'),loss_zero h,
    ← compatible (coverage h t)]

theorem law [Nonempty J] (l : Law F) {p : I → M} (t : Reading F p) (u : M)
    (iso : defect F (star u * u) 1 = 0) (m : J → I → ℝ) (n : I → ℝ) :
    ∃ d : ℕ, ∃ R : QuantumWeb M d, (∀ a, (R.act a).trace = F a) ∧
      Partition (fun i => R.act (p i)) ∧ (R.act u)ᴴ * R.act u = 1 ∧
      ∀ b, score F p u m n b = 0 ↔
      Commute (value (fun i => R.act (p i)) (amount m n b)) (R.act u) := by
  obtain ⟨d,R,h⟩ := (one_law_iff_quantum F).mp l
  have e := (detect h _ _).mp iso
  rw [map_mul,R.echo,map_one] at e
  exact ⟨d,R,h,coverage h t,e,test h t u m n⟩
end
end Witness354
#print axioms Witness354.first
#print axioms Witness354.two
#print axioms Witness354.sampled
#print axioms Witness354.nonnegative
#print axioms Witness354.loss_zero
#print axioms Witness354.right
#print axioms Witness354.left
#print axioms Witness354.block
#print axioms Witness354.split
#print axioms Witness354.compatible
#print axioms Witness354.coverage
#print axioms Witness354.test
#print axioms Witness354.law
