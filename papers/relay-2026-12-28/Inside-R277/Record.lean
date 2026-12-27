import InsideKernel
open Matrix InsideKernel InsideKernel.Reconstruction
open scoped ComplexOrder
namespace Record277
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 16000

universe u v
variable {V : Type u} {L : Links.{u,v} V} {n : V → ℕ}

structure ListOfSteps (L : Links.{u,v} V) where
  size : V → V → ℕ
  item : ∀ x y, Fin (size x y) → L.Hom x y

variable (S B : ListOfSteps L)

inductive Built : {x y : V} → L.Hom x y → Prop
  | start (x : V) : Built (L.id x)
  | step {x y z : V} {g : L.Hom x y} (i : Fin (S.size y z)) (h : Built g) :
      Built (L.comp (S.item y z i) g)

abbrev Coeff (x y : V) := Fin (B.size x y) → ℂ
abbrev RulesFor := ∀ x y z, Fin (S.size y z) → Fin (B.size x y) → Coeff B x z

variable (P Q : RecordWeb L n)

def combine (x y : V) (v : Coeff B x y) :=
  ∑ i, v i • P.act (B.item x y i)

def defects (r : RulesFor S B) (x y z : V) (i : Fin (S.size y z))
    (j : Fin (B.size x y)) :=
  P.act (L.comp (S.item y z i) (B.item x y j)) - combine B P x z (r x y z i j)

def Pass (r : RulesFor S B) : Prop :=
  ∀ x y z i j, let D := defects S B P r x y z i j
               trace (Dᴴ * D) = 0
theorem extend {r : RulesFor S B} (hp : Pass S B P r)
    (x y z : V) (i : Fin (S.size y z)) (v : Coeff B x y) :
    P.act (S.item y z i) * combine B P x y v =
      combine B P x z (fun a => ∑ j, v j * r x y z i j a) := by
  have h : ∀ j, P.act (S.item y z i) * P.act (B.item x y j) =
      combine B P x z (r x y z i j) := by
    intro j
    rw [← P.act_comp]
    exact sub_eq_zero.mp (trace_conjTranspose_mul_self_eq_zero_iff.mp (hp x y z i j))
  simp only [combine,Matrix.mul_sum,Matrix.mul_smul,h]
  simp only [Finset.smul_sum,smul_smul,Finset.sum_smul]
  rw [Finset.sum_comm]

theorem common_expansion {r : RulesFor S B} (hp : Pass S B P r) (hq : Pass S B Q r)
    (hi : ∀ x, ∃ j, B.item x x j = L.id x)
    {x y : V} (g : L.Hom x y) (hg : Built S g) :
    ∃ v, P.act g = combine B P x y v ∧ Q.act g = combine B Q x y v := by
  induction hg with
  | start =>
    obtain ⟨j,hj⟩ := hi x
    refine ⟨fun k => if k=j then 1 else 0, ?_, ?_⟩ <;> simp [combine,ite_smul,hj]
  | @step b c f i _ ih =>
    obtain ⟨v,hv,hw⟩ := ih
    refine ⟨fun k => ∑ j, v j * r x b c i j k,?_,?_⟩
    · rw [P.act_comp,hv,extend S B P hp]
    · rw [Q.act_comp,hw,extend S B Q hq]

theorem finite_to_all {r : RulesFor S B} (hp : Pass S B P r) (hq : Pass S B Q r)
    (hi : ∀ x, ∃ j, B.item x x j = L.id x)
    (gen : ∀ x y (g : L.Hom x y), Built S g)
    (test : ∀ x i, trace (P.act (B.item x x i)) = trace (Q.act (B.item x x i)))
    (x : V) (g : L.Hom x x) : trace (P.act g) = trace (Q.act g) := by
  obtain ⟨v,h,k⟩ := common_expansion S B P Q hp hq hi g (gen x x g)
  simp only [h,k,combine,trace_sum,trace_smul,test]

theorem one_frame_per_observer {r : RulesFor S B}
    (hp : Pass S B P r) (hq : Pass S B Q r)
    (hi : ∀ x, ∃ j, B.item x x j = L.id x)
    (gen : ∀ x y (g : L.Hom x y), Built S g)
    (test : ∀ x i, trace (P.act (B.item x x i)) = trace (Q.act (B.item x x i))) :
    ∃ U : ∀ x, Matrix (Fin (n x)) (Fin (n x)) ℂ,
      (∀ x, (U x)ᴴ * U x = 1 ∧ U x * (U x)ᴴ = 1) ∧
      ∀ {x y} (g : L.Hom x y), Q.act g = (U y)ᴴ * P.act g * U x :=
  RecordWeb.unique P Q (finite_to_all S B P Q hp hq hi gen test)

/-! A finite observer can test a candidate update by a sum of squared residuals.
For the calibrated variant the source is the j-th coordinate in the candidate. -/
section
variable {d m : ℕ} {A Y : Type} [Fintype Y]
variable (K : A → Y → Matrix (Fin d) (Fin d) ℂ)
    (T : A → Y → Matrix (Fin m) (Fin m) ℂ) (F : Matrix (Fin m) (Fin d) ℂ)

def Complete {k : ℕ} (L : A → Y → Matrix (Fin k) (Fin k) ℂ) : Prop :=
  ∀ a, ∑ y, (L a y)ᴴ * L a y = 1

def Fixed (G : Matrix (Fin d) (Fin d) ℂ) : Prop :=
  ∀ a, ∑ y, (K a y)ᴴ * G * K a y = G

def Intertwines : Prop := ∀ a y, T a y * F = F * K a y

def Dark : Prop := ∀ a y, let R := T a y * F - F * K a y; trace (Rᴴ * R) = 0

omit [Fintype Y] in
theorem dark_iff : Dark K T F ↔ Intertwines K T F := by
  simp only [Dark,Intertwines,trace_conjTranspose_mul_self_eq_zero_iff,sub_eq_zero]

theorem metric_fixed (ht : Complete T) (he : Intertwines K T F) :
    Fixed K (Fᴴ * F) := by
  intro a
  calc
    _ = ∑ y, Fᴴ * ((T a y)ᴴ * T a y) * F := by
      refine Finset.sum_congr rfl fun y _ => ?_
      calc
        _ = (F * K a y)ᴴ * (F * K a y) := by simp only [conjTranspose_mul, Matrix.mul_assoc]
        _ = _ := by rw [← he a y]; simp only [conjTranspose_mul, Matrix.mul_assoc]
    _ = Fᴴ * (∑ y, (T a y)ᴴ * T a y) * F := by rw [Matrix.mul_sum,Matrix.sum_mul]
    _ = _ := by rw [ht a,Matrix.mul_one]

theorem candidate_unique (j : Fin d)
    (ht : Complete T) (hd : Dark K T F) (anchor : (Fᴴ * F) j j = 1)
    (rigid : ∀ G : Matrix (Fin d) (Fin d) ℂ, Gᴴ = G → Fixed K G → G j j = 1 → G = 1) :
    Fᴴ * F = 1 ∧ Intertwines K T F := by
  have h := (dark_iff K T F).mp hd
  exact ⟨rigid _ (by simp only [conjTranspose_mul,conjTranspose_conjTranspose])
    (metric_fixed K T F ht h) anchor,h⟩

def branch {k : ℕ} (L : A → Y → Matrix (Fin k) (Fin k) ℂ) :
    List (A × Y) → Matrix (Fin k) (Fin k) ℂ
  | [] => 1
  | p::ps => L p.1 p.2 * branch L ps

omit [Fintype Y] in
theorem all_branches (he : Intertwines K T F) (w : List (A × Y)) :
    branch T w * F = F * branch K w := by
  induction w with
  | nil => simp [branch]
  | cons p ps ih =>
    rw [branch,branch,Matrix.mul_assoc,ih,← Matrix.mul_assoc,he,Matrix.mul_assoc]

omit [Fintype Y] in
theorem all_overlaps (he : Intertwines K T F) (hf : Fᴴ * F = 1)
    (w v : List (A × Y)) :
    (branch T w * F)ᴴ * (branch T v * F) = (branch K w)ᴴ * branch K v := by
  rw [all_branches K T F he,all_branches K T F he,conjTranspose_mul,
    ← Matrix.mul_assoc,Matrix.mul_assoc _ Fᴴ F,hf,Matrix.mul_one]

end

section
variable {d m : ℕ} {A Y : Type}
variable (K : A → Y → Matrix (Fin d) (Fin d) ℂ)
    (T : A → Y → Matrix (Fin m) (Fin m) ℂ)
    (S R : Matrix (Fin d) (Fin d) ℂ) (W : Matrix (Fin m) (Fin d) ℂ)

def Observed : Prop :=
  ∀ a y, let D := T a y * W - W * (R * K a y * S)
         trace (Dᴴ * D) = 0

theorem observed_iff (hr : R * S = 1) (hs : S * R = 1) :
    Observed K T S R W ↔ Intertwines K T (W * R) := by
  simp only [Observed, Intertwines, trace_conjTranspose_mul_self_eq_zero_iff, sub_eq_zero]
  constructor
  · intro h a y
    have g := congrArg (fun D => D * R) (h a y)
    simpa only [Matrix.mul_assoc, hs, Matrix.mul_one] using g
  · intro h a y
    have g := congrArg (fun D => D * S) (h a y)
    simpa only [Matrix.mul_assoc, hr, Matrix.mul_one] using g

theorem learned_history [Fintype Y] (hr : R * S = 1) (hs : S * R = 1)
    (j : Fin d) (ht : Complete T) (hd : Observed K T S R W)
    (anchor : ((W * R)ᴴ * (W * R)) j j = 1)
    (rigid : ∀ G : Matrix (Fin d) (Fin d) ℂ, Gᴴ = G → Fixed K G → G j j = 1 → G = 1)
    (w v : List (A × Y)) :
    (branch T w * (W * R))ᴴ * (branch T v * (W * R)) = (branch K w)ᴴ * branch K v := by
  have he := (observed_iff K T S R W hr hs).mp hd
  have hf := (candidate_unique K T (W * R) j ht ((dark_iff ..).mpr he) anchor rigid).1
  exact all_overlaps K T (W * R) he hf w v

theorem basis_separates (hs : S * R = 1)
    (H : Matrix (Fin d) (Fin d) ℂ) (h : Sᴴ * H * S = 0) : H = 0 := by
  have eq := congrArg (fun D => Rᴴ * D * R) h
  simp only [← Matrix.mul_assoc, ← conjTranspose_mul, hs, conjTranspose_one,
    Matrix.one_mul, Matrix.mul_zero, Matrix.zero_mul] at eq
  simpa only [Matrix.mul_assoc, hs, Matrix.mul_one] using eq

theorem rival_complete [Fintype Y] (F : Matrix (Fin d) (Fin d) ℂ)
    (R : Matrix (Fin d) (Fin d) ℂ) (hs : F * R = 1)
    (h : Fixed K (Fᴴ * F)) :
    Complete (fun a y => F * K a y * R) := by
  intro a
  calc
    _ = ∑ y, Rᴴ * ((K a y)ᴴ * (Fᴴ * F) * K a y) * R := by
      apply Finset.sum_congr rfl
      intro y _
      simp only [conjTranspose_mul, Matrix.mul_assoc]
    _ = Rᴴ * (∑ y, (K a y)ᴴ * (Fᴴ * F) * K a y) * R := by rw [Matrix.mul_sum,Matrix.sum_mul]
    _ = (F * R)ᴴ * (F * R) := by rw [h a,conjTranspose_mul]; simp only [Matrix.mul_assoc]
    _ = 1 := by rw [hs,conjTranspose_one,Matrix.one_mul]

end

theorem square_budget {err sigma delta beta : ℝ}
    (hs : 0 < sigma)
    (h : sigma^2 * delta^2 ≤ 4 * err^2 * (1 + delta) + beta^2) :
    delta ≤ (4*err^2 + Real.sqrt ((4*err^2)^2 + 4*sigma^2*(4*err^2+beta^2))) /
      (2*sigma^2) := by
  have hp : 0 < 2*sigma^2 := by positivity
  rw [le_div_iff₀ hp]
  have ht : (delta * (2*sigma^2) - 4*err^2)^2 ≤
      (4*err^2)^2 + 4*sigma^2*(4*err^2+beta^2) := by
    nlinarith only [mul_le_mul_of_nonneg_left h (sq_nonneg sigma)]
  have ha := Real.sqrt_le_sqrt ht
  rw [Real.sqrt_sq_eq_abs] at ha
  linarith only [(le_abs_self _).trans ha]

theorem accumulate (g : ℕ → ℝ) (b : ℕ → ℝ) (h₀ : g 0 = 0)
    (h : ∀ i, g (i+1) ≤ g i + b i) (n : ℕ) :
    g n ≤ ∑ i ∈ Finset.range n, b i := by
  induction n with
  | zero => simp [h₀]
  | succ n ih =>
    rw [Finset.sum_range_succ]
    exact (h n).trans (add_le_add ih le_rfl)

def price (q x : ℝ) := (Real.sqrt x - Real.sqrt ((1-q)*x+q))^2

theorem price_le (q x y : ℝ) (hq : 0 ≤ q) (hq' : q ≤ 1)
    (hx : 0 ≤ x) (hy : x ≤ y) : price q y ≤ price q x + (y-x) := by
  let a := 1-q
  have ha : 0 ≤ a := by unfold a; linarith
  have hb : a ≤ 1 := by unfold a; linarith
  have hy' : 0 ≤ y := hx.trans hy
  have ht : 0 ≤ y-x := by linarith
  have hl : 2 * Real.sqrt x * Real.sqrt (a*x+q) ≤ 2*x+q := by
    nlinarith [sq_nonneg (Real.sqrt x - Real.sqrt (a*x+q)),
      Real.sq_sqrt hx,Real.sq_sqrt (show 0 ≤ a*x+q by positivity),mul_le_mul_of_nonneg_right hb hx]
  have hbnd : Real.sqrt x * Real.sqrt (a*x+q) + a*(y-x) ≤
      Real.sqrt y * Real.sqrt (a*y+q) := by
    rw [← Real.sqrt_mul hx, ← Real.sqrt_mul hy']
    have hr : 2*a*Real.sqrt (x*(a*x+q)) ≤ 2*a*x+q := by
      rw [Real.sqrt_mul hx]
      nlinarith [mul_le_mul_of_nonneg_left hl ha, mul_le_mul_of_nonneg_right hb hq]
    apply le_of_sq_le_sq _ (by positivity)
    rw [Real.sq_sqrt (show 0 ≤ y*(a*y+q) by positivity)]
    rw [add_sq, Real.sq_sqrt (show 0 ≤ x*(a*x+q) by positivity)]
    nlinarith only [mul_le_mul_of_nonneg_right hr ht,
      mul_le_mul_of_nonneg_right (show a^2 ≤ a by nlinarith) (sq_nonneg (y-x))]
  change (Real.sqrt y - Real.sqrt (a*y+q))^2 ≤
    (Real.sqrt x - Real.sqrt (a*x+q))^2 + (y-x)
  nlinarith only [hbnd, Real.sq_sqrt hx,Real.sq_sqrt hy',
    Real.sq_sqrt (show 0 ≤ a*x+q by positivity),Real.sq_sqrt (show 0 ≤ a*y+q by positivity),
    mul_nonneg ha ht]

theorem no_cheaper_leak (q x y : ℝ) (hq : 0 ≤ q) (hq' : q ≤ 1)
    (hy : 0 ≤ y) (hm : x + y ≤ 1) :
    (price q (2*x) + price q (2*(1-x))) / 2 ≤
    1-x-y + (price q (2*x) + price q (2*y)) / 2 := by
  linarith [price_le q (2*y) (2*(1-x)) hq hq' (by linarith) (by linarith)]

section
open scoped InnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    [FiniteDimensional ℂ E]

omit [InnerProductSpace ℂ E] [FiniteDimensional ℂ E] in
theorem branch_cost (v w : E) (q x : ℝ) (h : ‖v‖^2=x)
    (k : ‖w‖^2=(1-q)*x+q) : price q x ≤ ‖v-w‖^2 := by
  unfold price
  rw [← k, ← h, Real.sqrt_sq (norm_nonneg _),Real.sqrt_sq (norm_nonneg _), ← sq_abs]
  exact pow_le_pow_left₀ (abs_nonneg _) (abs_norm_sub_norm_le _ _) _

theorem gram_extension {ι : Type*} [Fintype ι] (v w : ι → E)
    (h : gram ℂ v = gram ℂ w) :
    ∃ U : E →ₗᵢ[ℂ] E, ∀ i, U (v i) = w i := by
  classical
  let A := Fintype.linearCombination ℂ v
  let B := Fintype.linearCombination ℂ w
  have matchip : ∀ x y, ⟪B x, B y⟫_ℂ = ⟪A x, A y⟫_ℂ := by
    intro x y
    change ⟪∑ i, x i • w i, ∑ i, y i • w i⟫_ℂ = ⟪∑ i, x i • v i, ∑ i, y i • v i⟫_ℂ
    rw [← star_dotProduct_gram_mulVec, ← star_dotProduct_gram_mulVec, h]
  obtain ⟨R,hR⟩ := A.rangeRestrict.exists_rightInverse_of_surjective A.range_rangeRestrict
  have rep : ∀ z : LinearMap.range A, A (R z) = (z : E) := by
    intro z
    exact congrArg (fun T : LinearMap.range A →ₗ[ℂ] LinearMap.range A => (T z : E)) hR
  have iso : ∀ x y, ⟪(B.comp R) x, (B.comp R) y⟫_ℂ = ⟪x,y⟫_ℂ := by
    intro x y
    rw [LinearMap.comp_apply,LinearMap.comp_apply,matchip,rep,rep]
    rfl
  let J := (B.comp R).isometryOfInner iso
  refine ⟨J.extend,fun i => ?_⟩
  have onspan : ∀ x, J.extend (A x) = B x := by
    intro x
    change J.extend (A.rangeRestrict x : E) = B x
    rw [J.extend_apply]
    change B (R (A.rangeRestrict x)) = B x
    apply sub_eq_zero.mp
    rw [← map_sub, ← inner_self_eq_zero (𝕜 := ℂ), matchip, map_sub, rep]
    change ⟪A x - A x, A x - A x⟫_ℂ = 0
    simp
  have r := onspan (fun j => if j=i then 1 else 0)
  simpa [A,B,Fintype.linearCombination_apply,ite_smul] using r

end

end

#print axioms extend
#print axioms common_expansion
#print axioms finite_to_all
#print axioms one_frame_per_observer
#print axioms dark_iff
#print axioms metric_fixed
#print axioms candidate_unique
#print axioms all_branches
#print axioms all_overlaps
#print axioms observed_iff
#print axioms learned_history
#print axioms basis_separates
#print axioms rival_complete
#print axioms square_budget
#print axioms accumulate
#print axioms price_le
#print axioms no_cheaper_leak
#print axioms branch_cost
#print axioms gram_extension
end Record277
