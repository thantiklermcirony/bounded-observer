import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Algebra.Algebra.Subalgebra.Lattice

/-!
# R349 · Which directions can a shared reference expose?

D is the original accessible algebra. The family v contains a normalized
reference v e and the vectors coupled to that reference, including the tick
translates under study. The added operators are rank-one maps between the
reference and each vector, in both directions. No tensor split is assumed.
-/
namespace Contact349
noncomputable section

variable {E J : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
abbrev Op (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℂ E] := Module.End ℂ E

def outer (x y : E) : Op E := (innerₛₗ ℂ y).smulRight x

theorem act (x y z : E) : outer x y z = inner ℂ y z • x := rfl

def reached (D : Subalgebra ℂ (Op E)) (v : J → E) : Submodule ℂ E :=
  Submodule.span ℂ {x | ∃ A ∈ D, ∃ j, A (v j) = x}

def combined (D : Subalgebra ℂ (Op E)) (v : J → E) (e : J) : Subalgebra ℂ (Op E) :=
  Algebra.adjoin ℂ {A | A ∈ D ∨ ∃ j, A = outer (v j) (v e) ∨ A = outer (v e) (v j)}

/-- Closure of the baseline algebra under Hilbert-space adjoints. -/
def hasAdjoints (D : Subalgebra ℂ (Op E)) : Prop :=
  ∀ A ∈ D, ∃ B ∈ D, ∀ x y, inner ℂ (A x) y = inner ℂ x (B y)

variable {D : Subalgebra ℂ (Op E)} {v : J → E} {e : J}

theorem seed (D : Subalgebra ℂ (Op E)) (v : J → E) (j : J) :
    v j ∈ reached D v :=
  Submodule.subset_span ⟨1,D.one_mem,j,rfl⟩

theorem preserved {M : Op E} (hm : M ∈ D) {x : E} (hx : x ∈ reached D v) :
    M x ∈ reached D v := by
  unfold reached at hx
  induction hx using Submodule.span_induction with
  | mem x h =>
    obtain ⟨A,hA,j,rfl⟩ := h
    exact Submodule.subset_span ⟨M*A,D.mul_mem hm hA,j,rfl⟩
  | zero => rw [map_zero]; exact (reached D v).zero_mem
  | add x y _ _ ix iy => rw [map_add]; exact (reached D v).add_mem ix iy
  | smul a x _ ix => rw [map_smul]; exact (reached D v).smul_mem a ix

theorem invariant {M : Op E} (hm : M ∈ combined D v e) :
    ∀ x ∈ reached D v, M x ∈ reached D v := by
  unfold combined at hm
  induction hm using Algebra.adjoin_induction with
  | mem M h =>
    rcases h with h|⟨j,rfl|rfl⟩
    · exact fun _ hx => preserved h hx
    · exact fun x _ => (reached D v).smul_mem _ (seed D v j)
    · exact fun x _ => (reached D v).smul_mem _ (seed D v e)
  | algebraMap a =>
    intro x hx
    rw [Algebra.algebraMap_eq_smul_one,LinearMap.smul_apply,one_apply_eq_self]
    exact (reached D v).smul_mem a hx
  | add A B _ _ ia ib => exact fun x hx => (reached D v).add_mem (ia x hx) (ib x hx)
  | mul A B _ _ ia ib => exact fun x hx => ia _ (ib x hx)

theorem baseline {M : Op E} (hm : M ∈ D) (v : J → E) (e : J) :
    M ∈ combined D v e := Algebra.subset_adjoin (Or.inl hm)

theorem column (e : J) {x : E} (hx : x ∈ reached D v) :
    outer x (v e) ∈ combined D v e := by
  unfold reached at hx
  induction hx using Submodule.span_induction with
  | mem x h =>
    obtain ⟨A,hA,j,rfl⟩ := h
    have eq : outer (A (v j)) (v e) = A * outer (v j) (v e) := by
      ext z
      rw [act,mul_apply_eq_comp,act,map_smul]
    rw [eq]
    exact (combined D v e).mul_mem (baseline hA v e)
      (Algebra.subset_adjoin (Or.inr ⟨j,Or.inl rfl⟩))
  | zero =>
    have eq : outer 0 (v e) = 0 := by ext z; simp [act]
    rw [eq]; exact (combined D v e).zero_mem
  | add x y _ _ ix iy =>
    have eq : outer (x+y) (v e) = outer x (v e) + outer y (v e) := by
      ext z; simp [act,smul_add]
    rw [eq]; exact (combined D v e).add_mem ix iy
  | smul a x _ ix =>
    have eq : outer (a • x) (v e) = a • outer x (v e) := by
      ext z; rw [act,LinearMap.smul_apply,act,smul_comm]
    rw [eq]; exact (combined D v e).smul_mem ix a

theorem row (hD : hasAdjoints D) (e : J) {x : E} (hx : x ∈ reached D v) :
    outer (v e) x ∈ combined D v e := by
  unfold reached at hx
  induction hx using Submodule.span_induction with
  | mem x h =>
    obtain ⟨A,hA,j,rfl⟩ := h
    obtain ⟨B,hB,ad⟩ := hD A hA
    have eq : outer (v e) (A (v j)) = outer (v e) (v j) * B := by
      ext z
      rw [act,mul_apply_eq_comp,act,ad]
    rw [eq]
    exact (combined D v e).mul_mem
      (Algebra.subset_adjoin (Or.inr ⟨j,Or.inr rfl⟩)) (baseline hB v e)
  | zero =>
    have eq : outer (v e) 0 = 0 := by ext z; simp [act]
    rw [eq]; exact (combined D v e).zero_mem
  | add x y _ _ ix iy =>
    have eq : outer (v e) (x+y) = outer (v e) x + outer (v e) y := by
      ext z; simp [act,inner_add_left,add_smul]
    rw [eq]; exact (combined D v e).add_mem ix iy
  | smul a x _ ix =>
    have eq : outer (v e) (a • x) = star a • outer (v e) x := by
      ext z; simp [act,inner_smul_left,mul_smul]
    rw [eq]; exact (combined D v e).smul_mem ix (star a)

theorem all_pairs (hD : hasAdjoints D) (he : inner ℂ (v e) (v e) = 1)
    {x y : E} (hx : x ∈ reached D v) (hy : y ∈ reached D v) :
    outer x y ∈ combined D v e := by
  have eq : outer x y = outer x (v e) * outer (v e) y := by
    ext z; rw [mul_apply_eq_comp,act,act,act,inner_smul_right,he,mul_one]
  rw [eq]
  exact (combined D v e).mul_mem (column e hx) (row hD e hy)

theorem full_iff [FiniteDimensional ℂ E] (hD : hasAdjoints D)
    (he : inner ℂ (v e) (v e) = 1) :
    combined D v e = ⊤ ↔ reached D v = ⊤ := by
  constructor
  · intro h
    apply top_unique
    intro x _
    have a : outer x (v e) ∈ combined D v e := by rw [h]; trivial
    have b := invariant a (v e) (seed D v e)
    rwa [act,he,one_smul] at b
  · intro h
    apply top_unique
    intro A _
    let b := stdOrthonormalBasis ℂ E
    have eq : A = ∑ i, outer (A (b i)) (b i) := by
      ext x
      rw [LinearMap.sum_apply]
      calc
        A x = A (∑ i, inner ℂ (b i) x • b i) := by rw [b.sum_repr']
        _ = _ := by simp only [map_sum,map_smul,act]
    rw [eq]
    exact (combined D v e).sum_mem fun i _ =>
      all_pairs hD he (by rw [h]; trivial) (by rw [h]; trivial)

def commutes (D : Subalgebra ℂ (Op E)) (W : Op E) : Prop :=
  ∀ A ∈ D, ∀ y, W (A y) = A (W y)

/-- The perturbation W − c I vanishes on the reached space and
has range orthogonal to it. -/
def invisible (D : Subalgebra ℂ (Op E)) (v : J → E) (W : Op E) (c : ℂ) : Prop :=
  ∀ x ∈ reached D v, W x = c • x ∧ ∀ y, inner ℂ x (W y) = c * inner ℂ x y

theorem residual (hD : hasAdjoints D) (he : inner ℂ (v e) (v e) = 1)
    {W : Op E} (hw : commutes (combined D v e) W) :
    invisible D v W (inner ℂ (v e) (W (v e))) := by
  have action (x : E) (hx : x ∈ reached D v) :
      W x = inner ℂ (v e) (W (v e)) • x := by
    have a := hw _ (column e hx) (v e)
    rwa [act,act,he,one_smul] at a
  intro x hx
  refine ⟨action x hx,?_⟩
  intro y
  have h := hw _ (row hD e hx) y
  rw [act,act,map_smul,action _ (seed D v e)] at h
  have q := congrArg (fun t => inner ℂ (v e) t) h
  simp only [inner_smul_right,he,mul_one] at q
  rw [← q,mul_comm]

theorem commutant_iff (hD : hasAdjoints D) (he : inner ℂ (v e) (v e) = 1)
    (W : Op E) :
    commutes (combined D v e) W ↔ commutes D W ∧ ∃ c, invisible D v W c := by
  constructor
  · intro hw
    exact ⟨fun A hA => hw A (baseline hA v e), _, residual hD he hw⟩
  · rintro ⟨base,c,hc⟩ A hA
    unfold combined at hA
    have o (i j : J) (x : E) : W (outer (v i) (v j) x) = outer (v i) (v j) (W x) := by
      rw [act,act,map_smul,(hc _ (seed D v i)).1,(hc _ (seed D v j)).2,
          mul_smul,smul_comm]
    induction hA using Algebra.adjoin_induction with
    | mem A h =>
      rcases h with h|⟨j,rfl|rfl⟩
      · exact base A h
      · exact o j e
      · exact o e j
    | algebraMap a =>
      intro x
      rw [Algebra.algebraMap_eq_smul_one,LinearMap.smul_apply,one_apply_eq_self,
          map_smul,LinearMap.smul_apply,one_apply_eq_self]
    | add A B _ _ ia ib =>
      intro x
      rw [LinearMap.add_apply,map_add,ia,ib,LinearMap.add_apply]
    | mul A B _ _ ia ib =>
      intro x
      rw [mul_apply_eq_comp,ia,ib,mul_apply_eq_comp]

def sameShift (D : Subalgebra ℂ (Op E)) (U V : E ≃ₗ[ℂ] E) : Prop :=
  ∀ A ∈ D, ∀ x, U.symm (A (U x)) = V.symm (A (V x))

def ratio (U V : E ≃ₗ[ℂ] E) : Op E :=
  (U.symm.trans V).toLinearMap

theorem relative_commutant (D : Subalgebra ℂ (Op E)) (U V : E ≃ₗ[ℂ] E) :
    sameShift D U V ↔ commutes D (ratio U V) := by
  constructor
  · intro h A ha y
    change V (U.symm (A y)) = A (V (U.symm y))
    have a := congrArg V (h A ha (U.symm y))
    rwa [U.apply_symm_apply,V.apply_symm_apply] at a
  · intro h A ha y
    have a := h A ha (U y)
    change V (U.symm (A (U y))) = A (V (U.symm (U y))) at a
    apply V.injective
    rw [V.apply_symm_apply,a,U.symm_apply_apply]

theorem relative_iff (hD : hasAdjoints D) (he : inner ℂ (v e) (v e) = 1)
    (U V : E ≃ₗ[ℂ] E) :
    sameShift (combined D v e) U V ↔
      sameShift D U V ∧ ∃ c, invisible D v (ratio U V) c := by
  rw [relative_commutant,relative_commutant,commutant_iff hD he]

theorem unique_to_scalar (hD : hasAdjoints D) (he : inner ℂ (v e) (v e) = 1)
    (full : reached D v = ⊤) (U V : E ≃ₗ[ℂ] E) :
    sameShift (combined D v e) U V ↔ ∃ c : ℂ, ∀ x, V x = c • U x := by
  constructor
  · intro h
    obtain ⟨_,c,hc⟩ := (relative_iff hD he U V).mp h
    refine ⟨c,fun x => ?_⟩
    have eq := (hc (U x) (by rw [full]; trivial)).1
    change V (U.symm (U x)) = c • U x at eq
    rwa [U.symm_apply_apply] at eq
  · rintro ⟨c,hc⟩ A _ x
    apply V.injective
    rw [V.apply_symm_apply,hc,U.apply_symm_apply,hc,map_smul]

theorem common_phase (hD : hasAdjoints D) (he : inner ℂ (v e) (v e) = 1)
    (full : reached D v = ⊤) (U V : E ≃ₗ[ℂ] E)
    (unitU : ∀ x, inner ℂ (U x) (U x) = inner ℂ x x)
    (unitV : ∀ x, inner ℂ (V x) (V x) = inner ℂ x x)
    (same : sameShift (combined D v e) U V) :
    ∃ c : ℂ, star c * c = 1 ∧ ∀ x, V x = c • U x := by
  obtain ⟨c,hc⟩ := (unique_to_scalar hD he full U V).mp same
  refine ⟨c,?_,hc⟩
  have z := unitV (v e)
  rw [hc,inner_smul_left,inner_smul_right,unitU,he,mul_one] at z
  exact z

/-- A reversible exchange of r and x when they are orthogonal unit vectors.
The expression equals the identity for x = r. -/
def exchange (r x : E) : Op E := 1 - outer (x-r) (x-r)

def paired (r x : E) : Prop := x = r ∨ (inner ℂ x x = 1 ∧ inner ℂ x r = 0)

theorem exchange_adjoint (r x a b : E) :
    inner ℂ (exchange r x a) b = inner ℂ a (exchange r x b) := by
  rw [exchange,LinearMap.sub_apply,LinearMap.sub_apply,one_apply_eq_self,
      one_apply_eq_self,act,act,inner_sub_left,inner_sub_right,
      inner_smul_left,inner_smul_right]
  rw [inner_conj_symm,mul_comm]

theorem exchange_reference {r x : E} (hr : inner ℂ r r = 1) (hx : paired r x) :
    exchange r x r = x := by
  rw [exchange,LinearMap.sub_apply,one_apply_eq_self,act]
  rcases hx with rfl | ⟨_,hz⟩
  · simp
  · rw [inner_sub_left,hz,hr,zero_sub,neg_smul,one_smul,sub_neg_eq_add,add_sub_cancel]

theorem exchange_square {r x : E} (hr : inner ℂ r r = 1) (hx : paired r x) :
    exchange r x * exchange r x = 1 := by
  ext y
  rw [mul_apply_eq_comp,exchange]
  rcases hx with rfl | ⟨hn,hz⟩
  · simp [act]
  have h' : inner ℂ r x = 0 := inner_eq_zero_symm.mp hz
  have sq : inner ℂ (x-r) (x-r) = 1+1 := by
    rw [inner_sub_left,inner_sub_right,inner_sub_right,hn,hz,h',hr]
    simp
  simp only [LinearMap.sub_apply,one_apply_eq_self,act]
  rw [inner_sub_right,inner_smul_right,sq,mul_add,mul_one,← sub_sub,
      sub_self,zero_sub,neg_smul,sub_neg_eq_add,sub_add_cancel]


/-- A reversible phase flip exposes the reference projector by taking
the linear span with identity. -/
def phaseFlip (r : E) : Op E := 1 - (2 : ℂ) • outer r r

theorem flip_adjoint (r a b : E) :
    inner ℂ (phaseFlip r a) b = inner ℂ a (phaseFlip r b) := by
  rw [phaseFlip,LinearMap.sub_apply,LinearMap.sub_apply,one_apply_eq_self,
      one_apply_eq_self,LinearMap.smul_apply,LinearMap.smul_apply,act,act,inner_sub_left,
      inner_sub_right,inner_smul_left,inner_smul_right,inner_smul_left,
      inner_smul_right,inner_conj_symm,mul_comm (inner ℂ a r)]
  rw [show (starRingEnd ℂ) 2 = 2 by rw [← one_add_one_eq_two,map_add,map_one]]

theorem flip_square {r : E} (hr : inner ℂ r r = 1) :
    phaseFlip r * phaseFlip r = 1 := by
  ext x
  rw [mul_apply_eq_comp,phaseFlip]
  simp only [LinearMap.sub_apply,LinearMap.smul_apply,one_apply_eq_self,act]
  rw [inner_sub_right,inner_smul_right,inner_smul_right,hr,mul_one,two_mul,
      ← sub_sub,sub_self,zero_sub,neg_smul,smul_neg,sub_neg_eq_add,sub_add_cancel]

theorem phase_mem_iff (S : Subalgebra ℂ (Op E)) (r : E) :
    phaseFlip r ∈ S ↔ outer r r ∈ S := by
  constructor
  · intro h
    have t : (2 : ℂ) • outer r r ∈ S := by
      simpa only [phaseFlip,sub_sub_cancel] using S.sub_mem S.one_mem h
    have nz : (2 : ℂ) ≠ 0 := by norm_num
    simpa only [inv_smul_smul₀ nz] using S.smul_mem t (2 : ℂ)⁻¹
  · intro h
    exact S.sub_mem S.one_mem (S.smul_mem h 2)

def swaps (D : Subalgebra ℂ (Op E)) (v : J → E) (e : J) : Subalgebra ℂ (Op E) :=
  Algebra.adjoin ℂ {A | A ∈ D ∨ A = phaseFlip (v e) ∨ ∃ j, A = exchange (v e) (v j)}

theorem swaps_eq (hD : hasAdjoints D) (he : inner ℂ (v e) (v e) = 1)
    (hp : ∀ j, paired (v e) (v j)) :
    swaps D v e = combined D v e := by
  apply le_antisymm
  · apply Algebra.adjoin_le
    intro A h
    rcases h with a|rfl|⟨j,rfl⟩
    · exact baseline a v e
    · exact (phase_mem_iff _ _).mpr (column e (seed D v e))
    · have hq := (reached D v).sub_mem (seed D v j) (seed D v e)
      exact (combined D v e).sub_mem (combined D v e).one_mem (all_pairs hD he hq hq)
  · have p : outer (v e) (v e) ∈ swaps D v e :=
      (phase_mem_iff _ _).mp (Algebra.subset_adjoin (Or.inr (Or.inl rfl)))
    have s (j : J) : exchange (v e) (v j) ∈ swaps D v e :=
      Algebra.subset_adjoin (Or.inr (Or.inr ⟨j,rfl⟩))
    apply Algebra.adjoin_le
    intro A h
    rcases h with a | ⟨j,rfl|rfl⟩
    · exact Algebra.subset_adjoin (Or.inl a)
    · have q : outer (v j) (v e) = exchange (v e) (v j) * outer (v e) (v e) := by
        ext x
        rw [mul_apply_eq_comp,act,act,map_smul,exchange_reference he (hp j)]
      rw [q]
      exact (swaps D v e).mul_mem (s j) p
    · have q : outer (v e) (v j) = outer (v e) (v e) * exchange (v e) (v j) := by
        ext x
        rw [mul_apply_eq_comp,act,act,← exchange_adjoint,exchange_reference he (hp j)]
      rw [q]
      exact (swaps D v e).mul_mem p (s j)

end
end Contact349
#print axioms Contact349.act
#print axioms Contact349.seed
#print axioms Contact349.preserved
#print axioms Contact349.invariant
#print axioms Contact349.baseline
#print axioms Contact349.column
#print axioms Contact349.row
#print axioms Contact349.all_pairs
#print axioms Contact349.full_iff
#print axioms Contact349.residual
#print axioms Contact349.commutant_iff
#print axioms Contact349.relative_commutant
#print axioms Contact349.relative_iff
#print axioms Contact349.unique_to_scalar
#print axioms Contact349.common_phase
#print axioms Contact349.exchange_adjoint
#print axioms Contact349.exchange_reference
#print axioms Contact349.exchange_square
#print axioms Contact349.flip_adjoint
#print axioms Contact349.flip_square
#print axioms Contact349.phase_mem_iff
#print axioms Contact349.swaps_eq

