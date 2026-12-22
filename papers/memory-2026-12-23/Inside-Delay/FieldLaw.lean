import Sector
noncomputable section
open Module Sector
namespace FieldLaw

variable {V ι : Type*} [AddCommGroup V] [Module ℂ V]
variable {S P : Submodule ℂ V} {D X : Op V}

def moments (D X : Op V) : Submodule ℂ V where
  carrier := {v | ∀ n : ℕ, (D^n) (X v) = X ((D^n) v)}
  zero_mem' := by intro n; simp
  add_mem' := by
    intro u v h l n
    simp only [map_add,h n,l n]
  smul_mem' := by
    intro c v h n
    simp only [map_smul,h n]

theorem step : stable (moments D X) D := by
  intro u h n
  have a : D (X u) = X (D u) := by simpa using (h 1)
  have b := h (n+1)
  simpa only [pow_succ,mul_apply_eq_comp,a] using b

theorem allPowers (free : generated S P D) : S ≤ moments D X ↔ acts P D X := by
  constructor
  · intro zero u h
    have e := free.2.2 _ zero step h
    simpa using e 1
  · intro h v hv n
    have aux : ∀ m : ℕ, ∀ u ∈ P, (D^m) (X u) = X ((D^m) u) := by
      intro m
      induction m with
      | zero => intros; simp
      | succ m ih =>
        intro u hu
        rw [pow_succ, mul_apply_eq_comp, h u hu, ih (D u) (free.2.1 u hu),mul_apply_eq_comp]
    exact aux n v (free.1 hv)

def diff (F : ι → Op V) : Set (Op V) := {A | ∃ i j, A = F i - F j}

theorem subtract (L X F : Op V) (P : Submodule ℂ V) :
    acts P (L+F) (X+F) ↔ acts P (L-X) (X+F) := by
  have sub (A B : Op V) : acts P A B ↔ acts P (A-B) B := by
    unfold acts
    simp only [LinearMap.sub_apply,map_sub,sub_left_inj]
  rw [sub (L+F) (X+F), show L+F-(X+F) = L-X by abel]

theorem differences {L X : Op V} {F : ι → Op V} {W : ι → Submodule ℂ V}
    (h : ∀ i, acts (W i) (L-X) (X+F i)) :
    ∀ Y ∈ diff F, acts (⨅ i, W i) (L-X) Y := by
  rintro _ ⟨i,j,rfl⟩ u hu
  have a := h i u (((Submodule.mem_iInf W).mp hu) i)
  have b := h j u (((Submodule.mem_iInf W).mp hu) j)
  rw [show F i - F j = (X+F i)-(X+F j) by abel]
  simp only [LinearMap.sub_apply, map_sub] at *
  rw [a,b]
  abel

/-- Exact agreement at every controlled setting forces agreement on the
    full lab algebra on a single common, invariant support. -/
theorem one (L X : Op V) (A : Subalgebra ℂ (Op V)) (F : ι → Op V)
    (W : ι → Submodule ℂ V)
    (initial : ∀ Y ∈ A, stable S Y)
    (gen : A = Algebra.adjoin ℂ (diff F)) (hx : X ∈ A) (hf : ∀ i, F i ∈ A)
    (free : ∀ i, generated S (W i) (L+F i)) :
    (∀ i, S ≤ moments (L+F i) (X+F i)) ↔
    ∃ P : Submodule ℂ V, (∀ i, W i = P) ∧ stable P L ∧
      ∀ Y ∈ A, stable P Y ∧ acts P (L-X) Y := by
  constructor
  · intro quiet
    let B := ⨅ i, W i
    let C := core A B
    have ins : S ≤ C := by
      intro v hv Y y
      exact (Submodule.mem_iInf W).mpr fun i => (free i).1 (initial Y y v hv)
    have act : ∀ i, acts (W i) (L-X) (X+F i) :=
      fun i => (subtract _ _ _ _).mp ((allPowers (free i)).mp (quiet i))
    have comm : ∀ Y ∈ A, acts C (L-X) Y :=
      fun _ y => extend gen (differences act) y
    have inv : stable C L := by
      intro u hu Y y
      have m := comm Y y u hu
      have e : Y (L u) = (L-X) (Y u) + Y (X u) := by
        rw [m,LinearMap.sub_apply,map_sub]; abel
      rw [e]
      apply (Submodule.mem_iInf W).mpr
      intro i
      have a := (free i).2.1 (Y u) ((Submodule.mem_iInf W).mp (hu Y y) i)
      have b := (Submodule.mem_iInf W).mp (hu ((X+F i)*Y) (A.mul_mem (A.add_mem hx (hf i)) y)) i
      have c := (Submodule.mem_iInf W).mp (hu (Y*X) (A.mul_mem y hx)) i
      have d : (L-X) (Y u) = (L+F i) (Y u) - ((X+F i)*Y) u := by
        simp only [mul_apply_eq_comp,LinearMap.add_apply,LinearMap.sub_apply]; abel
      rw [d]
      exact (W i).add_mem ((W i).sub_mem a b) c
    have eq : ∀ i, W i = C := by
      intro i
      apply le_antisymm
      · apply (free i).2.2 C ins
        exact fun u hu => C.add_mem (inv u hu) (closed hu (hf i))
      · exact le_trans (subset A B) (iInf_le _ i)
    exact ⟨C,eq,inv,fun Y y => ⟨fun _ hu => closed hu y,comm Y y⟩⟩
  · rintro ⟨P,eq,_,h⟩ i
    apply (allPowers (free i)).mpr
    rw [subtract,eq i]
    exact (h _ (A.add_mem hx (hf i))).2

end FieldLaw

#print axioms FieldLaw.step
#print axioms FieldLaw.allPowers
#print axioms FieldLaw.subtract
#print axioms FieldLaw.differences
#print axioms FieldLaw.one
