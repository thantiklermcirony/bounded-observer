import RoundTrip
noncomputable section
open Matrix InsideKernel.Reconstruction QuietLift LocalMeter PathTime ConeOrbit LoopMap WordBasis Tags CrossTest FreeTick
namespace ReturnRoute
open Directed

variable {M L I R : Type*} [Monoid M] [StarMul M]
    {f : M → ℂ} {n : ℕ} {Q : QuantumWeb M n} {K : Kit M L I R} {w x y : M} {i j : I}

def distinctPorts (f : M → ℂ) (K : Kit M L I R) :=
  ∀ p i, K.port p i → Single f K (K.p p) i

theorem plain (a : Directed.idle K) (w x : M) (k : ℕ) :
    program K w x k (fly w x k) := by
  obtain ⟨s,t,v,c,d,e⟩ := a
  induction k with
  | zero => rfl
  | succ k ih =>
    refine ⟨_,s,t,v,ih,?_⟩
    simp [fly,change,c,d,e,push]

variable [Fintype L] [DecidableEq L] [Nonempty L] (h : Shows f Q) (b : Cal f K) (a : Directed.idle K)
include h b a
theorem common {z : M} (t : Single f K y j) (p : clash f z y) : hit f K z j := by
  obtain ⟨s,u,v,c,d,e⟩ := a
  obtain ⟨i,g,r⟩ := (crossing h b z y).mp
    ⟨s,u,v,by simpa [change,c,d,e,push] using p⟩
  exact (t i).mp r ▸ g

variable (l : turns f w)
include l
theorem seen (u : Single f K x i) (v : Single f K y j) (k : ℕ)
    (z : clash f (fly w x k) y) : path (edge f K w) k i j :=
  (clock h l b u k j).mp ⟨_,plain a w x k,common h b a v z⟩

theorem both {r : ℕ} (u : Single f K x i) (v : Single f K y j) (ne : i ≠ j)
    (p : LagTest.test (FreeTick.echo f w x) r)
    (z : ∃ k, clash f (fly w x k) y) :
    ∃ d e, 0<d ∧ 0<e ∧ d+e≤r ∧ path (edge f K w) d i j ∧ path (edge f K w) e j i ∧
      clash f (fly w x d) y ∧ clash f (fly w y e) x := by
  have si : ¬ clash f x y := fun q => ne ((u j).mp (common h b a v q))
  obtain ⟨d,e,c,g,k,t,r⟩ := RoundTrip.deadline h l p si z
  exact ⟨d,e,c,g,k,seen h b a l u v d t,seen h b a l v u e r,t,r⟩

theorem loop (port : distinctPorts f K) (ne : i ≠ j) (e : edge f K w i j) :
    ∃ d, 0<d ∧ d+1≤n*n ∧ path (edge f K w) d j i := by
  obtain ⟨p,q,xp,yq,c⟩ := e
  obtain ⟨r,g,t⟩ := RoundTrip.finite h l (K.p p)
  obtain ⟨u,d,s,v,k,_,route,_⟩ := both h b a l (port p i xp) (port q j yq) ne t ⟨1,c⟩
  exact ⟨d,v,by omega,route⟩

end ReturnRoute

#print axioms ReturnRoute.plain
#print axioms ReturnRoute.common
#print axioms ReturnRoute.seen
#print axioms ReturnRoute.both
#print axioms ReturnRoute.loop
