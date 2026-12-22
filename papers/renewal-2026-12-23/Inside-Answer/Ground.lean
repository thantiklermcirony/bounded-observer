import Clean
noncomputable section
open Routing Gates
namespace Ground

def weight (v : V) := ∑ l, v l ^ 2

theorem positive (v : V) : 0 ≤ weight v :=
  Finset.sum_nonneg fun _ _ => sq_nonneg _

theorem equal (x y : V) : weight (x-y) = 0 ↔ x = y := by
  unfold weight
  rw [Finset.sum_eq_zero_iff_of_nonneg (fun _ _ => sq_nonneg _)]
  constructor
  · intro h
    ext l
    have e := h l (Finset.mem_univ _)
    simpa [sub_eq_zero] using e
  · intro h l _
    simp [h]

def slot (f : Bool → ℝ) (t : Bool) : V := ∑ b, f b • ket (A b t)
def select (x : V) (b : Bool) := x (A b false)

theorem atSlot (f : Bool → ℝ) (t b : Bool) : slot f t (A b t) = f b := by
  cases b <;> simp [slot,ket,A,Finset.sum_apply]

theorem start (f : Bool → ℝ) : select (slot f false) = f := by
  exact funext (atSlot f false)

structure Path where
  a : V
  b : V
  c : V
  d : V
  e : V
  f : V

def energy (H : Op) (p : Path) :=
  weight (p.a - slot (select p.a) false) +
  weight (p.b - H p.a) +
  weight (p.c - Gates.split p.b) +
  weight (p.d - H p.c) +
  weight (p.e - Gates.join p.d) +
  weight (p.f - H p.e)

def history (H : Op) (u : Bool → ℝ) : Path :=
  let a := slot u false
  let b := H a
  let c := Gates.split b
  let d := H c
  let e := Gates.join d
  ⟨a,b,c,d,e,H e⟩

theorem minimum (H : Op) (p : Path) : 0 ≤ energy H p := by
  unfold energy
  exact add_nonneg (add_nonneg (add_nonneg (add_nonneg (add_nonneg (positive _) (positive _))
    (positive _)) (positive _)) (positive _)) (positive _)

theorem attain (H : Op) (u : Bool → ℝ) : energy H (history H u) = 0 := by
  simp [energy,history,start,weight]

theorem forced (H : Op) (p : Path) (h : energy H p = 0) :
    p = history H (select p.a) := by
  have zero (v w : V) (le : weight (v-w) ≤ energy H p) : v = w :=
    (equal v w).mp (le_antisymm (le.trans h.le) (positive _))
  have a := positive (p.a - slot (select p.a) false)
  have b := positive (p.b - H p.a)
  have c := positive (p.c - Gates.split p.b)
  have d := positive (p.d - H p.c)
  have e := positive (p.e - Gates.join p.d)
  have f := positive (p.f - H p.e)
  have ha : p.a = slot (select p.a) false := zero _ _ (by unfold energy; linarith)
  have hb : p.b = H p.a := zero _ _ (by unfold energy; linarith)
  have hc : p.c = Gates.split p.b := zero _ _ (by unfold energy; linarith)
  have hd : p.d = H p.c := zero _ _ (by unfold energy; linarith)
  have he : p.e = Gates.join p.d := zero _ _ (by unfold energy; linarith)
  have hf : p.f = H p.e := zero _ _ (by unfold energy; linarith)
  conv_lhs =>
    rw [← show Path.mk p.a p.b p.c p.d p.e p.f = p by rfl,hf,he,hd,hc,hb,ha]
  rfl

theorem ends (e : Addr) (neg rev : Bool) (u : Bool → ℝ) :
    (history (move e neg rev) u).f = (sign neg * sign rev) • slot u rev :=
  Clean.one e neg rev u

/-- Zero energy selects exactly the histories whose output bit answers
the reversal question. Both input amplitudes of the charge cell return. -/
theorem one (e : Addr) (neg rev : Bool) (p : Path) :
    energy (move e neg rev) p = 0 ↔
      ∃ u : Bool → ℝ, p = history (move e neg rev) u ∧
        p.a = slot u false ∧ p.f = (sign neg * sign rev) • slot u rev := by
  constructor
  · intro h
    obtain ⟨u,hu⟩ : ∃ u, p = history (move e neg rev) u := ⟨_,forced _ p h⟩
    rw [hu]
    exact ⟨u,rfl,rfl,ends e neg rev u⟩
  · rintro ⟨u,rfl,_,_⟩
    exact attain _ _

end Ground

#print axioms Ground.positive
#print axioms Ground.equal
#print axioms Ground.atSlot
#print axioms Ground.start
#print axioms Ground.minimum
#print axioms Ground.attain
#print axioms Ground.forced
#print axioms Ground.ends
#print axioms Ground.one
