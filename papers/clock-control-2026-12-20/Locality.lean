import Mathlib.Topology.Instances.RealVectorSpace
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/- The four inputs are independent symmetric tables at the four forward
   neighbours of a centre with zero perturbation. The time row has sign -1.
   The hypothesis is preservation of the local conservation test, with no
   assumption that the response is additive or that observers are isotropic. -/
namespace Locality
abbrev I := Fin 4
abbrev Row := I → ℝ
abbrev Table := I → Row
def Sym (S : Table) : Prop := ∀ i j, S i j = S j i
def liftRow (i : I) (v : Row) : Table :=
  fun a b => if a = i then v b else if b = i then v a else 0
def axis (i : I) (t : ℝ) : Row := fun a => if a = i then t else 0

def Preserves (F : Table → Table) : Prop :=
  ∀ A B C D : Table, Sym A → Sym B → Sym C → Sym D →
  A 0 = B 1 + C 2 + D 3 → F A 0 = F B 1 + F C 2 + F D 3

/-- Every row has a symmetric completion without changing its entries. -/
theorem lift_ok (i : I) (v : Row) : Sym (liftRow i v) ∧ liftRow i v i = v := by
  constructor
  · intro a b
    by_cases ha : a = i <;> by_cases hb : b = i <;> simp [liftRow,ha,hb]
  · funext a
    simp [liftRow]

/-- Balance of two nonzero rows makes every output row use the same rule. -/
theorem one_row (F : Table → Table) (h0 : F 0 = 0) (h : Preserves F)
    (S : Table) (hs : Sym S) (i : I) :
    F S i = F (liftRow 0 (S i)) 0 := by
  have z : Sym 0 := fun _ _ => rfl
  have eq : ∀ A B : Table, Sym A → Sym B → A 0 = B 1 → F A 0 = F B 1 := by
    intro A B ha hb e
    simpa [h0] using h A B 0 0 ha hb z z (by simpa using e)
  fin_cases i
  · exact (eq S (liftRow 1 (S 0)) hs (lift_ok _ _).1 (lift_ok _ _).2.symm).trans
      (eq (liftRow 0 (S 0)) (liftRow 1 (S 0)) (lift_ok _ _).1 (lift_ok _ _).1
        ((lift_ok _ _).2.trans (lift_ok _ _).2.symm)).symm
  · exact (eq (liftRow 0 (S 1)) S (lift_ok _ _).1 hs (lift_ok _ _).2).symm
  · have e := h (liftRow 0 (S 2)) 0 S 0 (lift_ok _ _).1 z hs z
      (by simpa using (lift_ok 0 (S 2)).2)
    simpa [h0] using e.symm
  · have e := h (liftRow 0 (S 3)) 0 0 S (lift_ok _ _).1 z z hs
      (by simpa using (lift_ok 0 (S 3)).2)
    simpa [h0] using e.symm

/-- A single continuous calibration and the local test force one scalar
    on every symmetric input. Its sign and value are not determined. -/
theorem one_coefficient (F : Table → Table) (h0 : F 0 = 0)
    (hs : ∀ S, Sym S → Sym (F S)) (h : Preserves F)
    (hc : Continuous (fun t : ℝ => F (liftRow 0 (axis 0 t)) 0 0)) :
    ∃ κ : ℝ, ∀ S, Sym S → ∀ i j, F S i j = κ * S i j := by
  let K : Row → Row := fun v => F (liftRow 0 v) 0
  have row : ∀ S, Sym S → ∀ i, F S i = K (S i) := one_row F h0 h
  have lift : ∀ i v, F (liftRow i v) i = K v := by
    intro i v
    rw [row _ (lift_ok _ _).1, (lift_ok i v).2]
  have z : Sym 0 := fun _ _ => rfl
  have hz : K 0 = 0 := by
    have e := row 0 z 0
    rw [h0] at e
    exact e.symm
  have add : ∀ v w, K (v+w) = K v + K w := by
    intro v w
    have e := h (liftRow 0 (v+w)) (liftRow 1 v) (liftRow 2 w) 0
      (lift_ok _ _).1 (lift_ok _ _).1 (lift_ok _ _).1 z (by
        rw [(lift_ok _ _).2, (lift_ok _ _).2, (lift_ok _ _).2]
        simp)
    rw [lift, lift, lift, h0] at e
    simpa using e
  have transfer : ∀ (i j : I) (v : Row), j ≠ i → K v j = K (axis i (v j)) i := by
    intro i j v ne
    have e := hs _ (lift_ok i v).1 i j
    have side : liftRow i v j = axis i (v j) := by
      funext k
      simp [liftRow,axis,ne]
    rw [lift, row _ (lift_ok _ _).1 j, side] at e
    exact e
  let f : ℝ →+ ℝ := {
    toFun := fun t => K (axis 0 t) 0
    map_zero' := by
      have e : axis 0 0 = 0 := by funext j; simp [axis]
      rw [e,hz]
      rfl
    map_add' := by
      intro a b
      have e : axis 0 (a+b) = axis 0 a + axis 0 b := by
        funext j
        by_cases h : j = 0 <;> simp [axis,h]
      rw [e,add]
      rfl }
  have coord : ∀ v j, K v j = f (v j) := by
    intro v j
    by_cases hj : j = 0
    · subst j
      rw [transfer 1 0 v (by decide),transfer 0 1 (axis 1 (v 0)) (by decide)]
      change K (axis 0 (axis 1 (v 0) 1)) 0 = K (axis 0 (v 0)) 0
      simp [axis]
    · exact transfer 0 j v hj
  refine ⟨f 1, ?_⟩
  intro S hS i j
  rw [row S hS,coord]
  have lin := map_real_smul f (show Continuous f from hc) (S i j) 1
  simpa only [smul_eq_mul,mul_one,mul_comm] using lin

end Locality
