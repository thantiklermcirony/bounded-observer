import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.Module
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Patch
open Finset

/-- Real and imaginary parts of a finite envelope after demodulation.
    Only positions 0 through 2*r-1 enter the measurement. -/
abbrev Wave := ℕ → ℝ × ℝ

def innerR (z w : ℝ × ℝ) : ℝ := z.1*w.1 + z.2*w.2

def power (r : ℕ) (v : Wave) : ℝ :=
  ∑ i ∈ range (2*r), innerR (v i) (v i)

def lag (r : ℕ) (v : Wave) (j : ℕ) : ℝ :=
  ∑ i ∈ range (2*r-j), innerR (v i) (v (i+j))

def blocks (r : ℕ) (b : ℝ) : Wave := fun i => (if i < r then 1 else b, 0)

/-- Divide the overlapping positions into the two within-block pieces
    and the piece crossing the sign change. -/
theorem count {r j : ℕ} (hj : j ≤ r) (b : ℝ) (hb : b*b=1) :
    lag r (blocks r b) j = 2*((r:ℝ)-j)+j*b := by
  unfold lag
  rw [show 2*r-j = (r-j)+j+(r-j) by omega,sum_range_add,sum_range_add]
  have one : (∑ i ∈ range (r-j), innerR (blocks r b i) (blocks r b (i+j))) =
      ∑ _i ∈ range (r-j), (1:ℝ) := by
    apply sum_congr rfl
    intro i hi
    have := mem_range.mp hi
    simp [innerR,blocks,show i<r by omega,show i+j<r by omega]
  have two : (∑ i ∈ range j, innerR (blocks r b (r-j+i))
      (blocks r b (r-j+i+j))) = ∑ _i ∈ range j, b := by
    apply sum_congr rfl
    intro i hi
    have := mem_range.mp hi
    simp [innerR,blocks,show r-j+i<r by omega,show ¬ r-j+i+j<r by omega]
  have three : (∑ i ∈ range (r-j), innerR (blocks r b (r-j+j+i))
      (blocks r b (r-j+j+i+j))) = ∑ _i ∈ range (r-j), (1:ℝ) := by
    apply sum_congr rfl
    intro i hi
    simp [innerR,blocks,show ¬ r-j+j+i<r by omega,show ¬ r-j+j+i+j<r by omega,hb]
  rw [one,two,three]
  simp [Nat.cast_sub hj]
  ring

theorem normalization (r : ℕ) (b : ℝ) (hb : b*b=1) :
    power r (blocks r b) = 2*(r:ℝ) := by
  simpa [lag,power] using count (Nat.zero_le r) b hb

noncomputable def read (r : ℕ) (v : Wave) (f : ℕ → ℝ) : ℝ :=
  ∑ j ∈ range (r+1), f j * (lag r v j / power r v)

/-- Reproduce the value of every real demodulated response through lag r. -/
theorem recover {r : ℕ} (hr : 0 < r) (f : ℕ → ℝ) :
    (3/2:ℝ)*read r (blocks r 1) f - (1/2:ℝ)*read r (blocks r (-1)) f =
    ∑ j ∈ range (r+1), f j := by
  unfold read
  rw [mul_sum,mul_sum,← sum_sub_distrib]
  apply sum_congr rfl
  intro j hj
  have k : j ≤ r := Nat.le_of_lt_succ (mem_range.mp hj)
  rw [count k 1 (by norm_num),count k (-1) (by norm_num),
      normalization r 1 (by norm_num),normalization r (-1) (by norm_num)]
  have pos : 0 < (r:ℝ) := by positivity
  field_simp
  ring

theorem twoPoint (z w : ℝ × ℝ) :
    2*|innerR z w| ≤ innerR z z + innerR w w := by
  unfold innerR
  rcases le_total 0 (z.1*w.1 + z.2*w.2) with h|h
  · rw [abs_of_nonneg h]
    nlinarith [sq_nonneg (z.1-w.1),sq_nonneg (z.2-w.2)]
  · rw [abs_of_nonpos h]
    nlinarith [sq_nonneg (z.1+w.1),sq_nonneg (z.2+w.2)]

theorem lastLag (r : ℕ) (v : Wave) :
    2*|lag r v r| ≤ power r v := by
  unfold lag power
  rw [show 2*r-r = r by omega,show 2*r = r+r by omega,sum_range_add]
  calc
    _ ≤ 2 * ∑ i ∈ range r, |innerR (v i) (v (i+r))| :=
      mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by norm_num)
    _ ≤ _ := by
      rw [mul_sum, ← sum_add_distrib]
      apply sum_le_sum
      intro i _
      rw [Nat.add_comm r i]
      exact twoPoint _ _

/-- Any finite collection of envelopes on these 2r sites reproducing
    every coefficient vector must pay at least two in absolute weights. -/
theorem optimal {ι : Type*} (r : ℕ) (s : Finset ι) (w : ι → ℝ) (v : ι → Wave)
    (hn : ∀ i ∈ s, 0 < power r (v i))
    (exactness : ∀ f, ∑ i ∈ s, w i * read r (v i) f = ∑ j ∈ range (r+1), f j) :
    2 ≤ ∑ i ∈ s, |w i| := by
  have top := exactness (fun j => if r=j then 1 else 0)
  simp [read,ite_mul] at top
  calc
    2 = 2 * |∑ i ∈ s, w i * (lag r (v i) r / power r (v i))| := by
      rw [top,abs_one,mul_one]
    _ ≤ 2 * ∑ i ∈ s, |w i * (lag r (v i) r / power r (v i))| :=
      mul_le_mul_of_nonneg_left (abs_sum_le_sum_abs _ _) (by norm_num)
    _ ≤ _ := by
      rw [mul_sum]
      apply sum_le_sum
      intro i hi
      have hp := hn i hi
      rw [abs_mul,abs_div,abs_of_pos hp,← mul_div_assoc,← mul_div_assoc,div_le_iff₀ hp]
      linarith [mul_le_mul_of_nonneg_left (lastLag r (v i)) (abs_nonneg (w i))]

theorem twoWaves (c t a b y : ℝ) (pos : 0 < c)
    (plus : a = (1-t)*y + t*c*y)
    (minus : b = (1-t)*y - t*c*y) :
    ((1+c)/(2*c))*a - ((1-c)/(2*c))*b = y := by
  rw [plus,minus]
  field_simp
  ring

/-- Finite-order transfer with independent errors in packet readouts
    and the last omitted terms of the target. -/
theorem transfer {r : ℕ} (hr : 0 < r) (f : ℕ → ℝ)
    {a b p ea eb ep : ℝ}
    (plus : |a-read r (blocks r 1) f| ≤ ea)
    (minus : |b-read r (blocks r (-1)) f| ≤ eb)
    (rest : |(∑ j ∈ range (r+1), f j)-p| ≤ ep) :
    |(3*a-b)/2-p| ≤ (3*ea+eb)/2 + ep := by
  have h := recover hr f
  rw [abs_le] at plus minus rest ⊢
  constructor <;> linarith

/-- The best possible overlap with any final register fixes the success
    bound when two freely evolved waves differ on an untouched arc. -/
theorem meeting {r arc loss forward backward gap : ℝ}
    (hr : 0 ≤ r) (hg : 0 ≤ gap)
    (f : forward ≤ loss) (b : backward ≤ loss)
    (compare : arc ≤ gap + forward + backward)
    (proj : gap^2 = 2-2*r) :
    r^2 ≤ (1 - (max 0 (arc-2*loss))^2/2)^2 := by
  have h : max 0 (arc-2*loss) ≤ gap := max_le hg (by linarith)
  have z := pow_le_pow_left₀ (le_max_left 0 (arc-2*loss)) h 2
  exact pow_le_pow_left₀ hr (by linarith) 2

/-- Two split doublets result in a ratio independent of the clock factor. -/
theorem unitFree {a b d k : ℝ} (ha : a < b) (hk : 0 < k) :
    k*(a+d) / (k*(b+d)-k*(a+d)) = (a+d)/(b-a) := by
  have ne := sub_pos.mpr ha
  rw [show k*(b+d)-k*(a+d)=k*(b-a) by ring]
  field_simp

theorem quadraticTest (a b r : ℝ) :
    (a+4*r)/(b-a) - 4*((a+r)/(b-a)) + 3*(a/(b-a)) = 0 := by ring

theorem intervalRefutation {x y z l h k : ℝ}
    (a : x ≤ h) (b : l ≤ y) (c : z ≤ k)
    (miss : k - 4*l + 3*h < 0) : z-4*y+3*x ≠ 0 := by
  linarith

/-- An explicit rational certificate for the six synthetic probability
    intervals after the inverse-angle calculation in trial.py. -/
theorem sixReadings {x y z : ℝ}
    (a : x ≤ 352386/1000000)
    (b : 633478/1000000 ≤ y)
    (c : z ≤ 1438819/1000000) : z-4*y+3*x ≠ 0 :=
  intervalRefutation a b c (by norm_num)

section Loop

/-- Rayleigh comparisons for S = X+Y, T = X-Y, Z = 2S+T.
    Each parameter is an extreme of a compressed Hermitian block. -/
theorem spread {s S t T Z : ℝ}
    (onS : 2*S+t ≤ Z) (onT : 2*s+T ≤ Z) :
    S-s ≤ Z-S-s-t ∧ T-t ≤ 2*(Z-S-s-t) := by
  constructor <;> linarith

/-- A loop of comparisons pays for all internal spreads even when
    the baseline levels on different vertices have no rate of convergence. -/
theorem loop {ι : Type*} [Fintype ι] (next : Equiv.Perm ι)
    (s S t T Z D err : ι → ℝ)
    (onS : ∀ i, 2*S i+t i ≤ Z i)
    (onT : ∀ i, 2*s i+T i ≤ Z i)
    (data : ∀ i, Z i - S i - s (next i) - t (next i) ≤ D i + err i) :
    (∑ i : ι, (S i - s i)) ≤ (∑ i : ι, (D i + err i)) ∧
    (∑ i : ι, (T i - t i)) ≤ 2*(∑ i : ι, (D i + err i)) := by
  have budget : (∑ i : ι, (Z i - S i - s i - t i)) ≤ (∑ i : ι, (D i + err i)) := by
    have obs := Finset.sum_le_sum (s := Finset.univ) (fun i _ => data i)
    simp only [sum_sub_distrib, Equiv.sum_comp next] at obs ⊢
    exact obs
  constructor
  · exact (sum_le_sum (fun i _ => (spread (onS i) (onT i)).1)).trans budget
  · apply le_trans _ (mul_le_mul_of_nonneg_left budget (by norm_num : (0:ℝ) ≤ 2))
    rw [mul_sum]
    exact sum_le_sum (fun i _ => (spread (onS i) (onT i)).2)

/-- Recover the rest block from the two signed observations. -/
theorem compression {s S t T x y a b e : ℝ}
    (xs : s ≤ x+y) (xS : x+y ≤ S) (xt : t ≤ x-y) (xT : x-y ≤ T)
    (as' : s ≤ a+b) (aS : a+b ≤ S) (at' : t ≤ a-b) (aT : a-b ≤ T)
    (h : S-s ≤ e) (k : T-t ≤ 2*e) :
    2*|y-b| ≤ 3*e ∧ 2*|x-a| ≤ 3*e := by
  rw [← abs_of_pos (show (0:ℝ)<2 by norm_num), ← abs_mul, ← abs_mul,abs_le,abs_le]
  constructor <;> constructor <;> linarith

/-- Subtracting the signed errors from the three comparisons cancels
    every affine scalar shift at one node. -/
theorem centre (z p q a b : ℝ) :
    (z+3*a+b)-2*(p+a+b)+(q-a+b) = z-2*p+q := by ring

end Loop

/-- The paired tag suppresses a leading even correction to the pencil. -/
theorem paired {s S t T Z H x y Y : ℝ} (s0 : s ≤ S) (s1 : S+t ≤ 2*x)
    (t1 : s+T ≤ 2*x) (z0 : 6*x ≤ Z+H) (yl : 6*s-3*T-Z ≤ 8*y)
    (yh : 8*Y ≤ 3*S-6*t+H) :
    0 ≤ Z+H-S-T-2*(s+t) ∧ 8*(Y-y) ≤ 9*(Z+H-S-T-2*(s+t)) := by
  constructor <;> linarith


/-- Add both tags and orientations. The four unobservable origins disappear. -/
theorem gaps (u U l L v V k K a b c d : ℝ) :
    (u-v-a+d)+(-L+K-a+d)+(U-V-c+b)+(-l+k-c+b)
      = (u-l)+(U-L)-(v-k)-(V-K)-2*((a-b)+(c-d)) := by ring

/-- At two radii the terms of degrees one, two and three cancel exactly. -/
theorem twoRadii (a b c d r : ℝ) (f : ℝ → ℝ)
    (h : ∀ t, f t = a+b*t+c*t^2+d*t^3) :
    (9*(f r+f (-r))-(f (3*r)+f (-3*r)))/16 = a := by
  simp only [h]
  ring

end Patch
#print axioms Patch.count
#print axioms Patch.normalization
#print axioms Patch.recover
#print axioms Patch.twoPoint
#print axioms Patch.lastLag
#print axioms Patch.optimal
#print axioms Patch.twoWaves
#print axioms Patch.transfer
#print axioms Patch.meeting
#print axioms Patch.unitFree
#print axioms Patch.quadraticTest
#print axioms Patch.intervalRefutation
#print axioms Patch.sixReadings
#print axioms Patch.spread
#print axioms Patch.loop
#print axioms Patch.compression
#print axioms Patch.centre
#print axioms Patch.paired
#print axioms Patch.gaps
#print axioms Patch.twoRadii
