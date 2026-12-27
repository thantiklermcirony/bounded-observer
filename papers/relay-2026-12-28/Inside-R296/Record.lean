import InsideKernel.Law
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open InsideKernel.Reconstruction
open Finset
namespace Record296
noncomputable section
set_option maxHeartbeats 1200000

section Order
variable {G : Type*} [Group G] [LinearOrder G] [MulLeftMono G] [MulRightMono G]

structure Standard (a : G) : Prop where
  pos : 1 < a
  bracket : ∀ x : G, ∃ k : ℤ, a^k ≤ x ∧ x < a^(k+1)

variable {a : G} (h : Standard a)

include h in
theorem exponents : StrictMono (fun k : ℤ => a^k) := by
  apply strictMono_int_of_lt_succ
  intro k
  rw [zpow_add,zpow_one]
  simpa using (mul_lt_mul_of_le_of_lt (le_refl (a^k)) h.pos)

def readings (a x : G) : Set ℝ :=
  {r | ∃ (n : ℕ) (k : ℤ), 0 < n ∧ a^k ≤ x^n ∧ r = (k:ℝ)/n}

def time (a x : G) : ℝ := sSup (readings a x)

include h in
omit [MulLeftMono G] [MulRightMono G] in
theorem cut_nonempty (x : G) : (readings a x).Nonempty := by
  obtain ⟨k,hk,_⟩ := h.bracket x
  exact ⟨(k:ℝ)/1,1,k,one_pos,by simpa using hk,by simp⟩

theorem repeat_le {x y : G} (hxy : x ≤ y) (n : ℕ) : x^n ≤ y^n := by
  induction n with
  | zero => simp
  | succ n ih => rw [pow_succ,pow_succ]; exact mul_le_mul' ih hxy

theorem repeat_lt {x y : G} (hxy : x < y) (n : ℕ) (hn : 0<n) : x^n < y^n := by
  cases n with
  | zero => omega
  | succ n =>
    rw [pow_succ,pow_succ]
    exact mul_lt_mul_of_le_of_lt (repeat_le hxy.le n) hxy

include h in
theorem upper {x : G} {k : ℤ} {n : ℕ} (hn : 0<n) (hu : x^n < a^k)
    {r : ℝ} (hr : r ∈ readings a x) : r ≤ (k:ℝ)/n := by
  obtain ⟨m,j,hm,hj,rfl⟩ := hr
  have hi := repeat_le hj n
  have lo := repeat_lt hu m hm
  rw [← pow_mul x,Nat.mul_comm m n, pow_mul x] at hi
  have hh : a^(j*(n:ℤ)) < a^(k*(m:ℤ)) := by
    rw [zpow_mul,zpow_mul,zpow_natCast,zpow_natCast]
    exact hi.trans_lt lo
  have l : j*(n:ℤ)<k*(m:ℤ) := (exponents h).lt_iff_lt.mp hh
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  exact_mod_cast l.le

include h in
theorem bounded (x : G) : BddAbove (readings a x) := by
  obtain ⟨k,_,hk⟩ := h.bracket (x^1)
  exact ⟨((k+1:ℤ):ℝ)/(1:ℕ),fun _ hr => upper h one_pos hk hr⟩

include h in
theorem lower_time {x : G} {k : ℤ} {n : ℕ} (hn : 0<n) (hl : a^k ≤ x^n) :
    (k:ℝ)/n ≤ time a x :=
  le_csSup (bounded h x) ⟨n,k,hn,hl,rfl⟩

include h in
theorem upper_time {x : G} {k : ℤ} {n : ℕ} (hn : 0<n) (hu : x^n < a^k) :
    time a x ≤ (k:ℝ)/n :=
  csSup_le (cut_nonempty h x) (fun _ h1 => upper h hn hu h1)

include h in
theorem time_mono : Monotone (time a) := by
  intro x y hxy
  apply csSup_le (cut_nonempty h x)
  rintro _ ⟨n,k,hn,hk,rfl⟩
  exact lower_time h hn (hk.trans (repeat_le hxy n))

theorem move_across {x y : G} (hle : x*y ≤ y*x) (n : ℕ) :
    x*y^n ≤ y^n*x := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ,← mul_assoc]
    exact (mul_le_mul' ih (le_refl y)).trans (by
      rw [mul_assoc,mul_assoc]
      exact mul_le_mul' (le_refl _) hle)

theorem sort_power {x y : G} (hxy : x*y ≤ y*x) (n : ℕ) :
    x^n*y^n ≤ (x*y)^n ∧ (x*y)^n ≤ y^n*x^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    constructor
    · rw [pow_succ,pow_succ,pow_succ]
      calc
        _ = x^n*(x*y^n)*y := by simp only [mul_assoc]
        _ ≤ x^n*(y^n*x)*y := mul_le_mul' (mul_le_mul' le_rfl (move_across hxy n)) le_rfl
        _ = x^n*y^n*(x*y) := by simp only [mul_assoc]
        _ ≤ _ := mul_le_mul' ih.1 le_rfl
    · rw [pow_succ',pow_succ',pow_succ']
      calc
        _ ≤ x*y*(y^n*x^n) := mul_le_mul' le_rfl ih.2
        _ = (x*y^(n+1))*x^n := by rw [pow_succ']; simp only [mul_assoc]
        _ ≤ y^(n+1)*x*x^n := mul_le_mul' (move_across hxy _) le_rfl
        _ = _ := by rw [pow_succ']; simp only [mul_assoc]

theorem sorted_bounds (x y : G) (n : ℕ) :
    (x^n*y^n ≤ (x*y)^n ∧ (x*y)^n ≤ y^n*x^n) ∨
    (y^n*x^n ≤ (x*y)^n ∧ (x*y)^n ≤ x^n*y^n) := by
  rcases le_total (x*y) (y*x) with l | r
  · exact Or.inl (sort_power l n)
  · exact Or.inr (sort_power (G := OrderDual G) (x := x) (y := y) r n).symm

include h in
theorem sum_error (x y : G) (n : ℕ) (hn : 0 < n) :
    |time a (x*y) - (time a x+time a y)| ≤ 2/n := by
  obtain ⟨j,lj,uj⟩ := h.bracket (x^n)
  obtain ⟨k,lk,uk⟩ := h.bracket (y^n)
  have h1 : a^(j+k) ≤ (x*y)^n := by
    rcases sorted_bounds x y n with l | r
    · rw [zpow_add]
      exact (mul_le_mul' lj lk).trans l.1
    · rw [add_comm,zpow_add]
      exact (mul_le_mul' lk lj).trans r.1
  have h2 : (x*y)^n < a^((j+1)+(k+1)) := by
    rcases sorted_bounds x y n with l | r
    · rw [add_comm,zpow_add]
      exact l.2.trans_lt (mul_lt_mul_of_le_of_lt uk.le uj)
    · rw [zpow_add]
      exact r.2.trans_lt (mul_lt_mul_of_le_of_lt uj.le uk)
  have apos : 0 < (n:ℝ) := by positivity
  have a1 := (div_le_iff₀ apos).mp (lower_time h hn lj)
  have a2 := (div_le_iff₀ apos).mp (lower_time h hn lk)
  have a3 := (div_le_iff₀ apos).mp (lower_time h hn h1)
  have b1 := (le_div_iff₀ apos).mp (upper_time h hn uj)
  have b2 := (le_div_iff₀ apos).mp (upper_time h hn uk)
  have b3 := (le_div_iff₀ apos).mp (upper_time h hn h2)
  push_cast at *
  rw [le_div_iff₀ apos, ← abs_of_pos apos, ← abs_mul, abs_le]
  constructor <;> linarith

include h in
theorem time_mul (x y : G) : time a (x*y) = time a x + time a y := by
  by_contra hne
  have hp := abs_pos.mpr (sub_ne_zero.mpr hne)
  obtain ⟨m,hm⟩ := exists_nat_one_div_lt (half_pos hp)
  have hu := sum_error h x y (m+1) (by omega)
  push_cast at hu
  rw [show (2:ℝ)/((m:ℝ)+1) = 2*(1/(m+1)) by ring] at hu
  linarith

include h in
theorem time_unit : time a a = 1 := by
  apply le_antisymm
  · apply csSup_le (cut_nonempty h a)
    rintro _ ⟨n,k,hn,hk,rfl⟩
    have ha : k ≤ (n:ℤ) := (exponents h).le_iff_le.mp (by simpa using hk)
    rw [div_le_iff₀ (by positivity),one_mul]
    exact_mod_cast ha
  · simpa using (lower_time h (n:=1) (k:=1) one_pos (x:=a) (by simp))

include h in
theorem time_one : time a 1 = 0 := by
  have hs := time_mul h 1 1
  rw [one_mul] at hs
  linarith

include h in
theorem time_pow (x : G) (n : ℕ) : time a (x^n) = n*time a x := by
  induction n with
  | zero => simp [time_one h]
  | succ n ih => rw [pow_succ,time_mul h,ih]; push_cast; ring

include h in
theorem time_inv (x : G) : time a x⁻¹ = -time a x := by
  have hs := time_mul h x⁻¹ x
  rw [inv_mul_cancel,time_one h] at hs
  linarith

include h in
theorem scale_strict {x y : G} (hlt : time a x < time a y) : x < y :=
  lt_of_not_ge (fun hge => hlt.not_ge (time_mono h hge))


include h in
theorem unique_time (f : G → ℝ) (fm : Monotone f) (fa : f a = 1)
    (fp : ∀ x y : G, f (x*y) = f x + f y) : f = time a := by
  have f1 : f 1 = 0 := by
    have hi := fp 1 1
    rw [one_mul] at hi
    linarith
  have fn (x : G) (n : ℕ) : f (x^n) = n*f x := by
    induction n with
    | zero => simp [f1]
    | succ n ih => rw [pow_succ,fp,ih]; push_cast; ring
  have fz (z : ℤ) : f (a^z) = z := by
    cases z with
    | ofNat n => simp [fn,fa]
    | negSucc n =>
      have hi := fp (a^(-(↑n+1):ℤ)) (a^((↑n+1):ℤ))
      rw [← zpow_add,neg_add_cancel,zpow_zero,f1,← Nat.cast_succ,zpow_natCast,fn,fa] at hi
      rw [Int.negSucc_eq,Int.cast_neg,Int.cast_add,Int.cast_one]
      push_cast at hi ⊢
      linarith
  funext x
  by_contra hne
  have hp := abs_pos.mpr (sub_ne_zero.mpr hne)
  obtain ⟨m,hm⟩ := exists_nat_one_div_lt hp
  let n := m+1
  have hn : 0 < n := Nat.succ_pos _
  have ha : 0 < (n:ℝ) := by positivity
  obtain ⟨k,hk,hk'⟩ := h.bracket (x^n)
  have hl := fm hk
  have hu := fm hk'.le
  rw [fz,fn] at hl
  rw [fn,fz] at hu
  have ll := (div_le_iff₀ ha).mp (lower_time h hn hk)
  have uu := (le_div_iff₀ ha).mp (upper_time h hn hk')
  have ht : |f x - time a x| ≤ 1/n := by
    rw [le_div_iff₀ ha,← abs_of_pos ha,← abs_mul,abs_le]
    push_cast at hu uu
    constructor <;> linarith
  dsimp only [n] at ht
  push_cast at ht
  exact hm.not_ge ht

end Order

section Matrices
open scoped Matrix ComplexOrder
variable {n : ℕ} {U : Matrix (Fin n) (Fin n) ℂ}

def loss (A : Matrix (Fin n) (Fin n) ℂ) : ℝ := n - A.trace.re

theorem trace_square {A : Matrix (Fin n) (Fin n) ℂ} (hA : A.PosSemidef) :
    (A*A).trace.re ≤ A.trace.re ^ 2 := by
  let V := hA.isHermitian.eigenvectorUnitary
  let D : Matrix (Fin n) (Fin n) ℂ := Matrix.diagonal (RCLike.ofReal ∘ hA.isHermitian.eigenvalues)
  have he : A = V.val * D * star V.val := by
    simpa only [Unitary.conjStarAlgAut_apply] using hA.isHermitian.spectral_theorem
  have hv : star V.val * V.val = 1 := V.property.1
  have ht : (A*A).trace = (D*D).trace := by
    calc
      _ = (V.val * (D*D) * star V.val).trace := by
        rw [he]
        simp only [mul_assoc, ← mul_assoc (star V.val) V.val, hv, one_mul]
      _ = _ := by rw [Matrix.trace_mul_cycle, hv, one_mul]
  rw [ht, hA.isHermitian.trace_eq_sum_eigenvalues]
  simp only [D,Matrix.diagonal_mul_diagonal,Matrix.trace_diagonal,Function.comp_apply,
    RCLike.ofReal_eq_complex_ofReal,Complex.re_sum,Complex.mul_re,Complex.ofReal_re,
    Complex.ofReal_im,zero_mul,sub_zero]
  rw [sq,Finset.sum_mul]
  apply Finset.sum_le_sum
  intro i hi
  exact mul_le_mul_of_nonneg_left (Finset.single_le_sum
    (fun j _ => hA.eigenvalues_nonneg j) hi) (hA.eigenvalues_nonneg i)

theorem expand_loss (l : Uᴴ*U=1) : (1-U)ᴴ*(1-U) = 1-U-(Uᴴ-1) := by
  rw [Matrix.conjTranspose_sub, Matrix.conjTranspose_one,sub_mul,one_mul,mul_sub,mul_one,l]

theorem dist_loss (l : Uᴴ*U=1) : ((1-U)ᴴ*(1-U)).trace.re = 2*loss U := by
  rw [expand_loss l]
  simp [Matrix.trace_sub,Matrix.trace_conjTranspose,loss]
  ring

theorem positive_loss (l : Uᴴ*U=1) : 0 ≤ loss U := by
  have hp := (Complex.nonneg_iff.mp (Matrix.posSemidef_conjTranspose_mul_self (1-U)).trace_nonneg).1
  rw [dist_loss l] at hp
  linarith

theorem invisible (l : Uᴴ*U=1) (hz : loss U = 0) : U = 1 := by
  have hp := (Complex.nonneg_iff.mp (Matrix.posSemidef_conjTranspose_mul_self (1-U)).trace_nonneg).2
  have he : ((1-U)ᴴ*(1-U)).trace = 0 := by
    apply Complex.ext
    · rw [dist_loss l,hz,mul_zero,Complex.zero_re]
    · exact hp.symm
  exact (sub_eq_zero.mp (Matrix.trace_conjTranspose_mul_self_eq_zero_iff.mp he)).symm

theorem doubling (l : Uᴴ*U=1) (r : U*Uᴴ=1) :
    (4 - 2*loss U)*loss U ≤ loss (U*U) := by
  have ll : (U*U)ᴴ*(U*U)=1 := by
    rw [Matrix.conjTranspose_mul,mul_assoc,← mul_assoc Uᴴ U U,l,one_mul,l]
  let A := (1-U)ᴴ*(1-U)
  have hid : A*A = A+A+A+A - (1-U*U)ᴴ*(1-U*U) := by
    dsimp only [A]
    rw [expand_loss l, expand_loss ll, Matrix.conjTranspose_mul]
    generalize Uᴴ = V at *
    calc
      _ = (1-U-(V-1))+(1-U-(V-1))+(1-U-(V-1))+(1-U-(V-1)) -
            (1-U*U-(V*V-1)) + ((U*V-1)+(V*U-1)) := by noncomm_ring
      _ = _ := by rw [l,r]; simp
  have ht := trace_square (Matrix.posSemidef_conjTranspose_mul_self (1-U))
  change (A*A).trace.re ≤ A.trace.re ^ 2 at ht
  rw [hid] at ht
  simp only [Matrix.trace_sub, Matrix.trace_add,Complex.sub_re,Complex.add_re,A,
    dist_loss l,dist_loss ll] at ht
  linarith

end Matrices

section Descent
open scoped Matrix
variable {G : Type*} [Group G] [StarMul G] {n : ℕ}
variable (Q : QuantumWeb G n) (echo : ∀ x : G, star x=x⁻¹)

include echo in
theorem unitaries (g : G) : (Q.act g)ᴴ*Q.act g=1 ∧ Q.act g*(Q.act g)ᴴ=1 := by
  rw [← Q.echo,echo,← map_mul,← map_mul,inv_mul_cancel,mul_inv_cancel,map_one]
  exact ⟨rfl,rfl⟩

include echo in
theorem reverse_loss (g : G) : loss (Q.act g⁻¹) = loss (Q.act g) := by
  rw [← echo,Q.echo]
  simp [loss,Matrix.trace_conjTranspose]

variable [LinearOrder G] [MulLeftMono G] [MulRightMono G]
variable {a : G} {c : ℝ} (h : Standard a)
variable (cap : ∀ g : G, 1 ≤ g → g ≤ a → loss (Q.act g) ≤ c) (hc : c < 3/2)

include echo cap hc in
theorem amplify (g : G) (hg : 1 ≤ g) (k : ℕ) (hk : g^(2^k : ℕ) ≤ a) :
    (4-2*c)^k * loss (Q.act g) ≤ loss (Q.act (g^(2^k : ℕ))) := by
  have hp : 0 < 4 - 2*c := by linarith
  induction k with
  | zero => simp
  | succ k ih =>
    let b := g^(2^k : ℕ)
    have hb : 1 ≤ b := one_le_pow_of_one_le' hg _
    rw [pow_succ (2:ℕ),pow_mul,sq] at hk ⊢
    have hb' : b ≤ a := le_trans (by simpa only [mul_one] using mul_le_mul' (le_refl b) hb) hk
    have hbb := cap b hb hb'
    have hu := unitaries Q echo b
    rw [pow_succ',mul_assoc,map_mul]
    calc
      _ ≤ (4-2*c)*loss (Q.act b) := mul_le_mul_of_nonneg_left (ih hb') hp.le
      _ ≤ (4-2*loss (Q.act b))*loss (Q.act b) :=
        mul_le_mul_of_nonneg_right (by linarith) (positive_loss hu.1)
      _ ≤ _ := doubling hu.1 hu.2

include echo cap hc h in
theorem continuous_loss :
    ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧ ∀ g : G, |time a g| < δ → loss (Q.act g) < ε := by
  intro ε hε
  obtain ⟨k,hk⟩ := pow_unbounded_of_one_lt (c/ε) (show 1 < 4-2*c by linarith)
  let m := (2^k : ℕ)
  have hm : 0 < (m:ℝ) := by dsimp [m]; positivity
  have aux (g : G) (hg : 1 ≤ g) (ht : time a g < 1/m) : loss (Q.act g) < ε := by
    have hw : g^m ≤ a := by
      apply le_of_lt
      apply scale_strict h
      rw [time_pow h,time_unit h,mul_comm]
      exact (lt_div_iff₀ hm).mp ht
    have he := (amplify Q echo cap hc g hg k hw).trans
      (cap _ (one_le_pow_of_one_le' hg m) hw)
    apply lt_of_mul_lt_mul_left _ (pow_nonneg (show 0 ≤ 4-2*c by linarith) k)
    exact he.trans_lt ((div_lt_iff₀ hε).mp hk)
  refine ⟨1/m,by positivity,?_⟩
  intro g ht
  rcases le_total 1 g with l | r
  · exact aux g l ((le_abs_self _).trans_lt ht)
  · rw [← reverse_loss Q echo]
    apply aux _ (by simpa using mul_le_mul' (le_refl (g⁻¹)) r)
    rw [time_inv h]
    exact (neg_le_abs _).trans_lt ht

include echo h cap hc in
theorem same_action (x y : G) (ht : time a x = time a y) : Q.act x = Q.act y := by
  have hs : time a (x⁻¹*y) = 0 := by rw [time_mul h,time_inv h,ht,neg_add_cancel]
  have hu := (unitaries Q echo (x⁻¹*y)).1
  have hz : loss (Q.act (x⁻¹*y)) = 0 := by
    apply le_antisymm _ (positive_loss hu)
    by_contra! hh
    obtain ⟨δ,hd,hl⟩ := continuous_loss Q echo h cap hc _ hh
    exact lt_irrefl _ (hl (x⁻¹*y) (by rwa [hs,abs_zero]))
  have hi := invisible hu hz
  calc
    Q.act x = Q.act x * Q.act (x⁻¹*y) := by rw [hi,mul_one]
    _ = Q.act y := by rw [← map_mul,mul_inv_cancel_left]

include echo h hc in
theorem ordered_law {W : G → ℂ} (hw : Law W)
    (bound : ∀ g : G, 1 ≤ g → g ≤ a → (W 1).re - (W g).re ≤ c) :
    Monotone (time a) ∧ time a a = 1 ∧
    (∀ x y, time a (x*y) = time a x + time a y) ∧
    ∃ (d : ℕ) (V : QuantumWeb G d), (∀ x, (V.act x).trace = W x) ∧
      (∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧ ∀ g : G, |time a g| < δ → loss (V.act g) < ε) ∧
      (∀ x y, time a x = time a y → V.act x = V.act y) ∧
      (∀ x y, V.act (x*y) = V.act (y*x)) := by
  obtain ⟨d,V,hv⟩ := (one_law_iff_quantum W).mp hw
  have b : ∀ g, 1 ≤ g → g ≤ a → loss (V.act g) ≤ c := by
    intro g hg ha
    have bb := bound g hg ha
    rw [← hv,← hv,map_one] at bb
    simpa [loss] using bb
  refine ⟨time_mono h,time_unit h,time_mul h,d,V,hv,continuous_loss V echo h b hc,
    same_action V echo h b hc,?_⟩
  intro x y
  apply same_action V echo h b hc
  rw [time_mul h,time_mul h,add_comm]

end Descent

end

#print axioms exponents
#print axioms cut_nonempty
#print axioms repeat_le
#print axioms repeat_lt
#print axioms upper
#print axioms bounded
#print axioms lower_time
#print axioms upper_time
#print axioms time_mono
#print axioms move_across
#print axioms sort_power
#print axioms sorted_bounds
#print axioms sum_error
#print axioms time_mul
#print axioms time_unit
#print axioms time_one
#print axioms time_pow
#print axioms time_inv
#print axioms scale_strict
#print axioms unique_time
#print axioms trace_square
#print axioms expand_loss
#print axioms dist_loss
#print axioms positive_loss
#print axioms invisible
#print axioms doubling
#print axioms unitaries
#print axioms reverse_loss
#print axioms amplify
#print axioms continuous_loss
#print axioms same_action
#print axioms ordered_law
end Record296
