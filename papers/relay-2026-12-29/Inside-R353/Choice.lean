import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-! R353. A coherent selector and a controlled click in one finite apparatus.
The projectors are treated by their defining equations. The frame calibration
is stated separately from construction of the selector and click projectors.
No independence between selector and object is assumed. -/

namespace Choice353
noncomputable section

theorem quadratic {a b t r M : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (ht : 0 ≤ t)
    (hr : 0 ≤ r) (h1 : 1 ≤ M) (h2 : t ≤ M)
    (det : t * r^2 ≤ (M-1)*(M-t)) :
    a^2 + 2*(t*(r*a*b)) + (t*b)^2 ≤ M * (a^2 + t*b^2) := by
  have x := mul_nonneg (sub_nonneg.mpr h1) (sq_nonneg a)
  have y := mul_nonneg (sub_nonneg.mpr h2) (mul_nonneg ht (sq_nonneg b))
  have z : 0 ≤ 2*(t*(r*a*b)) := by positivity
  have d := mul_le_mul_of_nonneg_right det (show 0 ≤ 4*t*a^2*b^2 by positivity)
  have q : (2*(t*(r*a*b)))^2 ≤ ((M-1)*a^2+(M-t)*(t*b^2))^2 := by
    linarith only [d,sq_nonneg ((M-1)*a^2-(M-t)*(t*b^2))]
  linarith only [(sq_le_sq₀ z (add_nonneg x y)).mp q]

def top (r t : ℝ) := (1+t+√((1-t)^2+4*t*r^2))/2

theorem top_spec {r t : ℝ} (ht : 0 ≤ t) :
    1 ≤ top r t ∧ t ≤ top r t ∧ t*r^2 = (top r t-1)*(top r t-t) := by
  unfold top
  have p : 0 ≤ 4*t*r^2 := by positivity
  have h := Real.sqrt_le_sqrt (le_add_of_nonneg_right (a := (1-t)^2) p)
  rw [Real.sqrt_sq_eq_abs] at h
  refine ⟨by linarith [(le_abs_self _).trans h],by linarith [(neg_le_abs _).trans h],?_⟩
  linarith only [Real.sq_sqrt (add_nonneg (sq_nonneg (1-t)) p)]

section Operators
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]

structure Projector (P : V → V) : Prop where
  twice : ∀ x, P (P x) = P x
  adj : ∀ x y, inner ℂ x (P y) = inner ℂ (P x) y

def Overlap (H G : V → V) (r : ℝ) : Prop :=
  ∀ x y, ‖inner ℂ (H x) (G y)‖ ≤ r * ‖H x‖ * ‖G y‖

variable {H G : V → V} {r t M : ℝ}

theorem born (h : Projector H) (x : V) :
    inner ℂ x (H x) = ((‖H x‖^2 : ℝ) : ℂ) := by
  have e := h.adj x (H x)
  rw [h.twice,inner_self_eq_norm_sq_to_K] at e
  simpa using e

theorem contract (h : Projector H) (x : V) :
    ‖H x‖ ≤ ‖x‖ := by
  have a := norm_inner_le_norm (𝕜:=ℂ) x (H x)
  rw [born h,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (sq_nonneg _)] at a
  nlinarith [norm_nonneg x]

theorem sequential (h : Projector H) (ov : Overlap H G r) (hr : 0 ≤ r) (x : V) :
    ‖H (G x)‖ ≤ r * ‖G x‖ := by
  have a := ov (G x) x
  rw [← h.adj,born h,Complex.norm_real,Real.norm_eq_abs,
    abs_of_nonneg (sq_nonneg _)] at a
  by_cases nz : ‖H (G x)‖ = 0
  · rw [nz]; exact mul_nonneg hr (norm_nonneg _)
  exact le_of_mul_le_mul_left (by linarith only [a]) ((norm_nonneg (H (G x))).lt_of_ne (Ne.symm nz))

theorem weighted (h : Projector H) (g : Projector G) (ov : Overlap H G r)
    (hr : 0 ≤ r) (ht : 0 ≤ t) (h1 : 1 ≤ M) (h2 : t ≤ M)
    (det : t * r^2 ≤ (M-1)*(M-t)) (x : V) :
    ‖H x‖^2 + t*‖G x‖^2 ≤ M * ‖x‖^2 := by
  let z := H x + (t:ℂ) • G x
  have test : inner ℂ x z = ((‖H x‖^2 + t*‖G x‖^2 : ℝ):ℂ) := by
    unfold z
    rw [inner_add_right,inner_smul_right,born h,born g,Complex.ofReal_add,Complex.ofReal_mul]
  have u : 0 ≤ ‖H x‖^2 + t*‖G x‖^2 := by positivity
  have cs := norm_inner_le_norm (𝕜:=ℂ) x z
  rw [test,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg u] at cs
  have qu := quadratic (norm_nonneg (H x)) (norm_nonneg (G x)) ht hr h1 h2 det
  have cr := mul_le_mul_of_nonneg_left ((Complex.re_le_norm _).trans (ov x x)) ht
  have up : ‖z‖^2 ≤ M * (‖H x‖^2 + t*‖G x‖^2) := by
    unfold z
    rw [norm_add_sq (𝕜:=ℂ),inner_smul_right,norm_smul,Complex.norm_real,
      Real.norm_eq_abs,abs_of_nonneg ht]
    change ‖H x‖^2 + 2*((t:ℂ) * inner ℂ (H x) (G x)).re + (t*‖G x‖)^2 ≤ _
    rw [Complex.re_ofReal_mul]
    linarith only [cr,qu]
  have cs2 := (sq_le_sq₀ u (by positivity)).mpr cs
  rw [mul_pow] at cs2
  have full := cs2.trans (mul_le_mul_of_nonneg_left up (sq_nonneg ‖x‖))
  rcases u.eq_or_lt with he|hp
  · rw [← he]
    exact mul_nonneg (by linarith) (sq_nonneg _)
  · apply le_of_mul_le_mul_left _ hp
    linarith only [full]


theorem weighted_top (h : Projector H) (g : Projector G) (ov : Overlap H G r)
    (hr : 0 ≤ r) (ht : 0 ≤ t) (x : V) :
    ‖H x‖^2 + t*‖G x‖^2 ≤ top r t * ‖x‖^2 := by
  obtain ⟨h1,h2,eq⟩ := top_spec (r:=r) ht
  exact weighted h g ov hr ht h1 h2 eq.le x

theorem score (h : Projector H) (g : Projector G) (ov : Overlap H G r)
    (hr : 0 ≤ r) (x : V) :
    ‖H x‖^2 + ‖G x‖^2 ≤ (1+r) * ‖x‖^2 := by
  have t : 1 ≤ 1+r := by linarith
  simpa using weighted h g ov hr zero_le_one t t (by linarith) x

theorem score_unit (h : Projector H) (g : Projector G) (ov : Overlap H G r)
    (hr : 0 ≤ r) {x : V} (hx : ‖x‖ = 1) :
    ‖H x‖^2 + ‖G x‖^2 ≤ 1+r := by
  simpa [hx] using score h g ov hr x

theorem compress (h : Projector H) (ov : Overlap H G r) (hr : 0 ≤ r)
    (x : V) : ‖H (G x)‖^2 ≤ r^2 * ‖G x‖^2 := by
  rw [← mul_pow]
  exact (sq_le_sq₀ (norm_nonneg _) (by positivity)).mpr (sequential h ov hr x)

theorem from_compression (h : Projector H) (hr : 0 ≤ r)
    (ratio : ∀ x, ‖H (G x)‖^2 ≤ r^2 * ‖G x‖^2) :
    Overlap H G r := by
  intro x y
  have a := ratio y
  rw [← mul_pow] at a
  have b := (sq_le_sq₀ (norm_nonneg _) (mul_nonneg hr (norm_nonneg _))).mp a
  rw [← h.twice x,← h.adj,h.twice]
  exact (norm_inner_le_norm (𝕜:=ℂ) _ _).trans
    ((mul_le_mul_of_nonneg_left b (norm_nonneg _)).trans_eq (by ring))

theorem compressed_eq (h : Projector H) (g : Projector G) (x : V) :
    inner ℂ x (G (H (G x))) = ((‖H (G x)‖^2 : ℝ) : ℂ) := by
  rw [g.adj,born h]

theorem reverse_overlap (ov : Overlap H G r) : Overlap G H r := by
  intro x y
  rw [← inner_conj_symm, RCLike.norm_conj, mul_right_comm]
  exact ov y x

theorem back (h : Projector H) (g : Projector G) (ov : Overlap H G r) (hr : 0 ≤ r)
    (x : V) : ‖G (H (G x))‖ ≤ r^2 * ‖G x‖ := by
  have a := sequential g (reverse_overlap ov) hr (G x)
  exact a.trans ((mul_le_mul_of_nonneg_left (sequential h ov hr x) hr).trans_eq (by ring))

/-- A word can contain interventions at arbitrary positions before pairs of
    projective tests. A norm-preserving operation is allowed at each position. -/
def chain (H G : V → V) (x : V) : List (V → V) → V
  | [] => x
  | U :: tail => chain H G (H (G (U x))) tail

theorem chain_norm (h : Projector H) (g : Projector G) (ov : Overlap H G r)
    (hr : 0 ≤ r) (x : V) (us : List (V → V))
    (steps : ∀ U ∈ us, ∀ y, ‖U y‖ ≤ ‖y‖) :
    ‖chain H G x us‖ ≤ r^us.length * ‖x‖ := by
  induction us generalizing x with
  | nil => simp [chain]
  | cons U tail ih =>
    rw [chain,List.length_cons,pow_succ,mul_assoc]
    refine (ih _ (fun W hw => steps W (List.mem_cons_of_mem U hw))).trans ?_
    apply mul_le_mul_of_nonneg_left _ (pow_nonneg hr _)
    exact (sequential h ov hr _).trans (mul_le_mul_of_nonneg_left
      ((contract g _).trans (steps U List.mem_cons_self x)) hr)

theorem chain_mass (h : Projector H) (g : Projector G) (ov : Overlap H G r)
    (hr : 0 ≤ r) (x : V) (us : List (V → V))
    (steps : ∀ U ∈ us, ∀ y, ‖U y‖ ≤ ‖y‖) :
    ‖chain H G x us‖^2 ≤ (r^2)^us.length * ‖x‖^2 := by
  have b := chain_norm h g ov hr x us steps
  have a := (sq_le_sq₀ (norm_nonneg _) ((norm_nonneg _).trans b)).mpr b
  rw [mul_pow,← pow_mul,mul_comm _ 2,pow_mul] at a
  exact a


theorem split_norm (g : Projector G) (x : V) :
    ‖x-G x‖^2 + ‖G x‖^2 = ‖x‖^2 := by
  rw [norm_sub_sq (𝕜:=ℂ),born g]
  change ‖x‖^2 - 2*(‖G x‖^2) + ‖G x‖^2 + ‖G x‖^2 = _
  ring

theorem split_inner (g : Projector G) (x y : V) :
    ‖inner ℂ x y‖ ≤ ‖G x‖*‖G y‖ + ‖x-G x‖*‖y-G y‖ := by
  have a : inner ℂ x y = inner ℂ (G x) (G y) + inner ℂ (x-G x) (y-G y) := by
    rw [inner_sub_left,inner_sub_right,inner_sub_right, g.adj (G x) y,g.twice]
    rw [g.adj x y]
    ring
  rw [a]
  exact (norm_add_le _ _).trans (add_le_add (norm_inner_le_norm _ _) (norm_inner_le_norm _ _))

theorem disk {a b s p r : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : 0 ≤ s)
    (hp : 0 ≤ p) (hr : 0 ≤ r) (norm : b^2+a^2=p^2) (unit : s^2+r^2=1) :
    r*a + s*b ≤ p := by
  apply (sq_le_sq₀ (by positivity) hp).mp
  linarith only [norm,congrArg (fun t => t * (b^2+a^2)) unit,sq_nonneg (s*a-r*b)]

theorem arc {a b y z s p r : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : 0 ≤ s)
    (hp : 0 ≤ p) (hr : 0 ≤ r) (hy : 0 ≤ y) (hz : 0 ≤ z)
    (norm : b^2+a^2=p^2) (unit : s^2+r^2=1) (ny : z^2+y^2=1)
    (est : a ≤ r*p) (cs : p^2 ≤ y*a + z*b) (good : r ≤ y) :
    p ≤ r*y + s*z := by
  have lz : z ≤ s := by
    apply (sq_le_sq₀ hz hs).mp
    linarith only [unit,ny,(sq_le_sq₀ hr hy).mpr good]
  rcases hp.eq_or_lt with h|pp
  · rw [← h]; positivity
  rcases hs.eq_or_lt with h|sp
  · have bz : b*z=0 := by rw [le_antisymm (lz.trans_eq h.symm) hz,mul_zero]
    apply le_of_mul_le_mul_right _ pp
    have k := mul_le_mul_of_nonneg_left est hy
    rw [← h]
    linarith only [cs,k,bz]
  have nz : 0 ≤ s*y-r*z := sub_nonneg.mpr
    (by rw [mul_comm r z]; exact mul_le_mul lz good hr hs)
  have d := mul_le_mul_of_nonneg_left (disk ha hb hs hp hr norm unit) hz
  have e := mul_le_mul_of_nonneg_left cs sp.le
  have k := mul_le_mul_of_nonneg_right est nz
  have w := congrArg (fun t => t*(p*z)) unit
  apply le_of_mul_le_mul_left _ (mul_pos sp pp)
  linarith only [d,e,k,w]

theorem frontier (h : Projector H) (g : Projector G) (ov : Overlap H G r)
    (hr : 0 ≤ r) (x : V) (unit : ‖x‖ = 1) (good : r ≤ ‖G x‖) :
    ‖H x‖ ≤ r * ‖G x‖ + √(1-r^2) * ‖x-G x‖ := by
  have cap := good.trans ((contract g x).trans_eq unit)
  have root : 0 ≤ 1-r^2 := by nlinarith
  have k := split_inner g x (H x)
  rw [born h,Complex.norm_real,Real.norm_eq_abs,abs_of_nonneg (sq_nonneg _)] at k
  have v := split_norm g x
  rw [unit,one_pow] at v
  exact arc (norm_nonneg _) (norm_nonneg _) (Real.sqrt_nonneg _) (norm_nonneg _) hr
    (norm_nonneg _) (norm_nonneg _) (split_norm g (H x))
    (by rw [Real.sq_sqrt root,sub_add_cancel]) v
    (sequential g (reverse_overlap ov) hr x) k good

theorem frontier_sq (h : Projector H) (g : Projector G) (ov : Overlap H G r)
    (hr : 0 ≤ r) (x : V) (unit : ‖x‖ = 1) (good : r^2 ≤ ‖G x‖^2) :
    ‖H x‖^2 ≤ (r * ‖G x‖ + √(1-r^2) * √(1-‖G x‖^2))^2 := by
  have v := split_norm g x
  rw [unit,one_pow] at v
  rw [← eq_sub_of_add_eq v,Real.sqrt_sq (norm_nonneg _)]
  exact (sq_le_sq₀ (norm_nonneg _) (by positivity)).mpr
    (frontier h g ov hr x unit ((sq_le_sq₀ hr (norm_nonneg _)).mp good))

/-- A rational error allowance d at the input bounds the click probability.
    No independence of the two systems is used. -/
theorem allowance (h : Projector H) (g : Projector G) (ov : Overlap H G r)
    (hr : 0 ≤ r) {s d : ℝ} (hs : 0 ≤ s) (norm : s^2+r^2=1)
    {x : V} (unit : ‖x‖ = 1) (err : ‖x-G x‖ ≤ d) (small : d ≤ s) :
    ‖H x‖^2 ≤ (r+s*d)^2 := by
  have b := split_norm g x
  rw [unit,one_pow] at b
  have good : r ≤ ‖G x‖ := by
    apply (sq_le_sq₀ hr (norm_nonneg _)).mp
    linarith only [b,norm,(sq_le_sq₀ (norm_nonneg _) hs).mpr (err.trans small)]
  have a := frontier h g ov hr x unit good
  rw [← eq_sub_of_add_eq norm,Real.sqrt_sq hs] at a
  have bound := a.trans (add_le_add
    (mul_le_mul_of_nonneg_left ((contract g x).trans_eq unit) hr)
    (mul_le_mul_of_nonneg_left err hs))
  rw [mul_one] at bound
  exact (sq_le_sq₀ (norm_nonneg _) ((norm_nonneg _).trans bound)).mpr bound

end Operators

section Register
variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℂ V]
variable {I : Type*} [Fintype I]

abbrev Joint (I : Type*) (V : Type*) := PiLp 2 (fun _ : I => V)

def controlled (E : I → V → V) (x : Joint I V) : Joint I V :=
  WithLp.toLp 2 (fun i => E i (x i))

def mean (x : Joint I V) : V :=
  ((Fintype.card I : ℂ)⁻¹) • ∑ i, x i

def uniform (x : Joint I V) : Joint I V :=
  WithLp.toLp 2 (fun _ => mean x)

theorem controlled_proj {E : I → V → V} (h : ∀ i, Projector (E i)) :
    Projector (controlled E) := by
  constructor
  · intro x
    apply PiLp.ext
    intro i
    exact (h i).twice _
  · intro x y
    rw [PiLp.inner_apply,PiLp.inner_apply]
    exact Finset.sum_congr rfl fun i _ => (h i).adj _ _

theorem uniform_proj [Nonempty I] : Projector (uniform (I:=I) (V:=V)) := by
  constructor
  · intro x
    have p : (Fintype.card I : ℂ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
    apply PiLp.ext
    intro i
    change (Fintype.card I : ℂ)⁻¹ • ∑ _ : I, mean x = mean x
    rw [Finset.sum_const,Finset.card_univ,← Nat.cast_smul_eq_nsmul ℂ,← mul_smul,
      inv_mul_cancel₀ p,one_smul]
  · intro x y
    rw [PiLp.inner_apply,PiLp.inner_apply]
    change ∑ i, inner ℂ (x i) (mean y) = ∑ i, inner ℂ (mean x) (y i)
    rw [← sum_inner,← inner_sum,mean,mean,inner_smul_left,inner_smul_right]
    simp

theorem controlled_mass (E : I → V → V) (x : Joint I V) :
    ‖controlled E (uniform x)‖^2 = ∑ i, ‖E i (mean x)‖^2 :=
  PiLp.norm_sq_eq_of_L2 _ _

theorem uniform_mass (x : Joint I V) :
    ‖uniform x‖^2 = Fintype.card I * ‖mean x‖^2 := by
  rw [PiLp.norm_sq_eq_of_L2]
  change ∑ _ : I, ‖mean x‖^2 = _
  rw [Finset.sum_const,Finset.card_univ,nsmul_eq_mul]

theorem resolution {E : I → V → V} {P : V → V}
    (h : ∀ i, Projector (E i)) (p : Projector P)
    (hp : ∀ v, ∑ i, E i v = P v) (v : V) :
    ∑ i, ‖E i v‖^2 = ‖P v‖^2 := by
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum,← born p,← hp,inner_sum]
  exact Finset.sum_congr rfl fun i _ => (born (h i) v).symm

def jointHit (E F : I → V → V) := controlled (Sum.elim E F)

theorem hit_proj {E F : I → V → V} (e : ∀ i, Projector (E i))
    (f : ∀ i, Projector (F i)) : Projector (jointHit E F) := by
  apply controlled_proj
  intro i
  cases i with
  | inl i => exact e i
  | inr i => exact f i

variable {P Q : V → V} {E F : I → V → V} {c r : ℝ}

theorem joint_compression (e : ∀ i, Projector (E i)) (f : ∀ i, Projector (F i))
    (p : Projector P) (q : Projector Q)
    (ep : ∀ v, ∑ i, E i v = P v) (fq : ∀ v, ∑ i, F i v = Q v)
    (x : Joint (I ⊕ I) V) :
    ‖jointHit E F (uniform x)‖^2 = ‖P (mean x)‖^2 + ‖Q (mean x)‖^2 := by
  rw [jointHit,controlled_mass,Fintype.sum_sum_type]
  exact congrArg₂ (·+·) (resolution e p ep (mean x)) (resolution f q fq (mean x))

/-- The overlap needed by the joint test follows from the two frame
    projections and the controlled sum of the individual effects. -/
theorem calibrate (e : ∀ i, Projector (E i)) (f : ∀ i, Projector (F i))
    (p : Projector P) (q : Projector Q)
    (ep : ∀ v, ∑ i, E i v = P v) (fq : ∀ v, ∑ i, F i v = Q v)
    (ov : Overlap P Q c) (hc : 0 ≤ c) (hr : 0 ≤ r)
    (scale : 1+c ≤ 2 * Fintype.card I * r^2) :
    Overlap (jointHit E F) uniform r := by
  apply from_compression (hit_proj e f) hr
  intro x
  rw [joint_compression e f p q ep fq,uniform_mass,Fintype.card_sum,Nat.cast_add]
  exact (score p q ov hc (mean x)).trans
    ((mul_le_mul_of_nonneg_right scale (sq_nonneg _)).trans_eq (by ring))

theorem selector [Nonempty I] (e : ∀ i, Projector (E i)) (f : ∀ i, Projector (F i))
    (p : Projector P) (q : Projector Q)
    (ep : ∀ v, ∑ i, E i v = P v) (fq : ∀ v, ∑ i, F i v = Q v)
    (ov : Overlap P Q c) (hc : 0 ≤ c) {t : ℝ} (ht : 0 ≤ t)
    {x : Joint (I ⊕ I) V} (unit : ‖x‖ = 1) :
    ‖jointHit E F x‖^2 + t * ‖uniform x‖^2 ≤
    top (√((1+c)/(2*Fintype.card I))) t := by
  have pp : 0 < 2*(Fintype.card I : ℝ) :=
    mul_pos (by norm_num) (by exact_mod_cast Fintype.card_pos (α:=I))
  have scale : 1+c ≤ 2*(Fintype.card I : ℝ) * (√((1+c)/(2*Fintype.card I)))^2 := by
    rw [Real.sq_sqrt (by positivity),mul_div_cancel₀ _ pp.ne']
  have cal := calibrate e f p q ep fq ov hc (Real.sqrt_nonneg _) scale
  simpa [unit] using weighted_top (hit_proj e f) uniform_proj cal (Real.sqrt_nonneg _) ht x

/-- Eight settings with two four-projector frames, c at most 3/5. -/
theorem eight [Nonempty I] (card : Fintype.card I = 4)
    (e : ∀ i, Projector (E i)) (f : ∀ i, Projector (F i))
    (p : Projector P) (q : Projector Q)
    (ep : ∀ v, ∑ i, E i v = P v) (fq : ∀ v, ∑ i, F i v = Q v)
    (ov : Overlap P Q (3/5)) {d : ℝ} {x : Joint (I ⊕ I) V}
    (unit : ‖x‖ = 1) (err : ‖x-uniform x‖ ≤ d) (small : d ≤ 2*√(1/5)) :
    ‖jointHit E F x‖^2 ≤ (1+2*d)^2/5 := by
  have sq : (√(1/5))^2=1/5 := Real.sq_sqrt (by norm_num)
  have cal := calibrate e f p q ep fq ov (by norm_num) (Real.sqrt_nonneg (1/5))
    (by rw [card,sq];norm_num)
  have b := allowance (hit_proj e f) uniform_proj cal (Real.sqrt_nonneg _)
    (by positivity) (by linarith only [sq]) unit err small
  exact b.trans_eq (by
    rw [show √(1/5)+2*√(1/5)*d=√(1/5)*(1+2*d) by ring,mul_pow,sq]
    ring)

/-- Two settings with one projector apiece, c at most 3/5. -/
theorem two [Nonempty I] (card : Fintype.card I = 1)
    (e : ∀ i, Projector (E i)) (f : ∀ i, Projector (F i))
    (p : Projector P) (q : Projector Q)
    (ep : ∀ v, ∑ i, E i v = P v) (fq : ∀ v, ∑ i, F i v = Q v)
    (ov : Overlap P Q (3/5)) {d : ℝ} {x : Joint (I ⊕ I) V}
    (unit : ‖x‖ = 1) (err : ‖x-uniform x‖ ≤ d) (small : d ≤ √(1/5)) :
    ‖jointHit E F x‖^2 ≤ (2+d)^2/5 := by
  have sq : (√(1/5))^2=1/5 := Real.sq_sqrt (by norm_num)
  have hr : 0 ≤ 2*√(1/5) := by positivity
  have cal := calibrate e f p q ep fq ov (by norm_num) hr
    (by rw [card,mul_pow,sq];norm_num)
  have b := allowance (hit_proj e f) uniform_proj cal hr
    (Real.sqrt_nonneg _) (by linarith only [sq]) unit err small
  exact b.trans_eq (by
    rw [show 2*√(1/5)+√(1/5)*d=√(1/5)*(2+d) by ring,mul_pow,sq]
    ring)

end Register

end
end Choice353
#print axioms Choice353.quadratic
#print axioms Choice353.top_spec
#print axioms Choice353.born
#print axioms Choice353.contract
#print axioms Choice353.sequential
#print axioms Choice353.weighted
#print axioms Choice353.weighted_top
#print axioms Choice353.score
#print axioms Choice353.score_unit
#print axioms Choice353.compress
#print axioms Choice353.from_compression
#print axioms Choice353.compressed_eq
#print axioms Choice353.reverse_overlap
#print axioms Choice353.back
#print axioms Choice353.chain_norm
#print axioms Choice353.chain_mass
#print axioms Choice353.split_norm
#print axioms Choice353.split_inner
#print axioms Choice353.disk
#print axioms Choice353.arc
#print axioms Choice353.frontier
#print axioms Choice353.frontier_sq
#print axioms Choice353.allowance
#print axioms Choice353.controlled_proj
#print axioms Choice353.uniform_proj
#print axioms Choice353.controlled_mass
#print axioms Choice353.uniform_mass
#print axioms Choice353.resolution
#print axioms Choice353.hit_proj
#print axioms Choice353.joint_compression
#print axioms Choice353.calibrate
#print axioms Choice353.selector
#print axioms Choice353.eight
#print axioms Choice353.two
