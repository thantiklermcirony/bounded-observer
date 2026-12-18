import Std

/-! Real-coordinate record states and an unlabelled swap echo.
The equalities are polynomial, so they work over any commutative ring.
No project files or external mathematical libraries are imported. -/
namespace LinkEcho
open Lean.Grind
attribute [local instance] Semiring.natCast

structure Link where
  left : Bool
  right : Bool
  active : Bool

def opposite (e : Link) : Bool := e.active && (e.left != e.right)

def count : List Link → Nat
  | [] => 0
  | e :: es => if opposite e then count es + 1 else count es

variable {R I : Type} [CommRing R]

def total {A : Type} (f : A → R) : List A → R
  | [] => 0
  | a :: as => f a + total f as

theorem scale {A : Type} (f : A → R) (xs : List A) (c : R) :
    total (fun a => f a * c) xs = total f xs * c := by
  induction xs with
  | nil => simp only [total]; grind
  | cons a as ih => simp only [total, ih]; grind

def dot (basis : List I) (u v : I → R) : R :=
  total (fun i => u i * v i) basis

theorem dot_symm (b : List I) (u v : I → R) : dot b u v = dot b v u := by
  unfold dot
  congr 1
  funext i
  exact CommSemiring.mul_comm _ _

/-- Coordinate sum of the overlap of u ⊗ v with a ⊗ b, times the
overlap for any remaining links. -/
def localSum (basis : List I) (u v a b : I → R) (tail : R) : R :=
  total (fun i => total (fun j => ((u i * v j) * (a i * b j)) * tail) basis) basis

theorem factor (basis : List I) (u v a b : I → R) (tail : R) :
    localSum basis u v a b tail = dot basis u a * (dot basis v b * tail) := by
  have inner (i : I) :
      total (fun j => ((u i * v j) * (a i * b j)) * tail) basis =
      (u i * a i) * (dot basis v b * tail) := by
    have h : (fun j => ((u i * v j) * (a i * b j)) * tail) =
        (fun j => (v j * b j) * (u i * a i * tail)) := by
      funext j
      grind
    rw [h, scale (fun j => v j * b j)]
    unfold dot
    grind
  unfold localSum
  simp only [inner]
  exact scale (fun i => u i * a i) basis _

/-- The same pair of record states is used on each link. A live link
exchanges the endpoint states. A dormant link leaves them in place. -/
def contribute (b : List I) (s : Bool → I → R) (e : Link) (t : R) : R :=
  let u := s e.left
  let v := s e.right
  localSum b u v (if e.active then v else u) (if e.active then u else v) t

theorem one_link (b : List I) (s : Bool → I → R) (r t : R)
    (unit : ∀ a, dot b (s a) (s a) = 1) (cross : dot b (s false) (s true) = r)
    (e : Link) :
    contribute b s e t = if opposite e then r^2 * t else t := by
  have rev : dot b (s true) (s false) = r := (dot_symm _ _ _).trans cross
  obtain ⟨a,c,d⟩ := e
  cases d <;> cases a <;> cases c <;>
    simp [contribute, opposite, factor, unit, cross, rev, Semiring.one_mul] <;> grind

def echo (b : List I) (s : Bool → I → R) : List Link → R
  | [] => 1
  | e :: es => contribute b s e (echo b s es)

theorem product_law (b : List I) (s : Bool → I → R) (r : R)
    (unit : ∀ a, dot b (s a) (s a) = 1) (cross : dot b (s false) (s true) = r)
    (es : List Link) : echo b s es = (r^2) ^ count es := by
  induction es with
  | nil => exact (Semiring.pow_zero _).symm
  | cons e es ih =>
    rw [echo, one_link b s r _ unit cross, count, ih]
    split
    · rw [Semiring.pow_succ (r^2) (count es), CommSemiring.mul_comm]
    · rfl

/-- Polynomial continuation in x = r² for a finite weighted ensemble. -/
def poly (samples : List (R × List Link)) (x : R) : R :=
  total (fun w => w.1 * x ^ count w.2) samples

theorem ensemble (b : List I) (s : Bool → I → R) (r : R)
    (unit : ∀ a, dot b (s a) (s a) = 1) (cross : dot b (s false) (s true) = r)
    (samples : List (R × List Link)) :
    total (fun w : R × List Link => w.1 * echo b s w.2) samples =
      poly samples (r^2) := by
  simp only [poly, product_law b s r unit cross]

def geometric (x : R) : Nat → R
  | 0 => 0
  | k+1 => geometric x k * x + 1

theorem diff_power (x : R) (k : Nat) :
    x^k - (1:R)^k = (x-1) * geometric x k := by
  induction k with
  | zero => simp only [Semiring.pow_zero, geometric]; grind
  | succ k ih =>
    have ones (n : Nat) : (1:R)^n = 1 := by
      induction n with
      | zero => exact Semiring.pow_zero _
      | succ n hn => rw [Semiring.pow_succ, hn, Semiring.one_mul]
    rw [ones] at ih
    rw [ones, Semiring.pow_succ, geometric]
    grind

theorem geometric_one (k : Nat) : geometric (1:R) k = (Nat.cast k : R) := by
  induction k with
  | zero => exact Semiring.natCast_zero.symm
  | succ k ih => rw [geometric, ih, Semiring.mul_one, Semiring.natCast_succ]

def slope (samples : List (R × List Link)) (x : R) : R :=
  total (fun w => w.1 * geometric x (count w.2)) samples

theorem difference_at_one (samples : List (R × List Link)) (x : R) :
    poly samples x - poly samples 1 = (x-1) * slope samples x := by
  unfold poly slope
  induction samples with
  | nil => simp only [total]; grind
  | cons w ws ih =>
    simp only [total]
    have h := diff_power x (count w.2)
    grind

theorem mean_at_one (samples : List (R × List Link)) :
    slope samples 1 =
      total (fun w : R × List Link => w.1 * (Nat.cast (count w.2) : R)) samples := by
  simp only [slope, geometric_one]

/-- Two cuts with six and four links under independent common loading p.
The recursion averages one inactive and one active crossing at each step. -/
def independent (p x : R) : Nat → R
  | 0 => 1
  | k+1 => (1-p) * independent p x k + p * (x * independent p x k)

theorem independent_law (p x : R) (m : Nat) :
    independent p x m = (1-p+p*x)^m := by
  induction m with
  | zero => exact (Semiring.pow_zero _).symm
  | succ m ih =>
    rw [independent, ih, Semiring.pow_succ]
    grind

theorem six_four_difference (p x : R) :
    independent p x 6 - independent p x 4 =
      (x-1) * p * (2+p*(x-1)) * (1-p+p*x)^4 := by
  rw [independent_law, independent_law]
  let a := 1-p+p*x
  have h : (x-1) * p * (2+p*(x-1)) = a^2-1 := by unfold a; grind
  rw [h]
  change a^6-a^4 = (a^2-1)*a^4
  grind

#print axioms independent_law
#print axioms six_four_difference
#print axioms factor
#print axioms one_link
#print axioms product_law
#print axioms ensemble
#print axioms difference_at_one
#print axioms mean_at_one
end LinkEcho
