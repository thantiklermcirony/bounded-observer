import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

import Mathlib.Tactic.LinearCombination

namespace Inside551
noncomputable section
open Finset
open scoped InnerProductSpace

variable {E G : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    [Group G] [Fintype G]

/-- z g is the state after a possible reassignment g. -/
structure Trial (G E : Type*) [Group G] [Fintype G]
    [NormedAddCommGroup E] [InnerProductSpace ℝ E] where
  z : G → E
  unit : ∀ g, ⟪z g,z g⟫_ℝ = 1
  cov : ∀ g a b, ⟪z (g*a),z (g*b)⟫_ℝ = ⟪z a,z b⟫_ℝ
  A : E →ₗ[ℝ] E
  test : ∀ x y, ⟪A x,y⟫_ℝ = ⟪A x,A y⟫_ℝ

variable (T : Trial G E)

def size (G : Type*) [Fintype G] : ℝ := Fintype.card G

def u : E := (size G)⁻¹ • ∑ i, T.z i

def p : ℝ := ⟪u T,u T⟫_ℝ

def accept (i : G) : ℝ := ⟪T.A (T.z i),T.A (T.z i)⟫_ℝ

def r : ℝ := accept T 1

def q : ℝ := (∑ i, accept T i) / size G

def cross : ℝ := ⟪T.A (T.z 1),u T⟫_ℝ

def lower (m a b : ℝ) : ℝ :=
  b/m + (max 0 (|m*a - 1| * Real.sqrt b - m * Real.sqrt (a*(1-a)*(1-b))))^2 /
    (m*(m-1))

theorem cs (v w : E) : ⟪v,w⟫_ℝ^2 ≤ ⟪v,v⟫_ℝ * ⟪w,w⟫_ℝ := by
  simpa only [real_inner_self_eq_norm_sq, mul_pow, sq_abs] using
    pow_le_pow_left₀ (abs_nonneg _) (abs_real_inner_le_norm v w) 2

theorem size_pos (K : Type*) [Group K] [Fintype K] : 0 < size K := by
  unfold size
  exact_mod_cast Fintype.card_pos

theorem common (g : G) : ⟪u T,T.z g⟫_ℝ = ⟪u T,T.z 1⟫_ℝ := by
  unfold u
  rw [real_inner_smul_left,real_inner_smul_left,sum_inner,sum_inner]
  have perm := Equiv.sum_comp (Equiv.mulLeft g) (fun i => ⟪T.z i,T.z g⟫_ℝ)
  rw [← perm]
  congr 1
  apply sum_congr rfl
  intro i _
  change ⟪T.z (g*i),T.z g⟫_ℝ = ⟪T.z i,T.z 1⟫_ℝ
  simpa only [mul_one] using T.cov g i 1

theorem mean_first : ⟪u T,T.z 1⟫_ℝ = p T := by
  have pos := size_pos G
  change _ = ⟪u T,(size G)⁻¹ • ∑ i,T.z i⟫_ℝ
  rw [real_inner_smul_right,inner_sum]
  have he : ∑ i, ⟪u T,T.z i⟫_ℝ = size G * ⟪u T,T.z 1⟫_ℝ := by
    calc
      _ = ∑ _i : G, ⟪u T,T.z 1⟫_ℝ := sum_congr rfl fun i _ => common T i
      _ = _ := by simp [size]
  rw [he,inv_mul_cancel_left₀ pos.ne']

theorem accept_first : ⟪T.A (T.z 1),T.z 1⟫_ℝ = r T := T.test _ _

theorem p_range : 0 ≤ p T ∧ p T ≤ 1 := by
  have s := cs (u T) (T.z 1)
  rw [mean_first,T.unit] at s
  change p T ^ 2 ≤ p T * 1 at s
  exact ⟨real_inner_self_nonneg,by nlinarith⟩

theorem r_range : 0 ≤ r T ∧ r T ≤ 1 := by
  have s := cs (T.A (T.z 1)) (T.z 1)
  rw [accept_first,T.unit] at s
  change r T ^ 2 ≤ r T * 1 at s
  exact ⟨real_inner_self_nonneg,by nlinarith⟩

theorem centered (z v w : E) (hz : ⟪z,z⟫_ℝ = 1)
    (hv : ⟪v,z⟫_ℝ = ⟪v,v⟫_ℝ) (hw : ⟪w,z⟫_ℝ = ⟪w,w⟫_ℝ) :
    (⟪v,w⟫_ℝ - ⟪w,w⟫_ℝ * ⟪v,v⟫_ℝ)^2 ≤
      ⟪v,v⟫_ℝ * (⟪w,w⟫_ℝ * (1-⟪w,w⟫_ℝ) * (1-⟪v,v⟫_ℝ)) := by
  have h := cs (v - ⟪v,v⟫_ℝ • z) (w - ⟪w,w⟫_ℝ • z)
  simp only [inner_sub_left, inner_sub_right, real_inner_smul_left, real_inner_smul_right,
    hz, real_inner_comm v z, real_inner_comm w z, hv, hw] at h
  linarith

theorem first_bound : (cross T - p T * r T)^2 ≤
    r T * (p T * (1-p T) * (1-r T)) :=
  centered (T.z 1) (T.A (T.z 1)) (u T) (T.unit _) (T.test _ _) (mean_first T)

theorem letter_sum :
    ∑ i, ⟪T.A (T.z 1), T.z i⟫_ℝ = size G * cross T := by
  unfold cross u
  rw [real_inner_smul_right,inner_sum,mul_inv_cancel_left₀ (size_pos G).ne']

theorem second_bound :
    (size G * cross T - r T)^2 ≤ r T * ((size G-1) * (size G*q T-r T)) := by
  classical
  let S := (univ : Finset G).erase 1
  have h := sum_sq_le_sum_mul_sum_of_sq_le_mul S
    (r:=fun i => ⟪T.A (T.z 1),T.z i⟫_ℝ) (f:=fun _ => r T) (g:=accept T)
    (fun i _ => (r_range T).1) (fun i _ => real_inner_self_nonneg)
    (fun i _ => by rw [T.test]; exact cs (T.A (T.z 1)) (T.A (T.z i)))
  have card : (S.card:ℝ) = size G-1 := by
    unfold S size
    rw [card_erase_of_mem (mem_univ _), card_univ,Nat.cast_sub (Fintype.card_pos : 0 < Fintype.card G)]
    simp
  have sc : ∑ i ∈ S, ⟪T.A (T.z 1),T.z i⟫_ℝ = size G * cross T - r T := by
    rw [← letter_sum, ← accept_first]
    exact (eq_sub_iff_add_eq).mpr (sum_erase_add _ _ (mem_univ _))
  have sa : ∑ i ∈ S, accept T i = size G * q T - r T := by
    unfold q r
    rw [mul_comm (size G), div_mul_cancel₀ _ (size_pos G).ne']
    exact (eq_sub_iff_add_eq).mpr (sum_erase_add _ _ (mem_univ _))
  rw [sc,sa,sum_const,nsmul_eq_mul,card] at h
  linarith

theorem q_nonneg : 0 ≤ q T :=
  div_nonneg (sum_nonneg fun _ _ => real_inner_self_nonneg) (size_pos G).le

theorem scalar_bound {m a b c x : ℝ} (hm : 1 < m)
    (hb : 0 ≤ b) (hc : 0 ≤ c)
    (h : (x-a*b)^2 ≤ b*(a*(1-a)*(1-b)))
    (g : (m*x-b)^2 ≤ b*((m-1)*(m*c-b))) :
    lower m a b ≤ c := by
  have pm : 0 < m := by linarith
  have dm : 0 < m-1 := by linarith
  rcases hb.eq_or_lt with z | pb
  · subst b
    have hh : 0 ≤ m * Real.sqrt (a * (1-a) * (1-0)) := by positivity
    unfold lower
    rw [Real.sqrt_zero,mul_zero,zero_sub,max_eq_left (neg_nonpos.mpr hh)]
    simpa using hc
  have xg : 0 ≤ (m-1)*(m*c-b) :=
    nonneg_of_mul_nonneg_right (le_trans (sq_nonneg _) g) pb
  have k := Real.abs_le_sqrt h
  have l := Real.abs_le_sqrt g
  rw [Real.sqrt_mul hb] at k l
  have z : |(m*a-1)*b| ≤ |m*x-b| + m*|x-a*b| := by
    rw [show (m*a-1)*b = (m*x-b) + -(m*(x-a*b)) by ring]
    simpa only [abs_neg,abs_mul,abs_of_pos pm] using abs_add_le (m*x-b) (-(m*(x-a*b)))
  rw [abs_mul,abs_of_pos pb] at z
  have cut : |m*a-1| * Real.sqrt b - m*Real.sqrt (a*(1-a)*(1-b))
      ≤ Real.sqrt ((m-1)*(m*c-b)) := by
    apply (mul_le_mul_iff_left₀ (Real.sqrt_pos.mpr pb)).mp
    have eq := Real.sq_sqrt hb
    linarith [mul_le_mul_of_nonneg_left k pm.le,
      congrArg (fun t => |m*a-1| * t) eq]
  have last := pow_le_pow_left₀ (le_max_left 0 _)
    (max_le (Real.sqrt_nonneg _) cut) 2
  rw [Real.sq_sqrt xg] at last
  unfold lower
  rw [← le_sub_iff_add_le', div_le_iff₀ (mul_pos pm dm)]
  convert last using 1
  field_simp

theorem lower_bound (hm : 1 < size G) : lower (size G) (p T) (r T) ≤ q T :=
  scalar_bound hm (r_range T).1
    (q_nonneg T) (first_bound T) (second_bound T)

def reject : Trial G E where
  z := T.z
  unit := T.unit
  cov := T.cov
  A := LinearMap.id - T.A
  test := by
    intro v w
    simp only [LinearMap.sub_apply,LinearMap.id_apply,inner_sub_left,inner_sub_right]
    have h : ⟪v,T.A w⟫_ℝ = ⟪T.A v,T.A w⟫_ℝ := by
      rw [real_inner_comm (T.A w), T.test,real_inner_comm (T.A v)]
    rw [h]
    ring

theorem rejected (g : G) : accept (reject T) g = 1-accept T g := by
  unfold accept
  rw [← (reject T).test]
  change ⟪T.z g - T.A (T.z g),T.z g⟫_ℝ = _
  rw [inner_sub_left,T.unit,T.test]

theorem reject_mean : q (reject T) = 1-q T := by
  unfold q
  simp_rw [rejected]
  rw [sum_sub_distrib,sub_div]
  have he : (∑ _ : G, (1:ℝ)) = size G := by simp [size]
  rw [he,div_self (size_pos G).ne']

theorem reassign (hm : 1 < size G) :
    lower (size G) (p T) (r T) ≤ q T ∧ q T ≤ 1 - lower (size G) (p T) (1-r T) := by
  refine ⟨lower_bound T hm,?_⟩
  have h := lower_bound (reject T) hm
  rw [reject_mean,show r (reject T) = 1 - r T from rejected T 1] at h
  exact le_sub_comm.mp h

theorem random_floor (hm : 1 < size G) : r T / size G ≤ q T := by
  apply le_trans _ (lower_bound T hm)
  unfold lower
  exact le_add_of_nonneg_right (div_nonneg (sq_nonneg _) (mul_pos (size_pos G) (sub_pos.mpr hm)).le)

theorem one_clean (h : p T = 1) : q T = r T := by
  have pos := size_pos G
  have g : ∀ W : Trial G E, p W = 1 → r W ≤ q W := by
    intro W hw
    have f := first_bound W
    rw [hw] at f
    have hh : cross W = r W := by nlinarith
    have bound := second_bound W
    rw [hh] at bound
    by_cases hs : size G = 1
    · rw [hs] at bound
      have hh1 : Fintype.card G = 1 := by
        unfold size at hs
        exact_mod_cast hs
      have su : Subsingleton G := Fintype.card_le_one_iff_subsingleton.mp hh1.le
      unfold q
      rw [hs,div_one,Finset.sum_eq_single 1]
      · exact le_rfl
      · intro i _ hi
        exact False.elim (hi (Subsingleton.elim _ _))
      · simp
    have sm : 1 < size G := by
      have he : (1:ℝ) ≤ size G := by unfold size; exact_mod_cast (Fintype.card_pos : 0 < Fintype.card G)
      exact lt_of_le_of_ne he (Ne.symm hs)
    rcases (r_range W).1.eq_or_lt with zero | hr
    · rw [← zero]; exact q_nonneg W
    apply (mul_le_mul_iff_right₀ (mul_pos hr (mul_pos pos (sub_pos.mpr sm)))).mp
    linarith
  have rev := g (reject T) h
  rw [reject_mean,show r (reject T) = 1 - r T from rejected T 1] at rev
  exact le_antisymm (by linarith) (g T h)

open scoped Classical

abbrev Space (G : Type*) := EuclideanSpace ℝ (Option (Option G))

def axis (i : Option (Option G)) : Space G := EuclideanSpace.single i 1

def hub (G : Type*) [Fintype G] : Space G := axis none

def pad (G : Type*) [Fintype G] : Space G := axis (some none)

def leaf (g : G) : Space G := axis (some (some g))

def mid (G : Type*) [Fintype G] : Space G := (size G)⁻¹ • ∑ i : G, leaf i

def ray (i : G) : Space G :=
  Real.sqrt (size G/(size G-1)) • (leaf i - mid G)

def states (a : ℝ) (i : G) : Space G :=
  Real.sqrt a • hub G + Real.sqrt (1-a) • ray i

omit [Group G] in
theorem axis_dot (i j : Option (Option G)) :
    ⟪axis i,axis j⟫_ℝ = if i=j then 1 else 0 := by
  simp [axis, EuclideanSpace.inner_single_left,PiLp.single_apply]

omit [Group G] in
theorem mid_leaf (i : G) : ⟪mid G,leaf i⟫_ℝ = (size G)⁻¹ := by
  simp [mid,real_inner_smul_left,sum_inner,leaf,axis_dot]

theorem mid_mid (K : Type*) [Group K] [Fintype K] :
    ⟪mid K,mid K⟫_ℝ = (size K)⁻¹ := by
  change ⟪mid K, (size K)⁻¹ • ∑ i : K, leaf i⟫_ℝ = _
  rw [real_inner_smul_right,inner_sum]
  simp_rw [mid_leaf]
  rw [sum_const,nsmul_eq_mul,card_univ]
  change (size K)⁻¹ * (size K * (size K)⁻¹) = _
  rw [mul_inv_cancel₀ (size_pos K).ne',mul_one]

theorem ray_dot (hm : 1 < size G) (i j : G) :
    ⟪ray i,ray j⟫_ℝ = if i=j then 1 else -(size G-1)⁻¹ := by
  have e : (Real.sqrt (size G / (size G-1))) ^ 2 = size G / (size G-1) :=
    Real.sq_sqrt (div_nonneg (size_pos G).le (sub_pos.mpr hm).le)
  unfold ray
  rw [real_inner_smul_left,real_inner_smul_right,← mul_assoc,← sq,e]
  rw [inner_sub_left,inner_sub_right,inner_sub_right,mid_leaf,mid_mid,
    real_inner_comm (mid G) (leaf i),mid_leaf]
  have p0 := size_pos G
  have p1 : 0 < size G - 1 := by linarith
  by_cases hij : i = j
  · subst j
    simp only [leaf,axis_dot,ite_true]
    field_simp
    ring
  · simp [leaf,axis_dot,hij]
    field_simp



omit [Group G] in
theorem ray_hub (g : G) : ⟪ray g,hub G⟫_ℝ = 0 := by
  simp [ray,mid,real_inner_smul_left,inner_sub_left,sum_inner,leaf,hub,axis_dot]

omit [Group G] in
theorem ray_pad (g : G) : ⟪ray g,pad G⟫_ℝ = 0 := by
  simp [ray,mid,real_inner_smul_left,inner_sub_left,sum_inner,leaf,pad,axis_dot]

def combo (a b c : ℝ) (i : G) : Space G :=
  a • hub G + b • ray i + c • pad G

theorem combo_dot (hm : 1 < size G) (a b c e f h : ℝ) (i j : G) :
    ⟪combo a b c i,combo e f h j⟫_ℝ =
      a*e+b*f*(if i=j then 1 else -(size G-1)⁻¹)+c*h := by
  have hh : ⟪hub G,hub G⟫_ℝ = 1 := by simp only [hub,axis_dot,ite_true]
  have hp : ⟪hub G,pad G⟫_ℝ = 0 := by simp [hub,pad,axis_dot]
  have pp : ⟪pad G,pad G⟫_ℝ = 1 := by simp only [pad,axis_dot,ite_true]
  simp only [combo,inner_add_left,inner_add_right,real_inner_smul_left,real_inner_smul_right,
    hh,hp,pp,real_inner_comm (hub G) (pad G),real_inner_comm (ray j) (hub G),
    real_inner_comm (ray j) (pad G),ray_hub,ray_pad,ray_dot hm]
  ring

omit [Group G] in
theorem states_combo (a : ℝ) (i : G) :
    states a i = combo (Real.sqrt a) (Real.sqrt (1-a)) 0 i := by
  simp [states,combo]

theorem states_dot (hm : 1 < size G) {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1) (i j : G) :
    ⟪states a i,states a j⟫_ℝ =
      a + (1-a)*(if i=j then 1 else -(size G-1)⁻¹) := by
  rw [states_combo,states_combo,combo_dot hm,Real.mul_self_sqrt ha,
    Real.mul_self_sqrt (sub_nonneg.mpr ha'),zero_mul,add_zero]

def line (w : E) : E →ₗ[ℝ] E where
  toFun x := ⟪w,x⟫_ℝ • w
  map_add' x y := by rw [inner_add_right,add_smul]
  map_smul' c x := by simp [real_inner_smul_right,mul_smul]

theorem line_project (w : E) (hw : ⟪w,w⟫_ℝ = 1) (x y : E) :
    ⟪line w x,y⟫_ℝ = ⟪line w x,line w y⟫_ℝ := by
  change ⟪⟪w,x⟫_ℝ • w,y⟫_ℝ = ⟪⟪w,x⟫_ℝ • w,⟪w,y⟫_ℝ • w⟫_ℝ
  rw [real_inner_smul_left,real_inner_smul_left,real_inner_smul_right,hw,mul_one]

def aim (K : Type*) [Group K] [Fintype K] (a b t : ℝ) : Space K :=
  combo (Real.sqrt b * Real.sqrt a + t * Real.sqrt (1-a))
    (Real.sqrt b * Real.sqrt (1-a) - t * Real.sqrt a) (Real.sqrt (1-b-t^2)) (1 : K)

theorem aim_norm (hm : 1 < size G) {a b t : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hb : 0 ≤ b) (ht : t^2 ≤ 1-b) : ⟪aim G a b t,aim G a b t⟫_ℝ = 1 := by
  unfold aim
  rw [combo_dot hm,ite_eq_left rfl,Real.mul_self_sqrt (sub_nonneg.mpr ht)]
  linear_combination
    ((Real.sqrt b)^2 + t^2) * Real.sq_sqrt ha +
    ((Real.sqrt b)^2 + t^2) * Real.sq_sqrt (sub_nonneg.mpr ha') + Real.sq_sqrt hb

theorem aim_hit (hm : 1 < size G) {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1) (b t : ℝ) :
    ⟪aim G a b t,states a 1⟫_ℝ = Real.sqrt b := by
  unfold aim
  rw [states_combo,combo_dot hm,ite_eq_left rfl]
  linear_combination Real.sqrt b * Real.sq_sqrt ha +
    Real.sqrt b * Real.sq_sqrt (sub_nonneg.mpr ha')

theorem aim_miss (hm : 1 < size G) {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1) (b t : ℝ)
    (g : G) (hg : g ≠ 1) :
    ⟪aim G a b t,states a g⟫_ℝ =
      ((size G*a-1)*Real.sqrt b + size G*Real.sqrt a*Real.sqrt (1-a)*t)/(size G-1) := by
  unfold aim
  rw [states_combo,combo_dot hm,ite_eq_right (Ne.symm hg)]
  have h1 := sub_pos.mpr hm
  apply (eq_div_iff h1.ne').mpr
  rw [add_mul,add_mul,mul_assoc _ (-(size G-1)⁻¹),neg_mul,inv_mul_cancel₀ h1.ne']
  linear_combination (size G-1) * Real.sqrt b * Real.sq_sqrt ha -
    Real.sqrt b * Real.sq_sqrt (sub_nonneg.mpr ha')

theorem partition_sum (v : G → ℝ) (x y : ℝ) (h : v 1 = x)
    (h' : ∀ g : G, g ≠ 1 → v g = y) : ∑ g, v g = x + (size G-1)*y := by
  have card : ((univ.erase (1 : G)).card:ℝ) = size G-1 := by
    unfold size
    rw [card_erase_of_mem (mem_univ _), card_univ,Nat.cast_sub (Fintype.card_pos : 0 < Fintype.card G)]
    simp
  rw [← sum_erase_add _ _ (mem_univ 1), h,add_comm]
  congr 1
  rw [sum_congr (s₂:=univ.erase (1:G)) (g:=fun _ => y) rfl
    (fun i hi => h' i (mem_erase.mp hi).1),sum_const,nsmul_eq_mul,card]

theorem choose_nonneg {x c b : ℝ} (hx : 0 ≤ x) (hc : 0 ≤ c) (hb : b ≤ 1) :
    ∃ t : ℝ, t^2 ≤ 1-b ∧ x+c*t=max 0 (x-c*Real.sqrt (1-b)) := by
  have hs := Real.sq_sqrt (sub_nonneg.mpr hb)
  by_cases h : c*Real.sqrt (1-b) ≤ x
  · exact ⟨-Real.sqrt (1-b),by rw [neg_sq,hs],by rw [max_eq_right (sub_nonneg.mpr h),mul_neg,sub_eq_add_neg x]⟩
  have h' := lt_of_not_ge h
  have pos : 0 < c := lt_of_le_of_ne hc (by
    intro he
    rw [← he,zero_mul] at h'
    linarith)
  have lt : x/c < Real.sqrt (1-b) := (div_lt_iff₀ pos).mpr (by rw [mul_comm]; exact h')
  refine ⟨-(x/c),?_,?_⟩
  · rw [neg_sq,← hs]
    exact pow_le_pow_left₀ (div_nonneg hx hc) lt.le 2
  · rw [max_eq_left (sub_nonpos.mpr h'.le),mul_neg,mul_div_cancel₀ _ pos.ne',add_neg_cancel]

theorem choose_sq (x : ℝ) {c b : ℝ} (hc : 0 ≤ c) (hb : b ≤ 1) :
    ∃ t : ℝ, t^2 ≤ 1-b ∧ (x+c*t)^2=(max 0 (|x|-c*Real.sqrt (1-b)))^2 := by
  obtain ⟨t,ht,he⟩ := choose_nonneg (abs_nonneg x) hc hb
  rw [← he]
  rcases le_total 0 x with h|h
  · exact ⟨t,ht,by rw [abs_of_nonneg h]⟩
  · exact ⟨-t,by rwa [neg_sq],by rw [abs_of_nonpos h];ring⟩

def model (hm : 1 < size G) {a b t : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hb : 0 ≤ b) (ht : t^2 ≤ 1-b) : Trial G (Space G) where
  z := states a
  unit := by
    intro i
    rw [states_dot hm ha ha',ite_eq_left rfl]
    ring
  cov := by
    intro k i j
    rw [states_dot hm ha ha',states_dot hm ha ha']
    simp only [mul_right_inj]
  A := line (aim G a b t)
  test := line_project _ (aim_norm hm ha ha' hb ht)

theorem model_p (hm : 1 < size G) {a b t : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hb : 0 ≤ b) (ht : t^2 ≤ 1-b) : p (model hm ha ha' hb ht) = a := by
  rw [← mean_first,u,real_inner_smul_left,sum_inner]
  change (size G)⁻¹ * ∑ i : G, ⟪states a i,states a 1⟫_ℝ = _
  have hh : ⟪states a (1:G),states a 1⟫_ℝ = 1 := (model hm ha ha' hb ht).unit 1
  have hn : ∀ i : G, i ≠ 1 → ⟪states a i,states a 1⟫_ℝ = a+(1-a)*(-(size G-1)⁻¹) := by
    intro i hi
    rw [states_dot hm ha ha',ite_eq_right hi]
  rw [partition_sum _ _ _ hh hn]
  have hp := size_pos G
  have hs := sub_pos.mpr hm
  field_simp
  ring

theorem model_accept (hm : 1 < size G) {a b t : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (hb : 0 ≤ b) (ht : t^2 ≤ 1-b) (i : G) :
    accept (model hm ha ha' hb ht) i = ⟪aim G a b t,states a i⟫_ℝ^2 := by
  unfold accept
  rw [← (model hm ha ha' hb ht).test]
  change ⟪⟪aim G a b t,states a i⟫_ℝ • aim G a b t,states a i⟫_ℝ = _
  rw [real_inner_smul_left,sq]

theorem lower_attained (K : Type*) [Group K] [Fintype K] (hm : 1 < size K)
    {a b : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1) (hb : 0 ≤ b) (hb' : b ≤ 1) :
    ∃ W : Trial K (Space K), p W = a ∧ r W = b ∧ q W = lower (size K) a b := by
  have ha0 := sub_nonneg.mpr ha'
  have hp := size_pos K
  have hs := sub_pos.mpr hm
  obtain ⟨t,ht,hc⟩ := choose_sq ((size K*a-1)*Real.sqrt b)
    (show 0 ≤ size K*Real.sqrt a*Real.sqrt (1-a) by positivity) hb'
  let W := model hm ha ha' hb ht
  have hh : accept W 1 = b := by
    rw [show W = model hm ha ha' hb ht from rfl,model_accept,aim_hit hm ha ha',Real.sq_sqrt hb]
  refine ⟨W,model_p hm ha ha' hb ht,hh,?_⟩
  have hn : ∀ i : K, i ≠ 1 → accept W i =
      (((size K*a-1)*Real.sqrt b+size K*Real.sqrt a*Real.sqrt (1-a)*t)/(size K-1))^2 := by
    intro i hi
    unfold W
    rw [model_accept,aim_miss hm ha ha' b t i hi]
  unfold q lower
  rw [partition_sum _ _ _ hh hn,div_pow,hc,abs_mul,abs_of_nonneg (Real.sqrt_nonneg b),
    Real.sqrt_mul (mul_nonneg ha ha0),Real.sqrt_mul ha,← mul_assoc (size K) _ (Real.sqrt (1-b)),← mul_assoc (size K) (Real.sqrt a)]
  field_simp

theorem upper_attained (K : Type*) [Group K] [Fintype K] (hm : 1 < size K)
    {a b : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1) (hb : 0 ≤ b) (hb' : b ≤ 1) :
    ∃ W : Trial K (Space K), p W = a ∧ r W = b ∧ q W = 1-lower (size K) a (1-b) := by
  obtain ⟨W,hw,hr,hq⟩ := lower_attained K hm ha ha' (sub_nonneg.mpr hb') (sub_le_self 1 hb)
  refine ⟨reject W,hw,?_,by rw [reject_mean,hq]⟩
  rw [show r (reject W) = 1-r W from rejected W 1,hr,sub_sub_cancel]

end
end Inside551

#print axioms Inside551.cs
#print axioms Inside551.size_pos
#print axioms Inside551.common
#print axioms Inside551.mean_first
#print axioms Inside551.accept_first
#print axioms Inside551.p_range
#print axioms Inside551.r_range
#print axioms Inside551.centered
#print axioms Inside551.first_bound
#print axioms Inside551.letter_sum
#print axioms Inside551.second_bound
#print axioms Inside551.q_nonneg
#print axioms Inside551.scalar_bound
#print axioms Inside551.lower_bound
#print axioms Inside551.rejected
#print axioms Inside551.reject_mean
#print axioms Inside551.reassign
#print axioms Inside551.random_floor
#print axioms Inside551.one_clean
#print axioms Inside551.axis_dot
#print axioms Inside551.mid_leaf
#print axioms Inside551.mid_mid
#print axioms Inside551.ray_dot
#print axioms Inside551.ray_hub
#print axioms Inside551.ray_pad
#print axioms Inside551.combo_dot
#print axioms Inside551.states_combo
#print axioms Inside551.states_dot
#print axioms Inside551.line_project
#print axioms Inside551.aim_norm
#print axioms Inside551.aim_hit
#print axioms Inside551.aim_miss
#print axioms Inside551.partition_sum
#print axioms Inside551.choose_nonneg
#print axioms Inside551.choose_sq
#print axioms Inside551.model_p
#print axioms Inside551.model_accept
#print axioms Inside551.lower_attained
#print axioms Inside551.upper_attained
