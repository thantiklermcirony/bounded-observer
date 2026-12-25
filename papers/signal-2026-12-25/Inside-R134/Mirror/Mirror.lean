import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

namespace Mirror
noncomputable section

def fee (f : ℝ → ℝ) (x h : ℝ) := (f (x+3*h) + 3*f (x-h))/4 - f x
def gap (f : ℝ → ℝ) (x h : ℝ) := fee f x h - fee f x (-h)
def diff (a b c d : ℝ) := d-3*c+3*b-a
def quad (a b c t : ℝ) := a+b*t+c*t^2
def fit (f : ℝ → ℝ) : ℝ → ℝ :=
  quad (f 0) (4*f (1/2)-3*f 0-f 1) (2*f 0-4*f (1/2)+2*f 1)
def rev (f : ℝ → ℝ) (t : ℝ) := f (1-t)

theorem center (h : ℝ) : (3*h+3*(-h))/4 = 0 ∧
    ((3*h)^2+3*(-h)^2)/4=3*h^2 := by constructor <;> ring

theorem stencil (f : ℝ → ℝ) (x h : ℝ) :
    diff (f (x-3*h)) (f (x-h)) (f (x+h)) (f (x+3*h)) = 4*gap f x h := by
  unfold gap fee diff
  rw [show x+3*(-h) = x-3*h by ring,show x- -h = x+h by ring]
  ring

theorem law (a b c x h : ℝ) : fee (quad a b c) x h = 3*c*h^2 := by
  unfold fee quad
  ring

theorem cubic (x h : ℝ) : gap (fun t => t^3) x h = 12*h^3 := by
  unfold gap fee
  ring

theorem anchors (f : ℝ → ℝ) :
    fit f 0=f 0 ∧ fit f (1/2)=f (1/2) ∧ fit f 1=f 1 := by
  unfold fit quad
  exact ⟨by ring, by ring, by ring⟩

theorem revgap (f : ℝ → ℝ) (x h : ℝ) : gap (rev f) x h = -gap f (1-x) h := by
  unfold gap fee rev
  rw [show 1-(x+3*h) = 1-x+3*(-h) by ring,show 1-(x-h) = 1-x- -h by ring,
      show 1-(x+3*(-h))=1-x+3*h by ring,show 1-(x- -h)=1-x-h by ring]
  ring

theorem residual (f : ℝ → ℝ) (x h : ℝ) :
    gap (fun t => f t-fit f t) x h = gap f x h := by
  have he : gap (fit f) x h = 0 := by unfold fit gap; rw [law,law]; ring
  calc
    _ = gap f x h - gap (fit f) x h := by unfold gap fee; ring
    _ = _ := by rw [he,sub_zero]

structure Strip (S : Set ℝ) : Prop where
  zero : (0:ℝ) ∈ S
  range : ∀ t ∈ S, 0 ≤ t ∧ t ≤ 1
  reflect : ∀ t ∈ S, 1-t ∈ S
  edge : ∀ t ∈ S, t ≤ 1/4 → 2*t ∈ S ∧ 4*t ∈ S
  core : ∀ t ∈ S, 1/4 ≤ t → t ≤ 1/2 → 2*t-1/2 ∈ S

def tests (f : ℝ → ℝ) (S : Set ℝ) (e : ℝ) : Prop :=
  (∀ t ∈ S, t ≤ 1/4 → |gap f (3*t/2) (t/2)| ≤ e ∧ |gap f (5*t/2) (t/2)| ≤ e) ∧
  (∀ t ∈ S, 1/4 ≤ t → t ≤ 1/2 → |gap f ((t+1/2)/2) ((1/2-t)/2)| ≤ e)

theorem edgeEstimate (f : ℝ → ℝ) (S : Set ℝ) (e t : ℝ) (z : f 0=0)
    (h : tests f S e) (ht : t ∈ S) (hx : t ≤ 1/4) :
    |8*f t-6*f (2*t)+f (4*t)| ≤ 16*e := by
  have a := stencil f (3*t/2) (t/2)
  have b := stencil f (5*t/2) (t/2)
  rw [show 3*t/2-3*(t/2)=0 by ring,show 3*t/2-t/2=t by ring,
      show 3*t/2+t/2=2*t by ring,show 3*t/2+3*(t/2)=3*t by ring,z] at a
  rw [show 5*t/2-3*(t/2)=t by ring,show 5*t/2-t/2=2*t by ring,
      show 5*t/2+t/2=3*t by ring,show 5*t/2+3*(t/2)=4*t by ring] at b
  unfold diff at a b
  have c := h.1 t ht hx
  rw [abs_le]
  constructor <;> linarith [abs_le.mp c.1,abs_le.mp c.2]

theorem inner (f : ℝ → ℝ) (S : Set ℝ) (e M t : ℝ) (w : Strip S)
    (z : f (1/2)=0) (h : tests f S e) (B : ∀ y ∈ S, |f y| ≤ M)
    (ht : t ∈ S) (l : 1/4 ≤ t) (u : t ≤ 1/2) :
    |3*f t| ≤ 2*M+4*e := by
  have a := stencil f ((t+1/2)/2) ((1/2-t)/2)
  rw [show (t+1/2)/2-3*((1/2-t)/2)=2*t-1/2 by ring,
      show (t+1/2)/2-(1/2-t)/2=t by ring,
      show (t+1/2)/2+(1/2-t)/2=1/2 by ring,
      show (t+1/2)/2+3*((1/2-t)/2)=1-t by ring,z] at a
  unfold diff at a
  rw [abs_le]
  constructor <;> linarith [abs_le.mp (h.2 t ht l u),
    abs_le.mp (B _ (w.reflect t ht)),abs_le.mp (B _ (w.core t ht l u))]

theorem halve (f : ℝ → ℝ) (S : Set ℝ) (e M t : ℝ) (w : Strip S) (he : 0 ≤ e)
    (z : f 0=0) (j : f (1/2)=0) (h : tests f S e) (B : ∀ y ∈ S, |f y| ≤ M)
    (ht : t ∈ S) (u : t ≤ 1/2) (hm : 8*e ≤ M) :
    |f t| ≤ (2*M+8*e)/3 := by
  rw [abs_le]
  rcases le_total (1/4:ℝ) t with l|l
  · constructor <;> linarith [abs_le.mp (inner f S e M t w j h B ht l u)]
  obtain ⟨t2,t4⟩ := w.edge t ht l
  have a := abs_le.mp (edgeEstimate f S e t z h ht l)
  have b := abs_le.mp (B _ t4)
  rcases le_total (1/4:ℝ) (2*t) with v|v
  · have c := abs_le.mp (inner f S e M (2*t) w j h B t2 v (by linarith))
    constructor <;> linarith
  · have c := abs_le.mp (edgeEstimate f S e (2*t) z h t2 v)
    rw [show 2*(2*t)=4*t by ring] at c
    have d := abs_le.mp (B _ (w.edge _ t2 v).2)
    constructor <;> linarith

theorem replace (f g : ℝ → ℝ) (S : Set ℝ) (e : ℝ)
    (p : ∀ x h, gap g x h=gap f x h) (h : tests f S e) : tests g S e := by
  unfold tests
  simp only [p]
  exact h

theorem finiteBound (f : ℝ → ℝ) (S : Set ℝ) (w : Strip S)
    (H : ∃ R, ∀ t ∈ S, |f t| ≤ R) : BddAbove ((fun t => |f t-fit f t|) '' S) := by
  obtain ⟨R,h⟩ := H
  let b := 4*f (1/2)-3*f 0-f 1
  let c := 2*f 0-4*f (1/2)+2*f 1
  refine ⟨R+(|f 0|+|b|+|c|), ?_⟩
  rintro _ ⟨t,ht,rfl⟩
  have r := w.range t ht
  have q : |b*t| ≤ |b| := by
    rw [abs_mul, abs_of_nonneg r.1]
    exact mul_le_of_le_one_right (abs_nonneg b) r.2
  have j : |c*t^2| ≤ |c| := by
    rw [abs_mul, abs_of_nonneg (sq_nonneg t)]
    exact mul_le_of_le_one_right (abs_nonneg c) (by nlinarith [r.1,r.2])
  refine (abs_sub (f t) (fit f t)).trans (add_le_add (h t ht) ?_)
  change |f 0+b*t+c*t^2| ≤ _
  exact (abs_add_le _ _).trans (add_le_add
    ((abs_add_le _ _).trans (add_le_add le_rfl q)) j)

theorem stability (f : ℝ → ℝ) (S : Set ℝ) (w : Strip S)
    (H : ∃ R, ∀ t ∈ S, |f t| ≤ R) (e : ℝ) (he : 0 ≤ e)
    (a : tests f S e) (b : tests (rev f) S e) :
    ∀ t ∈ S, |f t-fit f t| ≤ 8*e := by
  let g := fun t => f t-fit f t
  let V := (fun t => |g t|) '' S
  let M := sSup V
  have hs : V.Nonempty := ⟨_,0,w.zero,rfl⟩
  have B (t : ℝ) (ht : t ∈ S) : |g t| ≤ M :=
    le_csSup (finiteBound f S w H) ⟨t,ht,rfl⟩
  have B' (t : ℝ) (ht : t ∈ S) : |rev g t| ≤ M := B _ (w.reflect _ ht)
  have p : tests g S e := replace f g S e (residual f) a
  have p' : tests (rev g) S e := replace (rev f) (rev g) S e (by
    intro x h
    rw [revgap,revgap,residual]) b
  obtain ⟨h0,h1,h2⟩ := anchors f
  have z : g 0 = 0 := sub_eq_zero.mpr h0.symm
  have j : g (1/2)=0 := sub_eq_zero.mpr h1.symm
  have z' : rev g 0=0 := by unfold rev; rw [sub_zero]; exact sub_eq_zero.mpr h2.symm
  have j' : rev g (1/2)=0 := by unfold rev; rw [show (1:ℝ)-1/2=1/2 by norm_num]; exact j
  suffices h : M ≤ 8*e from fun t ht => (B t ht).trans h
  by_contra! hm
  have ctr : M ≤ (2*M+8*e)/3 := by
    apply csSup_le hs
    rintro _ ⟨t,ht,rfl⟩
    rcases le_total t (1/2:ℝ) with u|u
    · exact halve g S e M t w he z j p B ht u hm.le
    · have r := halve (rev g) S e M (1-t) w he z' j' p' B' (w.reflect t ht) (by linarith) hm.le
      unfold rev at r
      rwa [show 1-(1-t)=t by ring] at r
  linarith

theorem exactTable (f : ℝ → ℝ) (S : Set ℝ) (w : Strip S)
    (H : ∃ R, ∀ t ∈ S, |f t| ≤ R) (a : tests f S 0) (b : tests (rev f) S 0) :
    ∀ t ∈ S, f t=fit f t := by
  intro t ht
  have h := stability f S w H 0 le_rfl a b t ht
  rwa [mul_zero,abs_nonpos_iff,sub_eq_zero] at h

theorem whole : Strip (Set.Icc (0:ℝ) 1) := by
  constructor
  · exact ⟨le_rfl,by norm_num⟩
  · exact fun _ h => h
  · intro t ht
    exact ⟨by linarith [ht.2],by linarith [ht.1]⟩
  · intro t ht hx
    simp only [Set.mem_Icc]
    exact ⟨⟨by linarith [ht.1], by linarith⟩,⟨by linarith [ht.1],by linarith⟩⟩
  · intro t _ l u
    exact ⟨by linarith,by linarith⟩

def zone := Set.Icc (0:ℝ) 1

def shell (a x : ℝ) := 1 + 8*a*(x-1/2)^2

theorem positiveShell (a x : ℝ) (h : 0 ≤ a) : 0 < shell a x := by
  unfold shell
  linarith [mul_nonneg h (sq_nonneg (x-1/2))]

theorem clockRatio (A : ℝ → ℝ) (x H v : ℝ) (hx : x ∈ zone)
    (hd : HasDerivAt A (v/(H-(x-1/2)*v)) x)
    (ha : ∀ t ∈ zone, A t = fit A t)
    (h0 : A (1/2) = 0) (h1 : A 0 = A 1) :
    v/(H-(x-1/2)*v) = 8*A 1*(x-1/2) := by
  let Q := fun t : ℝ => (4*A 1)*(t-1/2)^2
  have hq : ∀ t ∈ zone, A t = Q t := by
    intro t h
    rw [ha t h]
    unfold fit quad Q
    rw [h0,h1]
    ring
  have d : HasDerivAt Q (8*A 1*(x-1/2)) x := by
    have c := ((((hasDerivAt_id' x).sub_const (1/2)).fun_pow 2).const_mul (4*A 1))
    convert c using 1
    norm_num
    ring
  have h := uniqueDiffOn_Icc (show (0:ℝ)<1 by norm_num) x hx
  have u : HasDerivWithinAt A (8*A 1*(x-1/2)) zone x :=
    d.hasDerivWithinAt.congr hq (hq x hx)
  exact (hd.hasDerivWithinAt.derivWithin h).symm.trans (u.derivWithin h)

theorem fixedRatio (H : ℝ → ℝ) (a x v : ℝ) (ha : 0 ≤ a)
    (hv : HasDerivAt H v x) (hr : 0 < H x-(x-1/2)*v)
    (hd : v/(H x-(x-1/2)*v)=8*a*(x-1/2)) :
    HasDerivAt (fun t => (H t)^2/shell a t) 0 x := by
  have s : HasDerivAt (shell a) (16*a*(x-1/2)) x := by
    have c := (((((hasDerivAt_id' x).sub_const (1/2)).fun_pow 2).const_mul (8*a)).const_add 1)
    unfold shell
    convert c using 1
    norm_num
    ring
  have b := (hv.fun_pow 2).div s (positiveShell a x ha).ne'
  have l := (div_eq_iff hr.ne').mp hd
  have z : ((2:ℝ)*H x*v*shell a x-(H x)^2*(16*a*(x-1/2)))=0 := by
    unfold shell
    linear_combination 2 * H x * l
  norm_num only [Nat.cast_ofNat,show 2-1=1 by rfl,pow_one] at b
  rw [z,zero_div] at b
  exact b

-- One implication from fee comparisons to an energy shell on the full patch.
theorem energyShell (H A : ℝ → ℝ) (v : ℝ → ℝ)
    (bound : ∃ R, ∀ t ∈ zone, |A t| ≤ R)
    (cost : tests A zone 0) (back : tests (rev A) zone 0)
    (rest : H (1/2)=1) (zero : A (1/2)=0)
    (symm : A 0=A 1) (ha : 0 ≤ A 1)
    (vel : ∀ t ∈ zone, HasDerivAt H (v t) t)
    (clock : ∀ t ∈ zone, 0 < H t-(t-1/2)*v t)
    (rate : ∀ t ∈ zone, HasDerivAt A (v t / (H t-(t-1/2)*v t)) t) :
    ∀ t ∈ zone, (H t)^2 = 1 + 8*A 1*(t-1/2)^2 := by
  let g := fun t => (H t)^2 / shell (A 1) t
  have p := exactTable A zone whole bound cost back
  have d (t : ℝ) (ht : t ∈ zone) : HasDerivAt g 0 t :=
    fixedRatio H (A 1) t (v t) ha (vel t ht) (clock t ht)
      (clockRatio A t (H t) (v t) ht (rate t ht) p zero symm)
  intro t ht
  have hm : (1/2:ℝ) ∈ zone := ⟨by norm_num,by norm_num⟩
  have k : ‖g t-g (1/2)‖ ≤ (0:ℝ)*‖t-1/2‖ := Convex.norm_image_sub_le_of_norm_deriv_le
    (fun u hu => (d u hu).differentiableAt)
    (fun u hu => by rw [(d u hu).deriv,norm_zero]) (convex_Icc _ _) hm ht
  rw [zero_mul, Real.norm_eq_abs, abs_nonpos_iff, sub_eq_zero] at k
  have h : g (1/2)=1 := by unfold g shell; rw [rest]; norm_num
  rw [h] at k
  exact (div_eq_one_iff_eq (positiveShell _ t ha).ne').mp k

end
end Mirror

#print axioms Mirror.center
#print axioms Mirror.stencil
#print axioms Mirror.law
#print axioms Mirror.cubic
#print axioms Mirror.anchors
#print axioms Mirror.revgap
#print axioms Mirror.residual
#print axioms Mirror.edgeEstimate
#print axioms Mirror.inner
#print axioms Mirror.halve
#print axioms Mirror.replace
#print axioms Mirror.finiteBound
#print axioms Mirror.stability
#print axioms Mirror.exactTable
#print axioms Mirror.whole
#print axioms Mirror.positiveShell
#print axioms Mirror.clockRatio
#print axioms Mirror.fixedRatio
#print axioms Mirror.energyShell
