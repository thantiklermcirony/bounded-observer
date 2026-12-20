import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

/- The circuit algebra is over single bits. Distances use square coordinates
   before the change to physical lattice coordinates. Entropies below are
   real scalars. The information inequalities are explicit hypotheses. -/
namespace Locality

def rectangle (x top right corner : Bool) : Bool :=
  x ^^ top ^^ right ^^ corner

theorem rectangle_zero (u v U V : Bool) :
    rectangle (u ^^ v) (u ^^ V) (U ^^ v) (U ^^ V) = false := by
  decide +revert

theorem rectangle_reverse (x t r c : Bool) :
    rectangle (rectangle x t r c) t r c = x := by
  decide +revert

theorem rectangle_circuit (x t r c : Bool) :
    (r ^^ ((c ^^ t) ^^ x)) = rectangle x t r c := by
  decide +revert

/- The descending pass writes adjacent differences with the first target
   unchanged. The ascending pass integrates them from the control bit. -/
def differences (prev : Bool) : List Bool → List Bool
  | [] => []
  | x :: xs => (prev ^^ x) :: differences x xs

def cumulative (prev : Bool) : List Bool → List Bool
  | [] => []
  | x :: xs => (prev ^^ x) :: cumulative (prev ^^ x) xs

theorem integrate (control prev : Bool) (xs : List Bool) :
    cumulative (control ^^ prev) (differences prev xs) =
      xs.map (fun x => control ^^ x) := by
  induction xs generalizing prev with
  | nil => rfl
  | cons x xs ih =>
    have h : ((control ^^ prev) ^^ (prev ^^ x)) = (control ^^ x) := by
      cases control <;> cases prev <;> cases x <;> rfl
    simp only [differences, cumulative, List.map_cons, h, ih]

theorem broadcast (control : Bool) (xs : List Bool) :
    cumulative control (differences false xs) = xs.map (fun x => control ^^ x) := by
  simpa using integrate control false xs

theorem layers (n : ℕ) (hn : 4 ≤ n) :
    (2*(n-1)-1) + (2*(n-2)-1) + max (2*(n-1)-1) (2*(n-2)-1) =
      6*n-11 := by
  omega

/- The panel anchored at the highest selected mode reads its coefficient
   and its XOR with each other coefficient. Strip offsets can be removed
   one coordinate at a time. -/
def panel {ι : Type} (c : Bool × (ι → Bool)) : Bool × (ι → Bool) :=
  (c.1, fun i => c.1 ^^ c.2 i)

theorem panel_inverse {ι : Type} (c : Bool × (ι → Bool)) : panel (panel c) = c := by
  apply Prod.ext
  · rfl
  · funext i
    change (c.1 ^^ (c.1 ^^ c.2 i)) = c.2 i
    cases c.1 <;> cases c.2 i <;> rfl

theorem panel_injective {ι : Type} :
    Function.Injective (panel (ι := ι)) :=
  Function.LeftInverse.injective panel_inverse

theorem recover_offset (a b s : Bool) :
    (s ^^ (s ^^ a ^^ b)) = (a ^^ b) := by
  decide +revert

def distance (du dv : ℤ) : ℤ := |du + dv| + |du - dv|

theorem square_metric (du dv : ℤ) : distance du dv = 2 * max |du| |dv| := by
  simp only [distance, abs_eq_max_neg]
  omega

theorem panel_separation (q v w : ℤ) (hq : 0 ≤ q) (hv : |v| ≤ q) (hw : |w| ≤ q) :
    distance (q - (-q)) (v-w) = 4*q := by
  rw [square_metric]
  simp only [abs_eq_max_neg] at *
  omega

theorem rim_separation (q u v x y : ℤ) (hp : max |u| |v| = q)
    (hr : max |x| |y| = 2*q) :
    2*q ≤ distance (x-u) (y-v) := by
  rw [square_metric]
  simp only [abs_eq_max_neg] at *
  omega

theorem cones_disjoint (r q d a b : ℤ) (hsmall : r < q) (hfar : 2*q ≤ d)
    (htri : d ≤ a+b) (ha : a ≤ r) : r < b := by
  omega

/- If X is the whole first side and the two E registers on the other
   side are disjoint, weak monotonicity is the displayed hypothesis. -/
def info (x y xy : ℝ) : ℝ := x + y - xy

theorem two_registers (x e₁ e₂ xe₁ xe₂ : ℝ)
    (hweak : e₁+e₂ ≤ xe₁+xe₂) :
    info x e₁ xe₁ + info x e₂ xe₂ ≤ 2*x := by
  unfold info
  linarith

/- d,e,de are entropies of the mean state. dc,ec,dec are their
   conditional averages. Orthogonal labels contribute m bits jointly. -/
theorem readable (m d e de dc ec dec : ℝ) (hread : de = m+dec)
    (hsub : 0 ≤ info d e de) :
    m ≤ (d-dc) + (e-ec) + info dc ec dec := by
  unfold info at *
  linarith

theorem one_panel (m cost d e de dec : ℝ) (hread : de = m+dec)
    (hsub : 0 ≤ info d e de)
    (hdata : info (m+d) (m+e) (2*m+dec) ≤ 2*cost) :
    m/2 ≤ cost := by
  unfold info at *
  linarith

/- The first two losses come from measuring b and then a. The retained
   information on either side bounds that of each individual panel. -/
theorem two_panels (m e afterB afterAB chiD chiE d₁ d₂ e₁ e₂ j₁ j₂ : ℝ)
    (hb : chiD + afterB ≤ e) (ha : chiE + afterAB ≤ afterB)
    (hd₁ : d₁ ≤ chiD) (hd₂ : d₂ ≤ chiD)
    (he₁ : e₁ ≤ chiE) (he₂ : e₂ ≤ chiE)
    (hr₁ : m ≤ d₁+e₁+j₁) (hr₂ : m ≤ d₂+e₂+j₂)
    (hpairs : j₁+j₂ ≤ 2*afterAB) : m ≤ e := by
  linarith

theorem cost (n j : ℕ) (hj : 1 ≤ j) (hk : j+3 ≤ 4*n) :
    4*n-(j+3)+(j-1) = 4*(n-1) := by
  omega

end Locality
