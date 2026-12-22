import InsideKernel.Law

noncomputable section
open Matrix InsideKernel.Reconstruction
open scoped ComplexOrder
namespace Ports

variable {M I : Type*} [Monoid M] [StarMul M] [Fintype I] [DecidableEq I]
  {n : ℕ} {f : M → ℂ} {Q : QuantumWeb M n}

def loss (f : M → ℂ) (a : ℂ) (x y : M) :=
  star a * a * f (star x * x) - star a * f (star x * y) -
    a * f (star y * x) + f (star y * y)

theorem compareWords (h : ∀ x, (Q.act x).trace = f x) (a : ℂ) (x y : M) :
    loss f a x y = 0 ↔ a • Q.act x = Q.act y := by
  rw [← sub_eq_zero (a := a • Q.act x), ← trace_conjTranspose_mul_self_eq_zero_iff,
    conjTranspose_sub, conjTranspose_smul, Matrix.sub_mul, Matrix.mul_sub, Matrix.mul_sub]
  simp only [Matrix.trace_sub, Matrix.smul_mul, Matrix.mul_smul, Matrix.trace_smul,
    smul_eq_mul, ← Q.echo, ← map_mul, h, loss]
  ring_nf

omit [Fintype I] [DecidableEq I] in
theorem sharp (Q : QuantumWeb M n) {x : M} (sharpWord : star x * x = x) :
    (Q.act x).conjTranspose = Q.act x ∧ Q.act x * Q.act x = Q.act x := by
  have e : (Q.act x).conjTranspose * Q.act x = Q.act x := by
    rw [← Q.echo, ← map_mul, sharpWord]
  have u := congrArg Matrix.conjTranspose e
  rw [conjTranspose_mul, conjTranspose_conjTranspose,e] at u
  exact ⟨u.symm, by rw [← u] at e; exact e⟩

structure Kit (f : M → ℂ) (p : I → M) (q : M) : Prop where
  label : ∀ i, star (p i) * p i = p i
  marker : star q * q = q
  separate : ∀ i j, i ≠ j → f (star (p i * p j) * (p i * p j)) = 0
  full : ∑ i, f (p i) = f 1
  here : ∀ i, loss f (Fintype.card I) (p i * q * p i) (p i) = 0
  there : ∀ i, loss f (Fintype.card I) (q * p i * q) q = 0

abbrev Mat (n : ℕ) := Matrix (Fin n) (Fin n) ℂ

def Units (E : I → I → Mat n) :=
  (∑ i, E i i) = 1 ∧ (∀ i j, (E i j).conjTranspose = E j i) ∧
    (∀ i j k l, E i j * E k l = if j = k then E i l else 0)

theorem completeFamily (P : I → Mat n)
    (self : ∀ i, (P i).conjTranspose = P i)
    (cross : ∀ i j, P i * P j = if i = j then P i else 0)
    (full : ∑ i, (P i).trace = (1 : Mat n).trace) : ∑ i, P i = 1 := by
  have mul : (∑ i, P i) * (∑ i, P i) = ∑ i, P i := by
    rw [Finset.sum_mul]
    apply Finset.sum_congr rfl
    intro i _
    simp [Finset.mul_sum,cross]
  rw [← sub_eq_zero, ← trace_conjTranspose_mul_self_eq_zero_iff]
  simp only [conjTranspose_sub,conjTranspose_sum,self,conjTranspose_one, Matrix.sub_mul,
    Matrix.mul_sub,mul,one_mul,mul_one,sub_self,Matrix.trace_sub,Matrix.trace_sum,full,Matrix.trace_zero]

theorem build (P : I → Mat n) (R : Mat n) (m : ℂ) (realM : star m = m)
    (self : ∀ i, (P i).conjTranspose = P i) (herm : R.conjTranspose = R)
    (cross : ∀ i j, P i * P j = if i = j then P i else 0)
    (full : ∑ i, (P i).trace = (1 : Mat n).trace)
    (a : ∀ i, m • (P i * R * P i) = P i)
    (b : ∀ i, m • (R * P i * R) = R) :
    ∃ E : I → I → Mat n, Units E ∧ ∀ i, E i i = P i := by
  refine ⟨fun i j => m • (P i * R * P j), ⟨?_,?_,?_⟩, a⟩
  · simp only [a,completeFamily P self cross full]
  · intro i j
    simp only [conjTranspose_smul,conjTranspose_mul,self,herm,realM,mul_assoc]
  · intro i j k l
    rw [Matrix.smul_mul,Matrix.mul_smul,
      show P i * R * P j * (P k * R * P l) = P i * (R * (P j * P k) * R) * P l by simp [mul_assoc],
      cross]
    split
    · have key : m • (P i * (R * P j * R) * P l) = P i * R * P l := by
        rw [← Matrix.smul_mul,← Matrix.mul_smul,b]
      rw [key]
    · simp

theorem extract (h : ∀ x, (Q.act x).trace = f x) {p : I → M} {q : M} (t : Kit f p q) :
    ∃ E : I → I → Mat n, Units E ∧ ∀ i, E i i = Q.act (p i) := by
  refine build (fun i => Q.act (p i)) (Q.act q) (Fintype.card I) (by simp)
    (fun i => (sharp Q (t.label i)).1) (sharp Q t.marker).1 ?_ ?_ ?_ ?_
  · intro i j
    split
    · next same => subst j; exact (sharp Q (t.label i)).2
    · next diff =>
        rw [← map_mul, ← trace_conjTranspose_mul_self_eq_zero_iff, ← Q.echo, ← map_mul,h]
        exact t.separate i j diff
  · simpa only [h, map_one] using t.full.trans (h 1).symm
  · intro i
    simpa only [map_mul] using (compareWords h _ _ _).mp (t.here i)
  · intro i
    simpa only [map_mul] using (compareWords h _ _ _).mp (t.there i)

theorem one [Nonempty I] (law : Law f) {p : I → M} {q : M} (t : Kit f p q) :
    ∃ n, ∃ Q : QuantumWeb M n, ∃ E : I → I → Mat n, ∃ d : ℕ,
      (∀ x, (Q.act x).trace = f x) ∧ Units E ∧ (∀ i, E i i = Q.act (p i)) ∧
      (∀ i, f (p i) = d) ∧ n = Fintype.card I * d := by
  obtain ⟨n,Q,h⟩ := (one_law_iff_quantum f).mp law
  obtain ⟨E,u,e⟩ := extract h t
  let i : I := Classical.arbitrary I
  obtain ⟨d,hd⟩ := law.share_whole (t.label i)
  have all : ∀ j, f (p j) = d := by
    intro j
    have z := Matrix.trace_mul_comm (E i j) (E j i)
    simp only [u.2.2,ite_true,e,h,hd] at z
    exact z.symm
  refine ⟨n,Q,E,d,h,u,e,all,?_⟩
  have a := t.full.trans (h 1).symm
  simp [all] at a
  exact_mod_cast a.symm

end Ports

#print axioms Ports.compareWords
#print axioms Ports.sharp
#print axioms Ports.completeFamily
#print axioms Ports.build
#print axioms Ports.extract
#print axioms Ports.one
