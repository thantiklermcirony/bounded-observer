import Mathlib.Probability.Moments.SubGaussian
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.LinearAlgebra.Matrix.ToLinearEquiv
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
open Matrix

open ProbabilityTheory MeasureTheory
open scoped NNReal

/-! R356. Exact distance from a finite square table to singularity.

The inverse certificate is a finite test on sign vectors. A dual
choice of signs extends it to the entire cube. The reciprocal radius
is attained by a rank-one change for unrestricted real tables.
Rejection of smaller memories uses only the lower bound and remains
valid when the competitor is restricted to probabilities. The final
results allow separate tolerances for matching the target and for
sampling noise. The last section adds a Hoeffding bound for independent
bounded trials within each cell. No independence across cells is needed. -/

namespace Rank356
noncomputable section
variable {V : Type*} [Fintype V]

abbrev Mat (V : Type*) := Matrix V V ℝ

def mass (x : V → ℝ) := ∑ i, |x i|
def corner (b : V → Bool) (i : V) : ℝ := if b i then 1 else -1
def chooseSigns (x : V → ℝ) (i : V) : Bool := decide (0 ≤ x i)
def check (A : Mat V) (c : ℝ) := ∀ b : V → Bool, mass (A *ᵥ corner b) ≤ c
def bound (A : Mat V) (c : ℝ) :=
  ∀ x : V → ℝ, ∀ r : ℝ, 0 ≤ r → (∀ i, |x i| ≤ r) → mass (A *ᵥ x) ≤ c*r
def within (M N : Mat V) (e : ℝ) := ∀ i j, |M i j - N i j| ≤ e
variable {A M N Y : Mat V} {c e r : ℝ}

theorem mass_nonneg (x : V → ℝ) : 0 ≤ mass x :=
  Finset.sum_nonneg fun _ _ => abs_nonneg _

theorem mass_pos {x : V → ℝ} (nz : x ≠ 0) : 0 < mass x := by
  obtain ⟨j,h⟩ := Function.ne_iff.mp nz
  exact Finset.sum_pos' (fun _ _ => abs_nonneg _)
    ⟨j,Finset.mem_univ j,abs_pos.mpr h⟩

theorem zero_mass : mass (0 : V → ℝ) = 0 := by simp [mass]

omit [Fintype V] in
theorem sign_abs (b : V → Bool) (i : V) : |corner b i| = 1 := by
  unfold corner
  split <;> simp

omit [Fintype V] in
theorem match_sign (x : V → ℝ) (i : V) : corner (chooseSigns x) i * x i = |x i| := by
  by_cases h : 0 ≤ x i
  · simp [corner,chooseSigns,h,abs_of_nonneg h]
  · simp [corner,chooseSigns,h,abs_of_neg (lt_of_not_ge h)]

theorem dual (x : V → ℝ) : corner (chooseSigns x) ⬝ᵥ x = mass x :=
  Finset.sum_congr rfl (fun i _ => match_sign x i)

theorem sign_bound (b : V → Bool) (x : V → ℝ) : corner b ⬝ᵥ x ≤ mass x := by
  apply Finset.sum_le_sum
  intro i _
  exact (le_abs_self _).trans_eq (by rw [abs_mul,sign_abs,one_mul])

theorem cube_pair (x y : V → ℝ) (small : ∀ i, |x i| ≤ r) :
    |y ⬝ᵥ x| ≤ mass y * r := by
  rw [mass,Finset.sum_mul]
  apply (Finset.abs_sum_le_sum_abs _ _).trans
  apply Finset.sum_le_sum
  intro i _
  rw [abs_mul]
  exact mul_le_mul_of_nonneg_left (small i) (abs_nonneg _)

/-- Choose the output signs first. The signs of that row combination
    pick one input corner which controls the value at x. -/
theorem one_corner (A : Mat V) (x : V → ℝ) (small : ∀ i, |x i| ≤ r)
    (pos : 0 ≤ r) : ∃ b : V → Bool, mass (A *ᵥ x) ≤ mass (A *ᵥ corner b) * r := by
  let s := chooseSigns (A *ᵥ x)
  let y := corner s ᵥ* A
  refine ⟨chooseSigns y,?_⟩
  calc
    _ = corner s ⬝ᵥ (A *ᵥ x) := (dual _).symm
    _ = y ⬝ᵥ x := Matrix.dotProduct_mulVec _ _ _
    _ ≤ mass y * r := (le_abs_self _).trans (cube_pair x y small)
    _ = (corner s ⬝ᵥ (A *ᵥ corner (chooseSigns y))) * r := by
      rw [Matrix.dotProduct_mulVec,dotProduct_comm,←dual y]
    _ ≤ _ := mul_le_mul_of_nonneg_right (sign_bound _ _) pos

theorem corners_iff (A : Mat V) (c : ℝ) : check A c ↔ bound A c := by
  constructor
  · intro h x r pos small
    obtain ⟨b,t⟩ := one_corner A x small pos
    exact t.trans (mul_le_mul_of_nonneg_right (h b) pos)
  · intro h b
    simpa only [mul_one] using h (corner b) 1 zero_le_one (fun i => (sign_abs b i).le)

theorem max_exists (A : Mat V) :
    ∃ b : V → Bool, check A (mass (A *ᵥ corner b)) := by
  classical
  obtain ⟨b,_,g⟩ := Finset.exists_max_image Finset.univ
    (fun s : V → Bool => mass (A *ᵥ corner s)) Finset.univ_nonempty
  exact ⟨b,fun s => g s (Finset.mem_univ s)⟩


theorem table_error (h : within M N e) (x : V → ℝ) (i : V) :
    |((M-N) *ᵥ x) i| ≤ e * mass x := by
  rw [Matrix.mulVec_apply_eq_sum,mass,Finset.mul_sum]
  apply (Finset.abs_sum_le_sum_abs _ _).trans
  apply Finset.sum_le_sum
  intro j _
  rw [abs_mul,Matrix.sub_apply]
  exact mul_le_mul_of_nonneg_right (h i j) (abs_nonneg _)

variable [DecidableEq V]

theorem loss_bound (inv : A * M = 1) (cert : check A c)
    (tol : within M N e) (pos : 0 ≤ e) (x : V → ℝ) (ker : N *ᵥ x = 0) :
    mass x ≤ c * e * mass x := by
  have h := (corners_iff _ _).mp cert ((M-N) *ᵥ x) (e * mass x)
    (mul_nonneg pos (mass_nonneg x)) (table_error tol x)
  rw [Matrix.sub_mulVec,ker,sub_zero,Matrix.mulVec_mulVec,inv,Matrix.one_mulVec,
    ←mul_assoc] at h
  exact h

theorem radius_bound (inv : A * M = 1) (cert : check A c) (cp : 0 < c)
    (sing : N.det = 0) (tol : within M N e) : 1/c ≤ e := by
  obtain ⟨x,ne,ker⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr sing
  obtain ⟨i,_⟩ := Function.ne_iff.mp ne
  have ep := (abs_nonneg _).trans (tol i i)
  have a := loss_bound inv cert tol ep x ker
  rw [div_le_iff₀ cp,mul_comm e c]
  apply (mul_le_mul_iff_left₀ (mass_pos ne)).mp
  rwa [one_mul]

/-- A strict pointwise separation follows by locating an entry with
    the largest absolute error. Equality at the radius is allowed. -/
theorem separated (inv : A * M = 1) (cert : check A c) (cp : 0 < c)
    (sing : N.det = 0) : ∃ i j, 1/c ≤ |M i j - N i j| := by
  obtain ⟨_,ne,_⟩ := Matrix.exists_mulVec_eq_zero_iff.mpr sing
  obtain ⟨i,_⟩ := Function.ne_iff.mp ne
  obtain ⟨p,_,maximal⟩ := Finset.exists_max_image (Finset.univ : Finset (V × V))
    (fun q => |M q.1 q.2 - N q.1 q.2|) ⟨(i,i),Finset.mem_univ _⟩
  exact ⟨p.1,p.2,radius_bound inv cert cp sing
    (fun a b => maximal (a,b) (Finset.mem_univ _))⟩

theorem small_rank (h : N.rank < Fintype.card V) : N.det = 0 := by
  by_contra nz
  have e := Matrix.rank_of_isUnit N
    ((Matrix.isUnit_iff_isUnit_det N).mpr (isUnit_iff_ne_zero.mpr nz))
  exact h.ne e

theorem rank_gap (inv : A * M = 1) (cert : check A c) (cp : 0 < c)
    (h : N.rank < Fintype.card V) : ∃ i j, 1/c ≤ |M i j - N i j| :=
  separated inv cert cp (small_rank h)

theorem full_rank (inv : A * M = 1) (cert : check A c) (cp : 0 < c)
    (ok : within M N e) (small : e < 1/c) : N.rank = Fintype.card V := by
  apply le_antisymm N.rank_le_card_width
  by_contra! h
  exact small.not_ge (radius_bound inv cert cp (small_rank h) ok)

theorem register_gap {S : Type*} [Fintype S] (inv : A * M = 1)
    (cert : check A c) (cp : 0 < c) (few : Fintype.card S < Fintype.card V)
    (answer : Matrix V S ℝ) (prepare : Matrix S V ℝ) :
    ∃ i j, 1/c ≤ |M i j - (answer * prepare) i j| :=
  rank_gap inv cert cp
    (((Matrix.rank_mul_le_left answer prepare).trans answer.rank_le_card_width).trans_lt few)


def cut (b : V → Bool) (x : V → ℝ) (c : ℝ) : Mat V :=
  vecMulVec (fun i => (1/c) * corner b i) (corner (chooseSigns x))

omit [Fintype V] [DecidableEq V] in
theorem cut_entry (b : V → Bool) (x : V → ℝ) (cp : 0 < c) (i j : V) :
    |cut b x c i j| = 1/c := by
  rw [cut,vecMulVec_apply,abs_mul,abs_mul,sign_abs,sign_abs,mul_one,mul_one,
    abs_of_pos (one_div_pos.mpr cp)]

omit [DecidableEq V] in
theorem cut_action (b : V → Bool) (x y : V → ℝ) (c : ℝ) :
    cut b x c *ᵥ y = ((corner (chooseSigns x) ⬝ᵥ y) / c) • corner b := by
  funext i
  rw [cut,Matrix.mulVec_apply_eq_sum,Pi.smul_apply,smul_eq_mul]
  simp only [vecMulVec_apply,mul_assoc,←Finset.mul_sum,dotProduct]
  ring

omit [DecidableEq V] in
theorem cut_hit (b : V → Bool) (x : V → ℝ) (h : mass x = c) (cp : 0 < c) :
    cut b x c *ᵥ x = corner b := by
  rw [cut_action,dual,h,div_self cp.ne',one_smul]

theorem null_direction (inv : A*M=1) (b : V → Bool) (x : V → ℝ)
    (y : V → ℝ) (h : (M-cut b x c) *ᵥ y = 0) :
    y = ((corner (chooseSigns x) ⬝ᵥ y) / c) • (A *ᵥ corner b) := by
  rw [sub_mulVec,sub_eq_zero,cut_action] at h
  have z := congrArg (fun v => A *ᵥ v) h
  rw [mulVec_mulVec,inv,one_mulVec,mulVec_smul] at z
  exact z

theorem hit_singular (inv : M*A=1) (b : V → Bool)
    (h : mass (A *ᵥ corner b) = c) (cp : 0 < c) :
    (M-cut b (A *ᵥ corner b) c).det=0 := by
  apply Matrix.exists_mulVec_eq_zero_iff.mp
  refine ⟨A *ᵥ corner b,?_,?_⟩
  · intro z
    rw [z,zero_mass] at h
    exact cp.ne h
  · rw [sub_mulVec,mulVec_mulVec,inv,one_mulVec,cut_hit b _ h cp,sub_self]

theorem one_lost (left : A*M=1) (right : M*A=1) (b : V → Bool)
    (h : mass (A *ᵥ corner b) = c) (cp : 0 < c) :
    (M-cut b (A *ᵥ corner b) c).rank + 1 = Fintype.card V := by
  let x := A *ᵥ corner b
  let Q := M - cut b x c
  have ne : x ≠ 0 := by
    intro z
    change mass x = c at h
    rw [z,zero_mass] at h
    exact cp.ne h
  have ker : LinearMap.ker Q.mulVecLin = Submodule.span ℝ {x} := by
    apply le_antisymm
    · intro y hy
      apply Submodule.mem_span_singleton.mpr
      exact ⟨_,(null_direction left b x y (c:=c) hy).symm⟩
    · apply (Submodule.span_singleton_le_iff_mem _ _).mpr
      change (M-cut b (A *ᵥ corner b) c) *ᵥ (A *ᵥ corner b) = 0
      rw [sub_mulVec,mulVec_mulVec,right,one_mulVec,cut_hit b _ h cp,sub_self]
  have q := Q.mulVecLin.finrank_range_add_finrank_ker
  rw [ker,finrank_span_singleton ne,Module.finrank_fintype_fun_eq_card,
    Matrix.finrank_range_mulVecLin] at q
  exact q


/-- A maximizing corner attains the singularity radius in unrestricted
    real matrices. Every entry changes by exactly the same magnitude.
    The construction does not promise a stochastic realization. -/
theorem attainment (left : A*M=1) (right : M*A=1)
    (b : V → Bool) (h : mass (A *ᵥ corner b) = c) (cp : 0 < c) :
    ∃ Q : Mat V, Q.det=0 ∧ Q.rank + 1 = Fintype.card V ∧
      ∀ i j, |M i j - Q i j| = 1/c := by
  refine ⟨_,hit_singular right b h cp,one_lost left right b h cp,?_⟩
  intro i j
  rw [Matrix.sub_apply,sub_sub_cancel,cut_entry b _ cp]

theorem max_positive [Nonempty V] (right : M*A=1) (b : V → Bool) :
    0 < mass (A *ᵥ corner b) := by
  apply mass_pos
  intro h
  have f := congrArg (fun v => M *ᵥ v) h
  simp only [mulVec_mulVec,right,one_mulVec,mulVec_zero] at f
  obtain ⟨i⟩ := ‹Nonempty V›
  have a := sign_abs b i
  rw [f,Pi.zero_apply,abs_zero] at a
  exact zero_ne_one a

/-- Exact radius theorem. The identity on a maximizing corner and
    the upper bound on all corners specify the finite certificate. -/
theorem exact_radius [Nonempty V] (M : Mat V) (nz : M.det ≠ 0) :
    ∃ c : ℝ, 0 < c ∧ check M⁻¹ c ∧ (∃ b, mass (M⁻¹ *ᵥ corner b) = c) ∧
      (∀ Q : Mat V, Q.det=0 → ∃ i j, 1/c ≤ |M i j - Q i j|) ∧
      (∃ Q : Mat V, Q.det=0 ∧ Q.rank + 1 = Fintype.card V ∧
        ∀ i j, |M i j - Q i j| = 1/c) := by
  obtain ⟨b,h⟩ := max_exists M⁻¹
  have r := Matrix.mul_nonsing_inv M (isUnit_iff_ne_zero.mpr nz)
  have l := Matrix.nonsing_inv_mul M (isUnit_iff_ne_zero.mpr nz)
  have pos := max_positive r b
  exact ⟨_,pos,h,⟨b,rfl⟩,fun _ q => separated l h pos q,attainment l r b rfl pos⟩

/- Distinguish the fixed acceptance tolerance e from the unknown
   deviation r of empirical frequencies from the true table. -/
omit [Fintype V] [DecidableEq V] in
theorem joined (a : within M Y e) (b : within N Y r) : within M N (e+r) := by
  intro i j
  apply (abs_sub_le _ (Y i j) _).trans
  rw [abs_sub_comm (Y i j)]
  exact add_le_add (a i j) (b i j)

theorem threshold (inv : A*M=1) (cert : check A c) (cp : 0 < c)
    (tol : e+r < 1/c) (accept : within M Y e) (accurate : within N Y r) :
    N.rank = Fintype.card V :=
  full_rank inv cert cp (joined accept accurate) tol

theorem wrong_accept (inv : A*M=1) (cert : check A c) (cp : 0 < c)
    (tol : e+r < 1/c) (accept : within M Y e) (h : N.rank < Fintype.card V) :
    ∃ i j, r < |N i j - Y i j| := by
  by_contra! accurate
  exact h.ne (threshold inv cert cp tol accept accurate)

theorem register_size {S : Type*} [Fintype S] (inv : A*M=1) (cert : check A c)
    (cp : 0 < c) (tol : e+r < 1/c) (accept : within M Y e)
    (answer : Matrix V S ℝ) (prepare : Matrix S V ℝ)
    (accurate : within (answer * prepare) Y r) :
    Fintype.card V ≤ Fintype.card S := by
  rw [←threshold inv cert cp tol accept accurate]
  exact (Matrix.rank_mul_le_left answer prepare).trans answer.rank_le_card_width


/- Statistical consequences. A table cell consists of m independent
   scores in [0,1] with a common mean. The same experiment space can
   couple different cells arbitrarily. -/
section Sampling
variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω} [IsProbabilityMeasure μ]
variable {m : ℕ}

structure Cell (μ : Measure Ω) (a : ℝ) (X : Fin m → Ω → ℝ) : Prop where
  independent : iIndepFun X μ
  measurable : ∀ k, AEMeasurable (X k) μ
  bounded : ∀ k, ∀ᵐ ω ∂μ, X k ω ∈ Set.Icc (0:ℝ) 1
  expectation : ∀ k, (∫ ω, X k ω ∂μ) = a

def average (X : Fin m → Ω → ℝ) (ω : Ω) := (∑ k, X k ω) / (m:ℝ)
def fluctuation (a : ℝ) (X : Fin m → Ω → ℝ) (ω : Ω) := ∑ k, (X k ω - a)

variable {a : ℝ} {X : Fin m → Ω → ℝ}

theorem sum_bound (h : Cell μ a X) :
    HasSubgaussianMGF (fluctuation a X) ((m:ℝ≥0)/4) μ := by
  have one (k : Fin m) (_ : k ∈ Finset.univ) :
      HasSubgaussianMGF (fun ω => X k ω - a) (1/4 : ℝ≥0) μ := by
    have s := hasSubgaussianMGF_of_mem_Icc (h.measurable k) (h.bounded k)
    rw [h.expectation k,sub_zero,nnNorm_one] at s
    norm_num at s
    exact s
  have indep : iIndepFun (fun k ω => X k ω - a) μ :=
    h.independent.comp (fun _ x => x-a) (fun _ => measurable_id.sub_const _)
  have total := HasSubgaussianMGF.sum_of_iIndepFun indep (c:=fun _ => (1/4:ℝ≥0)) one
  rw [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul,
    mul_one_div] at total
  exact total

omit [MeasurableSpace Ω] in
theorem fluctuations (hm : 0 < m) (a : ℝ) (X : Fin m → Ω → ℝ) (ω : Ω) :
    fluctuation a X ω = (m:ℝ) * (average X ω-a) := by
  rw [fluctuation,average,Finset.sum_sub_distrib,Finset.sum_const,Finset.card_univ,
    Fintype.card_fin,nsmul_eq_mul,mul_sub,mul_div_cancel₀ _ (by exact_mod_cast hm.ne')]

theorem cell_tail (hm : 0 < m) (hr : 0 ≤ r) (h : Cell μ a X) :
    μ.real {ω | r < |a - average X ω|} ≤ 2 * Real.exp (-2*(m:ℝ)*r^2) := by
  have n : 0 < (m:ℝ) := by exact_mod_cast hm
  have upper := (sum_bound h).measure_ge_le (mul_nonneg n.le hr)
  have lower := (sum_bound h).neg.measure_ge_le (mul_nonneg n.le hr)
  have exponent : -((m:ℝ)*r)^2 / (2 * (((m:ℝ≥0)/4:ℝ≥0):ℝ)) = -2*(m:ℝ)*r^2 := by
    push_cast
    field_simp
    ring
  rw [exponent] at upper lower
  rw [two_mul]
  refine (measureReal_mono ?_).trans
    ((measureReal_union_le _ _).trans (add_le_add upper lower))
  intro ω hω
  change r < |a - average X ω| at hω
  change (m:ℝ)*r ≤ fluctuation a X ω ∨ (m:ℝ)*r ≤ -fluctuation a X ω
  rw [fluctuations hm]
  by_cases z : r ≤ average X ω - a
  · exact Or.inl (mul_le_mul_of_nonneg_left z n.le)
  · right
    rw [←mul_neg]
    apply mul_le_mul_of_nonneg_left _ n.le
    by_contra! bad
    exact hω.not_ge (abs_le.mpr ⟨by linarith,by linarith⟩)


def empirical (data : V → V → Fin m → Ω → ℝ) (ω : Ω) : Mat V :=
  Matrix.of fun i j => average (data i j) ω

def risk (n m : ℕ) (r : ℝ) := 2*(n:ℝ)^2 * Real.exp (-2*(m:ℝ)*r^2)

variable {data : V → V → Fin m → Ω → ℝ}

omit [DecidableEq V] in
theorem table_tail (hm : 0 < m) (hr : 0 ≤ r) (cells : ∀ i j, Cell μ (N i j) (data i j)) :
    μ.real {ω | ¬ within N (empirical data ω) r} ≤ risk (Fintype.card V) m r := by
  let error (i j : V) := {ω | r < |N i j - average (data i j) ω|}
  have one (i : V) : μ.real (⋃ j, error i j) ≤
      (Fintype.card V:ℝ) * (2 * Real.exp (-2*(m:ℝ)*r^2)) := by
    apply (measureReal_iUnion_fintype_le (error i)).trans
    have h := Finset.sum_le_sum (s:=Finset.univ)
      (fun j _ => cell_tail hm hr (cells i j))
    rw [Finset.sum_const,Finset.card_univ,nsmul_eq_mul] at h
    exact h
  have cover : {ω | ¬ within N (empirical data ω) r} ⊆ ⋃ i, ⋃ j, error i j := by
    intro ω bad
    change ¬∀ i j, |N i j - average (data i j) ω| ≤ r at bad
    push Not at bad
    obtain ⟨i,j,h⟩ := bad
    exact Set.mem_iUnion.mpr ⟨i,Set.mem_iUnion.mpr ⟨j,h⟩⟩
  apply (measureReal_mono cover).trans
  apply (measureReal_iUnion_fintype_le _).trans
  apply (Finset.sum_le_sum (fun i _ => one i)).trans_eq
  rw [Finset.sum_const,Finset.card_univ,nsmul_eq_mul,risk]
  ring

/-- The prospective probability of accepting the target when the
    underlying table has deficient rank. Acceptance uses tolerance e.
    The sampling allowance r can be different from e. -/
theorem false_accept (inv : A*M=1) (cert : check A c) (cp : 0 < c)
    (hm : 0 < m) (hr : 0 ≤ r) (tol : e+r < 1/c)
    (cells : ∀ i j, Cell μ (N i j) (data i j)) (h : N.rank < Fintype.card V) :
    μ.real {ω | within M (empirical data ω) e} ≤ risk (Fintype.card V) m r := by
  refine (measureReal_mono ?_).trans (table_tail hm hr cells)
  intro ω pass accurate
  exact h.ne (threshold inv cert cp tol pass accurate)

/-- A finite classical register through which the two halves
    factorize is a special case of the rank obstruction. -/
theorem false_register {S : Type*} [Fintype S]
    (inv : A*M=1) (cert : check A c) (cp : 0 < c)
    (hm : 0 < m) (hr : 0 ≤ r) (tol : e+r < 1/c)
    (few : Fintype.card S < Fintype.card V) (answer : Matrix V S ℝ)
    (prepare : Matrix S V ℝ)
    (cells : ∀ i j, Cell μ ((answer*prepare) i j) (data i j)) :
    μ.real {ω | within M (empirical data ω) e} ≤ risk (Fintype.card V) m r :=
  false_accept inv cert cp hm hr tol cells
    (((Matrix.rank_mul_le_left answer prepare).trans answer.rank_le_card_width).trans_lt few)

omit [DecidableEq V] in
/-- Missing the target when it is correct uses the same table bound. -/
theorem false_reject (hm : 0 < m) (he : 0 ≤ e) (cells : ∀ i j, Cell μ (M i j) (data i j)) :
    μ.real {ω | ¬ within M (empirical data ω) e} ≤ risk (Fintype.card V) m e :=
  table_tail hm he cells


/- The two prospective risk bounds depend only on dimensions, trial
   counts and tolerances. They do not verify the two inverse tables. -/
theorem eight_steps {x a : ℝ} (hx : 0 ≤ x) (ha : 0 < a)
    (h : a ≤ ∑ k ∈ Finset.range 7, x^k / k.factorial) :
    a^8 ≤ Real.exp (8*x) := by
  have b := h.trans (Real.sum_le_exp_of_nonneg hx 7)
  have p := pow_le_pow_left₀ ha.le b 8
  rw [←Real.exp_natCast_mul] at p
  norm_num at p
  exact p

theorem four_risk : risk 4 640 (75/1000) < 24/1000 := by
  have b := eight_steps (x:=9/10) (a:=24594/10000) (by norm_num) (by norm_num)
    (by norm_num [Finset.sum_range_succ,Nat.factorial])
  rw [risk,show (-2:ℝ)*(640:ℕ)*(75/1000)^2= -(8*(9/10)) by norm_num,
    Real.exp_neg,←div_eq_mul_inv,div_lt_iff₀ (Real.exp_pos _)]
  norm_num at b ⊢
  linarith

theorem seven_risk : risk 7 3200 (35/1000) < 39/1000 := by
  have b := eight_steps (x:=98/100) (a:=26641/10000) (by norm_num) (by norm_num)
    (by norm_num [Finset.sum_range_succ,Nat.factorial])
  rw [risk,show (-2:ℝ)*(3200:ℕ)*(35/1000)^2= -(8*(98/100)) by norm_num,
    Real.exp_neg,←div_eq_mul_inv,div_lt_iff₀ (Real.exp_pos _)]
  norm_num at b ⊢
  linarith


/-- False decisions include either accepting under a rank deficit, or
    rejecting when the true table is the target. The alternatives are
    mutually exclusive under the inverse and norm hypotheses. -/
def errorEvent (M N : Mat V) (data : V → V → Fin m → Ω → ℝ) (e : ℝ) : Set Ω :=
  {ω | (N.rank < Fintype.card V ∧ within M (empirical data ω) e) ∨
    (N = M ∧ ¬ within M (empirical data ω) e)}

theorem error_control (inv : A*M=1) (cert : check A c) (cp : 0 < c)
    (hm : 0 < m) (he : 0 ≤ e) (tol : e+e < 1/c)
    (cells : ∀ i j, Cell μ (N i j) (data i j)) :
    μ.real (errorEvent M N data e) ≤ risk (Fintype.card V) m e := by
  refine (measureReal_mono ?_).trans (table_tail hm he cells)
  intro ω h acc
  rcases h with ⟨small,yes⟩ | ⟨rfl,no⟩
  · exact small.ne (threshold inv cert cp tol yes acc)
  · exact no acc

theorem witness_test (size : Fintype.card V = 4) (inv : A*M=1)
    (cert : check A c) (cp : 0 < c) (radius : 1536/10000 < 1/c)
    (obs : V → V → Fin 640 → Ω → ℝ) (cells : ∀ i j, Cell μ (N i j) (obs i j)) :
    μ.real (errorEvent M N obs (75/1000)) < 24/1000 := by
  have q := error_control inv cert cp (by norm_num) (e:=75/1000) (by norm_num)
    (by linarith) cells
  rw [size] at q
  exact q.trans_lt four_risk

theorem triangle_test (size : Fintype.card V = 7) (inv : A*M=1)
    (cert : check A c) (cp : 0 < c) (radius : 7173/100000 < 1/c)
    (obs : V → V → Fin 3200 → Ω → ℝ) (cells : ∀ i j, Cell μ (N i j) (obs i j)) :
    μ.real (errorEvent M N obs (35/1000)) < 39/1000 := by
  have q := error_control inv cert cp (by norm_num) (e:=35/1000) (by norm_num)
    (by linarith) cells
  rw [size] at q
  exact q.trans_lt seven_risk

end Sampling
end
end Rank356
#print axioms Rank356.mass_nonneg
#print axioms Rank356.mass_pos
#print axioms Rank356.zero_mass
#print axioms Rank356.sign_abs
#print axioms Rank356.match_sign
#print axioms Rank356.dual
#print axioms Rank356.sign_bound
#print axioms Rank356.cube_pair
#print axioms Rank356.one_corner
#print axioms Rank356.corners_iff
#print axioms Rank356.max_exists
#print axioms Rank356.table_error
#print axioms Rank356.loss_bound
#print axioms Rank356.radius_bound
#print axioms Rank356.separated
#print axioms Rank356.small_rank
#print axioms Rank356.rank_gap
#print axioms Rank356.full_rank
#print axioms Rank356.register_gap
#print axioms Rank356.cut_entry
#print axioms Rank356.cut_action
#print axioms Rank356.cut_hit
#print axioms Rank356.null_direction
#print axioms Rank356.hit_singular
#print axioms Rank356.one_lost
#print axioms Rank356.attainment
#print axioms Rank356.max_positive
#print axioms Rank356.exact_radius
#print axioms Rank356.joined
#print axioms Rank356.threshold
#print axioms Rank356.wrong_accept
#print axioms Rank356.register_size
#print axioms Rank356.sum_bound
#print axioms Rank356.fluctuations
#print axioms Rank356.cell_tail
#print axioms Rank356.table_tail
#print axioms Rank356.false_accept
#print axioms Rank356.false_register
#print axioms Rank356.false_reject
#print axioms Rank356.eight_steps
#print axioms Rank356.four_risk
#print axioms Rank356.seven_risk
#print axioms Rank356.error_control
#print axioms Rank356.witness_test
#print axioms Rank356.triangle_test
