import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Passage
open Real intervalIntegral Set MeasureTheory
noncomputable section

section Fold
variable {E : Type*} [NormedAddCommGroup E]
def oddPart (f : ℝ → E) (x : ℝ) := f x - f (-x)
def evenPart (f : ℝ → E) (x : ℝ) := f x + f (-x)

theorem leftWall (f : ℝ → E) : oddPart f 0 = 0 := by simp [oddPart]
theorem rightWall {L : ℝ} (f : ℝ → E) (period : ∀ t, f (t + 2*L) = f t) :
    oddPart f L = 0 := by
  have d := period (-L)
  rw [show -L + 2*L = L by ring] at d
  exact sub_eq_zero.mpr d

theorem twoImages (u v : E) :
    ‖u-v‖^2 ≤ 2*(‖u‖^2+‖v‖^2) := by
  have c := pow_le_pow_left₀ (norm_nonneg _) (norm_sub_le u v) 2
  nlinarith [sq_nonneg (‖u‖-‖v‖)]

theorem foldMass (f : ℝ → E) (h : Continuous f) {L : ℝ} (hl : 0 ≤ L) :
    (∫ a in 0..L, ‖oddPart f a‖^2) ≤ 2 * ∫ a in -L..L, ‖f a‖^2 := by
  have hc : Continuous (fun a => ‖f a‖^2) := h.norm.pow 2
  have hr : Continuous (fun a => ‖f (-a)‖^2) := hc.comp continuous_neg
  have ho : Continuous (fun a => ‖oddPart f a‖^2) :=
    (h.sub (h.comp continuous_neg)).norm.pow 2
  calc
    _ ≤ ∫ a in 0..L, 2*(‖f a‖^2+‖f (-a)‖^2) :=
      intervalIntegral.integral_mono_on hl (ho.intervalIntegrable _ _)
        ((continuous_const.mul (hc.add hr)).intervalIntegrable _ _)
        (fun a _ => twoImages (f a) (f (-a)))
    _ = _ := by
      rw [intervalIntegral.integral_const_mul, intervalIntegral.integral_add
        (hc.intervalIntegrable _ _) (hr.intervalIntegrable _ _),
        intervalIntegral.integral_comp_neg (fun a => ‖f a‖^2), neg_zero, add_comm,
        intervalIntegral.integral_add_adjacent_intervals
        (hc.intervalIntegrable _ _) (hc.intervalIntegrable _ _)]

theorem uniqueSheet {x c r L : ℝ} (small : r < L)
    (j k : ℤ) (hj : |x + 2*j*L-c| ≤ r) (hk : |x + 2*k*L-c| ≤ r) : j = k := by
  rw [abs_le] at hj hk
  by_contra ne
  rcases lt_or_gt_of_ne ne with m | m
  · have h : (j:ℝ)+1 ≤ (k:ℝ) := by exact_mod_cast (show j+1 ≤ k by omega)
    nlinarith [mul_le_mul_of_nonneg_right h (show 0 ≤ L by linarith)]
  · have h : (k:ℝ)+1 ≤ (j:ℝ) := by exact_mod_cast (show k+1 ≤ j by omega)
    nlinarith [mul_le_mul_of_nonneg_right h (show 0 ≤ L by linarith)]

variable [NormedSpace ℝ E] {f g k : ℝ → E}

theorem reflectedDeriv {x : ℝ} (h : HasDerivAt f (g (-x)) (-x)) :
    HasDerivAt (fun t => f (-t)) (-g (-x)) x := by
  have j := h.scomp x (hasDerivAt_id' x).neg
  rw [neg_one_smul] at j
  exact j

theorem firstSpace (h : ∀ x, HasDerivAt f (g x) x) (x : ℝ) :
    HasDerivAt (oddPart f) (evenPart g x) x := by
  have p := (h x).fun_sub (reflectedDeriv (g := g) (h (-x)))
  rw [sub_neg_eq_add] at p
  exact p

theorem secondSpace (h : ∀ x, HasDerivAt g (k x) x) (x : ℝ) :
    HasDerivAt (evenPart g) (oddPart k x) x := by
  have p := (h x).fun_add (reflectedDeriv (g := k) (h (-x)))
  rw [← sub_eq_add_neg] at p
  exact p

theorem timePart (u v : ℝ → ℝ → E) {t : ℝ}
    (h : ∀ x, HasDerivAt (fun s => u s x) (v t x) t) (x : ℝ) :
    HasDerivAt (fun s => oddPart (u s) x) (oddPart (v t) x) t :=
  (h x).sub (h (-x))

theorem residual (V : ℝ → E →ₗ[ℝ] E) (sym : ∀ a, V (-a) = V a)
    (x : ℝ) (c : ℝ) :
    oddPart (fun a => f a - c • k a - V a (g a)) x =
    oddPart f x - c • oddPart k x - V x (oddPart g x) := by
  simp only [oddPart, sym, map_sub, smul_sub]
  abel

end Fold

/- One input symbol per visit. The meter is preserved at each tap.
   Its arbitrary evolution between taps is handled separately by linearity. -/
section Gate
variable {M Y : Type*}

def perform (l : List (M → M)) (x : M) : M :=
  l.foldl (fun a f => f a) x

theorem roundTrip (l : List (M → M)) (x : M) :
    perform (l ++ l.reverse) x = perform l.reverse (perform l x) := by
  simp only [perform, List.foldl_append]

theorem twoTaps (l : List (M → M)) (A : M → M) (x : M) :
    perform ((l ++ [A]) ++ (l ++ [A]).reverse) x =
    perform l.reverse (A (A (perform l x))) := by
  simp only [perform, List.reverse_append, List.reverse_singleton, List.foldl_append,
    List.foldl_cons, List.foldl_nil]

theorem eraseTwice (l : List (M → M)) (A : M → M) (x : M)
    (inv : ∀ y, A (A y) = y) :
    perform ((l ++ [A]) ++ (l ++ [A]).reverse) x = perform l.reverse (perform l x) := by
  rw [twoTaps, inv]

def tap (A : M → M) (B : Y → M → M) (y : Y) (m : M) := A (B y (A m))

theorem reflectedTap (A : M → M) (B : Y → M → M) (y : Y) (m : M) :
    perform [A, B y, A].reverse m = tap A B y m := by rfl

structure Store (M Y : Type*) (N : ℕ) where
  empty : M
  slot : Y → ℕ → M
  half : M → M
  swap : Y → M → M
  fix : half empty = empty
  write : ∀ y, swap y empty = slot y 0
  undo : ∀ y, swap y (slot y 0) = empty
  hold : ∀ z y i, 0 < i → i < N → swap z (slot y i) = slot y i
  next : ∀ y i, i + 1 < N → half (half (slot y i)) = slot y (i+1)
  wrap : ∀ y, 0 < N → half (half (slot y (N-1))) = slot y 0

variable {N : ℕ} (S : Store M Y N)

def stored (y : Y) (i : ℕ) := S.half (S.slot y i)

theorem firstTap (y : Y) :
    tap S.half S.swap y S.empty = stored S y 0 := by
  rw [tap, S.fix, S.write, stored]

theorem advance (z y : Y) (i : ℕ) (h : i+1 < N) :
    tap S.half S.swap z (stored S y i) = stored S y (i+1) := by
  rw [tap, stored, S.next y i h, S.hold z y _ (by omega) h, stored]

theorem reset (y : Y) (h : 0 < N) :
    tap S.half S.swap y (stored S y (N-1)) = S.empty := by
  rw [tap, stored, S.wrap y h, S.undo, S.fix]

def run (w : ℕ → Y) : ℕ → M
  | 0 => S.empty
  | n+1 => tap S.half S.swap (w n) (run w n)

theorem firstRecord (w : ℕ → Y) (i : ℕ) (h : i < N) :
    run S w (i+1) = stored S (w 0) i := by
  induction i with
  | zero => exact firstTap S (w 0)
  | succ i ih =>
    rw [run, ih (by omega)]
    exact advance S _ _ i h

theorem noAbsorber (w : ℕ → Y) (h : 0 < N) (same : w N = w 0) :
    run S w (N+1) = S.empty := by
  rw [run, same]
  have p : run S w N = stored S (w 0) (N-1) := by
    have r := firstRecord S w (N-1) (by omega)
    rwa [Nat.sub_add_cancel h] at r
  rw [p, reset S _ h]

/- Intermediate stages of one additional visit, including a pathStep exchange. -/
theorem insideVisit (ok : Y → M → Prop) (A : M → M) (B : Y → M → M)
    (mem : ∀ y i, i < N → ok y (S.slot y i))
    (closed : ∀ y u, ok y u → ok y (S.half u))
    (pathStep : ∀ y u, ok y u → ok y (A u))
    (away : ∀ z y i, 0 < i → i < N → B z (S.slot y i) = S.slot y i)
    (z y : Y) (i : ℕ) (h : i+1 < N) :
    ok y (A (stored S y i)) ∧ ok y (B z (S.half (stored S y i))) ∧
    ok y (A (S.swap z (S.half (stored S y i)))) := by
  unfold stored
  rw [S.next y i h, away z y _ (by omega) h, S.hold z y _ (by omega) h]
  exact ⟨pathStep _ _ (closed _ _ (mem _ _ (by omega))), mem _ _ h, pathStep _ _ (mem _ _ h)⟩
end Gate

section Error
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

theorem foldCost {x y e : ℝ} (bound : x^2 ≤ 2*y^2) (close : y ≤ e) (pos : 0 ≤ y) :
    x ≤ √2*e := by
  have h := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  have hn : 0 ≤ e := pos.trans close
  apply le_of_sq_le_sq _ (by positivity)
  rw [mul_pow, h]
  exact bound.trans (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ pos close 2) (by norm_num))

theorem echoPlusWalls {r t e p b n : ℝ}
    (ht : √2*t = 128*n)
    (hr : r ≤ 4/10^11)
    (he : e ≤ 95/10^11)
    (hp : p ≤ 5/10^11) (hn : 1 ≤ n)
    (est : b ≤ √2 * r * t + p + 2*n*e) :
    b ≤ 71/10^10 * n := by
  rw [mul_right_comm, ht] at est
  have n0 : 0 ≤ n := by linarith
  linarith only [est,hp,hn,mul_le_mul_of_nonneg_left hr n0, mul_le_mul_of_nonneg_left he n0]

theorem returnBound {r t e p b n : ℝ} (ht : √2*t = 128*n)
    (hr : r ≤ 4/10^11)
    (he : e ≤ 95/10^11)
    (hp : p ≤ 5/10^11) (hn : 1 ≤ n)
    (est : b ≤ √2 * r * t + p + n*e) :
    b ≤ 62/10^10 * n := by
  rw [mul_right_comm, ht] at est
  have n0 : 0 ≤ n := by linarith
  linarith only [est,hp,hn,mul_le_mul_of_nonneg_left hr n0, mul_le_mul_of_nonneg_left he n0]

theorem foldDuhamel (V : ℝ → E) (D r : ℝ) (hD : 0 ≤ D)
    (d : ℝ → E) (hd : ∀ t ∈ Icc 0 D, HasDerivAt V (d t) t)
    (bound : ∀ t ∈ Icc 0 D, ‖d t‖^2 ≤ 2*r^2) (hr : 0 ≤ r) :
    ‖V D - V 0‖ ≤ √2*r*D := by
  have h (t : ℝ) (ht : t ∈ Icc 0 D) :
      HasDerivWithinAt V (d t) (Icc 0 D) t := (hd t ht).hasDerivWithinAt
  have m := Convex.norm_image_sub_le_of_norm_hasDerivWithin_le h
    (fun t ht => foldCost (bound t ht) le_rfl hr) (convex_Icc _ _)
    (left_mem_Icc.mpr hD) (right_mem_Icc.mpr hD)
  rwa [sub_zero,Real.norm_eq_abs,abs_of_nonneg hD] at m

omit [NormedSpace ℝ E] in
theorem track (exact ideal : ℕ → E) (e : ℝ)
    (same : exact 0 = ideal 0) (step : ∀ j, ‖exact (j+1)-ideal (j+1)‖ ≤
        ‖exact j-ideal j‖ + e) (n : ℕ) :
    ‖exact n - ideal n‖ ≤ (n:ℝ)*e := by
  induction n with
  | zero => simp [same]
  | succ j h =>
    rw [Nat.cast_succ]
    linarith only [h,step j]

omit [NormedSpace ℝ E] in
theorem eventLeak (R : E → E) (hc : ∀ u v, ‖R u-R v‖ ≤ ‖u-v‖)
    (exact trial : E) (eq : R trial = 0) (b : ℝ) (err : ‖exact-trial‖ ≤ b) :
    ‖R exact‖^2 ≤ b^2 := by
  have h := (hc exact trial).trans err
  rw [eq,sub_zero] at h
  exact pow_le_pow_left₀ (norm_nonneg _) h 2

end Error

end
end Passage

#print axioms Passage.leftWall
#print axioms Passage.rightWall
#print axioms Passage.twoImages
#print axioms Passage.foldMass
#print axioms Passage.uniqueSheet
#print axioms Passage.reflectedDeriv
#print axioms Passage.firstSpace
#print axioms Passage.secondSpace
#print axioms Passage.timePart
#print axioms Passage.residual
#print axioms Passage.roundTrip
#print axioms Passage.twoTaps
#print axioms Passage.eraseTwice
#print axioms Passage.reflectedTap
#print axioms Passage.firstTap
#print axioms Passage.advance
#print axioms Passage.reset
#print axioms Passage.firstRecord
#print axioms Passage.noAbsorber
#print axioms Passage.insideVisit
#print axioms Passage.foldCost
#print axioms Passage.echoPlusWalls
#print axioms Passage.returnBound
#print axioms Passage.foldDuhamel
#print axioms Passage.track
#print axioms Passage.eventLeak
