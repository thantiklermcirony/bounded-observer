import Return

namespace Order483
open Matrix Cycle481 InsideKernel.Reconstruction
open scoped Matrix
variable {ι : Type*} [Fintype ι]

noncomputable def diff (m : Box ι) : Box ι := rot m - rot (rot m)
noncomputable def signal (m : Box ι) : ℂ := (diff mᴴ * diff m).trace

theorem twice (a b c d e f : UnitMat ι) :
    (rot (rot (triple a b c)) * rot (rot (triple d e f))).trace =
      ((a*e)*(c*d)*(b*f)).trace := by
  rw [Cycle481.left,Cycle481.left,Cycle481.right,Cycle481.right,Cycle481.product,period,Cycle481.forward]
  rw [Matrix.trace_mul_cycle]

theorem cross (a b c d e f : UnitMat ι) :
    (rot (triple a b c) * rot (rot (triple d e f))).trace =
      (c*d).trace * (a*e).trace * (b*f).trace := by
  rw [Cycle481.left,Cycle481.right,Cycle481.right,Cycle481.product,period,Cycle481.plain]

theorem other (a b c d e f : UnitMat ι) :
    (rot (rot (triple a b c)) * rot (triple d e f)).trace =
      (b*d).trace * (c*e).trace * (a*f).trace := by
  rw [Cycle481.left,Cycle481.left,Cycle481.right,Cycle481.product,period,Cycle481.plain]

theorem cyclic_signal (a b c : UnitMat ι) :
    signal (triple a b c) =
    (2:ℂ) * ((((aᴴ*b)*(cᴴ*a)*(bᴴ*c)).trace.re : ℂ) -
       (((aᴴ*b).trace*(bᴴ*c).trace*(cᴴ*a).trace).re : ℂ)) := by
  unfold signal diff
  rw [Matrix.sub_mul,Matrix.mul_sub,Matrix.mul_sub,Matrix.trace_sub,Matrix.trace_sub,
    Matrix.trace_sub,Cycle481.measure]
  rw [show (triple a b c)ᴴ = triple aᴴ bᴴ cᴴ by
    simp only [triple,Matrix.conjTranspose_kronecker]]
  rw [cross,other,twice]
  have e (x y : UnitMat ι) : (yᴴ*x).trace = star (xᴴ*y).trace := by
    rw [← Matrix.trace_conjTranspose,Matrix.conjTranspose_mul,
      Matrix.conjTranspose_conjTranspose]
  rw [e a b,e b c,e c a]
  have g (z : ℂ) : (2:ℂ)*z.re=z+star z := by
    apply Complex.ext <;> simp
    ring
  rw [mul_sub,g,g]
  simp only [star_mul]
  ring

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}
noncomputable def delta (W : M → ℂ) (a b c : M) : ℝ :=
  (W (star a*b)*W (star b*c)*W (star c*a)).re -
  (W (star a*b*(star c*a)*(star b*c))).re

theorem from_table {n : ℕ} (q : QuantumWeb M n) (hq : ∀ a, (q.act a).trace=W a)
    (a b c : M) :
    signal (triple (q.act a) (q.act b) (q.act c)) = -2*(delta W a b c : ℂ) := by
  rw [cyclic_signal]
  simp only [delta,← q.echo,← map_mul,hq,Complex.ofReal_sub]
  ring

theorem trivial_paths {n : ℕ} (q : QuantumWeb M n) :
    signal (triple (q.act 1) (q.act 1) (q.act 1)) = -2*((n:ℂ)^3-n) := by
  rw [cyclic_signal]
  simp only [map_one,Matrix.conjTranspose_one,one_mul,Matrix.trace_one,
    Fintype.card_fin,Complex.mul_re,Complex.mul_im,Complex.natCast_re,Complex.natCast_im,
    Complex.ofReal_sub,Complex.ofReal_mul,Complex.ofReal_natCast,Complex.ofReal_zero]
  ring

theorem law_to_link (h : Law W) :
    ∃ (d : ℕ) (q : QuantumWeb M d), W 1 = d ∧ (∀ g, (q.act g).trace = W g) ∧
    ∀ a b c u v w : M,
      let read := fun x y z => signal (triple (q.act x) (q.act y) (q.act z))
      read 1 1 1 * read a b c * read u v w =
        -8*((d:ℂ)^3-d)*(delta W a b c : ℂ)*(delta W u v w : ℂ) := by
  obtain ⟨d,q,h1,hq,_⟩ := Return481.lift_law h
  refine ⟨d,q,h1,hq,?_⟩
  intro a b c u v w
  dsimp only
  rw [trivial_paths,from_table q hq,from_table q hq]
  ring

end Order483

#print axioms Order483.twice
#print axioms Order483.cross
#print axioms Order483.other
#print axioms Order483.cyclic_signal
#print axioms Order483.from_table
#print axioms Order483.trivial_paths
#print axioms Order483.law_to_link
