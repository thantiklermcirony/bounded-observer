import Cycle
import InsideKernel.Law
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination

/-! The cyclic return score from the exchange law. -/
namespace Return481
open InsideKernel.Reconstruction Matrix
open scoped Matrix ComplexConjugate

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}
variable {n : ℕ} {Q : QuantumWeb M n}

theorem lift_law (h : Law W) :
    ∃ (d : ℕ) (q : QuantumWeb M d), W 1 = d ∧
      (∀ g, (q.act g).trace = W g) ∧
      (∀ a b, ((q.act a)ᴴ * q.act b).trace = W (star a*b)) := by
  obtain ⟨d,q,hq⟩ := (one_law_iff_quantum W).mp h
  refine ⟨d,q,?_,hq,?_⟩
  · rw [← hq 1, map_one, trace_one, Fintype.card_fin]
  · intro a b
    rw [← q.echo, ← map_mul, hq]

theorem unitary (Q : QuantumWeb M n) (a : M)
    (h : star a*a=1) (k : a*star a=1) :
    (Q.act a)ᴴ * Q.act a = 1 ∧ Q.act a * (Q.act a)ᴴ = 1 := by
  rw [← Q.echo, ← map_mul, ← map_mul, h,k,map_one]
  exact ⟨rfl,rfl⟩

theorem echo (h : Law W) (a : M) : W (star a)=conj (W a) := by
  obtain ⟨d,q,_,hq,_⟩ := lift_law h
  rw [← hq, q.echo, Matrix.trace_conjTranspose, hq]
  rfl

theorem cyclic (h : Law W) (a b : M) : W (a*b)=W (b*a) := by
  obtain ⟨d,q,_,hq,_⟩ := lift_law h
  rw [← hq, ← hq, map_mul, map_mul, Matrix.trace_mul_comm]

theorem telescope (a b c : M)
    (ha : star a*a=1) (hb : b*star b=1) (hc : c*star c=1) :
    star a*b*(star b*c)*(star c*a) = 1 := by
  simp only [mul_assoc]
  rw [← mul_assoc c (star c), hc, one_mul, ← mul_assoc b (star b), hb, one_mul, ha]

theorem loop (a b c : M) (ha : a*star a=1) :
    (star a*b) * star (star a*c) * star (star a*b) * (star a*c)
       = star a*b*(star c*a)*(star b*c) := by
  simp only [star_mul,star_star,mul_assoc]
  rw [← mul_assoc a (star a) c,ha,one_mul]

noncomputable def phi (W : M → ℂ) (x y z : M) : ℂ :=
  2*W x*W y*W z - W (x*y*z) - W (x*z*y)

omit [StarMul M] in
theorem stay (W : M → ℂ) (d : ℝ) (e : W 1 = d) :
    (phi W 1 1 1).re = 2*d^3-2*d := by
  simp [phi,e,Complex.mul_re]
  ring

theorem swap (h : Law W) (d : ℝ) (e : W 1 = d)
    (x : M) (hx : x*star x=1) :
    (phi W x (star x) 1).re = 2*d*Complex.normSq (W x)-2*d := by
  have a : 2*W x*W (star x)=2*(Complex.normSq (W x) : ℂ) := by
    rw [echo h, mul_assoc,Complex.mul_conj]
  unfold phi
  rw [a, mul_one, mul_one, hx, e]
  simp [Complex.mul_re]
  ring

omit [StarMul M] in
theorem orbit (W : M → ℂ) (d : ℝ) (e : W 1 = d)
    (x y z : M) (ht : x*y*z=1) :
    (phi W x y z).re = 2*(W x*W y*W z).re-d-(W (x*z*y)).re := by
  unfold phi
  rw [ht,e,show (2:ℂ)*W x*W y*W z=2*(W x*W y*W z) by ring]
  simp [Complex.mul_re]

noncomputable def score (W : M → ℂ) (x y z : M) : ℝ :=
  (phi W 1 1 1).re + (phi W x (star x) 1).re +
  (phi W y (star y) 1).re + (phi W z (star z) 1).re + 2*(phi W x y z).re

theorem six (h : Law W) (d : ℝ) (e : W 1 = d)
    (x y z : M) (hx : x*star x=1) (hy : y*star y=1) (hz : z*star z=1)
    (ht : x*y*z=1) :
    score W x y z = 2*(d^3-5*d + d*(Complex.normSq (W x)+
      Complex.normSq (W y)+Complex.normSq (W z))+2*(W x*W y*W z).re-(W (x*z*y)).re) := by
  unfold score
  rw [stay W d e,swap h d e x hx,swap h d e y hy,swap h d e z hz,orbit W d e x y z ht]
  ring

theorem measured_return (h : Law W) :
    ∃ (d : ℕ) (q : QuantumWeb M d), W 1 = d ∧
      (∀ g, (q.act g).trace = W g) ∧
      ∀ a b c : M, let v := Cycle481.triple (q.act a) (q.act b) (q.act c)
                   (Cycle481.rot vᴴ * Cycle481.rot v).trace =
                     star (W ((star a*b)*(star c*a)*(star b*c))) := by
  obtain ⟨d,q,h1,hq,_⟩ := lift_law h
  refine ⟨d,q,h1,hq,?_⟩
  intro a b c
  dsimp only
  rw [Cycle481.measure, ← hq]
  simp only [map_mul, q.echo]

theorem observed_score (h : Law W) (d : ℝ) (e : W 1 = d)
    (a b c : M) (ha : star a*a=1) (ha' : a*star a=1)
    (hb : star b*b=1) (hb' : b*star b=1) (hc : star c*c=1) (hc' : c*star c=1) :
    score W (star a*b) (star b*c) (star c*a) =
    2*(d^3-5*d + d*(Complex.normSq (W (star a*b))+
      Complex.normSq (W (star b*c))+Complex.normSq (W (star c*a)))+
      2*(W (star a*b)*W (star b*c)*W (star c*a)).re -
      (W ((star a*b)*star (star a*c)*star (star a*b)*(star a*c))).re) := by
  rw [loop a b c ha']
  apply six h d e
  · rw [star_mul, star_star, mul_assoc, ← mul_assoc b (star b),hb',one_mul,ha]
  · rw [star_mul, star_star, mul_assoc, ← mul_assoc c (star c),hc',one_mul,hb]
  · rw [star_mul, star_star, mul_assoc, ← mul_assoc a (star a),ha',one_mul,hc]
  · exact telescope a b c ha hb' hc'

end Return481

#print axioms Return481.lift_law
#print axioms Return481.unitary
#print axioms Return481.echo
#print axioms Return481.cyclic
#print axioms Return481.telescope
#print axioms Return481.loop
#print axioms Return481.stay
#print axioms Return481.swap
#print axioms Return481.orbit
#print axioms Return481.six
#print axioms Return481.measured_return
#print axioms Return481.observed_score
