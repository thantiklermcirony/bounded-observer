import InsideKernel.Law
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.LinearAlgebra.Trace
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
open scoped ComplexOrder
open Matrix

/-! R354. A selection test for a single measured step and its physical inverse.

Matrices are composed rightmost first. The initial preparation on a side is
uniform on the whole side. The intermediate reading is a Lüders projection
without resetting degrees of freedom inside the destination. Reversal applies
the adjoint to the full moving space. No commutation of P and Q is needed.
The algebra works even when U is not unitary. Unitarity gives probabilities
at most one in the closed evolution interpretation. -/

namespace Back354
noncomputable section
abbrev Mat (d : ℕ) := Matrix (Fin d) (Fin d) ℂ
variable {d : ℕ} {P Q U K : Mat d}

structure Sharp (P : Mat d) : Prop where
  adj : Pᴴ = P
  idem : P * P = P

def size (P : Mat d) : ℝ := P.trace.re
def gram (K : Mat d) := Kᴴ * K
def mass (K : Mat d) := (gram K).trace.re
def step (P Q U : Mat d) := Q * U * P
def path (P Q U : Mat d) := P * Uᴴ * Q * U * P
def chance (P K : Mat d) := mass K / size P
def echo (K : Mat d) := mass (gram K) / mass K

theorem size_rank (p : Sharp P) :
    size P = (Module.finrank ℂ (LinearMap.range P.mulVecLin) : ℝ) := by
  have h : IsIdempotentElem P.mulVecLin := by
    change (Matrix.toLinAlgEquiv' P) * (Matrix.toLinAlgEquiv' P) = Matrix.toLinAlgEquiv' P
    rw [← map_mul,p.idem]
  rw [size,← P.trace_mulVecLin_eq,(LinearMap.isProj_range_iff_isIdempotentElem _).mpr h |>.trace,
    Complex.natCast_re]

theorem mass_nonneg (K : Mat d) : 0 ≤ mass K :=
  (Complex.nonneg_iff.mp (Matrix.posSemidef_conjTranspose_mul_self K).trace_nonneg).1

theorem mass_zero (K : Mat d) : mass K = 0 ↔ K = 0 := by
  constructor
  · intro h
    apply Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp
    exact Complex.ext h
      (Complex.nonneg_iff.mp (Matrix.posSemidef_conjTranspose_mul_self K).trace_nonneg).2.symm
  · intro h
    simp [h,mass,gram]

theorem mass_pos (nz : K ≠ 0) : 0 < mass K :=
  lt_of_le_of_ne (mass_nonneg K) (Ne.symm (mt (mass_zero K).mp nz))

theorem size_pos (p : Sharp P) (nz : P ≠ 0) : 0 < size P := by
  have h := mass_pos nz
  rwa [mass,gram,p.adj,p.idem] at h

theorem support (p : Sharp P) (Q U : Mat d) : step P Q U * P = step P Q U := by
  rw [step,mul_assoc,p.idem]

theorem sharp_gram (K : Mat d) : (gram K)ᴴ = gram K := by
  rw [gram,conjTranspose_mul,conjTranspose_conjTranspose]

theorem reverse_step (p : Sharp P) (q : Sharp Q) (U : Mat d) :
    step Q P Uᴴ = (step P Q U)ᴴ := by
  simp only [step,conjTranspose_mul,p.adj,q.adj,mul_assoc]

theorem path_eq (p : Sharp P) (q : Sharp Q) (U : Mat d) :
    path P Q U = gram (step P Q U) := by
  simp only [path,step,gram,conjTranspose_mul,p.adj,q.adj,mul_assoc]
  rw [← mul_assoc Q Q,q.idem]

theorem mass_adj (K : Mat d) : mass Kᴴ = mass K := by
  simp only [mass,gram,conjTranspose_conjTranspose]
  rw [trace_mul_comm]

theorem second (K : Mat d) : mass (gram K) = ((Kᴴ * K) * (Kᴴ * K)).trace.re := by
  rw [mass,gram.eq_def (gram K),sharp_gram]
  rfl

theorem second_adj (K : Mat d) : mass (gram Kᴴ) = mass (gram K) := by
  rw [second,second,conjTranspose_conjTranspose]
  rw [mul_assoc K Kᴴ,trace_mul_comm K]
  simp only [mul_assoc]

theorem flux (p : Sharp P) (q : Sharp Q) (U : Mat d) :
    mass (step Q P Uᴴ) = mass (step P Q U) ∧ mass (path Q P Uᴴ) = mass (path P Q U) := by
  rw [path_eq p q,path_eq q p,reverse_step p q,mass_adj,second_adj]
  exact ⟨rfl,rfl⟩

theorem both_paths (p : Sharp P) (q : Sharp Q) (U : Mat d) :
    mass (path P Q U) / mass (step P Q U) = echo (step P Q U) ∧
    mass (path Q P Uᴴ) / mass (step Q P Uᴴ) = echo (step P Q U) := by
  rw [(flux p q U).1,(flux p q U).2,path_eq p q]
  exact ⟨rfl,rfl⟩

theorem echo_adj (K : Mat d) : echo Kᴴ = echo K := by
  rw [echo,echo,second_adj,mass_adj]

theorem supported (p : Sharp P) (h : K * P = K) :
    gram K * P = gram K ∧ P * gram K = gram K := by
  have l : gram K * P = gram K := by rw [gram,mul_assoc,h]
  have r := congrArg (fun X : Mat d => Xᴴ) l
  simp only [conjTranspose_mul,sharp_gram,p.adj] at r
  exact ⟨l,r⟩

theorem variance (p : Sharp P) (h : K * P = K) (t : ℝ) :
    mass (gram K - t • P) =
      mass (gram K) - 2*t*mass K + t^2*size P := by
  obtain ⟨l,r⟩ := supported p h
  rw [mass,gram.eq_def (_ - _),conjTranspose_sub,sharp_gram,conjTranspose_smul,
    star_trivial,p.adj,sub_mul,mul_sub,mul_sub,Matrix.mul_smul,l,
    Matrix.smul_mul,r,Matrix.smul_mul,Matrix.mul_smul,p.idem]
  rw [trace_sub,trace_sub,trace_sub,trace_smul,trace_smul,trace_smul]
  rw [mass.eq_def (gram K),gram.eq_def (gram K),sharp_gram,mass,size]
  simp only [Complex.sub_re,Complex.real_smul,Complex.mul_re,Complex.ofReal_re,
    Complex.ofReal_im,zero_mul,sub_zero]
  ring

theorem support_nz (h : K * P = K) (nz : K ≠ 0) : P ≠ 0 := by
  intro e
  rw [e,mul_zero] at h
  exact nz h.symm

/-- The excess over a fresh same-direction experiment is a normalized
    squared error from a scaled isometry on the starting side. -/
theorem exact_gap (p : Sharp P) (h : K * P = K) (nz : K ≠ 0) :
    echo K - chance P K = mass (gram K - chance P K • P) / mass K := by
  have hp := size_pos p (support_nz h nz)
  have e : chance P K * size P = mass K := div_mul_cancel₀ _ hp.ne'
  apply (eq_div_iff (mass_pos nz).ne').mpr
  rw [variance p h,sub_mul,echo,div_mul_cancel₀ _ (mass_pos nz).ne']
  linear_combination -chance P K * e

theorem lower (p : Sharp P) (h : K * P = K) (nz : K ≠ 0) : chance P K ≤ echo K := by
  rw [← sub_nonneg,exact_gap p h nz]
  exact div_nonneg (mass_nonneg _) (mass_nonneg _)

theorem equal_iff (p : Sharp P) (h : K * P = K) (nz : K ≠ 0) :
    echo K = chance P K ↔ gram K = chance P K • P := by
  rw [← sub_eq_zero,exact_gap p h nz,div_eq_zero_iff,or_iff_left (mass_pos nz).ne',
    mass_zero,sub_eq_zero]

theorem two_bounds (p : Sharp P) (q : Sharp Q)
    (l : K * P = K) (r : Kᴴ * Q = Kᴴ) (nz : K ≠ 0) :
    max (chance P K) (chance Q Kᴴ) ≤ echo K := by
  have nz' : Kᴴ ≠ 0 := by simpa using nz
  have h := lower q r nz'
  rw [echo_adj] at h
  exact max_le (lower p l nz) h

theorem same_iff_size (p : Sharp P) (q : Sharp Q)
    (l : K * P = K) (r : Kᴴ * Q = Kᴴ) (nz : K ≠ 0) :
    chance P K = chance Q Kᴴ ↔ size P = size Q := by
  have nz' : Kᴴ ≠ 0 := by simpa using nz
  have a := size_pos p (support_nz l nz)
  have b := size_pos q (support_nz r nz')
  rw [chance,chance,mass_adj,div_eq_div_iff a.ne' b.ne',mul_right_inj' (mass_pos nz).ne',eq_comm]

/-- Both conditional tests agreeing with the corresponding fresh
    next-step probabilities is a two-sided condition. -/
def Fresh (P Q K : Mat d) : Prop :=
  echo K = chance Q Kᴴ ∧ echo Kᴴ = chance P K

theorem fresh_iff (p : Sharp P) (q : Sharp Q)
    (l : K * P = K) (r : Kᴴ * Q = Kᴴ) (nz : K ≠ 0) :
    Fresh P Q K ↔ gram K = chance P K • P ∧ gram Kᴴ = chance Q Kᴴ • Q := by
  have nz' : Kᴴ ≠ 0 := by simpa using nz
  rw [Fresh,←equal_iff p l nz,←equal_iff q r nz',echo_adj,and_comm]

theorem fresh_size (p : Sharp P) (q : Sharp Q)
    (l : K * P = K) (r : Kᴴ * Q = Kᴴ) (nz : K ≠ 0)
    (fresh : Fresh P Q K) : size P = size Q := by
  rw [← same_iff_size p q l r nz]
  exact fresh.2.symm.trans ((echo_adj K).trans fresh.1)

theorem smaller_side (p : Sharp P) (Q : Mat d)
    (l : K * P = K) (nz : K ≠ 0)
    (small : size P < size Q) :
    0 < chance P K - chance Q Kᴴ ∧
    chance P K - chance Q Kᴴ ≤ echo K - chance Q Kᴴ := by
  have a := size_pos p (support_nz l nz)
  refine ⟨sub_pos.mpr ?_,sub_le_sub (lower p l nz) le_rfl⟩
  rw [chance,chance,mass_adj]
  exact div_lt_div_of_pos_left (mass_pos nz) a small

/-- A rank mismatch forces at least one discrepancy as large
    as the absolute difference of the fresh transition rates. -/
theorem obstruction (p : Sharp P) (q : Sharp Q)
    (l : K * P = K) (r : Kᴴ * Q = Kᴴ) (nz : K ≠ 0) :
    |chance P K - chance Q Kᴴ| ≤
      max (echo K - chance Q Kᴴ) (echo Kᴴ - chance P K) := by
  obtain ⟨a,b⟩ := max_le_iff.mp (two_bounds p q l r nz)
  rw [echo_adj,abs_eq_max_neg]
  apply max_le
  · exact (sub_le_sub a (le_refl (chance Q Kᴴ))).trans (le_max_left _ _)
  · rw [neg_sub]
    exact (sub_le_sub b (le_refl (chance P K))).trans (le_max_right _ _)

theorem accuracy (p : Sharp P) (q : Sharp Q)
    (l : K * P = K) (r : Kᴴ * Q = Kᴴ) (nz : K ≠ 0) {ε : ℝ}
    (left : echo K - chance Q Kᴴ ≤ ε)
    (right : echo Kᴴ - chance P K ≤ ε) : |chance P K - chance Q Kᴴ| ≤ ε :=
  (obstruction p q l r nz).trans (max_le left right)

theorem gram_mul (X Y : Mat d) : gram (X*Y) = Yᴴ * gram X * Y := by
  simp only [gram,conjTranspose_mul,mul_assoc]

/-- An equality in the one-sided bound fixes the switching probability
    for every input factor Z supported on that side. -/
theorem uniform_input (p : Sharp P) (l : K * P = K) (nz : K ≠ 0)
    (eq : echo K = chance P K) {Z : Mat d} (supp : P*Z=Z) :
    gram (K*Z) = chance P K • gram Z := by
  rw [gram_mul,(equal_iff p l nz).mp eq,Matrix.mul_smul,Matrix.smul_mul,mul_assoc,supp]
  rfl

theorem uniform_mass (p : Sharp P) (l : K * P = K) (nz : K ≠ 0)
    (eq : echo K = chance P K) {Z : Mat d} (supp : P*Z=Z) :
    mass (K*Z) = chance P K * mass Z := by
  rw [mass,uniform_input p l nz eq supp,trace_smul,Complex.real_smul,
    Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero]
  rfl

theorem all_inputs (p : Sharp P) (q : Sharp Q)
    (l : K * P = K) (r : Kᴴ * Q = Kᴴ) (nz : K ≠ 0) (fresh : Fresh P Q K) :
    (∀ Z, P*Z=Z → mass (K*Z) = chance P K * mass Z) ∧
    (∀ Z, Q*Z=Z → mass (Kᴴ*Z) = chance Q Kᴴ * mass Z) := by
  have nz' : Kᴴ ≠ 0 := by simpa using nz
  exact ⟨fun _ => uniform_mass p l nz ((echo_adj K).symm.trans fresh.2),
    fun _ => uniform_mass q r nz' ((echo_adj K).trans fresh.1)⟩

theorem resolution (p : Sharp P) (Z : Mat d) :
    mass (P*Z) + mass ((1-P)*Z) = mass Z := by
  have b : gram (1-P) = 1-P := by
    simp [gram,p.adj,sub_mul,mul_sub,p.idem]
  have a : gram P = P := by rw [gram,p.adj,p.idem]
  rw [mass,mass,gram_mul,gram_mul,a,b,←Complex.add_re,←trace_add,
    ←add_mul,←mul_add,add_sub_cancel,mul_one]
  rfl

theorem contract (p : Sharp P) (Z : Mat d) : mass (P*Z) ≤ mass Z := by
  linarith only [resolution p Z,mass_nonneg ((1-P)*Z)]

theorem preserves (unit : Uᴴ*U=1) (Z : Mat d) : mass (U*Z) = mass Z := by
  rw [mass,gram_mul,gram,unit,mul_one]
  rfl

theorem step_ceiling (p : Sharp P) (q : Sharp Q) (unit : Uᴴ*U=1) :
    mass (step P Q U) ≤ size P := by
  rw [step,mul_assoc]
  have h := contract q (U*P)
  rw [preserves unit,mass.eq_def P,gram,p.adj,p.idem] at h
  exact h

theorem echo_ceiling (p : Sharp P) (q : Sharp Q) (unit : Uᴴ*U=1)
    (nz : step P Q U ≠ 0) : echo (step P Q U) ≤ 1 := by
  rw [echo,←path_eq p q,div_le_iff₀ (mass_pos nz),one_mul]
  have unit' : (Uᴴ)ᴴ*Uᴴ=1 := by
    rw [conjTranspose_conjTranspose]
    exact mul_eq_one_comm.mp unit
  have h := contract p (Uᴴ * step P Q U)
  rw [preserves unit'] at h
  simpa only [step,path,mul_assoc] using h

theorem step_support (p : Sharp P) (q : Sharp Q) (U : Mat d) :
    step P Q U * P = step P Q U ∧ (step P Q U)ᴴ * Q = (step P Q U)ᴴ := by
  rw [←reverse_step p q]
  exact ⟨support p _ _,support q _ _⟩

/-- Full round-trip statement. The raw one-way rates are measured on
    uniform inputs from opposite sides. The two conditional rates keep
    the selected, generally nonuniform state for the return trip. -/
theorem round_trip (p : Sharp P) (q : Sharp Q) (unit : Uᴴ*U=1)
    (nz : step P Q U ≠ 0) :
    let x := chance P (step P Q U)
    let y := chance Q (step Q P Uᴴ)
    let z := mass (path P Q U) / mass (step P Q U)
    let w := mass (path Q P Uᴴ) / mass (step Q P Uᴴ)
    z = w ∧ max x y ≤ z ∧ z ≤ 1 ∧
    |x-y| ≤ max (z-y) (w-x) ∧
    (z=y ∧ w=x → size P=size Q) ∧
    (z=y ∧ w=x ↔
      gram (step P Q U) = x • P ∧ gram (step Q P Uᴴ) = y • Q) := by
  obtain ⟨a,b⟩ := both_paths p q U
  obtain ⟨l,r⟩ := step_support p q U
  dsimp only
  rw [a,b,reverse_step p q]
  have h := obstruction p q l r nz
  rw [echo_adj] at h
  have hf := fresh_iff p q l r nz
  have hs := fresh_size p q l r nz
  rw [Fresh,echo_adj] at hf hs
  exact ⟨rfl,two_bounds p q l r nz,echo_ceiling p q unit nz,h,hs,hf⟩

/-! The remaining statements start at the finite record law. The score
    uses only values of F on products and echoes of the selected records.
    The additional tests of sharpness, reversibility and transfer also
    refer only to F. -/

open InsideKernel.Reconstruction
variable {M : Type*} [Monoid M] [StarMul M] {F : M → ℂ} {p q u : M}

def defect (F : M → ℂ) (a b : M) :=
  (F (star a * a) - F (star b * a)) - (F (star a * b) - F (star b * b))

def weight (F : M → ℂ) (a : M) := (F (star a * a)).re

def once (p q u : M) := q * u * p
def thereBack (p q u : M) := p * star u * q * u * p

def rate (F : M → ℂ) (p q u : M) := weight F (once p q u) / (F p).re
def after (F : M → ℂ) (p q u : M) := weight F (thereBack p q u) / weight F (once p q u)

structure Tests (F : M → ℂ) (p q u : M) : Prop where
  adjP : defect F (star p) p = 0
  idemP : defect F (p*p) p = 0
  adjQ : defect F (star q) q = 0
  idemQ : defect F (q*q) q = 0
  unit : defect F (star u * u) 1 = 0
  hit : 0 < weight F (once p q u)

variable {R : QuantumWeb M d}

theorem detect (h : ∀ a, (R.act a).trace = F a) (a b : M) :
    defect F a b = 0 ↔ R.act a = R.act b := by
  have eq : defect F a b = ((R.act a - R.act b)ᴴ * (R.act a - R.act b)).trace := by
    unfold defect
    simp only [←h,map_mul,R.echo,conjTranspose_sub,mul_sub,sub_mul,trace_sub]
  rw [eq,trace_conjTranspose_mul_self_eq_zero_iff,sub_eq_zero]

theorem weight_ok (h : ∀ a, (R.act a).trace = F a) (a : M) :
    weight F a = mass (R.act a) := by
  rw [weight,←h,map_mul,R.echo]
  rfl

theorem interpret (h : ∀ a, (R.act a).trace = F a) (t : Tests F p q u) :
    Sharp (R.act p) ∧ Sharp (R.act q) ∧ (R.act u)ᴴ * R.act u = 1 ∧
    step (R.act p) (R.act q) (R.act u) ≠ 0 := by
  have a := (detect h _ _).mp t.adjP
  have b := (detect h _ _).mp t.idemP
  have c := (detect h _ _).mp t.adjQ
  have e := (detect h _ _).mp t.idemQ
  have g := (detect h _ _).mp t.unit
  have f := t.hit
  rw [R.echo] at a c
  rw [map_mul] at b e
  rw [map_mul,R.echo,map_one] at g
  rw [weight_ok h,once,map_mul,map_mul] at f
  exact ⟨⟨a,b⟩,⟨c,e⟩,g,mt (mass_zero _).mpr f.ne'⟩

theorem rate_ok (h : ∀ a, (R.act a).trace = F a) (p q u : M) :
    rate F p q u = chance (R.act p) (step (R.act p) (R.act q) (R.act u)) := by
  rw [rate,weight_ok h,once,map_mul,map_mul,←h]
  rfl

theorem after_ok (h : ∀ a, (R.act a).trace = F a) (p q u : M) :
    after F p q u = mass (path (R.act p) (R.act q) (R.act u)) /
      mass (step (R.act p) (R.act q) (R.act u)) := by
  simp only [after,weight_ok h,thereBack,once,map_mul,R.echo,path,step]

theorem law_flux (law : Law F) (t : Tests F p q u) :
    weight F (once q p (star u)) = weight F (once p q u) ∧
    weight F (thereBack q p (star u)) = weight F (thereBack p q u) := by
  obtain ⟨n,B,h⟩ := (one_law_iff_quantum F).mp law
  obtain ⟨a,b,_,_⟩ := interpret h t
  simp only [weight_ok h,once,thereBack,map_mul,B.echo]
  exact flux a b (B.act u)

/-- The two echo probabilities, the rate asymmetry and its obstruction
    are all computable directly from the original return numbers. -/
theorem law_round_trip (law : Law F) (t : Tests F p q u) :
    let x := rate F p q u
    let y := rate F q p (star u)
    let z := after F p q u
    let w := after F q p (star u)
    z = w ∧ max x y ≤ z ∧ z ≤ 1 ∧
    |x-y| ≤ max (z-y) (w-x) ∧
    (z=y ∧ w=x → (F p).re=(F q).re) := by
  obtain ⟨n,B,h⟩ := (one_law_iff_quantum F).mp law
  obtain ⟨a,b,e,nz⟩ := interpret h t
  obtain ⟨i,j,k,l,m,_⟩ := round_trip a b e nz
  dsimp only
  rw [rate_ok h,rate_ok h,after_ok h,after_ok h,B.echo,← h p,← h q]
  exact ⟨i,j,k,l,m⟩

/-- If both fresh predictions hold, every direction on either side
    has the same switching probability in its own experiment. -/
theorem law_every_input (law : Law F) (t : Tests F p q u)
    (back : after F p q u = rate F q p (star u))
    (forth : after F q p (star u) = rate F p q u) :
    ∃ n : ℕ, ∃ B : QuantumWeb M n, (∀ a, (B.act a).trace = F a) ∧
      Sharp (B.act p) ∧ Sharp (B.act q) ∧ (B.act u)ᴴ * B.act u = 1 ∧
      (∀ Z, B.act p * Z = Z →
        mass (B.act (once p q u) * Z) = rate F p q u * mass Z) ∧
      (∀ Z, B.act q * Z = Z →
        mass (B.act (once q p (star u)) * Z) = rate F q p (star u) * mass Z) := by
  obtain ⟨n,B,h⟩ := (one_law_iff_quantum F).mp law
  obtain ⟨a,b,e,nz⟩ := interpret h t
  obtain ⟨l,r⟩ := step_support a b (B.act u)
  obtain ⟨i,j⟩ := both_paths a b (B.act u)
  rw [after_ok h,rate_ok h,B.echo,reverse_step a b,i] at back
  rw [after_ok h,rate_ok h,B.echo,j] at forth
  have g := all_inputs a b l r nz ⟨back,(echo_adj _).trans forth⟩
  refine ⟨n,B,h,a,b,e,?_⟩
  have s (x y z : M) : B.act (once x y z) = step (B.act x) (B.act y) (B.act z) := by
    simp only [once,step,map_mul]
  rw [rate_ok h,rate_ok h,s,s,B.echo,reverse_step a b]
  exact g

end
end Back354
#print axioms Back354.size_rank
#print axioms Back354.mass_nonneg
#print axioms Back354.mass_zero
#print axioms Back354.mass_pos
#print axioms Back354.size_pos
#print axioms Back354.support
#print axioms Back354.sharp_gram
#print axioms Back354.reverse_step
#print axioms Back354.path_eq
#print axioms Back354.mass_adj
#print axioms Back354.second
#print axioms Back354.second_adj
#print axioms Back354.flux
#print axioms Back354.both_paths
#print axioms Back354.echo_adj
#print axioms Back354.supported
#print axioms Back354.variance
#print axioms Back354.support_nz
#print axioms Back354.exact_gap
#print axioms Back354.lower
#print axioms Back354.equal_iff
#print axioms Back354.two_bounds
#print axioms Back354.same_iff_size
#print axioms Back354.fresh_iff
#print axioms Back354.fresh_size
#print axioms Back354.smaller_side
#print axioms Back354.obstruction
#print axioms Back354.accuracy
#print axioms Back354.gram_mul
#print axioms Back354.uniform_input
#print axioms Back354.uniform_mass
#print axioms Back354.all_inputs
#print axioms Back354.resolution
#print axioms Back354.contract
#print axioms Back354.preserves
#print axioms Back354.step_ceiling
#print axioms Back354.echo_ceiling
#print axioms Back354.step_support
#print axioms Back354.round_trip
#print axioms Back354.detect
#print axioms Back354.weight_ok
#print axioms Back354.interpret
#print axioms Back354.rate_ok
#print axioms Back354.after_ok
#print axioms Back354.law_flux
#print axioms Back354.law_round_trip
#print axioms Back354.law_every_input
