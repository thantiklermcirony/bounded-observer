import WholeLaw

noncomputable section
open Matrix InsideKernel.Reconstruction ObserverClosure

namespace Fresh

variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ} {W : M → ℂ}
    {Q : QuantumWeb M n} {Z X : Type*} [Fintype Z]

abbrev Pair (n : ℕ) := Fin n × Fin n

/-- A check on the input law, with no chosen matrix representation. -/
def full (W : M → ℂ) (n : ℕ) : Prop :=
  ∃ g : Pair n → M, IsUnit (Matrix.of (fun i j => W (star (g i) * g j)))

theorem frame (hn : 0 < n) (hQ : ∀ g, (Q.act g).trace = W g)
    (g : Pair n → M) (h : IsUnit (Matrix.of (fun i j => W (star (g i) * g j)))) :
    Submodule.span ℂ (Set.range (fun i => Q.act (g i))) = ⊤ := by
  let _ : NeZero n := ⟨hn.ne'⟩
  have lin : LinearIndependent ℂ (fun i => Q.act (g i)) := by
    rw [Fintype.linearIndependent_iff]
    intro u e
    have k : (Matrix.of (fun i j => W (star (g i) * g j))) *ᵥ u = 0 := by
      funext i
      have t := congrArg (fun B => trace ((Q.act (g i))ᴴ * B)) e
      simp only [Matrix.mul_sum, Matrix.mul_smul,trace_sum,trace_smul,smul_eq_mul,
        Matrix.mul_zero,trace_zero] at t
      simpa only [mulVec,dotProduct,Matrix.of_apply,Pi.zero_apply,← hQ,map_mul,
        Q.echo,mul_comm] using t
    have r := Matrix.mulVec_injective_of_isUnit h (k.trans (Matrix.mulVec_zero _).symm)
    exact fun i => congrFun r i
  have b := lin.span_eq_top_of_card_eq_finrank (by
    simp [Pair,Module.finrank_matrix])
  exact b

theorem spans (hn : 0 < n) (hQ : ∀ g, (Q.act g).trace = W g) (f : full W n) :
    Submodule.span ℂ (Set.range Q.act) = ⊤ := by
  obtain ⟨g,h⟩ := f
  have b := frame hn hQ g h
  apply top_unique
  rw [← b]
  exact Submodule.span_mono (by rintro _ ⟨i,rfl⟩; exact ⟨g i,rfl⟩)

theorem scalar_commutant (S : Mat n)
    (h : Submodule.span ℂ (Set.range Q.act) = ⊤)
    (c : ∀ g, Q.act g * S = S * Q.act g) :
    ∃ r : ℂ, S = r • (1 : Mat n) := by
  have eq (B : Mat n) : B * S = S * B := by
    have mem : B ∈ Submodule.span ℂ (Set.range Q.act) := by rw [h]; trivial
    refine Submodule.span_induction (p := fun x _ => x * S = S * x) ?_ ?_ ?_ ?_ mem
    · rintro _ ⟨g,rfl⟩
      exact c g
    · simp
    · intro u v _ _ t w
      rw [add_mul,mul_add,t,w]
    · intro r v _ t
      rw [Matrix.smul_mul,Matrix.mul_smul,t]
  obtain ⟨r,p⟩ := (Matrix.mem_range_scalar_iff_commute_single' (M := S)).mpr
    (fun i j => eq (Matrix.single i j 1))
  refine ⟨r,?_⟩
  rw [← p,Matrix.scalar_apply]
  ext i j
  by_cases t : i=j <;> simp [t]

/-- The column (i,j) is the field amplitude for moving charge j to i.
An initially pure link has no unrecorded output indices. -/
abbrev Hop (n : ℕ) (Z : Type*) := Matrix Z (Pair n) ℂ

def reduced (T : Hop n Z) (j k : Fin n) : Mat n :=
  Matrix.of (fun i l => (Tᴴ*T) (l,k) (i,j))

def faithful (T : Hop n Z) : Prop :=
  ∀ j k, trace (reduced T j k) = (1 : Mat n) k j

def localSymmetry (Q : QuantumWeb M n) (T : Hop n Z) : Prop :=
  ∀ j k g, Q.act g * reduced T j k = reduced T j k * Q.act g

theorem unique_rows {T : Hop n Z} (hn : 0 < n)
    (h : Submodule.span ℂ (Set.range Q.act) = ⊤) (iT : faithful T) (c : localSymmetry Q T) :
    Tᴴ * T = (n : ℂ)⁻¹ • (1 : Matrix (Pair n) (Pair n) ℂ) := by
  have nz : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  ext ⟨l,k⟩ ⟨i,j⟩
  obtain ⟨r,e⟩ := scalar_commutant _ h (c j k)
  have t := iT j k
  rw [e,trace_smul,trace_one,Fintype.card_fin,smul_eq_mul] at t
  have tr : r = (1 : Mat n) k j / (n : ℂ) := (eq_div_iff nz).mpr t
  change reduced T j k i l = _
  rw [e,tr]
  by_cases a : i=l <;> by_cases b : k=j <;>
    simp [a,b,Matrix.one_apply,div_eq_mul_inv]
  grind

theorem minimum {T : Hop n Z} (hn : 0 < n)
    (h : Tᴴ * T = (n : ℂ)⁻¹ • (1 : Matrix (Pair n) (Pair n) ℂ)) :
    n^2 ≤ Fintype.card Z := by
  have nz : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  have inv : ((n : ℂ) • Tᴴ) * T = 1 := by
    rw [Matrix.smul_mul,h,smul_smul,mul_inv_cancel₀ nz,one_smul]
  have t := (Matrix.rank_mul_le_right ((n : ℂ) • Tᴴ) T).trans T.rank_le_card_height
  simpa only [inv,Matrix.rank_one,Pair,Fintype.card_prod,Fintype.card_fin,pow_two] using t

/-- The standard link has one independent mode for every outgoing and
incoming index. The vacuum is a separate sector. -/
def plain (n : ℕ) (a : ℂ) : Hop n (Pair n) := a • (1 : Matrix (Pair n) (Pair n) ℂ)

theorem standard (hn : 0 < n) (a : ℂ) (ha : star a * a = (n : ℂ)⁻¹) :
    faithful (plain n a) ∧ localSymmetry Q (plain n a) := by
  have e (j k : Fin n) : reduced (plain n a) j k =
      (((n : ℂ)⁻¹ * (1 : Mat n) k j)) • (1 : Mat n) := by
    ext i l
    rw [reduced,plain,conjTranspose_smul,conjTranspose_one,Matrix.smul_mul,
      Matrix.mul_smul,smul_smul,ha,Matrix.one_mul,Matrix.of_apply]
    by_cases b : k=j <;> by_cases c : i=l <;> simp [b,c,Matrix.one_apply]
    grind
  constructor
  · intro j k
    have nz : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
    rw [e,trace_smul,trace_one,Fintype.card_fin,smul_eq_mul,mul_comm _ (n : ℂ),
      ← mul_assoc,mul_inv_cancel₀ nz,one_mul]
  · intro j k g
    rw [e,Matrix.mul_smul,Matrix.smul_mul,mul_one,one_mul]

/-- Input row (i,j) has parked reference i and incoming mobile j.
The columns may retain an arbitrary external correlation. -/
def carry (T : Hop n Z) (A : Matrix (Pair n) X ℂ) :
    Matrix ((Pair n) × Z) X ℂ :=
  Matrix.of (fun row x => ∑ j, T row.2 (row.1.1,j) * A (row.1.2,j) x)

def singlet (a : ℂ) (B : Matrix ((Pair n) × Z) X ℂ) : Matrix Z X ℂ :=
  Matrix.of (fun z x => star a * ∑ i, B ((i,i),z) x)

omit [Fintype Z] in
theorem transfer (T : Hop n Z) (a : ℂ) (A : Matrix (Pair n) X ℂ) :
    singlet a (carry T A) = star a • (T * A) := by
  ext z x
  simp only [singlet,carry,Matrix.of_apply,Matrix.smul_apply,smul_eq_mul,
    Matrix.mul_apply,Fintype.sum_prod_type]

theorem carried_gram (T : Hop n Z) (iT : faithful T) (A : Matrix (Pair n) X ℂ) :
    (carry T A)ᴴ * carry T A = Aᴴ * A := by
  ext x y
  have c (j k : Fin n) : (∑ i, ∑ z, star (T z (i,k)) * T z (i,j)) = (1 : Mat n) k j := by
    simpa only [trace,diag_apply,reduced,Matrix.of_apply,Matrix.mul_apply,conjTranspose_apply]
      using iT j k
  simp only [Matrix.mul_apply,carry,Matrix.of_apply,conjTranspose_apply,star_sum,star_mul,
    Fintype.sum_prod_type]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro r _
  simp only [Finset.sum_mul,Finset.mul_sum]
  rw [Finset.sum_comm (f := fun i z => _)]
  conv =>
    lhs
    enter [2,z]
    rw [Finset.sum_comm]
    enter [2,k]
    rw [Finset.sum_comm]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro k _
  rw [Finset.sum_comm]
  conv =>
    lhs
    enter [2,j]
    rw [Finset.sum_comm]
  simp only [Matrix.one_apply] at c
  have t (j : Fin n) : (∑ i, ∑ z, star (A (r,j) x) * star (T z (i,j)) *
      (T z (i,k) * A (r,k) y)) = star (A (r,j) x) * (if j = k then 1 else 0) *
        A (r,k) y := by
    rw [← c k j]
    simp only [Finset.sum_mul,Finset.mul_sum,mul_assoc]
  simp only [t]
  simp

theorem singlet_gram {T : Hop n Z} {a : ℂ} (ha : star a * a = (n : ℂ)⁻¹)
    (h : Tᴴ * T = (n : ℂ)⁻¹ • (1 : Matrix (Pair n) (Pair n) ℂ))
    (A : Matrix (Pair n) X ℂ) :
    (singlet a (carry T A))ᴴ * singlet a (carry T A) =
      ((n : ℂ)⁻¹ ^ 2) • (Aᴴ * A) := by
  rw [transfer,conjTranspose_smul,star_star,Matrix.smul_mul,Matrix.mul_smul,
    smul_smul,mul_comm a,ha,conjTranspose_mul,Matrix.mul_assoc,
    ← Matrix.mul_assoc Tᴴ,h,Matrix.smul_mul,Matrix.one_mul,Matrix.mul_smul,smul_smul,pow_two]

def amplitude (n : ℕ) : ℂ := (↑(Real.sqrt n) : ℂ)⁻¹

theorem scale (n : ℕ) : star (amplitude n) * amplitude n = (n : ℂ)⁻¹ := by
  rw [amplitude,star_inv₀,Complex.star_def,Complex.conj_ofReal,← mul_inv,
    ← Complex.ofReal_mul,Real.mul_self_sqrt (by positivity),Complex.ofReal_natCast]

/-- The exchange weight determines the count. The finite input test
certifies that the chosen charge acts on the entire sector. -/
theorem fresh_link (law : Law W) (nonzero : W 1 ≠ 0) :
    ∃ (n : ℕ) (Q : QuantumWeb M n), 0 < n ∧ W 1 = (n : ℂ) ∧
      (∀ g, (Q.act g).trace = W g) ∧
      (faithful (plain n (amplitude n)) ∧ localSymmetry Q (plain n (amplitude n))) ∧
      (full W n → ∀ (T : Hop n Z), faithful T → localSymmetry Q T →
        n^2 ≤ Fintype.card Z ∧
        Tᴴ*T = (n : ℂ)⁻¹ • (1 : Matrix (Pair n) (Pair n) ℂ) ∧
        ∀ (A : Matrix (Pair n) X ℂ),
        (carry T A)ᴴ * carry T A = Aᴴ * A ∧
        (singlet (amplitude n) (carry T A))ᴴ * singlet (amplitude n) (carry T A) =
          ((n : ℂ)⁻¹ ^ 2) • (Aᴴ * A)) := by
  obtain ⟨n,Q,hQ⟩ := (one_law_iff_quantum W).mp law
  have b := dim_read Q hQ
  have hn : 0 < n := Nat.pos_of_ne_zero (fun p => nonzero (by rw [b,p,Nat.cast_zero]))
  refine ⟨n,Q,hn,b,hQ,standard hn _ (scale n),?_⟩
  intro f T m c
  have k := unique_rows hn (spans hn hQ f) m c
  exact ⟨minimum hn k,k,fun A => ⟨carried_gram T m A,singlet_gram (scale n) k A⟩⟩


def block (T : Hop n Z) (j : Fin n) : Matrix (Fin n) Z ℂ :=
  Matrix.of fun i z => T z (i,j)

theorem product (T : Hop n Z) (j k : Fin n) :
    reduced T j k = block T j * (block T k)ᴴ := by
  ext a b
  simp only [reduced,block,Matrix.of_apply,Matrix.mul_apply,conjTranspose_apply]
  exact Finset.sum_congr rfl fun _ _ => mul_comm _ _

/-- A finite list of independent rotations at the arrival site. The
field transformation is identical for every incoming state j. -/
def separate (Q : QuantumWeb M n) (T : Hop n Z) (g : Pair n → M) : Prop :=
  ∀ i, star (g i) * g i = 1 ∧
    ∃ R : Matrix Z Z ℂ, (∀ j, Q.act (g i) * block T j = block T j * R) ∧
    (∀ j, Q.act (star (g i)) * block T j = block T j * Rᴴ)

theorem rotate (hn : 0 < n) (hQ : ∀ g, (Q.act g).trace = W g)
    (g : Pair n → M) (h : IsUnit (Matrix.of (fun i j => W (star (g i) * g j))))
    {T : Hop n Z} (s : separate Q T g) : localSymmetry Q T := by
  intro j k a
  have m : Q.act a ∈ Submodule.span ℂ (Set.range (fun i => Q.act (g i))) := by
    rw [frame hn hQ g h]
    trivial
  refine Submodule.span_induction
    (p := fun x _ => x * reduced T j k = reduced T j k * x) ?_ ?_ ?_ ?_ m
  · rintro _ ⟨i,rfl⟩
    obtain ⟨_,R,f,d⟩ := s i
    have e := congrArg Matrix.conjTranspose (d k)
    rw [Q.echo,conjTranspose_mul,conjTranspose_mul,conjTranspose_conjTranspose,
      conjTranspose_conjTranspose] at e
    rw [product,← Matrix.mul_assoc,f,Matrix.mul_assoc,← e,← Matrix.mul_assoc]
  · simp
  · intro u v _ _ t w
    rw [add_mul,mul_add,t,w]
  · intro r v _ t
    rw [Matrix.smul_mul,Matrix.mul_smul,t]

end Fresh

#print axioms Fresh.frame
#print axioms Fresh.spans
#print axioms Fresh.scalar_commutant
#print axioms Fresh.unique_rows
#print axioms Fresh.minimum
#print axioms Fresh.standard
#print axioms Fresh.transfer
#print axioms Fresh.carried_gram
#print axioms Fresh.singlet_gram
#print axioms Fresh.scale
#print axioms Fresh.fresh_link
#print axioms Fresh.product
#print axioms Fresh.rotate
