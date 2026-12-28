import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/-! R352. Reading one gate in a fixed orthonormal frame.
All pair probabilities are multiplied by two to remove the normalization
of the pair axis. Column signs are chosen in the real target before the
last test. The uniform input may be replaced by any full-support input. -/

namespace Frame352
noncomputable section

variable {I : Type*} [Fintype I]

def agrees (w : I → ℂ) (z : I → ℝ) : Prop :=
  (∀ i, ‖w i‖^2 = (z i)^2) ∧
  (∀ i j, i ≠ j → ‖w i+w j‖^2 = (z i+z j)^2)

def realVec (z : I → ℝ) : I → ℂ := fun i => (z i : ℂ)

omit [Fintype I] in
theorem collinear {w : I → ℂ} {z : I → ℝ} (m : agrees w z) (i j : I) :
    (z j:ℂ)*w i = (z i:ℂ)*w j := by
  by_cases eq : i = j
  · rw [eq]
  have q := m.2 i j eq
  rw [norm_add_sq_real,m.1 i,m.1 j] at q
  have p : inner ℝ (w i) (w j) = z i*z j := by linarith
  change z j • w i = z i • w j
  apply sub_eq_zero.mp
  apply norm_eq_zero.mp
  apply sq_eq_zero_iff.mp
  rw [norm_sub_sq_real,real_inner_smul_left,real_inner_smul_right,p,norm_smul,
    norm_smul,Real.norm_eq_abs,Real.norm_eq_abs,mul_pow,mul_pow,sq_abs,sq_abs,m.1 i,m.1 j]
  ring

theorem phase {w : I → ℂ} {z : I → ℝ} (unit : ∑ i, z i ^ 2 = 1)
    (m : agrees w z) : ∃ c : ℂ, ‖c‖ = 1 ∧ w = c • realVec z := by
  have nonzero : ∃ j, z j ≠ 0 := by
    by_contra! all
    simp [all] at unit
  obtain ⟨j,hj⟩ := nonzero
  have nz : (z j : ℂ) ≠ 0 := Complex.ofReal_ne_zero.mpr hj
  refine ⟨w j / (z j:ℂ),?_,?_⟩
  · have q : ‖w j‖ = |z j| :=
      (sq_eq_sq₀ (norm_nonneg _) (abs_nonneg _)).mp (by rw [m.1 j,sq_abs])
    rw [norm_div,q,Complex.norm_real,Real.norm_eq_abs,div_self (abs_ne_zero.mpr hj)]
  · funext i
    change w i = w j / (z j:ℂ) * (z i:ℂ)
    rw [div_mul_eq_mul_div,eq_div_iff nz,mul_comm (w i),collinear m,mul_comm]

section Synthesis
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]

def synth (u : I → V) (x : I → ℂ) := ∑ i, x i • u i

def frame (u : I → V) : Prop :=
  (∀ i, ‖u i‖ = 1) ∧ ∀ i j, i ≠ j → inner ℂ (u i) (u j) = 0

def coords (u : I → V) (x : V) : I → ℂ := fun i => inner ℂ (u i) x

theorem read_synth {u : I → V} (fr : frame u) (x : I → ℂ) :
    coords u (synth u x) = x := by
  funext j
  rw [coords,synth,inner_sum,Finset.sum_eq_single j]
  · rw [inner_smul_right,inner_self_eq_norm_sq_to_K,fr.1]
    simp
  · intro i _ ne
    rw [inner_smul_right,fr.2 j i ne.symm,mul_zero]
  · simp

theorem independent {u : I → V} (fr : frame u) : Function.Injective (synth u) :=
  (show Function.LeftInverse (coords u) (synth u) from read_synth fr).injective

theorem resolution {u : I → V} (fr : frame u) (x : V) :
    ‖x - synth u (coords u x)‖^2 = ‖x‖^2 - ∑ i, ‖coords u x i‖^2 := by
  have eval (y : V) (h : coords u y = coords u x) :
      inner ℂ (synth u (coords u x)) y = ((∑ i, ‖coords u x i‖^2 : ℝ) : ℂ) := by
    rw [synth,sum_inner,Complex.ofReal_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [inner_smul_left]
    change (starRingEnd ℂ) (coords u x i) * coords u y i = _
    rw [h,mul_comm,Complex.mul_conj,Complex.normSq_eq_norm_sq]
  have A := eval x rfl
  have B := eval (synth u (coords u x)) (read_synth fr _)
  rw [norm_sub_rev,norm_sub_sq (𝕜:=ℂ),← inner_self_eq_norm_sq (𝕜:=ℂ) (synth u (coords u x)),
    A,B,show ∀ r : ℝ, RCLike.re (r:ℂ) = r from fun _ => rfl]
  ring

theorem exhausted {u : I → V} (fr : frame u) {x : V} (unit : ‖x‖ = 1)
    (all : ∑ i, ‖coords u x i‖^2 = 1) : x = synth u (coords u x) := by
  apply sub_eq_zero.mp
  apply norm_eq_zero.mp
  apply sq_eq_zero_iff.mp
  rw [resolution fr,all,unit,one_pow,sub_self]



theorem scale (u : I → V) (c : ℂ) (x : I → ℂ) :
    synth u (c • x) = c • synth u x := by
  simp only [synth,Pi.smul_apply,smul_eq_mul,mul_smul,Finset.smul_sum]

theorem output {u : I → V} (fr : frame u) {x : V} (unit : ‖x‖ = 1)
    {z : I → ℝ} (real_unit : ∑ i, z i^2 = 1) (m : agrees (coords u x) z) :
    ∃ c : ℂ, ‖c‖ = 1 ∧ x = c • synth u (realVec z) := by
  have hx : ∑ i, ‖coords u x i‖^2 = 1 :=
    (Finset.sum_congr rfl fun i _ => m.1 i).trans real_unit
  obtain ⟨c,nc,h⟩ := phase real_unit m
  exact ⟨c,nc,(exhausted fr unit hx).trans (by rw [h,scale])⟩

/-- No specific reference amplitude is needed, only nonzero support.
    The target outputs need only be linearly independent. -/
theorem lock (A : V →ₗ[ℂ] V) (u v : I → V) (inj : Function.Injective (synth v))
    {c b : I → ℂ} {a : ℂ} (hb : ∀ i, b i ≠ 0)
    (axis : ∀ i, A (u i) = c i • v i)
    (extra : A (synth u b) = a • synth v b) :
    (∀ i, c i = a) ∧ ∀ x, A (synth u x) = a • synth v x := by
  have scaled (x : I → ℂ) : A (synth u x) = synth v (fun i => x i * c i) := by
    simp only [synth,map_sum,map_smul,axis,mul_smul]
  rw [scaled,← scale] at extra
  have f := inj extra
  have all (i : I) : c i = a := by
    have eq := congrFun f i
    change b i * c i = a * b i at eq
    exact mul_left_cancel₀ (hb i) (eq.trans (mul_comm _ _))
  refine ⟨all,fun x => ?_⟩
  rw [scaled,← scale]
  apply congrArg (synth v)
  funext i
  exact (congrArg (fun z => x i * z) (all i)).trans (mul_comm _ _)

def embed (u : I → V) : (I → ℂ) →ₗ[ℂ] V where
  toFun := synth u
  map_add' x y := by simp only [synth,Pi.add_apply,add_smul,Finset.sum_add_distrib]
  map_smul' := scale u

end Synthesis

section Gate
variable [DecidableEq I]
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]

def axis (j : I) : I → ℂ := fun i => if i = j then 1 else 0

theorem combine (O : (I → ℂ) →ₗ[ℂ] (I → ℂ)) (u : I → V) (x : I → ℂ) :
    synth (fun i => synth u (O (axis i))) x = synth u (O x) := by
  have basis : (∑ i, x i • axis i) = x := by
    ext j
    simp [Finset.sum_apply,axis]
  change ∑ i, x i • embed u (O (axis i)) = embed u (O x)
  conv => rhs; rw [← basis]
  rw [map_sum,map_sum]
  simp only [map_smul]

/-- The chosen signed real model columns and extra output have unit length.
    A is the physical gate. O is the complex extension of the target gate.
    Equality of all axis and pair probabilities for the listed inputs implies
    equality of the linear maps up to one common phase, even with spare space. -/
theorem read_gate (A : V →ₗ[ℂ] V) {u : I → V} (fr : frame u)
    (O : (I → ℂ) →ₗ[ℂ] (I → ℂ)) (inj : Function.Injective O)
    {b : I → ℂ} (hb : ∀ i, b i ≠ 0)
    (Z : I → I → ℝ) (z : I → ℝ)
    (real_axis : ∀ i, O (axis i) = realVec (Z i)) (real_extra : O b = realVec z)
    (unit_axis : ∀ i, ∑ j, Z i j ^ 2 = 1) (unit_extra : ∑ j, z j ^ 2 = 1)
    (actual_axis : ∀ i, ‖A (u i)‖ = 1) (actual_extra : ‖A (synth u b)‖ = 1)
    (check_axis : ∀ i, agrees (coords u (A (u i))) (Z i))
    (check_extra : agrees (coords u (A (synth u b))) z) :
    ∃ c : ℂ, ‖c‖ = 1 ∧ A.comp (embed u) = c • ((embed u).comp O) := by
  let v := fun i => synth u (O (axis i))
  have hi : Function.Injective (synth v) := by
    intro x y h
    unfold v at h
    rw [combine,combine] at h
    exact inj (independent fr h)
  have hit (i : I) : ∃ a : ℂ, A (u i) = a • v i := by
    obtain ⟨a,_,q⟩ := output fr (actual_axis i) (unit_axis i) (check_axis i)
    exact ⟨a,by unfold v; rw [real_axis]; exact q⟩
  choose a ha using hit
  obtain ⟨c,nc,q⟩ := output fr actual_extra unit_extra check_extra
  rw [← real_extra,← combine] at q
  have locked := (lock A u v hi hb ha q).2
  refine ⟨c,nc,?_⟩
  apply LinearMap.ext
  intro x
  change A (synth u x) = c • synth u (O x)
  rw [locked]
  unfold v
  rw [combine]

end Gate


section Preparation

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]

theorem certain {x y : V} (hx : ‖x‖ = 1) (hy : ‖y‖ = 1)
    (hit : ‖inner ℂ y x‖^2 = 1) : x = inner ℂ y x • y := by
  apply sub_eq_zero.mp
  apply norm_eq_zero.mp
  apply sq_eq_zero_iff.mp
  rw [norm_sub_sq (𝕜:=ℂ),inner_smul_right,← inner_conj_symm x y,norm_smul,hx,hy,
      Complex.mul_conj,Complex.normSq_eq_norm_sq,hit,mul_one,hit]
  norm_num

omit [Fintype I] in
theorem axes (u v : I → V) (hu : ∀ i, ‖u i‖ = 1) (hv : ∀ i, ‖v i‖ = 1)
    (hit : ∀ i, ‖inner ℂ (v i) (u i)‖^2 = 1)
    (dark : ∀ i j, i ≠ j → ‖inner ℂ (v i) (u j)‖^2 = 0) :
    frame u := by
  refine ⟨hu,fun i j ne => ?_⟩
  have z := norm_eq_zero.mp (sq_eq_zero_iff.mp (dark i j ne))
  rw [certain (hu i) (hv i) (hit i),inner_smul_left,z,mul_zero]

/-- If each axis occurs equally often, its otherwise arbitrary phase can
    make the extra preparation the uniform sum. β = 1/√n in the paper. -/
theorem rephase {u : I → V} (fr : frame u) {x : V} (unit : ‖x‖ = 1)
    {β : ℝ} (pos : 0 < β) (total : (Fintype.card I : ℝ)*β^2 = 1)
    (flat : ∀ i, ‖coords u x i‖^2 = β^2) :
    ∃ c : I → ℂ, (∀ i, ‖c i‖ = 1) ∧ frame (fun i => c i • u i) ∧
      x = synth (fun i => c i • u i) (fun _ => (β:ℂ)) := by
  let c := fun i => coords u x i / (β:ℂ)
  have n (i : I) : ‖c i‖ = 1 := by
    have b := (sq_eq_sq₀ (norm_nonneg _) pos.le).mp (flat i)
    rw [show c i = coords u x i / (β:ℂ) from rfl,norm_div,Complex.norm_real,
      Real.norm_eq_abs,abs_of_pos pos,b,div_self pos.ne']
  refine ⟨c,n,⟨?_,?_⟩,?_⟩
  · intro i
    rw [norm_smul,n,fr.1,one_mul]
  · intro i j ne
    rw [inner_smul_left,inner_smul_right,fr.2 i j ne,mul_zero,mul_zero]
  · have all : ∑ i, ‖coords u x i‖^2 = 1 := by
      simp only [flat,Finset.sum_const,Finset.card_univ,nsmul_eq_mul,total]
    apply (exhausted fr unit all).trans
    unfold synth
    refine Finset.sum_congr rfl fun i _ => ?_
    unfold c
    rw [← mul_smul,mul_div_cancel₀ _ (Complex.ofReal_ne_zero.mpr pos.ne')]

/-- The two half-intensities use the whole norm. The extra prepared state
    then fixes their relative phase by equality in the parallelogram law. -/
theorem pair {u : I → V} (fr : frame u) {i j : I} (ne : i ≠ j)
    {y : V} (unit : ‖y‖ = 1)
    (hi : ‖inner ℂ (u i) y‖^2 = 1/2) (hj : ‖inner ℂ (u j) y‖^2 = 1/2)
    {β : ℝ} (pos : 0 < β)
    (extra : ‖inner ℂ (synth u (fun _ => (β:ℂ))) y‖^2 = 2*β^2) :
    ∃ c : ℂ, ‖c‖ = 1 ∧ y = c • (((1 / √2 : ℝ):ℂ) • (u i + u j)) := by
  let v : Bool → V := fun b => if b then u i else u j
  have vf : frame v := by
    refine ⟨?_,?_⟩
    · intro b; cases b <;> simp [v,fr.1]
    · intro b c q
      cases b <;> cases c <;> simp_all only [v,ne_eq,not_true_eq_false,Bool.false_eq_true,
        ite_false,ite_true,fr.2 i j ne,fr.2 j i ne.symm]
  have all : ∑ k, ‖coords v y k‖^2 = 1 := by
    rw [Fintype.sum_bool]
    change ‖inner ℂ (u i) y‖^2 + ‖inner ℂ (u j) y‖^2 = 1
    rw [hi,hj]; norm_num
  have small := exhausted vf unit all
  rw [synth,Fintype.sum_bool] at small
  let a := inner ℂ (u i) y
  let b := inner ℂ (u j) y
  change y = a • u i + b • u j at small
  let x := synth u (fun _ => (β:ℂ))
  have coeff (k : I) : inner ℂ x (u k) = (β:ℂ) := by
    have q : inner ℂ (u k) x = (β:ℂ) := congrFun (read_synth fr (fun _ => (β:ℂ))) k
    rw [← inner_conj_symm,q,Complex.conj_ofReal]
  have amp : inner ℂ x y = (a+b)*(β:ℂ) := by
    rw [small,inner_add_right,inner_smul_right,inner_smul_right,coeff,coeff,add_mul]
  change ‖inner ℂ x y‖^2 = 2*β^2 at extra
  rw [amp,norm_mul,mul_pow,Complex.norm_real,Real.norm_eq_abs,sq_abs] at extra
  have sum := mul_right_cancel₀ (by positivity : β^2 ≠ 0) extra
  have eq : a = b := by
    have p := parallelogram_law_with_norm ℂ a b
    apply sub_eq_zero.mp
    apply norm_eq_zero.mp
    apply sq_eq_zero_iff.mp
    change ‖a‖^2 = _ at hi
    change ‖b‖^2 = _ at hj
    linarith
  refine ⟨a*(√2:ℝ),?_,?_⟩
  · apply (sq_eq_sq₀ (norm_nonneg _) zero_le_one).mp
    change ‖a‖^2 = _ at hi
    rw [norm_mul,mul_pow,Complex.norm_real,Real.norm_eq_abs,sq_abs,hi,
      Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
    norm_num
  · rw [small,← eq,← smul_add,← mul_smul,Complex.ofReal_div,Complex.ofReal_one,
      mul_assoc,mul_one_div_cancel (by positivity : ((√2:ℝ):ℂ) ≠ 0),mul_one]


theorem phase_free (x y : V) {c : ℂ} (nc : ‖c‖ = 1) :
    ‖inner ℂ (c • x) y‖^2 = ‖inner ℂ x y‖^2 := by
  rw [inner_smul_left,norm_mul,RCLike.norm_conj,nc,one_mul]

theorem pair_probability (x y w : V) {c : ℂ} (nc : ‖c‖ = 1) :
    2 * ‖inner ℂ (c • (((1/√2:ℝ):ℂ) • (x+y))) w‖^2 =
      ‖inner ℂ x w + inner ℂ y w‖^2 := by
  rw [phase_free _ _ nc,inner_smul_left,inner_add_left,norm_mul,mul_pow,
    RCLike.norm_conj,Complex.norm_real,Real.norm_eq_abs,sq_abs,div_pow,
    Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]
  ring

end Preparation

end
end Frame352
#print axioms Frame352.collinear
#print axioms Frame352.phase
#print axioms Frame352.read_synth
#print axioms Frame352.independent
#print axioms Frame352.resolution
#print axioms Frame352.exhausted
#print axioms Frame352.scale
#print axioms Frame352.output
#print axioms Frame352.lock
#print axioms Frame352.combine
#print axioms Frame352.read_gate
#print axioms Frame352.certain
#print axioms Frame352.axes
#print axioms Frame352.rephase
#print axioms Frame352.pair
#print axioms Frame352.phase_free
#print axioms Frame352.pair_probability
