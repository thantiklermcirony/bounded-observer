import Return

namespace Exchange481
open Cycle481 Return481 InsideKernel.Reconstruction Matrix
open scoped Matrix
variable {ι M : Type*} [Fintype ι] [Monoid M] [StarMul M] {W : M → ℂ}

noncomputable def coefficient (v u : Box ι) : ℝ :=
  let x := vᴴ * u
  (2*x.trace - (rot (rot x)).trace - (rot x).trace).re

noncomputable def sumSix (a b c : UnitMat ι) : ℝ :=
  let v := triple a b c
  coefficient v v + coefficient v (triple b a c) +
  coefficient v (triple a c b) + coefficient v (triple c b a) +
  coefficient v (triple b c a) + coefficient v (triple c a b)

theorem coefficient_trace {n : ℕ} (q : QuantumWeb M n)
    (hq : ∀ g, (q.act g).trace=W g) (a b c u v w : M) :
    coefficient (triple (q.act a) (q.act b) (q.act c))
      (triple (q.act u) (q.act v) (q.act w)) =
      (phi W (star a*u) (star b*v) (star c*w)).re := by
  unfold coefficient
  dsimp only
  rw [show (triple (q.act a) (q.act b) (q.act c))ᴴ =
      triple (q.act a)ᴴ (q.act b)ᴴ (q.act c)ᴴ by
      simp only [triple, Matrix.conjTranspose_kronecker],
      Cycle481.product, Cycle481.plain, Cycle481.backward, Cycle481.forward]
  unfold phi
  simp only [← hq, map_mul, q.echo,mul_assoc]

theorem change_order (h : Law W) (x y z : M) :
    phi W x y z = phi W z x y := by
  have a : W (x*y*z) = W (z*x*y) := by rw [cyclic h (x*y) z,mul_assoc]
  have b : W (x*z*y) = W (z*y*x) := by
    rw [mul_assoc,cyclic h x (z*y)]
  unfold phi
  rw [a,b]
  ring

theorem reverse_order (h : Law W) (x y z : M) :
    (phi W (star z) (star x) (star y)).re = (phi W x y z).re := by
  have p : phi W (star z) (star x) (star y) = star (phi W x y z) := by
    have e : ∀ t, W (star t) = star (W t) := echo h
    have a : W (star z*star x*star y) = star (W (x*z*y)) := by
      rw [cyclic h (star z*star x) (star y), ← e,star_mul,star_mul]
    have b : W (star z*star y*star x) = star (W (x*y*z)) := by
      rw [← e, star_mul,star_mul,mul_assoc]
    unfold phi
    rw [a,b,e,e,e]
    simp only [star_sub,star_mul,star_ofNat]
    ring
  rw [p]
  rfl

theorem from_matrix {n : ℕ} (q : QuantumWeb M n)
    (h : Law W) (hq : ∀ g, (q.act g).trace=W g)
    (a b c : M) (ha : star a*a=1) (hb : star b*b=1) (hc : star c*c=1) :
    sumSix (q.act a) (q.act b) (q.act c) = score W (star a*b) (star b*c) (star c*a) := by
  unfold sumSix score
  dsimp only
  simp only [coefficient_trace q hq,ha,hb,hc]
  have e (i j : M) : star j*i = star (star i*j) := by rw [star_mul,star_star]
  rw [e a b,e b c,e c a,change_order h 1 (star b*c) (star (star b*c)),
    change_order h (star (star b*c)) 1 (star b*c),
    change_order h (star (star c*a)) 1 (star c*a),
    reverse_order h (star a*b) (star b*c) (star c*a)]
  ring

theorem law_to_score (h : Law W) :
    ∃ (n : ℕ) (q : QuantumWeb M n), W 1 = n ∧
    (∀ g, (q.act g).trace=W g) ∧
    ∀ a b c : M, star a*a=1 → a*star a=1 →
       star b*b=1 → b*star b=1 → star c*c=1 → c*star c=1 →
      sumSix (q.act a) (q.act b) (q.act c) =
      2*((n:ℝ)^3-5*n + n*(Complex.normSq (W (star a*b))+
        Complex.normSq (W (star b*c))+Complex.normSq (W (star c*a)))+
        2*(W (star a*b)*W (star b*c)*W (star c*a)).re -
        (W ((star a*b)*star (star a*c)*star (star a*b)*(star a*c))).re) := by
  obtain ⟨n,q,hn,hq,_⟩ := lift_law h
  refine ⟨n,q,hn,hq,?_⟩
  intro a b c h1 h2 h3 h4 h5 h6
  rw [from_matrix q h hq a b c h1 h3 h5]
  exact observed_score h n (by simpa using hn) a b c h1 h2 h3 h4 h5 h6

end Exchange481

#print axioms Exchange481.coefficient_trace
#print axioms Exchange481.change_order
#print axioms Exchange481.reverse_order
#print axioms Exchange481.from_matrix
#print axioms Exchange481.law_to_score
