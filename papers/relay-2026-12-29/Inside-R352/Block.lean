import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R352. Aggregate tests for a block model.
The row decomposition is an explicit hypothesis. The aggregate comparison
does not require knowing the individual off-diagonal entries of B.
Only symmetry of B is used in the sums. Physical entries are nonnegative. -/

namespace Block352
noncomputable section

section Totals

variable {I S E : Type*} [Fintype I] [NormedAddCommGroup E]
variable (B : I → I → ℝ) (a : S → I → ℝ) (r : S → I → E) (Y : S → I → ℝ)

def rows : Prop :=
  ∀ s i, Y s i = (∑ j, a s j ^ 2 * B i j) + ‖r s i‖^2

def cost (s : S) := ∑ i, ‖r s i‖^2

def gap (base s : S) := (∑ i, Y s i) - ∑ j, a s j ^ 2 * Y base j

theorem cost_zero (s : S) : cost r s = 0 ↔ ∀ i, r s i = 0 := by
  rw [cost, Finset.sum_eq_zero_iff_of_nonneg (fun i _ => sq_nonneg _)]
  simp only [Finset.mem_univ,forall_const,sq_eq_zero_iff,norm_eq_zero]

theorem baseline (h : rows B a r Y) {base : S} (one : ∀ i, a base i = 1) :
    (∑ i, Y base i) - (∑ i, ∑ j, B i j) = cost r base := by
  unfold rows at h
  simp only [h,one,one_pow,one_mul,Finset.sum_add_distrib,cost,add_sub_cancel_left]

theorem total (h : rows B a r Y) (sym : ∀ i j, B i j = B j i) (s : S) :
    (∑ i, Y s i) = (∑ j, a s j ^ 2 * ∑ i, B j i) + cost r s := by
  unfold rows at h
  simp only [h,Finset.sum_add_distrib,cost,Finset.mul_sum]
  rw [Finset.sum_comm]
  congr 1
  refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => ?_
  rw [sym i j]

/-- The weighted residual at the baseline is essential if its test has not
    yet passed. A vanishing difference alone can conceal two nonzero costs. -/
theorem balance (h : rows B a r Y) (sym : ∀ i j, B i j = B j i)
    {base : S} (one : ∀ i, a base i = 1) (s : S) :
    cost r s = gap a Y base s + ∑ j, a s j ^ 2 * ‖r base j‖^2 := by
  have b (j : I) : Y base j = (∑ i, B j i) + ‖r base j‖^2 := by
    simpa only [one,one_pow,one_mul] using h base j
  rw [gap,total B a r Y h sym s]
  simp only [b,mul_add,Finset.sum_add_distrib]
  ring

theorem certificate (h : rows B a r Y) (sym : ∀ i j, B i j = B j i)
    {base : S} (one : ∀ i, a base i = 1) :
    ((∑ i, Y base i) = (∑ i, ∑ j, B i j) ∧
      ∀ s, (∑ i, Y s i) = ∑ j, a s j ^ 2 * Y base j) ↔
      ∀ s i, r s i = 0 := by
  have b := baseline B a r Y h one
  constructor
  · rintro ⟨b0,gs⟩
    have z : ∀ i, r base i = 0 := (cost_zero r base).mp
      (b.symm.trans (sub_eq_zero.mpr b0))
    intro s
    apply (cost_zero r s).mp
    rw [balance B a r Y h sym one s,gap,gs]
    simp [z]
  · intro z
    constructor
    · exact sub_eq_zero.mp (b.trans ((cost_zero r base).mpr (z base)))
    · intro s
      have q := balance B a r Y h sym one s
      rw [(cost_zero r s).mpr (z s)] at q
      apply sub_eq_zero.mp
      simpa [gap,z] using q.symm

theorem single_le (s : S) (i : I) : ‖r s i‖^2 ≤ cost r s :=
  Finset.single_le_sum (f:=fun j => ‖r s j‖^2) (fun j _ => sq_nonneg ‖r s j‖) (Finset.mem_univ i)

theorem budget (h : rows B a r Y) (sym : ∀ i j, B i j = B j i)
    {base : S} (one : ∀ i, a base i = 1) (s : S)
    {ε η D : ℝ} (base_error : (∑ i, Y base i) - (∑ i, ∑ j, B i j) ≤ ε)
    (setting_error : gap a Y base s ≤ η) (d : 0 ≤ D) (cap : ∀ i, a s i ^ 2 ≤ D) :
    cost r s ≤ η + D*ε ∧ ∀ i, ‖r s i‖ ≤ √(η + D*ε) := by
  rw [baseline B a r Y h one] at base_error
  have q : cost r s ≤ η + D*ε := by
    rw [balance B a r Y h sym one s]
    apply add_le_add setting_error
    apply le_trans _ (mul_le_mul_of_nonneg_left base_error d)
    rw [cost,Finset.mul_sum]
    exact Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_right (cap i) (sq_nonneg _)
  exact ⟨q,fun i => Real.le_sqrt_of_sq_le ((single_le r s i).trans q)⟩

end Totals

section Energies
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
variable (K : V →ₗ[ℂ] V)

def defect (x : V) (a : ℝ) := K x - (a:ℂ) • x

theorem identity (sym : ∀ x y, inner ℂ (K x) y = inner ℂ x (K y))
    (x y : V) (a b : ℝ) :
    ((a-b:ℝ):ℂ) * inner ℂ x y =
      inner ℂ x (defect K y b) - inner ℂ (defect K x a) y := by
  rw [defect,defect,inner_sub_right,inner_sub_left,inner_smul_right,inner_smul_left,
    Complex.conj_ofReal,sym,Complex.ofReal_sub]
  ring

theorem energy_gap (sym : ∀ x y, inner ℂ (K x) y = inner ℂ x (K y))
    (x y : V) (a b : ℝ) :
    |a-b| * ‖inner ℂ x y‖ ≤
      ‖x‖*‖defect K y b‖ + ‖defect K x a‖*‖y‖ := by
  have q := norm_sub_le (inner ℂ x (defect K y b)) (inner ℂ (defect K x a) y)
  rw [← identity K sym,norm_mul,Complex.norm_real,Real.norm_eq_abs] at q
  exact q.trans (add_le_add (norm_inner_le_norm _ _) (norm_inner_le_norm _ _))

theorem equal_energy (sym : ∀ x y, inner ℂ (K x) y = inner ℂ x (K y))
    {x y : V} {a b : ℝ} (hx : defect K x a = 0) (hy : defect K y b = 0)
    (overlap : inner ℂ x y ≠ 0) : a = b := by
  have q := identity K sym x y a b
  rw [hx,hy,inner_zero_right,inner_zero_left,sub_self] at q
  exact sub_eq_zero.mp (Complex.ofReal_eq_zero.mp ((mul_eq_zero.mp q).resolve_right overlap))

theorem energy_bound (sym : ∀ x y, inner ℂ (K x) y = inner ℂ x (K y))
    {x y : V} {a b δ : ℝ} (hx : ‖defect K x a‖^2 ≤ δ) (hy : ‖defect K y b‖^2 ≤ δ)
    (overlap : inner ℂ x y ≠ 0) :
    |a-b| ≤ ((‖x‖+‖y‖) * √δ)/‖inner ℂ x y‖ := by
  apply (le_div_iff₀ (norm_pos_iff.mpr overlap)).mpr
  apply le_trans (energy_gap K sym x y a b)
  rw [add_mul,mul_comm ‖y‖]
  exact add_le_add (mul_le_mul_of_nonneg_left (Real.le_sqrt_of_sq_le hy) (norm_nonneg _))
    (mul_le_mul_of_nonneg_right (Real.le_sqrt_of_sq_le hx) (norm_nonneg _))

end Energies


section Orthogonal
variable {I V : Type*} [Fintype I] [NormedAddCommGroup V] [InnerProductSpace ℂ V]

theorem pythagoras (x : I → V) (orth : ∀ i j, i ≠ j → inner ℂ (x i) (x j) = 0) :
    ‖∑ i, x i‖^2 = ∑ i, ‖x i‖^2 := by
  have d (i : I) : ∑ j, inner ℂ (x i) (x j) = inner ℂ (x i) (x i) := by
    rw [Finset.sum_eq_single i]
    · intro j _ ne; exact orth i j ne.symm
    · simp
  rw [← inner_self_eq_norm_sq (𝕜:=ℂ),sum_inner]
  simp only [inner_sum,d,map_sum,inner_self_eq_norm_sq]

theorem components (p : I → V) (unit : ∀ j, ‖p j‖ = 1)
    (orth : ∀ i j, i ≠ j → inner ℂ (p i) (p j) = 0)
    (a : I → ℝ) (c : I → ℂ) (r : V) (away : ∀ j, inner ℂ (p j) r = 0) :
    ‖(∑ j, ((a j:ℂ)*c j) • p j) + r‖^2 =
      (∑ j, a j ^ 2 * ‖c j‖^2) + ‖r‖^2 := by
  let x := fun j => ((a j:ℂ)*c j) • p j
  have q (i j : I) (ne : i ≠ j) : inner ℂ (x i) (x j) = 0 := by
    simp only [x,inner_smul_left,inner_smul_right,orth i j ne,mul_zero]
  have h : inner ℂ (∑ j, x j) r = 0 := by
    simp only [sum_inner,x,inner_smul_left,away,mul_zero,Finset.sum_const_zero]
  change ‖(∑ j, x j) + r‖^2 = _
  rw [norm_add_sq (𝕜:=ℂ),h,pythagoras x q]
  simp only [x,norm_smul,norm_mul,unit,Complex.norm_real,Real.norm_eq_abs,
    mul_pow,sq_abs,mul_one,map_zero,mul_zero,add_zero]

end Orthogonal


section Block

variable {I S V : Type*} [Fintype I] [NormedAddCommGroup V] [InnerProductSpace ℂ V]
variable (p v : I → V) (H : S → V →ₗ[ℂ] V) (d a : S → I → ℝ)

/-- The exposed columns of the self-adjoint generators. -/
def ports : Prop :=
  (∀ i, ‖p i‖ = 1) ∧
  (∀ i j, i ≠ j → inner ℂ (p i) (p j) = 0) ∧
  (∀ i j, inner ℂ (p i) (v j) = 0) ∧
  (∀ s x y, inner ℂ (H s x) y = inner ℂ x (H s y)) ∧
  (∀ s j, H s (p j) = (d s j:ℂ) • p j + (a s j:ℂ) • v j)

def gram (i j : I) := ‖inner ℂ (v j) (v i)‖^2

omit [Fintype I] in
theorem gram_sym (i j : I) : gram v i j = gram v j i := by
  rw [gram,gram,← inner_conj_symm (v i) (v j),RCLike.norm_conj]

def visible (s : S) (i : I) :=
  ∑ j, ((a s j:ℂ) * inner ℂ (v j) (v i)) • p j

def hidden (s : S) (i : I) :=
  defect (H s) (v i) (d s i) - visible p v a s i

def read (s : S) (i : I) := ‖defect (H s) (v i) (d s i)‖^2

theorem away (h : ports p v H d a) (s : S) (i j : I) :
    inner ℂ (p j) (hidden p v H d a s i) = 0 := by
  obtain ⟨unit,orth,apart,sym,action⟩ := h
  rw [hidden,inner_sub_right,defect,inner_sub_right,inner_smul_right,apart,mul_zero,
    sub_zero,← sym,action,inner_add_left,inner_smul_left,inner_smul_left,apart,mul_zero,
    zero_add,Complex.conj_ofReal,visible,inner_sum,Finset.sum_eq_single j]
  · rw [inner_smul_right,inner_self_eq_norm_sq_to_K,unit]
    simp
  · intro k _ ne
    rw [inner_smul_right,orth j k ne.symm,mul_zero]
  · simp

theorem decomposition (h : ports p v H d a) :
    rows (gram v) a (hidden p v H d a) (read v H d) := by
  intro s i
  have q := components p h.1 h.2.1 (a s) (fun j => inner ℂ (v j) (v i))
    (hidden p v H d a s i) (away p v H d a h s i)
  change ‖visible p v a s i + hidden p v H d a s i‖^2 = _ at q
  rw [show visible p v a s i + hidden p v H d a s i = defect (H s) (v i) (d s i)
      by rw [hidden,add_sub_cancel]] at q
  exact q

theorem block (h : ports p v H d a) {base : S} (one : ∀ i, a base i = 1) :
    ((∑ i, read v H d base i) = (∑ i, ∑ j, gram v i j) ∧
      ∀ s, (∑ i, read v H d s i) = ∑ j, a s j ^ 2 * read v H d base j) ↔
      ∀ s i, H s (v i) = visible p v a s i + (d s i:ℂ) • v i := by
  rw [certificate _ _ _ _ (decomposition p v H d a h) (gram_sym v) one]
  simp only [hidden,defect,sub_eq_iff_eq_add,zero_add]

theorem orthogonal (h : ports p v H d a) (s : S) (i j : I) :
    inner ℂ (visible p v a s i) (v j) = 0 := by
  simp only [visible,sum_inner,inner_smul_left,h.2.2.1,mul_zero,Finset.sum_const_zero]

theorem coupled (h : ports p v H d a) (s : S) (i j : I) :
    |d s i-d s j| * ‖inner ℂ (v i) (v j)‖ ≤
      ‖v i‖ * ‖hidden p v H d a s j‖ + ‖hidden p v H d a s i‖ * ‖v j‖ := by
  have z := identity (H s) (h.2.2.2.1 s) (v i) (v j) (d s i) (d s j)
  have y : inner ℂ (v i) (visible p v a s j) = 0 := by
    rw [← inner_conj_symm,orthogonal p v H d a h,map_zero]
  have q := norm_sub_le (inner ℂ (v i) (hidden p v H d a s j))
    (inner ℂ (hidden p v H d a s i) (v j))
  have eq : inner ℂ (v i) (hidden p v H d a s j) -
      inner ℂ (hidden p v H d a s i) (v j) =
      ((d s i-d s j:ℝ):ℂ) * inner ℂ (v i) (v j) := by
    rw [z,hidden,hidden,inner_sub_right,inner_sub_left,y,orthogonal p v H d a h,
      sub_zero,sub_zero]
  rw [eq,norm_mul,Complex.norm_real,Real.norm_eq_abs] at q
  exact q.trans (add_le_add (norm_inner_le_norm _ _) (norm_inner_le_norm _ _))




/-- One baseline equality and one equality for each tested setting force
    a common energy on every overlapping pair. -/
theorem lock (h : ports p v H d a) {base : S} (one : ∀ i, a base i = 1)
    (z : (∑ i, read v H d base i) = ∑ i, ∑ j, gram v i j)
    (q : ∀ s, (∑ i, read v H d s i) = ∑ j, a s j ^ 2 * read v H d base j)
    (s : S) (i j : I) (overlap : inner ℂ (v i) (v j) ≠ 0) :
    d s i = d s j := by
  have r := (certificate _ _ _ _ (decomposition p v H d a h) (gram_sym v) one).mp ⟨z,q⟩
  have g := coupled p v H d a h s i j
  rw [r s i,r s j,norm_zero,mul_zero,zero_mul,add_zero] at g
  exact sub_eq_zero.mp (abs_nonpos_iff.mp (nonpos_of_mul_nonpos_left g
    (norm_pos_iff.mpr overlap)))

end Block

end
end Block352
#print axioms Block352.cost_zero
#print axioms Block352.baseline
#print axioms Block352.total
#print axioms Block352.balance
#print axioms Block352.certificate
#print axioms Block352.single_le
#print axioms Block352.budget
#print axioms Block352.identity
#print axioms Block352.energy_gap
#print axioms Block352.equal_energy
#print axioms Block352.energy_bound
#print axioms Block352.pythagoras
#print axioms Block352.components
#print axioms Block352.gram_sym
#print axioms Block352.away
#print axioms Block352.decomposition
#print axioms Block352.block
#print axioms Block352.orthogonal
#print axioms Block352.coupled
#print axioms Block352.lock
