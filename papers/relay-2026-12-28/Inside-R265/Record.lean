import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.NoncommRing
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open Set
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record265
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

/- R265. Directed link products; left multiplication is later transport.
No spectral-limit or finite-precision assumptions are discharged in this file. -/

section Grid
variable {M : Type*} [Monoid M]
def edgeBase (R : ℕ → ℕ → M) : ℕ → M
  | 0 => 1
  | n+1 => R n 0 * edgeBase R n

def frame (R L : ℕ → ℕ → M) (r : ℕ) : ℕ → M
  | 0 => edgeBase R r
  | l+1 => L r l * frame R L r l

def flat (R L : ℕ → ℕ → M) : Prop :=
  ∀ r l, L (r+1) l * R r l = R r (l+1) * L r l

inductive route (R L : ℕ → ℕ → M) : ℕ → ℕ → M → Prop where
  | origin : route R L 0 0 1
  | right {r l : ℕ} {V : M} : route R L r l V → route R L (r+1) l (R r l * V)
  | left {r l : ℕ} {V : M} : route R L r l V → route R L r (l+1) (L r l * V)

variable (R L : ℕ → ℕ → M)
theorem frame_right (h : flat R L) (r l : ℕ) :
    frame R L (r+1) l = R r l * frame R L r l := by
  induction l with
  | zero => rfl
  | succ l ih =>
    change L (r+1) l * frame R L (r+1) l = R r (l+1) * (L r l * frame R L r l)
    rw [ih,← mul_assoc,h r l,mul_assoc]

theorem frame_left (r l : ℕ) :
    frame R L r (l+1) = L r l * frame R L r l := rfl

theorem canonical_route (r l : ℕ) : route R L r l (frame R L r l) := by
  induction l with
  | zero =>
    induction r with
    | zero => exact .origin
    | succ n ih => exact .right ih
  | succ n ih => exact .left ih

theorem route_formula (h : flat R L) {r l : ℕ} {V : M} (p : route R L r l V) :
    V = frame R L r l := by
  induction p with
  | origin => rfl
  | right p ih => rw [ih,frame_right R L h]
  | left p ih => rw [ih,frame_left]

theorem path_independent (h : flat R L) {r l : ℕ} {U V : M}
    (p : route R L r l U) (q : route R L r l V) : U = V :=
  (route_formula R L h p).trans (route_formula R L h q).symm

theorem flat_of_paths (hc : ∀ r l, ∀ a b : M,
    a * frame R L r l = b * frame R L r l → a=b)
    (h : ∀ r l, ∀ a b, route R L r l a → route R L r l b → a=b) : flat R L := by
  intro r l
  apply hc r l
  rw [mul_assoc,mul_assoc]
  exact h _ _ _ _ (.left (.right (canonical_route R L r l)))
    (.right (.left (canonical_route R L r l)))
end Grid

section Score
variable {ι κ : Type*} [Fintype ι] [Fintype κ]
def energy (A : Matrix ι κ ℂ) : ℝ := ∑ i, ∑ j, ‖A i j‖^2

theorem energy_nonnegative (A : Matrix ι κ ℂ) : 0 ≤ energy A := by
  unfold energy
  exact Finset.sum_nonneg (fun _ _ => Finset.sum_nonneg (fun _ _ => sq_nonneg _))

theorem energy_zero (A : Matrix ι κ ℂ) : energy A = 0 ↔ A=0 := by
  constructor
  · intro h
    ext i j
    have hi : ∑ j, ‖A i j‖^2 ≤ energy A :=
      Finset.single_le_sum (f:=fun i => ∑ j, ‖A i j‖^2)
        (fun _ _ => Finset.sum_nonneg (fun _ _ => sq_nonneg _)) (Finset.mem_univ i)
    have hj : ‖A i j‖^2 ≤ ∑ j, ‖A i j‖^2 :=
      Finset.single_le_sum (f:=fun j => ‖A i j‖^2) (fun _ _ => sq_nonneg _) (Finset.mem_univ j)
    have hz : ‖A i j‖ = 0 := by nlinarith
    exact norm_eq_zero.mp hz
  · rintro rfl
    simp [energy]

theorem dark_iff_flat (A B : Matrix ι κ ℂ) (w : ℝ) (hw : 0 < w) :
    w * energy (A-B) = 0 ↔ A=B := by
  rw [mul_eq_zero,or_iff_right hw.ne',energy_zero,sub_eq_zero]

theorem score_pair {α β : Type*} [Fintype α] [Fintype β]
    (A B : Matrix ι κ ℂ) (C D : Matrix α β ℂ) {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    x*energy (A-B)+y*energy (C-D) = 0 ↔ A=B ∧ C=D := by
  rw [← dark_iff_flat A B x hx, ← dark_iff_flat C D y hy]
  have h1 := mul_nonneg hx.le (energy_nonnegative (A-B))
  have h2 := mul_nonneg hy.le (energy_nonnegative (C-D))
  constructor
  · intro h
    constructor <;> linarith
  · rintro ⟨h,g⟩
    linarith

theorem energy_scaling (A : Matrix ι κ ℂ) (c : ℂ) :
    energy (c • A) = ‖c‖^2 * energy A := by
  simp [energy,Finset.mul_sum,mul_pow]

omit [Fintype ι] [Fintype κ] in
theorem local_cancellation (A B : Matrix ι κ ℂ) (c s b : ℂ) :
    (c*s*s*b^3) • A + ((-s)*s*c*b^3) • B = (c*s^2*b^3) • (A-B) := by
  rw [show c*s*s*b^3 = c*s^2*b^3 by ring,
      show (-s)*s*c*b^3 = -(c*s^2*b^3) by ring,neg_smul,smul_sub,sub_eq_add_neg]

theorem bright_calibration {p q : ℝ} (hp : p ∈ Icc (0:ℝ) 1)
    (hq : q ∈ Icc (0:ℝ) 1) (h : p*q=1) : p=1 ∧ q=1 := by
  have a := mul_le_of_le_one_right hp.1 hq.2
  have b := mul_le_of_le_one_left hq.1 hp.2
  constructor <;> linarith [hp.2,hq.2]
end Score

section Local
variable {ι : Type*} [Fintype ι] [DecidableEq ι]

theorem branch_orthogonal (A B : Matrix ι ι ℂ)
    (h : Aᴴ*A=1) (h0 : Aᴴ*B=0) : B=0 := by
  have h' : A*Aᴴ=1 := mul_eq_one_comm.mp h
  calc
    B = (A * Aᴴ) * B := by rw [h',one_mul]
    _ = 0 := by rw [Matrix.mul_assoc,h0,mul_zero]

theorem block_separation (A B C D : Matrix ι ι ℂ)
    (h : Aᴴ*A+Cᴴ*C=1) (g : Aᴴ*B+Cᴴ*D=0) (f : Bᴴ*B+Dᴴ*D=1)
    (hc : energy C=0) : B=0 ∧ Aᴴ*A=1 ∧ Dᴴ*D=1 := by
  rw [energy_zero] at hc
  subst C
  simp at h g
  have b := branch_orthogonal A B h g
  subst B
  simp at f
  exact ⟨rfl,h,f⟩

theorem remove_frames (P Q A B : Matrix ι ι ℂ) (hp : Pᴴ*P=1) (hq : Q*Qᴴ=1)
    (h : P*A*Q=P*B*Q) : A=B := by
  have h' := congrArg (fun X => Pᴴ*X*Qᴴ) h
  simp only [← Matrix.mul_assoc,hp,one_mul] at h'
  simpa only [Matrix.mul_assoc,hq,mul_one] using h'

theorem dark_grid (R L : ℕ → ℕ → Matrix ι ι ℂ) (w : ℝ) (hw : 0 < w)
    (d : ∀ r l, w*energy (L (r+1) l * R r l - R r (l+1) * L r l) = 0)
    {r l : ℕ} {U V : Matrix ι ι ℂ} (p : route R L r l U) (q : route R L r l V) :
    U=V := by
  have h : flat R L := fun i j => (dark_iff_flat _ _ _ hw).mp (d i j)
  exact path_independent R L h p q

theorem trimer (a b c : ℂ) (h : a*b=1) (g : b*c=1) (f : c*a=1) :
    a=c ∧ a=b ∧ (a=1 ∨ a = -1) := by
  have e : a=c := by linear_combination c*h - a*g
  have d : a=b := by linear_combination b*f - a*g
  subst c
  subst b
  have p : (a-1)*(a+1)=0 := by linear_combination f
  exact ⟨rfl,rfl,(mul_eq_zero.mp p).imp sub_eq_zero.mp (fun h' => by linear_combination h')⟩

omit [Fintype ι] in
theorem pair_identity_scalar {κ : Type*} [DecidableEq κ] [Nonempty ι] [Nonempty κ]
    (A : Matrix ι ι ℂ) (B : Matrix κ κ ℂ)
    (h : ∀ i j k l, A i j * B k l = (1 : Matrix ι ι ℂ) i j * (1 : Matrix κ κ ℂ) k l) :
    ∃ a b : ℂ, a*b=1 ∧ A=a • (1 : Matrix ι ι ℂ) ∧ B=b • (1 : Matrix κ κ ℂ) := by
  obtain ⟨i⟩ := ‹Nonempty ι›
  obtain ⟨k⟩ := ‹Nonempty κ›
  have t : A i i * B k k = 1 := by simpa using h i i k k
  have hA : A i i ≠ 0 := by intro h'; rw [h',zero_mul] at t; exact zero_ne_one t
  have hB : B k k ≠ 0 := by intro h'; rw [h',mul_zero] at t; exact zero_ne_one t
  refine ⟨A i i,B k k,t,?_,?_⟩
  · ext x y
    simp only [Matrix.smul_apply,smul_eq_mul]
    apply mul_right_cancel₀ hB
    rw [h x y k k, Matrix.one_apply_eq,mul_one]
    linear_combination -((1 : Matrix ι ι ℂ) x y)*t
  · ext x y
    simp only [Matrix.smul_apply,smul_eq_mul]
    apply mul_left_cancel₀ hA
    rw [h i i x y,Matrix.one_apply_eq,one_mul,← mul_assoc,t,one_mul]
end Local

theorem earliest {M d t r s u v : ℕ} (hd : 1 ≤ d)
    (h : r=s+d) (g : u=v+d) (hu : u ≤ t) (hw : s+M ≤ v) :
    M+1 ≤ t ∧ M+d ≤ t := by omega

theorem earliest_extremes {M t r s u v : ℕ} (ht : t=M+1)
    (h : r=s+1) (g : u=v+1) (hu : u ≤ t) (hw : s+M ≤ v) :
    s=0 ∧ r=1 ∧ v=M ∧ u=M+1 := by omega

theorem gain_max {x : ℝ} (hx : 0 ≤ x) (h : x ≤ 1) :
    x^4*(1-x)^2 ≤ 16/729 := by
  have a : 0 ≤ x^2*(1-x) := mul_nonneg (sq_nonneg x) (sub_nonneg.mpr h)
  have b : x^2*(1-x) ≤ 4/27 := by
    nlinarith [mul_nonneg (sq_nonneg (3*x-2)) (show 0 ≤ 3*x+1 by linarith)]
  nlinarith [mul_nonneg (sub_nonneg.mpr b) (show 0 ≤ 4/27+x^2*(1-x) by linarith)]

theorem gain_at_optimum : (2/3:ℝ)^4*(1-2/3)^2=16/729 := by norm_num

/- Projective transport. Each group element represents a unitary class
modulo scalar phase. Only injectivity of the product representation is used. -/
section Clock
variable {G H K : Type*} [Group K]
variable (pair : G → H → K)
variable (A B : G) (F D : H) (J V : K)

def common : Prop := A=B ∧ F=D ∧ V*J=J*pair A D
def twoTicks : Prop :=
  V*J*pair A D = J*pair A D*pair A F ∧
  V*J*pair A D = J*pair A D*pair B D

theorem two_ticks_force
    (h : ∀ a b f d, pair a f=pair b d → a=b ∧ f=d)
    (ok : twoTicks pair A B F D J V) : common pair A B F D J V := by
  obtain ⟨x,y⟩ := h A B F D (mul_left_cancel (ok.1.symm.trans ok.2))
  refine ⟨x,y,?_⟩
  have m := ok.1
  rw [y] at m
  exact mul_right_cancel m

theorem common_passes (h : common pair A B F D J V) :
    twoTicks pair A B F D J V := by
  unfold twoTicks
  rw [h.2.2,← h.1,h.2.1]
  exact ⟨rfl,rfl⟩

theorem exact_clock_criterion (h : ∀ a b f d, pair a f=pair b d → a=b ∧ f=d) :
    twoTicks pair A B F D J V ↔ common pair A B F D J V :=
  ⟨two_ticks_force pair A B F D J V h,common_passes pair A B F D J V⟩

def oneStep (x : Bool × Bool) : K :=
  pair (if x.1 then A else B) (if x.2 then F else D)

theorem every_direction (h : common pair A B F D J V) (x : Bool × Bool) :
    oneStep pair A B F D x = pair A D := by
  unfold oneStep
  simp [← h.1,h.2.1]

theorem every_path (h : common pair A B F D J V) (p : List (Bool × Bool)) :
    (p.map (oneStep pair A B F D)).prod=(pair A D)^p.length := by
  induction p with
  | nil => simp
  | cons x xs ih => rw [List.map_cons,List.prod_cons,ih,every_direction pair A B F D J V h,
                          List.length_cons,pow_succ']

theorem store_power (C : K) (h : V*J=J*C) (t : ℕ) :
    V^t * J=J*C^t := by
  induction t with
  | zero => simp
  | succ n ih => rw [pow_succ,mul_assoc,h,← mul_assoc,ih,mul_assoc,pow_succ]

theorem tag_independent (h : common pair A B F D J V) (p : List (Bool × Bool))
    (T : ℕ) (le : p.length ≤ T) :
    V^(T-p.length) * J * (p.map (oneStep pair A B F D)).prod = J*(pair A D)^T := by
  rw [every_path pair A B F D J V h,store_power J V _ h.2.2, mul_assoc,← pow_add,Nat.sub_add_cancel le]

theorem finite_to_all (h : ∀ a b f d, pair a f=pair b d → a=b ∧ f=d)
    (ok : twoTicks pair A B F D J V) (p : List (Bool × Bool)) (T : ℕ)
    (le : p.length ≤ T) :
    V^(T-p.length) * J * (p.map (oneStep pair A B F D)).prod = J*(pair A D)^T :=
  tag_independent pair A B F D J V (two_ticks_force pair A B F D J V h ok) p T le

theorem clock_unique (X Y : K) (h1 : X*J=J*pair A D)
    (h2 : Y*J=J*pair A D) : X=Y := mul_right_cancel (h1.trans h2.symm)
end Clock

section Correction
variable {n : Type*} [DecidableEq n] [Fintype n]
theorem same_inverse (A B R : Matrix n n ℂ) (a b : ℂ) (ha : a ≠ 0)
    (hA : A*Aᴴ=1) (hB : B*Bᴴ=1)
    (p : R*A=a • (1 : Matrix n n ℂ)) (q : R*B=b • (1 : Matrix n n ℂ)) :
    Aᴴ=(a⁻¹*b) • Bᴴ := by
  have l : R=a • Aᴴ := by
    have e := congrArg (fun x => x*Aᴴ) p
    simpa only [Matrix.mul_assoc,hA,mul_one,smul_mul_assoc,one_mul] using e
  have r : R=b • Bᴴ := by
    have e := congrArg (fun x => x*Bᴴ) q
    simpa only [Matrix.mul_assoc,hB,mul_one,smul_mul_assoc,one_mul] using e
  rw [← smul_smul,← r,l,inv_smul_smul₀ ha]
end Correction

theorem from_average_loss {a b c z η : ℝ}
    (loss : a^2 + b^2 + c^2 ≤ 9*η)
    (h : 0 ≤ z) (hx : z ≤ a+c) (hy : z ≤ b+c) :
    z^2 ≤ 27*η/2 := by
  have h1 : 0 ≤ (a+b+2*c)-2*z := by linarith
  have h2 : 0 ≤ a+b+2*c+2*z := by linarith
  nlinarith [mul_nonneg h1 h2, sq_nonneg (a-b), sq_nonneg (2*a-c), sq_nonneg (2*b-c)]

theorem loss_over_horizon {η d δ T : ℝ}
    (h1 : δ ≤ T*d) (h2 : 0 ≤ δ) (h3 : d^2 ≤ 27*η) :
    δ^2 ≤ 27*T^2*η := by
  have ht : 0 ≤ T*d + δ := by linarith
  have hx : 0 ≤ T*d - δ := by linarith
  nlinarith [mul_nonneg ht hx, mul_le_mul_of_nonneg_left h3 (sq_nonneg T)]

theorem weighted_step {w s a b : ℝ} (hw : 0 < w) (hs : 0 < s) :
    (a + s*b)^2 / (w+s) ≤ a^2/w + s*b^2 := by
  field_simp
  nlinarith [mul_nonneg hs.le (sq_nonneg (a-w*b))]

theorem inversions (r l : ℕ) : r*l ≤ (r+l)^2/4 := by
  have h : 4*(r*l) ≤ (r+l)^2 := by
    have p : 4*((r:ℤ)*l) ≤ ((r:ℤ)+l)^2 := by nlinarith [sq_nonneg ((r:ℤ)-(l:ℤ))]
    exact_mod_cast p
  omega

end

#print axioms frame_right
#print axioms frame_left
#print axioms canonical_route
#print axioms route_formula
#print axioms path_independent
#print axioms flat_of_paths
#print axioms energy_nonnegative
#print axioms energy_zero
#print axioms dark_iff_flat
#print axioms score_pair
#print axioms energy_scaling
#print axioms local_cancellation
#print axioms bright_calibration
#print axioms branch_orthogonal
#print axioms block_separation
#print axioms remove_frames
#print axioms dark_grid
#print axioms trimer
#print axioms pair_identity_scalar
#print axioms earliest
#print axioms earliest_extremes
#print axioms gain_max
#print axioms gain_at_optimum
#print axioms two_ticks_force
#print axioms common_passes
#print axioms exact_clock_criterion
#print axioms every_direction
#print axioms every_path
#print axioms store_power
#print axioms tag_independent
#print axioms finite_to_all
#print axioms clock_unique
#print axioms same_inverse
#print axioms from_average_loss
#print axioms loss_over_horizon
#print axioms weighted_step
#print axioms inversions
end Record265
