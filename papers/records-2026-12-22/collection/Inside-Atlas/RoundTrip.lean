import FreeTick
import Faithful
noncomputable section
open Matrix InsideKernel.Reconstruction QuietLift LocalMeter PathTime ConeOrbit LoopMap WordBasis Tags CrossTest FreeTick
namespace RoundTrip

variable {M : Type*} [Monoid M] [StarMul M]
    {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n} {w x y : M} {r : ℕ}

theorem indepUntil {k : ℕ} (g : ∀ r, r < k → ¬recurs Q w x r) :
    LinearIndependent ℂ (fun j : Fin k => Q.act (fly w x j.val)) := by
  induction k with
  | zero =>
    apply Fintype.linearIndependent_iff.mpr
    intro c s i
    exact Fin.elim0 i
  | succ k ih =>
    apply Fintype.linearIndependent_iff.mpr
    intro c s i
    rw [Fin.sum_univ_castSucc] at s
    simp only [Fin.val_castSucc,Fin.val_last] at s
    have a : c (Fin.last k)=0 := by
      by_contra q
      apply g k (by omega)
      refine ⟨fun j => (-(c (Fin.last k))⁻¹)*c j.castSucc,?_⟩
      have t := eq_neg_of_add_eq_zero_left s
      simp only [← smul_smul]
      rw [← Finset.smul_sum,t,neg_smul,smul_neg,inv_smul_smul₀ q,neg_neg]
    rw [a,zero_smul,add_zero] at s
    refine Fin.lastCases a (fun j => ?_) i
    exact Fintype.linearIndependent_iff.mp (ih (fun d t => g d (by omega)))
      (fun i => c i.castSucc) s j

variable (h : Shows f Q) (l : turns f w)
include h l

theorem finite (x : M) : ∃ r, r ≤ n*n ∧ LagTest.test (FreeTick.echo f w x) r := by
  by_contra! no
  have t : LinearIndependent ℂ (fun j : Fin (n*n+1) => Q.act (fly w x j.val)) :=
    indepUntil fun r a z => no r (by omega) ((criterion h l x r).mpr z)
  have s := t.fintype_card_le_finrank
  rw [Fintype.card_fin,Module.finrank_matrix,Module.finrank_self,Fintype.card_fin,mul_one] at s
  omega

theorem early (p : LagTest.test (FreeTick.echo f w x) r) {k : ℕ}
    (z : clash f (fly w x k) y) : ∃ i, i<r ∧ clash f (fly w x i) y := by
  have t : Faithful.gramTest (Faithful.orbitGram (Q.act w) (Q.act x)) r := by
    unfold LagTest.test at p
    simp only [entry h l,FreeTick.evolve] at p
    exact p
  obtain ⟨c,s⟩ := Faithful.reduceGram t k
  rw [conflict h,FreeTick.evolve,s] at z
  by_contra! no
  apply z
  apply ReadTags.sum
  intro i _
  have e := no i.val i.isLt
  rwa [conflict h,FreeTick.evolve,not_ne_iff] at e

/-- If two words start commuting, every spontaneous contact has a spontaneous
    reverse contact. The first two times together fit inside one return rank. -/
theorem deadline (p : LagTest.test (FreeTick.echo f w x) r) (q : ¬clash f x y)
    (z : ∃ k, clash f (fly w x k) y) :
    ∃ a b, 0<a ∧ 0<b ∧ a+b≤r ∧ clash f (fly w x a) y ∧ clash f (fly w y b) x := by
  classical
  let a := Nat.find z
  have t : clash f (fly w x a) y := Nat.find_spec z
  have pos : 0<a := Nat.pos_of_ne_zero (by intro u;rw [u,fly] at t;exact q t)
  have lt : a<r := by
    obtain ⟨i,g,e⟩ := early h l p t
    exact lt_of_le_of_lt (Nat.find_min' z e) g
  let m := r-a
  have g := (slide h l _ _ m).mpr t
  rw [← FreeTick.add] at g
  obtain ⟨j,u,e⟩ := early h l p g
  have bound : j < m := by
    by_contra! v
    have a0 : clash f (fly w x (j-m)) y :=
      (slide h l _ _ m).mp (by rwa [← FreeTick.add,Nat.sub_add_cancel v])
    have aa : a ≤ j-m := Nat.find_min' z a0
    dsimp only [m] at aa
    omega
  refine ⟨a,m-j,pos,by omega,by unfold m;omega,t,?_⟩
  have rev : clash f (fly w y m) (fly w x j) := by
    rw [conflict h,ne_comm,← conflict h]
    exact e
  apply (slide h l _ _ j).mp
  rwa [← FreeTick.add,Nat.sub_add_cancel bound.le]

end RoundTrip

#print axioms RoundTrip.indepUntil
#print axioms RoundTrip.finite
#print axioms RoundTrip.early
#print axioms RoundTrip.deadline
