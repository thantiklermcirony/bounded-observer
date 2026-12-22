import Blind

/-!
A unitary spectrum bridge for the phase-independent score.
The two power traces are computed with algebraic multiplicities.
-/
noncomputable section
open Matrix
namespace ObserverSpectrum

open scoped Matrix.Norms.L2Operator in
theorem phase {n : ℕ} (A : Matrix (Fin n) (Fin n) ℂ) (h : Aᴴ * A = 1)
    (x : ℂ) (hx : x ∈ A.charpoly.roots) : x * star x = 1 := by
  have hu : A ∈ unitary (Matrix (Fin n) (Fin n) ℂ) := ⟨h,mul_eq_one_comm.mp h⟩
  have hs : x ∈ spectrum ℂ A :=
    Matrix.mem_spectrum_iff_isRoot_charpoly.mpr
      ((Polynomial.mem_roots A.charpoly_monic.ne_zero).mp hx)
  have p := spectrum.norm_eq_one_of_unitary hu hs
  rw [Blind.sq,p,one_pow,Complex.ofReal_one]

theorem roots_two (A : Matrix (Fin 2) (Fin 2) ℂ) (h : Aᴴ * A = 1) :
    ∃ x y : ℂ, x * star x = 1 ∧ y * star y = 1 ∧
      A.trace = x+y ∧ (A^2).trace = x^2+y^2 := by
  have r : A.charpoly.roots.card = 2 := by
    rw [← (IsAlgClosed.splits A.charpoly).natDegree_eq_card_roots,
      Matrix.charpoly_natDegree_eq_dim,Fintype.card_fin]
  obtain ⟨x,y,e⟩ := Multiset.card_eq_two.mp r
  have t : A.trace = x+y := by
    rw [Matrix.trace_eq_sum_roots_charpoly,e]
    simp
  have d : A.det = x*y := by
    rw [Matrix.det_eq_prod_roots_charpoly,e]
    simp
  refine ⟨x,y,phase A h x (by simp [e]),phase A h y (by simp [e]),t,?_⟩
  have c : (A^2).trace = A.trace^2-2*A.det := by
    simp only [pow_two,trace_fin_two,Matrix.mul_apply,Fin.sum_univ_two,det_fin_two]
    ring
  rw [c,t,d]
  ring

theorem roots_three (A : Matrix (Fin 3) (Fin 3) ℂ) (h : Aᴴ * A = 1) :
    ∃ x y z : ℂ, x * star x = 1 ∧ y * star y = 1 ∧ z * star z = 1 ∧
      A.trace = x+y+z ∧ (A^2).trace = x^2+y^2+z^2 := by
  have r : A.charpoly.roots.card = 3 := by
    rw [← (IsAlgClosed.splits A.charpoly).natDegree_eq_card_roots,
      Matrix.charpoly_natDegree_eq_dim,Fintype.card_fin]
  obtain ⟨x,y,z,e⟩ := Multiset.card_eq_three.mp r
  have t : A.trace = x+y+z := by
    rw [Matrix.trace_eq_sum_roots_charpoly,e]
    simp [add_assoc]
  have d : A.det = x*y*z := by
    rw [Matrix.det_eq_prod_roots_charpoly,e]
    simp [mul_assoc]
  have u : (1-A).det = (1-x)*(1-y)*(1-z) := by
    have s := (IsAlgClosed.splits A.charpoly).eval_eq_prod_roots_of_monic A.charpoly_monic 1
    rw [Matrix.eval_charpoly,map_one,e] at s
    simpa [mul_assoc] using s
  refine ⟨x,y,z,phase A h x (by simp [e]),phase A h y (by simp [e]),
    phase A h z (by simp [e]),t,?_⟩
  have c : (A^2).trace = A.trace^2-2*((1-A).det+A.trace+A.det-1) := by
    simp [pow_two,trace_fin_three,Matrix.mul_apply,Fin.sum_univ_three,det_fin_three]
    ring
  rw [c,t,d,u]
  ring

theorem pair (x y : ℂ) (hx : x * star x = 1) (hy : y * star y = 1) :
    x = y ↔ ‖(x+y)/2‖^2 = 1 := by
  constructor
  · intro e
    rw [← e,show (x+x)/2 = x by ring]
    rw [Blind.sq] at hx
    exact_mod_cast hx
  · intro e
    have s := Blind.sq ((x+y)/2)
    rw [e,Complex.ofReal_one] at s
    simp only [star_div₀,star_add,star_ofNat] at s
    have t : (x-y)*star (x-y) = 0 := by
      rw [star_sub]
      linear_combination 2*hx + 2*hy - 4*s
    exact sub_eq_zero.mp ((mul_eq_zero.mp t).elim id (fun u => by simpa only [star_star,star_zero] using congrArg star u))

theorem triple (x y z : ℂ) (hx : x * star x = 1) (hy : y * star y = 1)
    (hz : z * star z = 1) : (x = y ∧ x = z) ↔ ‖(x+y+z)/3‖^2 = 1 := by
  constructor
  · rintro ⟨e,f⟩
    rw [← e,← f,show (x+x+x)/3 = x by ring]
    rw [Blind.sq] at hx
    exact_mod_cast hx
  · intro e
    have s := Blind.sq ((x+y+z)/3)
    rw [e,Complex.ofReal_one] at s
    simp only [star_div₀,star_add,star_ofNat] at s
    have t : (x-y)*star (x-y)+(x-z)*star (x-z)+(y-z)*star (y-z) = 0 := by
      simp only [star_sub]
      linear_combination 3*hx + 3*hy + 3*hz - 9*s
    obtain ⟨a,b,_⟩ := LoopTest.each_zero _ _ _ t
    exact ⟨sub_eq_zero.mp a,sub_eq_zero.mp b⟩

theorem two (A : Matrix (Fin 2) (Fin 2) ℂ) (h : Aᴴ * A = 1) :
    let a := A.trace/2
    let b := (A^2).trace/2
    Blind.test a b ≤ 0 ∧ (Blind.test a b = 0 ↔ ‖a‖^2 = 1) := by
  obtain ⟨x,y,hx,hy,t,u⟩ := roots_two A h
  rw [t,u]
  obtain ⟨s,k⟩ := Blind.two x y hx hy
  exact ⟨s,k.trans (pair x y hx hy)⟩

theorem three (A : Matrix (Fin 3) (Fin 3) ℂ) (h : Aᴴ * A = 1) :
    let a := A.trace/3
    let b := (A^2).trace/3
    0 ≤ Blind.test a b ∧ (Blind.test a b = 0 ↔ ‖a‖^2 = 1) := by
  obtain ⟨x,y,z,hx,hy,hz,t,u⟩ := roots_three A h
  rw [t,u]
  obtain ⟨s,k⟩ := Blind.three x y z hx hy hz
  exact ⟨s,k.trans (triple x y z hx hy hz)⟩

end ObserverSpectrum

#print axioms ObserverSpectrum.phase
#print axioms ObserverSpectrum.roots_two
#print axioms ObserverSpectrum.roots_three
#print axioms ObserverSpectrum.pair
#print axioms ObserverSpectrum.triple
#print axioms ObserverSpectrum.two
#print axioms ObserverSpectrum.three
