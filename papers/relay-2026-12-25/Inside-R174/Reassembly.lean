import Mathlib.Tactic.Abel
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Module
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

open Set Filter
noncomputable section
namespace Reassembly

variable {S V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

structure Lab (S V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] where
  n : ℕ
  positive : 0 < n
  path : S → S → Prop
  refl : ∀ s, path s s
  rev : ∀ {s t}, path s t → path t s
  seq : ∀ {s t u}, path s t → path t u → path s u
  mark : V → S
  quiet : ∀ {x y}, path (mark x) (mark y) → x = y
  flip : S → S
  reverse : ∀ {s t}, path s t → path (flip t) (flip s)
  fixed : ∀ x, flip (mark x) = mark x
  stack : S → S → S
  out : V → S
  together : ∀ {s t x}, path s (mark x) → path t (mark x) → path (stack s t) (out x)
  still : ∀ {x y}, path (out x) (out y) → x = y
  rack : List V → S
  reorder : ∀ {xs ys : List V}, xs.Perm ys → path (rack xs) (rack ys)
  meet : V → V → V
  swap : ∀ x y, meet x y = meet y x
  reflect : ∀ b x y, meet (b - x) (b - y) = b - meet x y
  dock : V → List V → S
  fuse : ∀ x y xs, path (rack (x :: y :: xs)) (dock (meet x y) xs)
  pack : ∀ a, path (rack (List.replicate n a)) (out a)

variable (L : Lab S V)

theorem twice (x y : V) : L.meet x y + L.meet x y = x + y := by
  have h := L.reflect (x+y) x y
  rw [add_sub_cancel_left,add_sub_cancel_right,L.swap y x] at h
  exact eq_sub_iff_add_eq.mp h

theorem slide (x y a : V) (xs : List V) :
    L.path (L.rack (x :: y :: xs)) (L.rack ((x+y-a) :: a :: xs)) := by
  have e : L.meet x y = L.meet (x+y-a) a := by
    have h : (2:ℝ) • L.meet x y = (2:ℝ) • L.meet (x+y-a) a := by
      rw [two_smul, two_smul, twice, twice, sub_add_cancel]
    exact (smul_right_injective V (by norm_num : (2:ℝ) ≠ 0)) h
  refine L.seq (L.fuse x y xs) (L.rev ?_)
  rw [e]
  exact L.fuse _ _ _

theorem gather (xs : List V) (x a : V) (ys : List V) :
    L.path (L.rack (x :: (xs ++ ys)))
      (L.rack ((x + xs.sum - xs.length • a) :: (List.replicate xs.length a ++ ys))) := by
  induction xs generalizing x ys with
  | nil => simpa using L.refl (L.rack (x :: ys))
  | cons y xs ih =>
    have p : (a :: (xs ++ ys)).Perm (xs ++ (a :: ys)) := List.perm_middle.symm
    refine L.seq (slide L x y a (xs ++ ys)) (L.seq (L.reorder (p.cons _)) ?_)
    have h := ih (x+y-a) (a :: ys)
    rw [List.length_cons,List.sum_cons,add_smul,one_smul,List.replicate_succ']
    rw [show x + (y + xs.sum) - (xs.length • a + a) = x+y-a + xs.sum - xs.length • a by abel]
    simpa only [List.append_assoc,List.singleton_append] using h

theorem concentrate (xs : List V) (len : xs.length = L.n) (a : V)
    (h : xs.sum = L.n • a) : L.path (L.rack xs) (L.out a) := by
  cases xs with
  | nil =>
    have hh := L.positive
    rw [← len] at hh
    exact False.elim (Nat.lt_irrefl 0 hh)
  | cons x xs =>
    have e : L.n = xs.length + 1 := len.symm
    rw [List.sum_cons,e,add_smul,one_smul] at h
    have g := gather L xs x a []
    rw [List.append_nil,List.append_nil,h,add_sub_cancel_left] at g
    have r := L.pack a
    rw [e,List.replicate_succ] at r
    exact L.seq g r

theorem same (z : S) (x : V) (h : L.path z (L.mark x)) :
    L.path (L.flip z) (L.mark x) := by
  have r := L.rev (L.reverse h)
  rwa [L.fixed] at r

theorem twins (z : S) (x a : V) (xs : List V)
    (reset : L.path z (L.mark x))
    (pool : L.path (L.stack z (L.flip z)) (L.rack xs))
    (len : xs.length = L.n) (h : xs.sum = L.n • a) : x = a := by
  exact L.still (L.seq (L.rev (L.together reset (same L z x reset)))
      (L.seq pool (concentrate L xs len a h)))

structure Reading (z : S) where
  x : V
  reset : L.path z (L.mark x)
  pulses : List V
  pool : L.path (L.stack z (L.flip z)) (L.rack pulses)
  len : pulses.length = L.n

theorem calibrate {z : S} (r : Reading L z) :
    r.pulses.sum = (L.n:ℝ) • r.x := by
  have nz : (L.n:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt L.positive)
  have h := twins L z r.x ((L.n:ℝ)⁻¹ • r.pulses.sum) r.pulses r.reset r.pool r.len
    (by rw [← Nat.cast_smul_eq_nsmul ℝ, smul_smul, mul_inv_cancel₀ nz, one_smul])
  rw [h,smul_smul,mul_inv_cancel₀ nz,one_smul]

theorem balance {z w : S} (r : Reading L z) (s : Reading L w)
    (free : L.path z w) : r.pulses.sum = s.pulses.sum := by
  have eq : r.x = s.x := L.quiet (L.seq (L.rev r.reset) (L.seq free s.reset))
  rw [calibrate,calibrate,eq]

theorem mean (xs : List V) (len : xs.length = L.n) :
    L.path (L.rack xs) (L.out ((L.n:ℝ)⁻¹ • xs.sum)) := by
  have nz : (L.n:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt L.positive)
  apply concentrate L xs len
  rw [← Nat.cast_smul_eq_nsmul ℝ, smul_smul, mul_inv_cancel₀ nz, one_smul]

theorem paired {xs ys : List V} (hx : xs.length = L.n) (hy : ys.length = L.n)
    (p : L.path (L.rack xs) (L.rack ys)) : xs.sum = ys.sum := by
  have nz : (L.n:ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt L.positive)
  have h := L.still (L.seq (L.rev (mean L xs hx)) (L.seq p (mean L ys hy)))
  exact (smul_right_injective V (inv_ne_zero nz)) h

theorem viaTwin {z w : S} (r : Reading L z) (s : Reading L w)
    (free : L.path z w) : L.path (L.rack r.pulses) (L.rack s.pulses) := by
  have e := L.quiet (L.seq (L.rev r.reset) (L.seq free s.reset))
  have h := L.together r.reset (same L z r.x r.reset)
  rw [e] at h
  exact L.seq (L.rev r.pool) (L.seq h (L.seq
    (L.rev (L.together s.reset (same L w s.x s.reset))) s.pool))

end Reassembly
#print axioms Reassembly.twice
#print axioms Reassembly.slide
#print axioms Reassembly.gather
#print axioms Reassembly.concentrate
#print axioms Reassembly.same
#print axioms Reassembly.twins
#print axioms Reassembly.calibrate
#print axioms Reassembly.balance
#print axioms Reassembly.mean
#print axioms Reassembly.paired
#print axioms Reassembly.viaTwin
