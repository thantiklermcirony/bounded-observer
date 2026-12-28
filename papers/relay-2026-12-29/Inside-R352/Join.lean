import Frame
import Share

/-! R352. Two private probability tests imply the exchange law.
The calibrated frames and repeatable unitary gate matrices are inputs.
No intertwining or overlap between the two frames is assumed. -/

namespace Join352
noncomputable section
open Matrix Share352
open scoped ComplexConjugate ComplexOrder

variable {d n : ℕ}

/-- A calibrated test reads the four axis probabilities and twice the
    probabilities of the six normalized pair tests. -/
def returns (w z : Fin n → ℂ) : Prop :=
  Frame352.agrees w (fun i => (z i).re)

def uniform : Fin 4 → ℂ := fun _ => 1/2

def probes (x : Fin 4 → ℂ) : Prop :=
  (∃ j, x = Pi.single j 1) ∨ x = uniform

/-- T is the local frame. Neither probability input uses the other launch. -/
def passes (W : Fin 3 → Mat d d) (T : Mat d 4) : Prop :=
  ∀ s x, probes x → returns ((Tᴴ * (W s * T)) *ᵥ x) (rot s *ᵥ x)

theorem real_rot (s : Fin 3) (i j : Fin 4) : conj (rot s i j) = rot s i j := by
  fin_cases s <;> fin_cases i <;> fin_cases j <;> norm_num [rot,real_t]

theorem probe_real {x : Fin 4 → ℂ} (hx : probes x) (i : Fin 4) : conj (x i) = x i := by
  rcases hx with ⟨j,rfl⟩ | rfl
  · by_cases eq : i = j <;> simp [eq]
  · simpa [uniform] using Complex.conj_ofReal ((1:ℝ)/2)

theorem probe_unit {x : Fin 4 → ℂ} (hx : probes x) : star x ⬝ᵥ x = 1 := by
  rcases hx with ⟨j,rfl⟩ | rfl
  · simp [dotProduct,Pi.single_apply]
  · norm_num [dotProduct,uniform,Fin.sum_univ_succ]

theorem image_real (s : Fin 3) {x : Fin 4 → ℂ} (hx : probes x) (i : Fin 4) :
    (((rot s *ᵥ x) i).re : ℂ) = (rot s *ᵥ x) i := by
  have r : conj ((rot s *ᵥ x) i) = (rot s *ᵥ x) i := by
    simp only [mulVec,dotProduct,map_sum,map_mul,probe_real hx,real_rot]
  have a := congrArg Complex.im r
  rw [Complex.conj_im] at a
  apply Complex.ext
  · rfl
  · rw [Complex.ofReal_im];linarith

theorem image_unit (s : Fin 3) {x : Fin 4 → ℂ} (hx : probes x) :
    ∑ i, ((rot s *ᵥ x) i).re ^ 2 = 1 := by
  have u : star (rot s *ᵥ x) ⬝ᵥ (rot s *ᵥ x) = 1 := by
    rw [star_mulVec,← dotProduct_mulVec,mulVec_mulVec,unitary_rot,one_mulVec,probe_unit hx]
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum,Complex.ofReal_one,← u]
  unfold dotProduct
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Complex.ofReal_pow,pow_two,Pi.star_apply,← image_real s hx i,Complex.star_def,
    Complex.conj_ofReal,Complex.ofReal_re]

theorem ray (s : Fin 3) {x w : Fin 4 → ℂ} (hx : probes x)
    (test : returns w (rot s *ᵥ x)) :
    ∃ c : ℂ, ‖c‖ = 1 ∧ w = c • (rot s *ᵥ x) := by
  obtain ⟨c,hc,q⟩ := Frame352.phase (image_unit s hx) test
  have e : Frame352.realVec (fun i => ((rot s *ᵥ x) i).re) = rot s *ᵥ x :=
    funext (image_real s hx)
  exact ⟨c,hc,q.trans (congrArg (fun v => c • v) e)⟩

/-- The extra, uniform ray fixes the phases left undetermined by the axes. -/
theorem compressed (s : Fin 3) (M : Mat 4 4)
    (check : ∀ x, probes x → returns (M *ᵥ x) (rot s *ᵥ x)) :
    ∃ c : ℂ, phase c ∧ M = c • rot s := by
  have col (j : Fin 4) : ∃ z : ℂ, ∀ i, M i j = z * rot s i j := by
    have hx : probes (Pi.single j 1) := Or.inl ⟨j,rfl⟩
    obtain ⟨z,_,h⟩ := ray s hx (check _ hx)
    rw [mulVec_single_one,mulVec_single_one] at h
    exact ⟨z,fun i => congrFun h i⟩
  choose b hb using col
  have m : M = rot s * diagonal b := by
    ext i j
    rw [Matrix.mul_diagonal,hb,mul_comm]
  have extra : probes uniform := Or.inr rfl
  obtain ⟨c,nc,uc⟩ := ray s extra (check _ extra)
  rw [m,← mulVec_mulVec,← mulVec_smul] at uc
  have q := congrArg (fun x => (rot s)ᴴ *ᵥ x) uc
  simp only [mulVec_mulVec,← Matrix.mul_assoc,unitary_rot,Matrix.one_mul,one_mulVec] at q
  have uniform_phase (i : Fin 4) : b i = c := by
    have eq := congrFun q i
    rw [mulVec_diagonal,Pi.smul_apply,smul_eq_mul] at eq
    exact mul_right_cancel₀ (by norm_num [uniform] : uniform i ≠ 0) eq
  refine ⟨c,(unit_iff c).mpr nc,?_⟩
  ext i j
  rw [Matrix.smul_apply,smul_eq_mul,hb,uniform_phase]

/-- A unitary compression of an isometric output leaves no hidden component. -/
theorem no_leak {T V : Mat d n} (ht : Tᴴ * T = 1) (hv : Vᴴ * V = 1)
    (full : (Tᴴ * V)ᴴ * (Tᴴ * V) = 1) : V = T * (Tᴴ * V) := by
  let X := V - T * (Tᴴ * V)
  have orth : Tᴴ * X = 0 := by
    unfold X
    rw [Matrix.mul_sub,← Matrix.mul_assoc,ht,Matrix.one_mul,sub_self]
  have ss : Xᴴ * X = 0 := by
    calc
      _ = Vᴴ * X := by
        change (V - T * (Tᴴ * V))ᴴ * X = _
        rw [conjTranspose_sub,Matrix.sub_mul,conjTranspose_mul,Matrix.mul_assoc,orth,
          Matrix.mul_zero,sub_zero]
      _ = _ := by
        unfold X
        rw [conjTranspose_mul,conjTranspose_conjTranspose] at full
        rw [Matrix.mul_sub,hv,← Matrix.mul_assoc,full,sub_self]
  exact sub_eq_zero.mp (Matrix.conjTranspose_mul_self_eq_zero.mp ss)

theorem recover {W : Fin 3 → Mat d d} {T : Mat d 4} (ht : Tᴴ * T = 1)
    (hw : ∀ s, (W s)ᴴ * W s = 1) (check : passes W T) :
    ∃ c : Fin 3 → ℂ, (∀ s, phase (c s)) ∧ ∀ s, W s * T = c s • (T * rot s) := by
  choose c hc q using (fun s => compressed s (Tᴴ * (W s * T)) (check s))
  refine ⟨c,hc,fun s => ?_⟩
  have norm : (W s * T)ᴴ * (W s * T) = 1 := by
    rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc (W s)ᴴ,hw,Matrix.one_mul,ht]
  have full : (Tᴴ * (W s * T))ᴴ * (Tᴴ * (W s * T)) = 1 := by
    rw [q,conjTranspose_smul,Matrix.smul_mul,Matrix.mul_smul,smul_smul,
      show star (c s) * c s = 1 from hc s,one_smul,unitary_rot]
  have e := no_leak ht norm full
  rw [q,Matrix.mul_smul] at e
  exact e


/-- Words are given in chronological order. -/
def run (W : Fin 3 → Mat d d) : List (Fin 3) → Mat d d
  | [] => 1
  | s :: tail => run W tail * W s

theorem propagate {W : Fin 3 → Mat d d} {T : Mat d 4} {c : Fin 3 → ℂ}
    (hc : ∀ s, phase (c s)) (gate : ∀ s, W s * T = c s • (T * rot s))
    (w : List (Fin 3)) :
    ∃ z : ℂ, ‖z‖ = 1 ∧ run W w * T = z • (T * run rot w) := by
  induction w with
  | nil => exact ⟨1,norm_one,by simp [run]⟩
  | cons s tail ih =>
    obtain ⟨z,nz,eq⟩ := ih
    refine ⟨c s*z,?_,?_⟩
    · rw [norm_mul,nz,(unit_iff _).mp (hc s),mul_one]
    · rw [run,run,Matrix.mul_assoc,gate,Matrix.mul_smul,← Matrix.mul_assoc,eq,
        Matrix.smul_mul,smul_smul,Matrix.mul_assoc]

/-- Send down the first frame's column i, detect in the second frame's column j. -/
def exchange (W : Fin 3 → Mat d d) (T U : Mat d 4) (w : List (Fin 3)) (i j : Fin 4) :=
  ‖(Uᴴ * (run W w * T)) j i‖^2

theorem common {W : Fin 3 → Mat d d} {T U : Mat d 4}
    (thin : d < 8) (ht : Tᴴ * T = 1) (hu : Uᴴ * U = 1) (hw : ∀ s, (W s)ᴴ * W s = 1)
    (private₁ : passes W T) (private₂ : passes W U) :
    (∃ z : ℂ, ‖z‖ = 1 ∧ U = z • T) ∧
    ∀ w i j, exchange W T U w i j = ‖run rot w j i‖^2 := by
  obtain ⟨_,hc,first⟩ := recover ht hw private₁
  obtain ⟨_,hb,second⟩ := recover hu hw private₂
  obtain ⟨_,same⟩ := four_axes thin ht hu hw hc hb first second
  refine ⟨same,fun w i j => ?_⟩
  obtain ⟨z,nz,eq⟩ := same
  obtain ⟨r,nr,word⟩ := propagate hc first w
  rw [exchange,word,eq,conjTranspose_smul,Matrix.smul_mul,Matrix.mul_smul,
    ← Matrix.mul_assoc,ht,Matrix.one_mul,Matrix.smul_apply,Matrix.smul_apply,
    smul_eq_mul,smul_eq_mul,norm_mul,norm_mul,norm_star,nz,nr,one_mul,one_mul]

/-- Letter 1 is indexed by 0 in Lean. Two forward rotations transfer axis
    one to axis two with certainty, using only the two private test tables. -/
theorem first_exchange {W : Fin 3 → Mat d d} {T U : Mat d 4}
    (thin : d < 8) (ht : Tᴴ * T = 1) (hu : Uᴴ * U = 1) (hw : ∀ s, (W s)ᴴ * W s = 1)
    (private₁ : passes W T) (private₂ : passes W U) :
    exchange W T U [0,0] 0 1 = 1 := by
  rw [(common thin ht hu hw private₁ private₂).2]
  have entry : run rot [0,0] 1 0 = 1 := by
    norm_num [run,rot,Matrix.mul_apply,Fin.sum_univ_succ,half]
  rw [entry,norm_one,one_pow]

end
end Join352
#print axioms Join352.real_rot
#print axioms Join352.probe_real
#print axioms Join352.probe_unit
#print axioms Join352.image_real
#print axioms Join352.image_unit
#print axioms Join352.ray
#print axioms Join352.compressed
#print axioms Join352.no_leak
#print axioms Join352.recover
#print axioms Join352.propagate
#print axioms Join352.common
#print axioms Join352.first_exchange
