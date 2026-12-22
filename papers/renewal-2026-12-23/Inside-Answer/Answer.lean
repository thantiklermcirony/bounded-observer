import Ground

noncomputable section
open Routing Gates Ground
namespace Answer

def hit (v : V) (t : Bool) := ∑ l : Label, if l.2.2 = t then (v l)^2 else 0
def readout (p : Path) := hit p.f true / weight p.f

theorem support (u : Bool → ℝ) (t : Bool) (l : Label) (ne : l.2.2 ≠ t) :
    slot u t l = 0 := by
  have h (b : Bool) : l ≠ A b t := fun z => ne (by rw [z]; rfl)
  simp [slot,Finset.sum_apply,ket,h]

theorem read (u : Bool → ℝ) (t : Bool) (r : ℝ) :
    hit (r • slot u t) true =
      if t then weight (r • slot u t) else 0 := by
  unfold hit weight
  cases t
  · apply Finset.sum_eq_zero
    intro l _
    split
    · next h =>
        have e : l.2.2 ≠ false := by simp [h]
        simp [support u false l e]
    · rfl
  · rw [ite_eq_left rfl]
    apply Finset.sum_congr rfl
    intro l _
    split
    · rfl
    · next h => simp [support u true l h]

theorem present (u : Bool → ℝ) (t : Bool) (c : ℝ) (hc : c ≠ 0)
    (active : u ≠ 0) : weight (c • slot u t) ≠ 0 := by
  intro h
  have z := (equal (c • slot u t) 0).mp (by simpa using h)
  apply active
  ext b
  have x := congrFun z (A b t)
  simpa [atSlot,hc] using x

theorem phase (a b : Bool) : sign a * sign b ≠ 0 := by
  cases a <;> cases b <;> norm_num [sign]

theorem one (e : Addr) (neg rev : Bool) (p : Path)
    (ground : energy (move e neg rev) p = 0) (nonzero : p.a ≠ 0) :
    weight p.f ≠ 0 ∧ readout p = if rev then 1 else 0 := by
  obtain ⟨u,_,ha,hf⟩ := (Ground.one e neg rev p).mp ground
  have active : u ≠ 0 := by
    intro h
    apply nonzero
    simp [ha,h,slot]
  have ok := present u rev _ (phase neg rev) active
  rw [readout,hf,read]
  refine ⟨ok,?_⟩
  split <;> simp [ok]

theorem existsReader (e : Addr) (neg rev : Bool) :
    ∃ p : Path, energy (move e neg rev) p = 0 ∧ p.a ≠ 0 ∧
      weight p.f ≠ 0 ∧ readout p = if rev then 1 else 0 := by
  let u : Bool → ℝ := fun b => if b then 0 else 1
  let H := move e neg rev
  have hn : (history H u).a ≠ 0 := by
    intro h
    have a : slot u false = 0 := h
    have b := atSlot u false false
    simp [a,u] at b
  exact ⟨history H u,attain H u,hn,one e neg rev _ (attain H u) hn⟩

end Answer

#print axioms Answer.support
#print axioms Answer.read
#print axioms Answer.present
#print axioms Answer.phase
#print axioms Answer.one
#print axioms Answer.existsReader
