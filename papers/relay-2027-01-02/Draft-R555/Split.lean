import Archive
import Markers

namespace Inside555
open InsideKernel.Reconstruction Inside547 Inside553 Finset
noncomputable section

/-- Common additions may introduce a repeatable background. -/
structure PairRead (V : Type) [AddCommMonoid V] where
  f : V → ℝ
  a : V → ℝ
  r : V → V → ℝ
  nonneg : ∀ x y, 0 ≤ r x y
  total : ∀ x y, f x + f y = a (x+y) + r x y
  common : ∀ x y t, r (x+t) (y+t) - r x y = r t t - r 0 0

variable {V : Type} [AddCommMonoid V] (D : PairRead V)

def cross (x y : V) : ℝ := (D.f (x+y) - D.f x - D.f y + D.f 0)/2

def drift (x : V) : ℝ := D.f x - D.f 0 - cross D x x

theorem symm_cross (x y : V) : cross D x y = cross D y x := by
  unfold cross
  rw [add_comm x y]
  ring

theorem third (x y t : V) :
    D.f (x+y+t) - D.f (x+y) - D.f (x+t) - D.f (y+t)
      + D.f x + D.f y + D.f t - D.f 0 = 0 := by
  have h := D.total (x+t) (y+t)
  rw [add_add_add_comm x t y t] at h
  have k := D.total ((x+y)+t) (0+t)
  rw [add_add_add_comm (x+y) t 0 t, add_zero] at k
  have l := D.total (x+y) 0
  rw [add_zero] at l
  have d := D.common (x+y) 0 t
  simp only [zero_add] at k d
  linarith only [h,k,l,d,D.total x y,D.common x y t]

theorem cross_left (x y t : V) : cross D (x+y) t = cross D x t + cross D y t := by
  unfold cross
  linarith only [third D x y t]

theorem cross_right (x y t : V) : cross D t (x+y) = cross D t x + cross D t y := by
  rw [symm_cross D t, cross_left, symm_cross D x, symm_cross D y]

def lin (x : V) : V →+ ℝ where
  toFun := fun y => cross D y x
  map_zero' := by simp [cross]
  map_add' := fun y z => cross_left D y z x

def residual : V →+ ℝ where
  toFun := drift D
  map_zero' := by simp [drift,cross]
  map_add' := by
    intro x y
    unfold drift
    rw [cross_left, cross_right, cross_right, symm_cross D y x]
    unfold cross
    ring

def background : V →+ ℝ where
  toFun := fun x => D.r x x - D.r 0 0
  map_zero' := sub_self _
  map_add' := by
    intro x y
    linarith only [D.common x x y]

theorem duplicate (x : V) :
    residual D x = 0 ↔ D.f (x+x) - D.f 0 = 4*(D.f x-D.f 0) := by
  change drift D x = 0 ↔ _
  unfold drift cross
  constructor <;> intro h <;> linarith only [h]

theorem split_score (x : V) :
    D.f x = D.f 0 + residual D x + cross D x x := by
  change _ = D.f 0 + drift D x + _
  unfold drift
  ring

def diff (x y : V) : ℝ := cross D x x + cross D y y - 2 * cross D x y

theorem doubled (x y : V) :
    D.r (x+x) (y+y) = 2 * diff D x y + background D (x+y) + D.r 0 0 := by
  have h := D.total (x+x) (y+y)
  rw [add_add_add_comm x x y y] at h
  change _ = 2 * diff D x y + (D.r (x+y) (x+y) - D.r 0 0) + D.r 0 0
  unfold diff cross
  linarith only [h,D.total (x+y) (x+y)]

theorem scale_cross (x y : V) (n : ℕ) :
    cross D (n • x) (n • y) = (n:ℝ)^2 * cross D x y := by
  have a (u v : V) : cross D (n • u) v = (n:ℝ) * cross D u v := by
    change lin D v (n • u) = (n:ℝ) * lin D v u
    rw [map_nsmul, nsmul_eq_mul]
  rw [a,symm_cross D x,a,symm_cross D y]
  ring

theorem repeated (x y : V) (n : ℕ) :
    D.r (n • x + n • x) (n • y + n • y) =
      (n:ℝ)^2 * (2 * diff D x y) + n * background D (x+y) + D.r 0 0 := by
  rw [doubled, ← smul_add, map_nsmul, nsmul_eq_mul]
  unfold diff
  rw [scale_cross, scale_cross, scale_cross]
  ring

theorem positive_diff (x y : V) : 0 ≤ diff D x y := by
  suffices h : 0 ≤ 2 * diff D x y by linarith only [h]
  apply limiting _ (background D (x+y) + D.r 0 0)
  intro n
  have h := D.nonneg (n • x + n • x) (n • y + n • y)
  rw [repeated] at h
  cases n with
  | zero => simp
  | succ n =>
    push_cast at *
    nlinarith only [h, mul_nonneg (Nat.cast_nonneg (α:=ℝ) n) (D.nonneg 0 0)]

variable {I : Type} [Fintype I]

def bundle (x : I → V) (n : I → ℕ) := ∑ i, n i • x i

theorem expand (x : I → V) (m n : I → ℕ) :
    cross D (bundle x m) (bundle x n) =
      ∑ i, ∑ j, (m i : ℝ) * n j * cross D (x i) (x j) := by
  have ev (z : V) (k : I → ℕ) :
      cross D (bundle x k) z = ∑ i, (k i : ℝ) * cross D (x i) z := by
    change lin D z (∑ i, k i • x i) = ∑ i, (k i : ℝ) * lin D z (x i)
    simp only [map_sum,map_nsmul,nsmul_eq_mul]
  rw [ev]
  apply sum_congr rfl
  intro i _
  rw [symm_cross D (x i),ev,mul_sum]
  apply sum_congr rfl
  intro j _
  rw [symm_cross D (x j), mul_assoc]

theorem count_score (x : I → V) (n : I → ℕ) :
    D.f (bundle x n) = D.f 0 + (∑ i, (n i : ℝ) * residual D (x i)) +
      ∑ i, ∑ j, (n i : ℝ) * n j * cross D (x i) (x j) := by
  rw [split_score D (bundle x n),expand]
  simp only [bundle,map_sum,map_nsmul,nsmul_eq_mul]

theorem signed (x : I → V) (m n : I → ℕ) :
    diff D (bundle x m) (bundle x n) =
      quad (fun i j => cross D (x i) (x j)) (fun i => (m i : ℝ) - n i) := by
  have h : diff D (bundle x m) (bundle x n) =
      cross D (bundle x m) (bundle x m) + cross D (bundle x n) (bundle x n)
      - cross D (bundle x m) (bundle x n) - cross D (bundle x n) (bundle x m) := by
    unfold diff
    rw [symm_cross D (bundle x n) (bundle x m)]
    ring
  rw [h,expand,expand,expand,expand]
  simp only [quad, ← sum_add_distrib, ← sum_sub_distrib]
  exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring

theorem integer_pos (x : I → V) (v : I → ℤ) :
    0 ≤ quad (fun i j => cross D (x i) (x j)) (fun i => (v i : ℝ)) := by
  let m := fun i => (v i).toNat
  let n := fun i => (-v i).toNat
  have h := positive_diff D (bundle x m) (bundle x n)
  rw [signed] at h
  have eq : (fun i => (m i : ℝ) - n i) = (fun i => (v i : ℝ)) := by
    funext i
    have w : (m i : ℤ) - (n i : ℤ) = v i := by dsimp [m,n]; omega
    exact_mod_cast w
  rw [eq] at h
  exact h

theorem real_pos (x : I → V) :
    Pos (fun i j => cross D (x i) (x j)) := by
  intro c
  let P := fun y : I → ℝ => 0 ≤ quad (fun i j => cross D (x i) (x j)) y
  have closed : IsClosed {y | P y} := by
    unfold P quad
    apply isClosed_le continuous_const
    exact continuous_finsetSum _ fun i _ => continuous_finsetSum _ fun j _ =>
      ((continuous_apply i).mul (continuous_apply j)).mul continuous_const
  have dr : DenseRange (fun q : I → ℚ => fun i => (q i : ℝ)) :=
    DenseRange.piMap (X:=fun _ : I => ℚ) (Y:=fun _ => ℝ) (f:=fun _ => Rat.cast)
      (fun _ => Rat.denseRange_cast)
  apply dr.induction_on (p:=P) c closed
  intro q
  obtain ⟨b,v,p,e⟩ := clear_denominators q
  have bpos : 0 < (b : ℝ)^2 := by positivity
  unfold P
  apply nonneg_of_mul_nonneg_right _ bpos
  convert integer_pos D x v using 1
  simp only [quad,mul_sum,e]
  exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring

open Classical in
def token (i : I) : I → ℕ := fun j => if j=i then 1 else 0

def unpack (p : I → ℕ) : I → ℝ := fun i => (p i : ℝ)

omit [Fintype I] in
theorem unpack_add (p q : I → ℕ) :
    unpack (p+q) = unpack p + unpack q := by
  ext i
  simp [unpack]

def canonical (H : I → I → ℝ) (hp : Pos H) : PairRead (I → ℕ) where
  f := fun p => quad H (unpack p)
  a := fun p => quad H (unpack p) / 2
  r := fun p q => quad H (unpack p - unpack q) / 2
  nonneg := by
    intro x y
    exact div_nonneg (hp _) (by norm_num)
  total := by
    intro x y
    rw [unpack_add]
    linarith only [square_split H (unpack x) (unpack y)]
  common := by
    intro x y t
    simp only [unpack_add,add_sub_add_right_eq_sub,sub_self]

def Tested (H : I → I → ℝ) : Prop :=
  ∃ P : PairRead (I → ℕ), (∀ x, 0 ≤ P.f x ∧ 0 ≤ P.a x) ∧
    ∀ i j, cross P (token i) (token j) = H i j

theorem single_pair (H : I → I → ℝ) (hp : Pos H)
    (i j : I) :
    cross (canonical H hp) (token i) (token j) = (H i j + H j i)/2 := by
  classical
  unfold cross
  simp only [canonical,unpack_add]
  have eq (v w : I → ℝ) :
      quad H (v+w) - quad H v - quad H w =
      (∑ a, ∑ b, v a * w b * H a b) + ∑ a, ∑ b, w a * v b * H a b := by
    simp only [quad,Pi.add_apply,← sum_add_distrib,← sum_sub_distrib]
    exact sum_congr rfl fun a _ => sum_congr rfl fun b _ => by ring
  rw [eq]
  simp [unpack,token,quad,ite_mul,mul_ite]

theorem tested_iff (H : I → I → ℝ) :
    Tested H ↔ (∀ i j, H i j = H j i) ∧ Pos H := by
  constructor
  · rintro ⟨P, _,e⟩
    constructor
    · intro i j
      rw [← e, ← e, symm_cross]
    · have h := real_pos P (fun i : I => token i)
      simp_rw [e] at h
      exact h
  · rintro ⟨s,h⟩
    refine ⟨canonical H h, fun x => ⟨h _, div_nonneg (h _) (by norm_num)⟩, ?_⟩
    intro i j
    rw [single_pair, s i j]
    ring

variable {M : Type} [Monoid M] [StarMul M] {S : Multiset M → ℝ} {d : ℝ}

def Devices (S : Multiset M → ℝ) : Prop :=
  ∀ (k : ℕ) {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin k)) (a : I → Fin k → M),
    Tested (fun i j => S (bag (σ i) (σ j) (a i) (a j)))

theorem devices_iff : Devices S ↔ Whole S ∧ Solid S := by
  constructor
  · intro h
    constructor
    · intro X
      obtain ⟨n,x,hx⟩ := spell X
      let a : Bool → Fin n → M := fun b => if b then x else fun _ => 1
      have v := ((tested_iff _).mp (h n (fun _ : Bool => 1) a)).1 true false
      have e : bag 1 1 (a false) (a true) = X := by
        rw [fixed]
        simpa [a] using hx
      rw [bag_rev,e] at v
      exact v
    · intro k I _ σ a
      exact ((tested_iff _).mp (h k σ a)).2
  · rintro ⟨w,h⟩ k I _ σ a
    apply (tested_iff _).mpr
    refine ⟨?_, h k σ a⟩
    intro i j
    rw [bag_rev, w]

theorem reconstruction (hd : 0 < d) (size : S {1} = d) :
    (Idle (normed S d) ∧ Repeat S ∧ Devices S) ↔
      ∃ (n : ℕ) (T : QuantumWeb M n), ∀ s, S s = (record T s).re := by
  rw [devices_iff, ← flag_reconstruction hd size, solid_iff]
  unfold Basic
  have hz (h : Idle (normed S d)) : S 0 = 1 := by
    have he := h 0
    simpa [normed,size,hd.ne'] using he.symm
  tauto

/-- The correction on undoubled lists need not vanish on integer data. -/
def offset (x : V) : ℝ :=
  D.a x - D.a 0 - residual D x - cross D x x / 2 + background D x / 2

theorem offset_zero : offset D 0 = 0 := by
  simp [offset,cross]

theorem parity (x t : V) : offset D (x+(t+t)) = offset D x := by
  have h := D.total (x+t) (0+t)
  rw [add_add_add_comm x t 0 t, add_zero, zero_add] at h
  have g := D.total x 0
  rw [add_zero] at g
  have k := D.common x 0 t
  rw [zero_add] at k
  have b : background D t = D.r t t - D.r 0 0 := rfl
  unfold offset
  simp only [map_add,cross_left,cross_right]
  rw [symm_cross D t x]
  linarith only [h,g,k,b,split_score D (x+t),split_score D t,split_score D x,
    cross_left D x t (x+t), cross_right D x t x, cross_right D x t t, symm_cross D t x, map_add (residual D) x t]

theorem divisible (x y : V) (h : x = y+y) : offset D x = 0 := by
  rw [h,← zero_add (y+y),parity,offset_zero]

theorem outlet (x y : V) :
    D.r x y = D.r 0 0 + (background D x + background D y)/2 +
      diff D x y / 2 - offset D (x+y) := by
  have h := D.total 0 0
  rw [zero_add] at h
  unfold diff offset
  rw [map_add, map_add, cross_left, cross_right, cross_right, symm_cross D y x]
  linarith only [h,D.total x y,split_score D x,split_score D y]

/-- Exact finite-length constraint before taking an unbounded copy limit. -/
theorem finite_budget (x y : V) (n : ℕ) :
    -(n * background D (x+y) + D.r 0 0) ≤ (n:ℝ)^2 * (2 * diff D x y) := by
  have e := D.nonneg (n • x + n • x) (n • y + n • y)
  rw [repeated] at e
  linarith only [e]

def intercept (f : V → ℝ) (x y t : V) :=
  f (x+y+t) - f (x+y) - f (x+t) - f (y+t) + f x + f y + f t - f 0

def increment (r : V → V → ℝ) (x y t : V) := r (x+t) (y+t) - r x y

def gap (f a : V → ℝ) (r : V → V → ℝ) (x y : V) :=
  f x + f y - a (x+y) - r x y

theorem observable (f a : V → ℝ) (r : V → V → ℝ) (x y t : V) :
    intercept f x y t = increment r (x+y) 0 t - increment r x y t
    + gap f a r (x+y+t) t - gap f a r (x+y) 0
    - gap f a r (x+t) (y+t) + gap f a r x y := by
  unfold intercept increment gap
  rw [zero_add, add_zero, add_add_add_comm x t y t, add_assoc (x+y) t t]
  ring

def miss (f : V → ℝ) (x y : V) :=
  2*intercept f x y y + intercept f (x+y) y y + 3*(f (y+y)-4*f y+3*f 0)

theorem contrast (f : V → ℝ) (x y : V) :
    3*(f (x+y)-f 0) - (f (x+y+y+y)-f 0) =
      2*(f x-f 0) - 6*(f y-f 0) - miss f x y := by
  unfold miss intercept
  ring

theorem clean_contrast (x y : V) (h : D.f (y+y) - D.f 0 = 4*(D.f y-D.f 0)) :
    3*(D.f (x+y)-D.f 0) - (D.f (x+y+y+y)-D.f 0) =
      2*(D.f x-D.f 0) - 6*(D.f y-D.f 0) := by
  rw [contrast]
  unfold miss intercept
  rw [third D x y y, third D (x+y) y y]
  linarith only [h]

open Inside554

theorem paired_test (a b c d : Cell) (f g : V → ℝ) (x y : V)
    (ap : f x-f 0 = a.p) (aq : f y-f 0 = a.q)
    (bp : g x-g 0 = b.p) (bq : g y-g 0 = b.q)
    (u : f (x+y)-f 0 = a.r 1 1) (v : g (y+x)-g 0 = b.r 1 1)
    (s : f (x+y+y+y)-f 0 = a.r 1 3) (t : g (y+x+x+x)-g 0 = b.r 3 1)
    (ha : 0 ≤ a.r 1 3) (hb : 0 ≤ b.r 3 1)
    (hc : 0 ≤ c.r 1 1) (hd : 0 ≤ d.r 1 1)
    (w : score a b c = 3/4) :
    1/8 + (c.p+c.q)/3 ≤ rate a b c d + (miss f x y + miss g y x)/12 := by
  have i := contrast f x y
  have j := contrast g y x
  rw [u,s,ap,aq] at i
  rw [v,t,bq,bp] at j
  unfold score at w
  unfold rate
  linarith only [ha,hb,hc,hd,w,i,j]

/-- Exact cancellation of the linear part on generators suffices on lists. -/
theorem calibrated (x : I → V) (h : ∀ i, D.f (x i + x i) - D.f 0 = 4*(D.f (x i)-D.f 0))
    (n : I → ℕ) : D.f (bundle x n) - D.f 0 =
      quad (fun i j => cross D (x i) (x j)) (unpack n) := by
  have e : ∀ i, residual D (x i) = 0 := fun i => (duplicate D _).mpr (h i)
  rw [count_score]
  simp only [e,mul_zero,sum_const_zero,add_zero,quad,unpack]
  ring

theorem nuisance_nonneg (x : V) : 0 ≤ background D x := by
  by_contra! neg
  obtain ⟨n,h⟩ := exists_nat_gt (D.r 0 0 / (-background D x))
  have k := (div_lt_iff₀ (neg_pos.mpr neg)).mp h
  have j : D.r (n • x) (n • x) - D.r 0 0 = (n : ℝ) * background D x := by
    change background D (n • x) = _
    rw [map_nsmul,nsmul_eq_mul]
  linarith only [D.nonneg (n • x) (n • x),j,k]

end
end Inside555

#print axioms Inside555.symm_cross
#print axioms Inside555.third
#print axioms Inside555.cross_left
#print axioms Inside555.cross_right
#print axioms Inside555.duplicate
#print axioms Inside555.split_score
#print axioms Inside555.doubled
#print axioms Inside555.scale_cross
#print axioms Inside555.repeated
#print axioms Inside555.positive_diff
#print axioms Inside555.expand
#print axioms Inside555.count_score
#print axioms Inside555.signed
#print axioms Inside555.integer_pos
#print axioms Inside555.real_pos
#print axioms Inside555.unpack_add
#print axioms Inside555.single_pair
#print axioms Inside555.tested_iff
#print axioms Inside555.devices_iff
#print axioms Inside555.reconstruction
#print axioms Inside555.offset_zero
#print axioms Inside555.parity
#print axioms Inside555.divisible
#print axioms Inside555.outlet
#print axioms Inside555.finite_budget
#print axioms Inside555.observable
#print axioms Inside555.contrast
#print axioms Inside555.clean_contrast
#print axioms Inside555.paired_test
#print axioms Inside555.calibrated
#print axioms Inside555.nuisance_nonneg
