import Holonomy

noncomputable section
open Matrix InsideKernel.Reconstruction ObserverClosure InternalReader ThermalPath
open Realization HistorySpace LoopTest

namespace Candidate

variable {M I O : Type*} [Monoid M] [StarMul M] {W V : M → ℂ}

def traces (W : M → ℂ) (u v r t : M) (a b d : ℂ) : Prop :=
  unitReturn W u = b ∧ unitReturn W v = a^2 ∧ unitReturn W r = star d ∧
  unitReturn W t = d * star a

omit [StarMul M] in
theorem score_read {u v r t : M} {a b d : ℂ} (h : traces W u v r t a b d) :
    meter (pairReading (unitReturn W)) u v r t = score a b d := by
  rw [LoopTest.gram,h.1,h.2.1,h.2.2.1,h.2.2.2,score,two,three,mul_assoc (2 : ℂ) d]

omit [StarMul M] in
theorem invariant :
    pairReading (unitReturn (mirror W)) = pairReading (unitReturn W) := by
  have k (g : M) : unitReturn (mirror W) g = star (unitReturn W g) := by
    simp only [mirror,unitReturn,star_div₀]
  funext u v
  simp [pairReading,k]

variable {X Y : Type*} [Fintype X] [DecidableEq X] [Fintype Y] [DecidableEq Y]

/-- Two candidate exchange laws that supply these four loop products.
If they pass the finite reader test, both colour blocks must be scalar
fifth roots. A shared scalar at one loop need not imply global agreement. -/
theorem bounded_observer_selection [Fintype O] (hw : Law W) (hv : Law V)
    (w0 : W 1 ≠ 0) (v0 : V 1 ≠ 0) (menu : I × O → M)
    (gen : ∀ g, ∃ w, trip menu w = g) (D : Reader X) (F : Reader Y)
    (u v r t : M) (x y z p q : ℂ)
    (hx : x * star x = 1) (hy : y * star y = 1) (hz : z * star z = 1)
    (hp : p * star p = 1) (hq : q * star q = 1)
    (h3 : traces W u v r t ((x+y+z)/3) ((x^2+y^2+z^2)/3) (x*y*z))
    (h2 : traces V u v r t ((p+q)/2) ((p^2+q^2)/2) (star (p*q))) :
    ∃ (n m : ℕ) (Q : QuantumWeb M n) (P : QuantumWeb M m),
      W 1 = (n : ℂ) ∧ V 1 = (m : ℂ) ∧ 0 < n ∧ 0 < m ∧
      (∀ g, (Q.act g).trace = W g) ∧ (∀ g, (P.act g).trace = V g) ∧
      ((∃ R S, reports D Q R (requested menu (n^2 + m^2)) ∧
        reports F P S (requested menu (n^2 + m^2)) ∧
        0 < R 1 1 ∧ 0 < S 1 1 ∧ agrees menu (n^2 + m^2) R S) ↔
       (Book (record W menu) ∧ Book (record V menu) ∧ record W menu = record V menu ∧
        stable W V n m ∧ complete Q menu ∧ complete P menu ∧
        (∀ i, (bounded_replay Q menu i ↔ Fintype.card O = 1) ∧
              (bounded_replay P menu i ↔ Fintype.card O = 1)) ∧
        (x = y ∧ x = z ∧ x^5 = 1) ∧ (p = q ∧ p^5 = 1))) := by
  obtain ⟨n,m,Q,P,en,em,hn,hm,hQ,hP,k⟩ :=
    bounded_observer_with_reader hw hv w0 v0 menu gen D F
  refine ⟨n,m,Q,P,en,em,hn,hm,hQ,hP,?_⟩
  rw [k]
  constructor
  · rintro ⟨bw,bv,e,s,c,f,g⟩
    refine ⟨bw,bv,e,s,c,f,g,?_⟩
    have same : pairReading (unitReturn W) = pairReading (unitReturn V) := by
      rcases (multiplicity Q P hQ hP w0 v0).mp s with a|a
      · rw [a]
      · rw [← a,invariant]
    have eq := congrArg (fun Z => meter Z u v r t) same
    rw [score_read h3,score_read h2] at eq
    obtain ⟨a,b⟩ := three_sign x y z hx hy hz
    obtain ⟨l,j⟩ := two_sign p q hp hq
    exact ⟨b.mp (by linarith),j.mp (by linarith)⟩
  · rintro ⟨bw,bv,e,s,c,f,g,_⟩
    exact ⟨bw,bv,e,s,c,f,g⟩

end Candidate

#print axioms Candidate.score_read
#print axioms Candidate.invariant
#print axioms Candidate.bounded_observer_selection
