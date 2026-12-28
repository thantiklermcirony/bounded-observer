import InsideKernel.Law
import Stop
import Mathlib.Analysis.InnerProductSpace.PiL2

/-!
R348. The stopping condition and the predicted answers use only the original
complex returns, a clock path and a family of labelled operations. No signal
tensor factor is an input. Lists are latest first.
-/
namespace Return348
noncomputable section
open Matrix InsideKernel.Reconstruction

variable {σ : Type*}
section Observation

def col (G : List σ → List σ → ℂ) (k : ℕ) (w : List σ) :
    {l : List σ // l.length = k} → ℂ := fun l => G l.val w

/-- Columns padded with a final chronological idle span the complete table. -/
def ready (G : List σ → List σ → ℂ) (e : σ) (n : ℕ) : Prop :=
  ∀ w : List σ, w.length = n+1 →
    col G (n+1) w ∈ Submodule.span ℂ
      {x | ∃ v : List σ, v.length = n ∧ col G (n+1) (e :: v) = x}

open Stop347
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
  (V : σ → E →ₗ[ℂ] E) (v : E)

def readout (k : ℕ) : E →ₗ[ℂ] ({l : List σ // l.length = k} → ℂ) where
  toFun x l := inner ℂ (word V v l.val) x
  map_add' x y := by ext l : 1; exact inner_add_right _ _ _
  map_smul' c x := by ext l : 1; exact inner_smul_right _ _ _

theorem separate {k : ℕ} {x y : E}
    (hx : x ∈ reach V v k) (hy : y ∈ reach V v k)
    (eq : readout V v k x = readout V v k y) : x = y := by
  have hz : ∀ z ∈ reach V v k, inner ℂ z (x-y) = 0 := by
    intro z h
    unfold reach at h
    induction h using Submodule.span_induction with
    | mem z h =>
        obtain ⟨l, hl, rfl⟩ := h
        rw [inner_sub_right]
        exact sub_eq_zero.mpr (congrFun eq ⟨l,hl⟩)
    | zero => simp
    | add a b _ _ ha hb => rw [inner_add_left,ha,hb,add_zero]
    | smul a b _ hb => rw [inner_smul_left,hb,mul_zero]
  have h := hz (x-y) ((reach V v k).sub_mem hx hy)
  exact sub_eq_zero.mp (inner_self_eq_zero.mp h)

theorem measured_plateau {G : List σ → List σ → ℂ} {e : σ} {n : ℕ}
    (idle : V e v = v)
    (obs : ∀ l w, inner ℂ (word V v l) (word V v w) = G l w)
    (yes : ready G e n) :
    reach V v n = reach V v (n+1) := by
  have inc := nested V v idle (Nat.le_succ n)
  refine le_antisymm inc (Submodule.span_le.mpr ?_)
  rintro _ ⟨w,hw,rfl⟩
  have idcol (a : List σ) :
      col G (n+1) a = readout V v (n+1) (word V v a) := by
    funext l
    exact (obs l.val a).symm
  have result : col G (n+1) w ∈ (reach V v n).map (readout V v (n+1)) := by
    refine (Submodule.span_le.mpr ?_) (yes w hw)
    rintro _ ⟨l,hl,rfl⟩
    rw [idcol, padding V v idle]
    exact ⟨_, hl ▸ occurs V v l, rfl⟩
  obtain ⟨y,hy,eq⟩ := result
  rw [idcol] at eq
  have hm : word V v w ∈ reach V v (n+1) := hw ▸ occurs V v w
  rw [← separate V v (inc hy) hm eq]
  exact hy


theorem plateau_measured {G : List σ → List σ → ℂ} {e : σ} {n : ℕ}
    (idle : V e v = v)
    (obs : ∀ l w, inner ℂ (word V v l) (word V v w) = G l w)
    (eq : reach V v n = reach V v (n+1)) : ready G e n := by
  intro w hw
  let D := Submodule.span ℂ {x | ∃ l : List σ, l.length = n ∧ col G (n+1) (e :: l) = x}
  have idcol (a : List σ) :
      col G (n+1) a = readout V v (n+1) (word V v a) := by
    funext l
    exact (obs l.val a).symm
  have h : reach V v n ≤ D.comap (readout V v (n+1)) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨l,hl,rfl⟩
    apply Submodule.subset_span
    exact ⟨l,hl,by rw [idcol, padding V v idle]⟩
  rw [idcol]
  exact h (all_words V v idle eq w)

theorem time_bound [FiniteDimensional ℂ E] {e : σ} (idle : V e v = v) (nz : v ≠ 0) :
    ∃ n ≤ Module.finrank ℂ E - 1, reach V v n = reach V v (n+1) := by
  by_contra h
  have growth : ∀ k ≤ Module.finrank ℂ E, k+1 ≤ Module.finrank ℂ (reach V v k) := by
    intro k
    induction k with
    | zero =>
      intro _
      have le : Submodule.span ℂ {v} ≤ reach V v 0 :=
        Submodule.span_le.mpr (Set.singleton_subset_iff.mpr (occurs V v []))
      simpa only [finrank_span_singleton nz] using Submodule.finrank_mono le
    | succ k ih =>
      intro hk
      have neq : reach V v k ≠ reach V v (k+1) := fun e => h ⟨k, by omega, e⟩
      have step' := Submodule.finrank_lt_finrank_of_lt
        (lt_of_le_of_ne (nested V v idle (Nat.le_succ k)) neq)
      exact Nat.succ_le_of_lt (lt_of_le_of_lt (ih ((Nat.le_succ k).trans hk)) step')
  exact Nat.not_succ_le_self _ ((growth _ le_rfl).trans (Submodule.finrank_le _))

end Observation
variable {M : Type*} [Monoid M] [StarMul M]
def history (u : M) (C : σ → M) (l : List σ) : M :=
  l.foldl (fun x s => star u * x * u * C s) 1

def returns (F : M → ℂ) (u : M) (C : σ → M) (l r : List σ) : ℂ :=
  F (star (history u C l) * history u C r)

abbrev Mat (d : ℕ) := Matrix (Fin d) (Fin d) ℂ
abbrev HS (d : ℕ) := EuclideanSpace ℂ (Fin d × Fin d)
variable {d : ℕ}

def vector : Mat d ≃ₗ[ℂ] HS d where
  toFun X := WithLp.toLp 2 (fun p => X p.1 p.2)
  invFun z := Matrix.of (fun i j => z (i,j))
  left_inv _ := rfl
  right_inv _ := rfl
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem pairing (X Y : Mat d) :
    inner ℂ (vector X) (vector Y) = (Xᴴ * Y).trace := by
  rw [PiLp.inner_apply, Fintype.sum_prod_type, Matrix.trace, Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro i _
  rw [diag_apply, Matrix.mul_apply]
  apply Finset.sum_congr rfl
  intro j _
  rw [conjTranspose_apply]
  change Y j i * star (X j i) = _
  exact mul_comm _ _

def step (Q : QuantumWeb M d) (u : M) (C : σ → M) (s : σ) : HS d →ₗ[ℂ] HS d where
  toFun x := vector ((Q.act u)ᴴ * vector.symm x * Q.act u * Q.act (C s))
  map_add' a b := by simp only [map_add, mul_add, add_mul]
  map_smul' z x := by simp only [map_smul, mul_smul_comm, smul_mul_assoc]; rfl

def seed (d : ℕ) : HS d := vector (1 : Mat d)

theorem image (Q : QuantumWeb M d) (u : M) (C : σ → M) (l : List σ) :
    Stop347.word (step Q u C) (seed d) l = vector (Q.act (history u C l)) := by
  induction l using List.reverseRecOn with
  | nil => simp [Stop347.word,seed,history]
  | append_singleton l s ih =>
    rw [Stop347.append,ih]
    simp only [history, List.foldl_append, List.foldl_cons, List.foldl_nil,
      step, LinearMap.coe_mk, AddHom.coe_mk, LinearEquiv.symm_apply_apply,
      map_mul,Q.echo]

theorem law_data {F : M → ℂ} (h : Law F)
    {u : M} (hu : star u * u = 1) (C : σ → M) {e : σ} (he : C e = 1) :
    ∃ d : ℕ, ∃ V : σ → HS d →ₗ[ℂ] HS d,
      F 1 = d ∧ V e (seed d) = seed d ∧
      ∀ l w, inner ℂ (Stop347.word V (seed d) l) (Stop347.word V (seed d) w) =
        returns F u C l w := by
  obtain ⟨d,Q,hQ⟩ := (one_law_iff_quantum F).mp h
  refine ⟨d,step Q u C,?_,?_,?_⟩
  · rw [← hQ,map_one,trace_one,Fintype.card_fin]
  · have a : (Q.act u)ᴴ * Q.act u = 1 := by rw [← Q.echo,← map_mul,hu,map_one]
    simp only [step,seed,LinearMap.coe_mk,AddHom.coe_mk,LinearEquiv.symm_apply_apply,
      he,map_one,mul_one,a]
  · intro l w
    rw [image,image,pairing,returns,← hQ,map_mul,Q.echo]

/-- Two systems obeying the one law agree on every rotating-frame comparison
    if a single finite table agrees and its final-idle columns span. -/
theorem one_law_forecast {N : Type*} [Monoid N] [StarMul N]
    {F : M → ℂ} {G : N → ℂ} (hF : Law F) (hG : Law G)
    {u : M} {z : N} (hu : star u * u = 1) (hz : star z * z = 1)
    (C : σ → M) (D : σ → N) {e : σ} (he : C e = 1) (hd : D e = 1)
    {n : ℕ} (yes : ready (returns F u C) e n)
    (data : ∀ l r : List σ, l.length = n+1 → r.length = n+1 →
      returns F u C l r = returns G z D l r) (l r : List σ) :
    returns F u C l r = returns G z D l r := by
  obtain ⟨i,V,_,vi,vh⟩ := law_data hF hu C he
  obtain ⟨j,W,_,wi,wh⟩ := law_data hG hz D hd
  have flat := measured_plateau V (seed i) vi vh yes
  have hg : Stop347.sameGram V (seed i) W (seed j) (n+1) := by
    intro a b ha hb
    rw [vh,wh,data a b ha hb]
  rw [← vh,← wh]
  exact Stop347.predictive V (seed i) W (seed j) vi wi flat hg l r


def lab (u : M) (C : σ → M) (l : List σ) : M :=
  l.foldl (fun x a => x * u * C a) 1

def table (F : M → ℂ) (u : M) (C : σ → M) (l r : List σ) : ℂ :=
  F (star (lab u C l) * lab u C r)

theorem strip {u : M} (h : u * star u = 1) (C : σ → M) (l : List σ) :
    lab u C l = u ^ l.length * history u C l := by
  induction l using List.reverseRecOn with
  | nil => simp [lab,history]
  | append_singleton l s ih =>
    have h1 : lab u C (l ++ [s]) = lab u C l * u * C s := by simp [lab]
    have h2 : history u C (l ++ [s]) = star u * history u C l * u * C s := by simp [history]
    rw [h1,h2,ih,List.length_append,List.length_singleton,pow_succ]
    simp only [mul_assoc]
    rw [← mul_assoc u (star u),h,one_mul]

theorem power_cancel {u : M} (h : star u * u = 1) (n : ℕ) :
    star (u^n) * u^n = 1 := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,star_mul,mul_assoc,← mul_assoc (star (u^n)),ih,one_mul,h]

theorem tick_cancel {u : M} (h : star u * u = 1) (g : u * star u = 1)
    (F : M → ℂ) (C : σ → M) {l r : List σ} (len : l.length = r.length) :
    table F u C l r = returns F u C l r := by
  rw [table, strip g, strip g, star_mul,len,mul_assoc,← mul_assoc (star (u^r.length)),
      power_cancel h,one_mul,returns]

theorem equal_ready (X Y : List σ → List σ → ℂ)
    (eq : ∀ l r : List σ, l.length = r.length → X l r = Y l r)
    (e : σ) (n : ℕ) : ready X e n ↔ ready Y e n := by
  have c (w : List σ) (hw : w.length = n+1) : col X (n+1) w = col Y (n+1) w := by
    funext i
    exact eq _ _ (i.property.trans hw.symm)
  have s : {x | ∃ v : List σ, v.length = n ∧ col X (n+1) (e :: v) = x} =
      {x | ∃ v : List σ, v.length = n ∧ col Y (n+1) (e :: v) = x} := by
    ext x
    constructor
    · rintro ⟨v,hv,rfl⟩
      exact ⟨v,hv,(c _ (by simp [hv])).symm⟩
    · rintro ⟨v,hv,rfl⟩
      exact ⟨v,hv,c _ (by simp [hv])⟩
  unfold ready
  rw [s]
  exact forall_congr' fun w => forall_congr' fun hw => by rw [c w hw]

theorem deadline {F : M → ℂ} (h : Law F) (nz : F 1 ≠ 0)
    {u : M} (hu : star u * u = 1) (gu : u * star u = 1)
    (C : σ → M) {e : σ} (he : C e = 1) :
    ∃ d : ℕ, F 1 = d ∧ ∃ n ≤ d*d-1, ready (table F u C) e n := by
  obtain ⟨d,V,hd,vi,vh⟩ := law_data h hu C he
  have dv : d ≠ 0 := by intro a; apply nz; rw [hd,a,Nat.cast_zero]
  let _ : NeZero d := ⟨dv⟩
  have ne : seed d ≠ 0 := by
    intro hz
    exact one_ne_zero (vector.injective (show vector (1 : Mat d) = vector 0 from
      hz.trans (map_zero vector).symm))
  obtain ⟨n,hn,eq⟩ := time_bound V (seed d) vi ne
  refine ⟨d,hd,n,?_,?_⟩
  · simpa only [HS,finrank_euclideanSpace,Fintype.card_prod,Fintype.card_fin] using hn
  · exact (equal_ready _ _ (fun _ _ len => tick_cancel hu gu F C len) e n).mpr
      (plateau_measured V (seed d) vi vh eq)

/-- Directly on the original return tables. Only the supplied tick is
    reversible. No faithfulness, dimension or subsystem is separately supplied. -/
theorem one_law_records {N : Type*} [Monoid N] [StarMul N]
    {F : M → ℂ} {G : N → ℂ} (hF : Law F) (hG : Law G)
    {u : M} {z : N} (hu : star u * u = 1) (gu : u * star u = 1)
    (hz : star z * z = 1) (gz : z * star z = 1)
    (C : σ → M) (D : σ → N) {e : σ} (he : C e = 1) (hd : D e = 1)
    {n : ℕ} (yes : ready (table F u C) e n)
    (data : ∀ l r : List σ, l.length = n+1 → r.length = n+1 →
      table F u C l r = table G z D l r) (l r : List σ) (len : l.length = r.length) :
    table F u C l r = table G z D l r := by
  have hr := (equal_ready _ _ (fun _ _ h => tick_cancel hu gu F C h) e n).mp yes
  rw [tick_cancel hu gu F C len,tick_cancel hz gz G D len]
  refine one_law_forecast hF hG hu hz C D he hd hr ?_ l r
  intro a b ha hb
  have same := ha.trans hb.symm
  rw [← tick_cancel hu gu F C same,← tick_cancel hz gz G D same]
  exact data a b ha hb


/-- A single finite observation certificate with a uniform conclusion
    against every one-law rival with the same labelled interface. -/
theorem finite_observer {F : M → ℂ} (h : Law F) (nz : F 1 ≠ 0)
    {u : M} (hu : star u * u = 1) (gu : u * star u = 1)
    (C : σ → M) {e : σ} (he : C e = 1) :
    ∃ d : ℕ, F 1 = d ∧ ∃ n ≤ d*d-1, ready (table F u C) e n ∧
      ∀ {N : Type*} [Monoid N] [StarMul N] (G : N → ℂ), Law G →
        ∀ (z : N), star z * z = 1 → z * star z = 1 →
        ∀ D : σ → N, D e = 1 →
        (∀ l r : List σ, l.length = n+1 → r.length = n+1 →
          table F u C l r = table G z D l r) →
        ∀ l r : List σ, l.length = r.length → table F u C l r = table G z D l r := by
  obtain ⟨d,hd,n,hn,yes⟩ := deadline h nz hu gu C he
  refine ⟨d,hd,n,hn,yes,?_⟩
  intro N _ _ G hG z hz gz D hd' data
  exact one_law_records h hG hu gu hz gz C D he hd' yes data

end
end Return348
#print axioms Return348.separate
#print axioms Return348.measured_plateau
#print axioms Return348.pairing
#print axioms Return348.image
#print axioms Return348.law_data
#print axioms Return348.one_law_forecast
#print axioms Return348.plateau_measured
#print axioms Return348.time_bound
#print axioms Return348.strip
#print axioms Return348.power_cancel
#print axioms Return348.tick_cancel
#print axioms Return348.equal_ready
#print axioms Return348.deadline
#print axioms Return348.one_law_records
#print axioms Return348.finite_observer
