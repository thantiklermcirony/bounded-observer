import InsideKernel.Law
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Inverse
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Analysis.Matrix.PosDef
import Mathlib.Algebra.BigOperators.NatAntidiagonal
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Analysis.Complex.Order
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

open Matrix
open scoped ComplexOrder
namespace Record289
noncomputable section
set_option maxHeartbeats 2000000
set_option maxRecDepth 12000


open Real
open InsideKernel.Reconstruction
open scoped ComplexOrder

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}

theorem question_parts {p : M} (hp : star p * p=p) : star p=p ∧ p*p=p := by
  have a : star p=p := by
    have s := congrArg star hp
    rwa [star_mul,star_star,hp,eq_comm] at s
  exact ⟨a,by rwa [a] at hp⟩

theorem unit_cut (two : LawOfTwo W) {p : M} (h : star p*p=p)
    (one : W p=1) (x y : M) :
    W (p*x*(p*y))=W (p*x)*W (p*y) := by
  obtain ⟨self,sq⟩ := question_parts h
  let a := W (p*x)*W (p*y)-W (p*x*(p*y))
  let b := W (star x*p)*W (star y*p)-W (star y*p*(star x*p))
  let r := W (star x*x)*W (star y*y)
  have A (c : ℂ) : 0 ≤ star c*a+c*b+r := by
    have t := two 3 ![1, Equiv.swap 0 1, 1] ![![p,p], ![p,p], ![x,y]] ![c,-c,1]
    have s2 : (Equiv.swap (0 : Fin 2) 1) * (Equiv.swap (0 : Fin 2) 1) = 1 := Equiv.swap_mul_self _ _
    simp only [Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
      Matrix.cons_val_fin_one, Matrix.tail_cons, Matrix.head_cons, inv_one, mul_one, one_mul,
      Equiv.swap_inv, s2, side_one, side_swap, Fin.prod_univ_two, Equiv.Perm.one_apply,
      Equiv.swap_apply_left, Equiv.swap_apply_right, star_one, star_neg,self,sq,one] at t
    dsimp only [a,b,r]
    convert t using 1
    ring
  have s := nothing_to_add (a:=a+b) (k:=r) fun t => by
    have z := A t
    rw [RCLike.star_def,Complex.conj_ofReal] at z
    convert z using 1
    ring
  have d := nothing_to_add (a:= -Complex.I*a+Complex.I*b) (k:=r) fun t => by
    have z := A (t*Complex.I)
    rw [RCLike.star_def,map_mul,Complex.conj_ofReal,Complex.conj_I] at z
    convert z using 1
    ring
  have e : Complex.I*(2*a)=0 := by linear_combination Complex.I*s-d
  have z := (mul_eq_zero.mp ((mul_eq_zero.mp e).resolve_left Complex.I_ne_zero)).resolve_left two_ne_zero
  exact (sub_eq_zero.mp z).symm

theorem alternate (two : LawOfTwo W) {p : M} (h : star p*p=p)
    (one : W p=1) (q : M) (n : ℕ) :
    W ((p*q)^(n+1))=W (p*q)^(n+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have e : W ((p*q)*(p*q)^(n+1))=W (p*q)*W ((p*q)^(n+1)) := by
      rw [pow_succ' (p*q) n, mul_assoc p q ((p*q)^n)]
      exact unit_cut two h one q _
    rw [pow_succ' (p*q) (n+1),e,ih,pow_succ' (W (p*q)) (n+1)]


theorem weight_positive (law : Law W) (x : M) : 0 ≤ W (star x*x) := by
  have t := law 1 1 ![1] ![![x]] ![1]
  simpa only [Fin.sum_univ_one,Matrix.cons_val_zero, inv_one, mul_one, side_one,
    Fin.prod_univ_one, Equiv.Perm.one_apply,star_one,one_mul] using t

theorem ray_overlap (law : Law W) {p q : M} (hp : star p*p=p)
    (hq : star q*q=q) (a : W p=1) (b : W q=1) :
    0 ≤ W (p*q) ∧ W (p*q) ≤ 1 := by
  obtain ⟨sp,pp⟩ := question_parts hp
  obtain ⟨sq,qq⟩ := question_parts hq
  constructor
  · have t := weight_positive law (q*p)
    rw [star_mul,sp,sq,mul_assoc p q,← mul_assoc q q,qq,law.start p (q*p),
      mul_assoc,pp,law.start q p] at t
    exact t
  · have t := law 1 2 ![1,1] ![![p],![q]] ![1,-1]
    simp only [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.cons_val_fin_one,inv_one,mul_one,side_one,Fin.prod_univ_one,
      Equiv.Perm.one_apply,star_one,one_mul,star_neg,sp,sq,pp,qq,a,b,law.start q p] at t
    have r : 0 ≤ (1-W (p*q)) + (1-W (p*q)) := by
      convert t using 1
      ring
    apply sub_nonneg.mp
    have h := Complex.le_def.mp r
    rw [Complex.le_def]
    simp only [Complex.add_re,Complex.add_im,Complex.zero_re,Complex.zero_im] at h ⊢
    constructor <;> linarith [h.1,h.2]

theorem observed_gap (law : Law W) {p : M} (hp : star p*p=p)
    (a : W p=1) (q : M) :
    W (p*q)-W (p*q*(p*q))=W (p*q)*(1-W (p*q)) := by
  rw [unit_cut law.two hp a]
  ring

open Real

theorem return_angle (law : Law W) {p q : M} (hp : star p*p=p)
    (hq : star q*q=q) (a : W p=1) (b : W q=1) :
    ∃ χ : ℝ, 0 ≤ χ ∧ χ ≤ π/2 ∧ W (p*q)=(↑(cos χ ^ 2) : ℂ) ∧
      ∀ n : ℕ, W ((p*q)^(n+1))=(↑(cos χ ^ 2) : ℂ)^(n+1) := by
  obtain ⟨l,u⟩ := ray_overlap law hp hq a b
  have x := Complex.le_def.mp l
  have y := Complex.le_def.mp u
  simp only [Complex.zero_re,Complex.zero_im,Complex.one_re,Complex.one_im] at x y
  set t := √(W (p*q)).re
  have lo : 0 ≤ t := Real.sqrt_nonneg _
  have hi : t ≤ 1 := by
    have s : t^2 = (W (p*q)).re := Real.sq_sqrt x.1
    nlinarith [y.1]
  have eq : W (p*q)=(↑(cos (arccos t) ^ 2) : ℂ) := by
    rw [Real.cos_arccos (by linarith) hi]
    apply Complex.ext
    · simp only [Complex.ofReal_re]
      exact (Real.sq_sqrt x.1).symm
    · simp only [Complex.ofReal_im]
      linarith [x.2]
  refine ⟨arccos t, Real.arccos_nonneg _, Real.arccos_le_pi_div_two.mpr lo, eq, ?_⟩
  intro n
  rw [alternate law.two hp a,eq]

open Matrix

/-- Two measured moments certify one overlap for every continuation. -/
theorem uniform_criterion (law : Law W) {p q : M}
    (hp : star p*p=p) (hq : star q*q=q) (a : ℂ)
    (first : W (p*q)=a*W p) :
    W (p*q*(p*q))=a*W (p*q) ↔ ∀ b : M, W (p*q*p*b)=a*W (p*b) := by
  constructor
  · intro second
    obtain ⟨sp,pp⟩ := question_parts hp
    obtain ⟨sq,_⟩ := question_parts hq
    let y := p*q*p
    have yp : y*p=y := by dsimp only [y]; rw [mul_assoc,pp]
    have py : p*y=y := by dsimp only [y]; rw [← mul_assoc,← mul_assoc,pp]
    have ys : star y=y := by dsimp only [y]; rw [star_mul,star_mul,sp,sq,mul_assoc]
    have yy : W (y*y)=a*W (p*q) := by
      rw [show y*y=p*(q*p*(p*q*p)) by dsimp only [y]; simp only [mul_assoc]]
      rw [law.start p, mul_assoc,yp,show q*p*y=q*(p*y) by rw [mul_assoc],py]
      dsimp only [y]
      rw [show q*(p*q*p)=(q*(p*q))*p by simp only [mul_assoc]]
      rw [law.start _ p,← mul_assoc,second]
    have wy : W y=W (p*q) := by
      dsimp only [y]
      rw [law.start _ p,← mul_assoc,pp]
    obtain ⟨n,Q,ev⟩ := (one_law_iff_quantum W).mp law
    have hc : (Q.act y)ᴴ=Q.act y := by rw [← Q.echo,ys]
    have pc : (Q.act p)ᴴ=Q.act p := by rw [← Q.echo,sp]
    have key : Q.act y=a • Q.act p := by
      apply sub_eq_zero.mp
      apply Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp
      rw [conjTranspose_sub,conjTranspose_smul,hc,pc,sub_mul,mul_sub,mul_sub]
      simp only [Matrix.smul_mul,Matrix.mul_smul,← map_mul,yp,py,pp,
        Matrix.trace_sub,Matrix.trace_smul,smul_eq_mul,ev,yy,wy,first]
      ring
    intro b
    change W (y*b) = _
    rw [← ev,← ev,map_mul Q.act y b,key,map_mul Q.act p b,Matrix.smul_mul,trace_smul,smul_eq_mul]
  · intro h
    rw [← mul_assoc (p*q) p q]
    exact h q

theorem uniform_powers (law : Law W) {p q : M}
    (hp : star p*p=p) (hq : star q*q=q) (a : ℂ)
    (first : W (p*q)=a*W p) (second : W (p*q*(p*q))=a*W (p*q)) (n : ℕ) :
    W ((p*q)^(n+1))=a^(n+1)*W p := by
  induction n with
  | zero => simpa using first
  | succ n ih =>
    have u := (uniform_criterion law hp hq a first).mp second (q*(p*q)^n)
    have v : W ((p*q)^(n+1+1))=a*W ((p*q)^(n+1)) := by
      rw [pow_succ' (p*q) (n+1),pow_succ' (p*q) n]
      simpa only [mul_assoc] using u
    rw [v,ih,pow_succ' a (n+1),mul_assoc]



/- Two paths, with the record in the ordinary 0/1 basis. -/
theorem herald_minus (s : ℝ) :
    s/2 + (-s/2) = 0 ∧ (s/2)^2 + (-s/2)^2 = s^2/2 := by
  constructor <;> ring

theorem born_once (x : ℝ) :
    sin (2*x)^2/2=2*(cos x)^2*(1-(cos x)^2) := by
  rw [sin_two_mul]
  linear_combination 2 * cos x ^ 2 * sin_sq_add_cos_sq x

theorem odd_yield (x : ℝ) (n : ℕ) (h : ((2*n+1:ℕ):ℝ)*x=π/2) :
    sin (2*(n:ℝ)*x)^2=cos x^2 := by
  push_cast at h
  rw [show 2*(n:ℝ)*x=π/2-x by linarith,sin_pi_div_two_sub]

theorem even_yield (x : ℝ) (n : ℕ) (h : ((2*n:ℕ):ℝ)*x=π/2) :
    sin (2*(n:ℝ)*x)^2=1 := by
  push_cast at h
  rw [h,sin_pi_div_two,one_pow]

theorem change_test (c s x y : ℝ) (h : c^2+s^2=1) :
    (s*y)^2+(s*x)^2=s^2*(x^2+y^2) ∧
    (c*x)^2+(-c*y)^2+(s*y)^2+(s*x)^2=x^2+y^2 ∧
    s*x-c*y=(-c*y)+s*x := by
  refine ⟨by ring,?_,by ring⟩
  linear_combination (x^2+y^2)*h

theorem flag_identity (c s : ℝ) :
    let Z : Matrix (Fin 2) (Fin 2) ℝ := !![1,0;0,-1]
    let X : Matrix (Fin 2) (Fin 2) ℝ := !![0,1;1,0]
    let B : Matrix (Fin 2) (Fin 2) ℝ := !![c,s;s,-c]
    B - Z * B * Z = (2*s) • X ∧ Z * (B + Z * B * Z) = (2*c) • (1:Matrix (Fin 2) (Fin 2) ℝ) := by
  dsimp only
  constructor <;> ext i j <;> fin_cases i <;> fin_cases j <;>
    simp [Matrix.mul_apply, Fin.sum_univ_two] <;> ring

theorem paired_weight (x y : ℕ) (h : x ≤ 1) (k : y ≤ 1) :
    (x + y) % 2 + 2 * (if x=1 ∧ y=1 then 1 else 0) = x+y := by
  split <;> omega

theorem rises (up down b weight : ℕ) (balance : down=up+b)
    (steps : weight=up+down) (bit : b≤1) :
    weight % 2=b ∧ weight/2=up := by omega

theorem parity_phase (m : ℕ) (x : ℝ) (h : 2*x=(2*(m:ℝ)+1)*π) :
    cos (2*x) = -1 ∧ sin (2*x)=0 := by
  rw [h, show (2*(m:ℝ)+1)*π = (m:ℝ)*(2*π)+π by ring,add_comm,
    Real.cos_add_nat_mul_two_pi, Real.sin_add_nat_mul_two_pi,Real.cos_pi,Real.sin_pi]
  simp


theorem pair_formula (x y : ℝ) :
    sin x ^ 2 + sin y ^ 2 = 1 - cos (x+y)*cos (x-y) := by
  rw [cos_add,cos_sub]
  linear_combination (1 - sin y ^ 2) * sin_sq_add_cos_sq x + cos x ^ 2 * sin_sq_add_cos_sq y

theorem pair_compact (x y a : ℝ) (hx : 0 ≤ x) (ha : x ≤ a)
    (hb : a ≤ y) (hy : y ≤ π/2) (h : sin x^2+sin y^2 ≤ 1) :
    sin a ^ 2 + sin (x+y-a)^2 ≤ sin x^2+sin y^2 := by
  have hp := Real.pi_pos
  have hs : x+y ≤ π/2 := by
    have he : sin x ≤ sin (π/2-y) := by
      rw [sin_pi_div_two_sub]
      nlinarith [sin_sq_add_cos_sq y,cos_nonneg_of_mem_Icc (show y ∈ Set.Icc (-(π/2)) (π/2) from ⟨by linarith,hy⟩)]
    have hxy : x ≤ π/2-y := by
      by_contra! ht
      exact (not_lt_of_ge he) (Real.strictMonoOn_sin (by constructor <;> linarith)
        (by constructor <;> linarith) ht)
    linarith
  rw [pair_formula,pair_formula,show a+(x+y-a)=x+y by ring]
  have hc : 0 ≤ cos (x+y) := cos_nonneg_of_mem_Icc ⟨by linarith,hs⟩
  apply sub_le_sub_left
  apply mul_le_mul_of_nonneg_left _ hc
  rw [← Real.cos_abs (x-y),← Real.cos_abs (a-(x+y-a))]
  have k : |x-y|=y-x := by rw [abs_of_nonpos (by linarith)];ring
  rw [k]
  exact Real.strictAntiOn_cos.antitoneOn
    ⟨abs_nonneg _,abs_le.mpr ⟨by linarith,by linarith⟩⟩
    ⟨by linarith,by linarith⟩ (abs_le.mpr ⟨by linarith,by linarith⟩)


/- The angular averaging step, including a rare large error. -/
open Finset

theorem angular_average {ι : Type*} [DecidableEq ι] (s : Finset ι)
    (x : ι → ℝ) (a : ℝ) (rangeX : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ π/2)
    (mean : ∑ i ∈ s, x i = s.card * a)
    (budget : ∑ i ∈ s, sin (x i)^2 ≤ 1) :
    s.card * sin a ^ 2 ≤ ∑ i ∈ s, sin (x i)^2 := by
  revert x
  refine Finset.strongInductionOn s ?_
  · intro s ih x rangeX mean budget
    by_cases all : ∀ i ∈ s, x i = a
    · rw [Finset.sum_congr rfl (show ∀ i ∈ s, sin (x i)^2=sin a ^2 by
        intro i hi;rw [all i hi]),Finset.sum_const,nsmul_eq_mul]
    obtain ⟨i,hi,xi⟩ : ∃ i ∈ s, x i < a := by
      by_contra! h
      have l := Finset.sum_lt_sum (s:=s) (f:=fun _ => a) (g:=x) h (by
        push Not at all
        obtain ⟨i,hi,hx⟩ := all
        exact ⟨i,hi,lt_of_le_of_ne (h i hi) (Ne.symm hx)⟩)
      rw [sum_const,nsmul_eq_mul,mean] at l
      exact lt_irrefl _ l
    obtain ⟨j,hj,xj⟩ : ∃ j ∈ s, a < x j := by
      by_contra! h
      have l := Finset.sum_lt_sum (s:=s) (g:=fun _ => a) (f:=x) h ⟨i,hi,xi⟩
      rw [sum_const,nsmul_eq_mul,mean] at l
      exact lt_irrefl _ l
    have ji : j ≠ i := by rintro rfl;linarith
    let t := s.erase i
    have jt : j ∈ t := mem_erase.mpr ⟨ji,hj⟩
    let z := x i+x j-a
    let y (k : ι) := if k=j then z else x k
    have splitSum (f : ℝ → ℝ) : (∑ k ∈ t, f (y k)) + f (x j) + f (x i) =
        (∑ k ∈ s, f (x k)) + f z := by
      have eq : (∑ k ∈ t.erase j, f (y k)) = (∑ k ∈ t.erase j, f (x k)) := by
        apply sum_congr rfl
        intro k hk
        simp [y,(mem_erase.mp hk).1]
      have r := add_sum_erase t (fun k => f (y k)) jt
      rw [show y j=z by simp [y], eq] at r
      have w := add_sum_erase s (fun k => f (x k)) hi
      change f (x i)+(∑ k ∈ t, f (x k))=_ at w
      linarith [add_sum_erase t (fun k => f (x k)) jt]
    have cap : sin (x i)^2+sin (x j)^2 ≤ 1 := by
      have w := add_sum_erase s (fun k => sin (x k)^2) hi
      change sin (x i)^2+(∑ k ∈ t, sin (x k)^2)=_ at w
      linarith [add_sum_erase t (fun k => sin (x k)^2) jt,
        show 0 ≤ ∑ k ∈ t.erase j, sin (x k)^2 from sum_nonneg (fun _ _ => sq_nonneg _)]
    have pair := pair_compact (x i) (x j) a (rangeX i hi).1 xi.le xj.le (rangeX j hj).2 cap
    have count : (s.card:ℝ)=t.card+1 := by
      exact_mod_cast (Finset.card_erase_add_one hi).symm
    have cost : (∑ k ∈ t, sin (y k)^2) + sin a^2 ≤ ∑ k ∈ s, sin (x k)^2 := by
      change sin a^2+sin z^2 ≤ _ at pair
      linarith [splitSum (fun b => sin b^2)]
    have sub := ih t (erase_ssubset hi) y (by
      intro k hk
      by_cases e : k=j
      · simp only [y,e,ite_true,z]
        constructor <;> linarith [(rangeX i hi).1,(rangeX j hj).2]
      · rw [show y k=x k by simp [y,e]]
        exact rangeX k (mem_of_mem_erase hk)) (by
      rw [count,add_mul,one_mul] at mean
      have sub := splitSum (fun b => b)
      dsimp only [z] at sub
      linarith) (by linarith [sq_nonneg (sin a)])
    rw [count,add_mul,one_mul]
    linarith


theorem error_budget {ι : Type*} [DecidableEq ι] (s : Finset ι) (hs : 0 < s.card)
    (x : ι → ℝ) (z : ℝ) (rangeX : ∀ i ∈ s, 0 ≤ x i ∧ x i ≤ π/2)
    (lz : 0 ≤ z) (uz : z ≤ π/2)
    (cap : s.card * sin z ^ 2 ≤ 1)
    (budget : ∑ i ∈ s, sin (x i)^2 ≤ s.card * sin z^2) :
    ∑ i ∈ s, x i ≤ s.card*z := by
  let a := (∑ i ∈ s, x i) / s.card
  have hc : 0 < (s.card:ℝ) := by exact_mod_cast hs
  have mean : ∑ i ∈ s, x i = s.card*a := by
    dsimp [a];field_simp
  have ha : 0 ≤ a := div_nonneg (sum_nonneg fun i hi => (rangeX i hi).1) hc.le
  have ua : a ≤ π/2 := by
    have w := sum_le_sum (s:=s) (f:=x) (g:=fun _ => π/2) (fun i hi => (rangeX i hi).2)
    rw [sum_const,nsmul_eq_mul,mean] at w
    exact le_of_mul_le_mul_left w hc
  have t := le_of_mul_le_mul_left ((angular_average s x a rangeX mean (budget.trans cap)).trans budget) hc
  have hp := Real.pi_pos
  have h : a ≤ z := by
    by_contra! bad
    have k := Real.strictMonoOn_sin (show z ∈ Set.Icc (-(π/2)) (π/2) from ⟨by linarith,uz⟩)
      (show a ∈ Set.Icc (-(π/2)) (π/2) from ⟨by linarith,ua⟩) bad
    nlinarith [Real.sin_nonneg_of_nonneg_of_le_pi lz (by linarith)]
  rw [mean]
  exact mul_le_mul_of_nonneg_left h hc.le

end

#print axioms question_parts
#print axioms unit_cut
#print axioms alternate
#print axioms weight_positive
#print axioms ray_overlap
#print axioms observed_gap
#print axioms return_angle
#print axioms uniform_criterion
#print axioms uniform_powers
#print axioms herald_minus
#print axioms born_once
#print axioms odd_yield
#print axioms even_yield
#print axioms change_test
#print axioms flag_identity
#print axioms paired_weight
#print axioms rises
#print axioms parity_phase
#print axioms pair_formula
#print axioms pair_compact
#print axioms angular_average
#print axioms error_budget
end Record289
