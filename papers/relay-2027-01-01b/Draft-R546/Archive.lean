import InsideKernel.Law

namespace Inside546

open InsideKernel.Reconstruction

noncomputable section
variable {M : Type*} [Monoid M] [StarMul M] {k : ℕ}

def E (W : M → ℂ) {k : ℕ} (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M) : ℂ :=
  side W (τ * σ⁻¹) fun t => star (a (σ⁻¹ t)) * b (σ⁻¹ t)

def fixPerm (σ : Equiv.Perm (Fin k)) : Equiv.Perm (Fin (k+1)) :=
  Equiv.Perm.decomposeFin.symm (0, σ)

def markPerm (u : Bool) (σ : Equiv.Perm (Fin k)) : Equiv.Perm (Fin (k+2)) :=
  if u then Equiv.Perm.decomposeFin.symm (((fixPerm σ) 0).succ, fixPerm σ)
  else fixPerm (fixPerm σ)

def markPath (a : Fin k → M) : Fin (k+2) → M :=
  Fin.cons 1 (Fin.cons 1 a)

theorem fix_zero (σ : Equiv.Perm (Fin k)) : fixPerm σ 0 = 0 :=
  Equiv.Perm.decomposeFin_symm_apply_zero _ _

theorem fix_succ (σ : Equiv.Perm (Fin k)) (i : Fin k) :
    fixPerm σ i.succ = (σ i).succ := by
  rw [fixPerm, Equiv.Perm.decomposeFin_symm_apply_succ, Equiv.swap_self, Equiv.refl_apply]

theorem perm_back (σ : Equiv.Perm (Fin k)) (i : Fin k) : σ⁻¹ (σ i) = i :=
  σ.symm_apply_apply i

theorem fix_rel (σ τ : Equiv.Perm (Fin k)) :
    fixPerm τ * (fixPerm σ)⁻¹ = fixPerm (τ * σ⁻¹) := by
  rw [mul_inv_eq_iff_eq_mul]
  ext i
  rw [Equiv.Perm.mul_apply]
  refine Fin.cases ?_ (fun t => ?_) i
  · rw [fix_zero, fix_zero, fix_zero]
  · rw [fix_succ, fix_succ, fix_succ, Equiv.Perm.mul_apply, perm_back]

theorem E_fix (W : M → ℂ) (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M) (x y : M) :
    E W (fixPerm σ) (fixPerm τ) (Fin.cons x a) (Fin.cons y b) =
      W (star x * y) * E W σ τ a b := by
  have h : (fun t => star ((Fin.cons x a : Fin (k+1) → M) ((fixPerm σ)⁻¹ t)) *
          (Fin.cons y b : Fin (k+1) → M) ((fixPerm σ)⁻¹ t)) =
      (Fin.cons (star x * y) (fun t => star (a (σ⁻¹ t)) * b (σ⁻¹ t)) : Fin (k+1) → M) := by
    funext i
    obtain ⟨i, rfl⟩ := (fixPerm σ).surjective i
    simp only [perm_back]
    refine Fin.cases ?_ (fun t => ?_) i
    · simp only [fix_zero, Fin.cons_zero]
    · simp only [fix_succ, Fin.cons_succ, perm_back]
  unfold E
  rw [fix_rel, h, fixPerm, side_stay, Fin.cons_zero, Fin.tail_cons]

theorem mark_zero (u : Bool) (σ : Equiv.Perm (Fin k)) :
    markPerm u σ 0 = if u then (0 : Fin (k+1)).succ else 0 := by
  cases u <;> simp [markPerm, fix_zero]

theorem mark_one (u : Bool) (σ : Equiv.Perm (Fin k)) :
    markPerm u σ (0 : Fin (k+1)).succ = if u then 0 else (0 : Fin (k+1)).succ := by
  cases u
  · change fixPerm (fixPerm σ) (0 : Fin (k+1)).succ = (0 : Fin (k+1)).succ
    rw [fix_succ, fix_zero]
  · change Equiv.Perm.decomposeFin.symm (((fixPerm σ) 0).succ, fixPerm σ)
        (0 : Fin (k+1)).succ = 0
    rw [Equiv.Perm.decomposeFin_symm_apply_succ, Equiv.swap_apply_right]

theorem mark_succ (u : Bool) (σ : Equiv.Perm (Fin k)) (i : Fin k) :
    markPerm u σ i.succ.succ = (σ i).succ.succ := by
  cases u
  · rw [show markPerm false σ = fixPerm (fixPerm σ) from rfl, fix_succ, fix_succ]
  · change Equiv.Perm.decomposeFin.symm (((fixPerm σ) 0).succ, fixPerm σ) _ = _
    rw [Equiv.Perm.decomposeFin_symm_apply_succ, fix_succ, fix_zero,
      Equiv.swap_apply_of_ne_of_ne (Fin.succ_ne_zero _)
        (fun h => Fin.succ_ne_zero _ (Fin.succ_injective _ h))]

theorem mark_rel (σ τ : Equiv.Perm (Fin k)) (u v : Bool) :
    markPerm v τ * (markPerm u σ)⁻¹ =
      markPerm (if u = v then false else true) (τ * σ⁻¹) := by
  rw [mul_inv_eq_iff_eq_mul]
  ext i
  rw [Equiv.Perm.mul_apply]
  refine Fin.cases ?_ (fun j => ?_) i
  · cases u <;> cases v <;>
      simp only [mark_zero, mark_one, Bool.false_eq_true, Bool.true_eq_false, ite_false, ite_true]
  · refine Fin.cases ?_ (fun t => ?_) j
    · cases u <;> cases v <;>
        simp only [mark_zero, mark_one, Bool.false_eq_true, Bool.true_eq_false, ite_false, ite_true]
    · rw [mark_succ, mark_succ, mark_succ, Equiv.Perm.mul_apply, perm_back]

omit [StarMul M] in
theorem side_mark (W : M → ℂ) (σ : Equiv.Perm (Fin k)) (a : Fin k → M) (u : Bool) :
    side W (markPerm u σ) (markPath a) =
      (if u then W 1 else W 1 ^ 2) * side W σ a := by
  cases u
  · change side W (fixPerm (fixPerm σ)) (markPath a) = W 1 ^ 2 * side W σ a
    unfold fixPerm markPath
    rw [side_stay, Fin.cons_zero, Fin.tail_cons, side_stay, Fin.cons_zero, Fin.tail_cons,
      pow_two, mul_assoc]
  · change side W (Equiv.Perm.decomposeFin.symm (((fixPerm σ) 0).succ, fixPerm σ))
        (markPath a) = W 1 * side W σ a
    have hz : markPath a 0 = 1 := Fin.cons_zero ..
    rw [side_join, hz, mul_one, Function.update_eq_self, markPath, Fin.tail_cons,
      fixPerm, side_stay, Fin.cons_zero, Fin.tail_cons]

theorem E_mark (W : M → ℂ) (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M) (u v : Bool) :
    E W (markPerm u σ) (markPerm v τ) (markPath a) (markPath b) =
      (if u = v then W 1 ^ 2 else W 1) * E W σ τ a b := by
  have h : (fun t => star (markPath a ((markPerm u σ)⁻¹ t)) *
          markPath b ((markPerm u σ)⁻¹ t)) =
      markPath (fun t => star (a (σ⁻¹ t)) * b (σ⁻¹ t)) := by
    funext i
    obtain ⟨i, rfl⟩ := (markPerm u σ).surjective i
    simp only [perm_back]
    refine Fin.cases ?_ (fun j => ?_) i
    · cases u <;> simp [markPath, mark_zero]
    · refine Fin.cases ?_ (fun t => ?_) j
      · rw [mark_one]
        cases u <;> simp [markPath]
      · simp only [mark_succ, markPath, Fin.cons_succ, perm_back]
  unfold E
  rw [mark_rel, h, side_mark]
  by_cases huv : u = v <;> simp [huv]

open scoped ComplexOrder
open Finset
set_option maxHeartbeats 2400000
set_option maxRecDepth 4500

def Balanced (W : M → ℂ) : Prop :=
  ∀ (k m : ℕ) (σ : Fin m → Equiv.Perm (Fin k)) (a : Fin m → Fin k → M) (c : Fin m → ℂ),
    (∑ i, c i) = 0 → 0 ≤ ∑ i, ∑ j, star (c i) * c j * E W (σ i) (σ j) (a i) (a j)

variable {W : M → ℂ}

theorem listed (H : Balanced W) (k : ℕ) {ι : Type} [Fintype ι]
    (σ : ι → Equiv.Perm (Fin k)) (a : ι → Fin k → M) (c : ι → ℂ)
    (sum0 : (∑ i, c i) = 0) :
    0 ≤ ∑ i, ∑ j, star (c i) * c j * E W (σ i) (σ j) (a i) (a j) := by
  let e := Fintype.equivFin ι
  have sh : (∑ i, c (e.symm i)) = 0 := (e.symm.sum_comp c).trans sum0
  have h := H k (Fintype.card ι) (fun i => σ (e.symm i)) (fun i => a (e.symm i))
    (fun i => c (e.symm i)) sh
  convert h using 1
  rw [← e.symm.sum_comp]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← e.symm.sum_comp (fun j => star (c (e.symm i)) * c j *
    E W (σ (e.symm i)) (σ j) (a (e.symm i)) (a j))]

def delta (F : Bool → Bool → ℂ) : ℂ :=
  F false false - F false true - F true false + F true true

def Liftable (W : M → ℂ) (F : Bool → Bool → ℂ) : Prop :=
  ∀ k : ℕ, ∃ (n : ℕ) (s : Bool → Equiv.Perm (Fin k) → Equiv.Perm (Fin n))
    (p : Bool → (Fin k → M) → Fin n → M), ∀ i j σ τ a b,
    E W (s i σ) (s j τ) (p i a) (p j b) = F i j * E W σ τ a b

theorem weighted (H : Balanced W) {F : Bool → Bool → ℂ} (L : Liftable W F)
    (k m : ℕ) (σ : Fin m → Equiv.Perm (Fin k)) (a : Fin m → Fin k → M) (c : Fin m → ℂ) :
    0 ≤ delta F * ∑ i, ∑ j, star (c i) * c j * E W (σ i) (σ j) (a i) (a j) := by
  obtain ⟨n,s,p,h⟩ := L k
  have t := listed H n (ι := Fin m × Bool) (fun z => s z.2 (σ z.1))
    (fun z => p z.2 (a z.1)) (fun z => if z.2 then -c z.1 else c z.1)
    (by simp [Fintype.sum_prod_type])
  simp only [Fintype.sum_prod_type, Fintype.sum_bool, h, ite_true, Bool.false_eq_true, ite_false,
    star_neg] at t
  convert t using 1
  simp only [mul_sum, ← sum_add_distrib]
  refine sum_congr rfl fun i _ => sum_congr rfl fun j _ => ?_
  unfold delta
  ring

theorem marker_nonneg (H : Balanced W) {F : Bool → Bool → ℂ} (L : Liftable W F) :
    0 ≤ delta F := by
  have t := weighted H L 0 1 (fun _ => 1) (fun _ _ => 1) (fun _ => 1)
  simpa [E, side] using t

theorem via_marker (H : Balanced W) {F : Bool → Bool → ℂ} (L : Liftable W F)
    (d : delta F ≠ 0) : Law W := by
  intro k m σ a c
  have m1 := marker_nonneg H L
  have t := weighted H L k m σ a c
  have h := mul_nonneg (inv_nonneg.mpr m1) t
  rw [inv_mul_cancel_left₀ d] at h
  exact h

def tag (W : M → ℂ) (x : Bool → M) (i j : Bool) := W (star (x i) * x j)

theorem single_tag (W : M → ℂ) (x : Bool → M) : Liftable W (tag W x) := by
  intro k
  exact ⟨k+1,fun _ => fixPerm,fun i a => Fin.cons (x i) a,
    fun i j σ τ a b => E_fix W σ τ a b (x i) (x j)⟩

theorem double_tag (W : M → ℂ) (x y : Bool → M) :
    Liftable W (fun i j => tag W x i j * tag W y i j) := by
  intro k
  refine ⟨k+2,fun _ σ => fixPerm (fixPerm σ),
    fun i a => Fin.cons (x i) (Fin.cons (y i) a), ?_⟩
  intro i j σ τ a b
  rw [E_fix, E_fix, mul_assoc]
  rfl

theorem stay_tag (W : M → ℂ) :
    Liftable W (fun i j => if i=j then W 1 ^ 2 else W 1) := by
  intro k
  exact ⟨k+2,markPerm,fun _ => markPath,fun i j σ τ a b => E_mark W σ τ a b i j⟩

theorem constant_legal (W : M → ℂ) (n : ℕ) (h : ∀ x, W x = n) : Law W := by
  apply (one_law_iff_quantum W).mpr
  refine ⟨n,⟨1,fun g => ?_⟩,fun g => ?_⟩
  · simp
  · simp [h]

theorem scalar_silence (t x y z w : ℂ) (a : t-x-y+z=0) (b : t-y-x+w=0)
    (c : t*t-x*x-y*y+z*z=0) (d : t*t-x*y-y*x+z*w=0) : x=t := by
  have h : (x-y)^2=0 := by
    linear_combination -c + d + z * a - z * b
  have eq := sub_eq_zero.mp (sq_eq_zero_iff.mp h)
  subst y
  have h' : (x-t)^2=0 := by
    linear_combination c/2 - (z+2*x-t)/2 * a
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp h')

theorem balanced_law (H : Balanced W) : Law W := by
  by_contra bad
  have silent : ∀ F, Liftable W F → delta F = 0 := by
    intro F L
    by_contra ne
    exact bad (via_marker H L ne)
  have same : ∀ g, W g = W 1 := by
    intro g
    let x : Bool → M := fun b => if b then g else 1
    let y : Bool → M := fun b => if b then star g else 1
    have h1 := silent _ (single_tag W x)
    have h2 := silent _ (single_tag W y)
    have h3 := silent _ (double_tag W x x)
    have h4 := silent _ (double_tag W x y)
    simp [delta,tag,x,y] at h1 h2 h3 h4
    exact scalar_silence (W 1) (W g) (W (star g)) (W (star g*g)) (W (g*star g)) h1 h2 h3 h4
  have h := silent _ (stay_tag W)
  simp [delta] at h
  have q : W 1 * (W 1 - 1) = 0 := by linear_combination h/2
  rcases mul_eq_zero.mp q with l|r
  · apply bad
    exact constant_legal W 0 (fun g => by rw [same g, l, Nat.cast_zero])
  · apply bad
    exact constant_legal W 1 (fun g => by rw [same g, sub_eq_zero.mp r, Nat.cast_one])

theorem balanced_iff_quantum (W : M → ℂ) : Balanced W ↔
    ∃ (n : ℕ) (Q : QuantumWeb M n), ∀ g, (Q.act g).trace = W g := by
  rw [← one_law_iff_quantum W]
  exact ⟨balanced_law,fun h k m σ a c _ => h k m σ a c⟩

end
end Inside546

#print axioms Inside546.fix_zero
#print axioms Inside546.fix_succ
#print axioms Inside546.perm_back
#print axioms Inside546.fix_rel
#print axioms Inside546.E_fix
#print axioms Inside546.mark_zero
#print axioms Inside546.mark_one
#print axioms Inside546.mark_succ
#print axioms Inside546.mark_rel
#print axioms Inside546.side_mark
#print axioms Inside546.E_mark
#print axioms Inside546.listed
#print axioms Inside546.weighted
#print axioms Inside546.marker_nonneg
#print axioms Inside546.via_marker
#print axioms Inside546.single_tag
#print axioms Inside546.double_tag
#print axioms Inside546.stay_tag
#print axioms Inside546.constant_legal
#print axioms Inside546.scalar_silence
#print axioms Inside546.balanced_law
#print axioms Inside546.balanced_iff_quantum
