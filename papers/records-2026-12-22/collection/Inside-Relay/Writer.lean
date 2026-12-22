import ReadingPorts
import MustMeet
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge Rack NodeAverage RefTable OrbitRack
open scoped InnerProductSpace
namespace Writer

variable {ι Y : Type*} [Fintype ι] [Fintype Y] {h R n : ℕ}
  {p : Fin n → ℝ} {X : ι → Space n} {t W b : ℝ}

abbrev Ports (ι Y : Type*) [Fintype ι] [Fintype Y] (K n : ℕ) :=
  OrthonormalBasis (ι × Y × Fin K) ℂ (Space n)

def runs (p : Fin n → ℝ) (X : ι → Space n) (t : ℝ) {K : ℕ}
    (B : Ports ι Y K n) (a : ι → Fin K → Y) : Prop :=
  ∀ i (l : Fin K), roll (cost p) t X l.val i = B (i,a i l,l)

theorem solutions [Nonempty ι] (y : Y) (hh : 0 < h) (hr : 0 < R) (ht : 0 < t)
    (enough : 2 * half (h*R) t ≤ W) :
    ∃ (n : ℕ) (p : Fin n → ℝ) (X : ι → Space n) (b : ℝ),
      Room p X (fair ι) h R (waste (h*R) (Fintype.card Y)) t b W ∧
      bill (fair ι) (average p X) = minimum (h*R) (waste (h*R) (Fintype.card Y)) t W ∧
      (∀ a : ι → Fin (h*R) → Y, ∃ B : Ports ι Y (h*R) n, runs p X t B a) := by
  classical
  let d := Fintype.equivFin (ι × Y × Fin (h*R))
  exact ⟨_,_,_,_,FullPrice.fits y t W d hh hr ht enough,
    FullPrice.pays d y t W (Nat.mul_pos hh hr),
    fun a => ReadingPorts.install y t W d hh hr ht a⟩

def latch (y : Y) (f : ι → Y) (i : ι) (m : Fin (h*R)) :=
  if m.val = 0 then y else f i

theorem initially {y : Y} {f : ι → Y} {B : Ports ι Y (h*R) n}
    (a : runs p X t B (latch (h:=h) (R:=R) y f)) (hk : 0 < h*R) (i : ι) :
    X i = B (i,y,⟨0,hk⟩) := by
  simpa [latch,ClockFrame.start] using a i ⟨0,hk⟩

theorem delivered {y : Y} {f : ι → Y} {B : Ports ι Y (h*R) n}
    (a : runs p X t B (latch (h:=h) (R:=R) y f)) (i : ι) (m : ℕ) (hm : 0 < m) (k : m < h*R) :
    roll (cost p) t X m i = B (i,f i,⟨m,k⟩) := by
  simpa [latch,hm.ne'] using a i ⟨m,k⟩

theorem reset {y : Y} {f : ι → Y} {B : Ports ι Y (h*R) n}
    (a : runs p X t B (latch (h:=h) (R:=R) y f)) (hh : 0 < h) (hr : 1 < R) (i : ι) :
    h % h = 0 ∧ ∃ l : Fin (h*R), l.val = h ∧ roll (cost p) t X h i = B (i,f i,l) := by
  have v : h < h * R := by simpa using Nat.mul_lt_mul_of_pos_left hr hh
  exact ⟨Nat.mod_self _,⟨h,v⟩,rfl,delivered a i h hh v⟩

end Writer

#print axioms Writer.solutions
#print axioms Writer.initially
#print axioms Writer.delivered
#print axioms Writer.reset
