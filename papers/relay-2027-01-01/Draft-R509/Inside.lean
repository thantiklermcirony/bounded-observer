import InsideKernel.Law
import Mathlib.LinearAlgebra.Trace
open Module

namespace Inside509

variable {V W : Type*} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
variable {ι : Type*} (b : Basis ι ℝ V) (e : V ≃ₗ[ℝ] W)
variable (g : V →ₗ[ℝ] V →ₗ[ℝ] ℝ) (h : W →ₗ[ℝ] W →ₗ[ℝ] ℝ)

theorem pairExtend (pair : ∀ i j, g (b i) (b j) = h (e (b i)) (e (b j))) (x y : V) :
    g x y = h (e x) (e y) := by
  have eq : g = (LinearMap.llcomp ℝ V W ℝ).flip e.toLinearMap ∘ₗ (h ∘ₗ e.toLinearMap) := by
    apply b.ext
    intro i
    apply b.ext
    exact pair i
  rw [eq]
  rfl

theorem readExtend (t : V →ₗ[ℝ] ℝ) (u : W →ₗ[ℝ] ℝ)
    (read : ∀ i, t (b i) = u (e (b i))) (x : V) : t x = u (e x) := by
  have eq : t = u.comp e.toLinearMap := b.ext fun i => read i
  rw [eq]
  rfl

theorem branchExtend (A : V →ₗ[ℝ] V →ₗ[ℝ] V) (B : W →ₗ[ℝ] W →ₗ[ℝ] W)
    (pair : ∀ i j, g (b i) (b j) = h (e (b i)) (e (b j)))
    (separate : ∀ x y : W, (∀ z, h x z = h y z) → x = y)
    (three : ∀ i j k, g (A (b i) (b j)) (b k) = h (B (e (b i)) (e (b j))) (e (b k)))
    (x y : V) : e (A x y) = B (e x) (e y) := by
  have basis (i j : ι) : e (A (b i) (b j)) = B (e (b i)) (e (b j)) := by
    apply separate
    have eq : (h (e (A (b i) (b j)))).comp e.toLinearMap =
        (h (B (e (b i)) (e (b j)))).comp e.toLinearMap := by
      apply b.ext
      intro k
      exact (pairExtend b e g h pair _ _).symm.trans (three i j k)
    intro z
    obtain ⟨v, rfl⟩ := e.surjective z
    exact DFunLike.congr_fun eq v
  have eq : (LinearMap.llcomp ℝ V V W e.toLinearMap) ∘ₗ A =
      (LinearMap.llcomp ℝ V W W).flip e.toLinearMap ∘ₗ (B ∘ₗ e.toLinearMap) := by
    apply b.ext
    intro i
    apply b.ext
    exact basis i
  exact DFunLike.congr_fun (DFunLike.congr_fun eq x) y

inductive Record (ι γ : Type*) where
  | start : ι → Record ι γ
  | join : γ → Record ι γ → Record ι γ → Record ι γ

variable {γ : Type*}

def readTree (v : ι → V) (A : γ → V →ₗ[ℝ] V →ₗ[ℝ] V) : Record ι γ → V
  | .start i => v i
  | .join c s u => A c (readTree v A s) (readTree v A u)

theorem treeTest (A : γ → V →ₗ[ℝ] V →ₗ[ℝ] V) (B : γ → W →ₗ[ℝ] W →ₗ[ℝ] W)
    (t : V →ₗ[ℝ] ℝ) (u : W →ₗ[ℝ] ℝ) (read : ∀ i, t (b i) = u (e (b i)))
    (pair : ∀ i j, g (b i) (b j) = h (e (b i)) (e (b j)))
    (separate : ∀ x y : W, (∀ z, h x z = h y z) → x = y)
    (three : ∀ c i j k, g (A c (b i) (b j)) (b k) = h (B c (e (b i)) (e (b j))) (e (b k)))
    (s : Record ι γ) : t (readTree b A s) = u (readTree (fun i => e (b i)) B s) := by
  have key : e (readTree b A s) = readTree (fun i => e (b i)) B s := by
    induction s with
    | start i => rfl
    | join c s v hs hv =>
      rw [readTree, readTree, branchExtend b e g h (A c) (B c) pair separate (three c), hs, hv]
  rw [readExtend b e t u read, key]

theorem observable (hpos : ∀ x : W, h x x = 0 → x = 0) (x y : W)
    (agree : ∀ z, h x z = h y z) : x = y := by
  apply sub_eq_zero.mp
  apply hpos
  rw [map_sub h x y, LinearMap.sub_apply, agree, sub_self]

theorem certifyBasis [Fintype ι] [Nonempty ι] [FiniteDimensional ℝ V] (v : ι → V)
    (cap : finrank ℝ V ≤ Fintype.card ι)
    (detect : ∀ c : ι → ℝ, (∀ j, ∑ i, c i * g (v i) (v j) = 0) → ∀ i, c i = 0) :
    ∃ b : Basis ι ℝ V, ∀ i, b i = v i := by
  have indep : LinearIndependent ℝ v := by
    rw [Fintype.linearIndependent_iff]
    intro c hc
    apply detect
    intro j
    have e0 := congrArg (fun x => g x (v j)) hc
    simpa [map_sum, LinearMap.sum_apply] using e0
  have eq := Nat.le_antisymm indep.fintype_card_le_finrank cap
  let basis := basisOfLinearIndependentOfCardEqFinrank indep eq
  exact ⟨basis, fun i => by simp [basis]⟩

theorem coneSplit {E : Type*} [AddCommGroup E] [Module ℝ E]
    (J : E → E → E) (A B x : E) (t : E →ₗ[ℝ] ℝ)
    (extremal : ∃ a b : ℝ, A = a • x ∧ B = b • x)
    (tx : t x = 1) (sign : J x x = A-B) :
    J x x = t (J x x) • x := by
  obtain ⟨a,b,ha,hb⟩ := extremal
  rw [sign, ha, hb, ← sub_smul]
  simp [tx]

open Matrix in
theorem raySquare {m : ℕ} (X : Matrix (Fin m) (Fin m) ℂ) (c : ℝ)
    (hX : Xᴴ=X) (hc : 0 < c) (square : X * X = (c:ℂ) • X) :
    ∃ Y : Matrix (Fin m) (Fin m) ℂ, X = Yᴴ * Y := by
  let k : ℂ := (Real.sqrt c : ℂ)⁻¹
  have sk : star k = k := by simp [k]
  have ok : k*k*c = 1 := by
    have h1 : (↑(Real.sqrt c) : ℂ)*↑(Real.sqrt c) = (c:ℂ) := by
      exact_mod_cast Real.mul_self_sqrt hc.le
    rw [show k*k = (c:ℂ)⁻¹ by rw [← h1]; exact (mul_inv _ _).symm]
    exact inv_mul_cancel₀ (by exact_mod_cast hc.ne')
  refine ⟨k • X, ?_⟩
  rw [conjTranspose_smul, sk, hX, smul_mul_assoc, mul_smul_comm, square,
    smul_smul, smul_smul, ok, one_smul]

open Matrix in
theorem plane {m : ℕ} (P Q : Matrix (Fin m) (Fin m) ℂ)
    (hp : P * P = P) (hq : Q * Q = Q) :
    P + Q - (P*Q+Q*P) = (P-Q)*(P-Q) := by
  rw [sub_mul, mul_sub, mul_sub, hp, hq]
  abel

theorem escape (p b : ℕ → ℝ) (a : 0 < b 0)
    (purity : ∀ i, 0 ≤ p i ∧ p i ≤ 1)
    (iter : ∀ i, (1-p i)*b (i+1) = b i + (b i)^2) (n : ℕ) :
    b 0 + (n:ℝ)*(b 0)^2 ≤ b n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have hn : b 0 ≤ b n := le_trans (le_add_of_nonneg_right (by positivity)) ih
    have hnext : 0 ≤ b (n+1) := by
      by_contra! neg
      have h := mul_nonpos_of_nonneg_of_nonpos (sub_nonneg.mpr (purity n).2) neg.le
      rw [iter] at h
      nlinarith
    have inc := mul_nonneg (purity n).1 hnext
    push_cast
    nlinarith [iter n, sq_le_sq' (show -b n ≤ b 0 by linarith) hn]

theorem positiveLimit (p b : ℕ → ℝ) (bounded : ∀ i, b i ≤ 1)
    (purity : ∀ i, 0 ≤ p i ∧ p i ≤ 1)
    (iter : ∀ i, (1-p i)*b (i+1) = b i + (b i)^2) :
    b 0 ≤ 0 := by
  by_contra! a
  obtain ⟨n,hn⟩ := exists_nat_gt (1 / (b 0)^2)
  have nh := (div_lt_iff₀ (sq_pos_of_pos a)).mp hn
  linarith [escape p b a purity iter n, bounded n]

theorem ratio (a L r s t : ℝ) (ha : 0 < a) (low : a ≤ L)
    (ht : t < 1) (hr : 0 ≤ r) (bound : r ≤ t)
    (step : (1+L)*s = r*(1+L*r)) : s ≤ r*((1+a*t)/(1+a)) := by
  rw [← mul_div_assoc, le_div_iff₀ (by linarith)]
  apply le_of_mul_le_mul_left _ (show 0 < 1+L by linarith)
  have key : (1+L*r)*(1+a) ≤ (1+a*t)*(1+L) := by
    nlinarith [mul_nonneg (show 0 ≤ L-a by linarith) (show 0 ≤ 1-t by linarith),
      mul_nonneg (show 0 ≤ L*(t-r) by exact mul_nonneg (by linarith) (by linarith))
        (show 0 ≤ 1+a by linarith)]
  rw [← mul_assoc, step]
  nlinarith [mul_le_mul_of_nonneg_left key hr]

theorem sharpen (a : ℝ) (L r : ℕ → ℝ) (ha : 0 < a) (low : ∀ i, a ≤ L i)
    (gap : r 0 < 1) (hr : ∀ i, 0 ≤ r i)
    (step : ∀ i, (1+L i)*r (i+1) = r i*(1+L i*r i)) (n : ℕ) :
    r n ≤ r 0 * ((1+a*r 0)/(1+a))^n := by
  have q1 : (1+a*r 0)/(1+a) ≤ 1 := (div_le_iff₀ (by linarith)).mpr (by nlinarith)
  have q0 : 0 ≤ (1+a*r 0)/(1+a) := by have := hr 0; positivity
  induction n with
  | zero => simp
  | succ n ih =>
    have h := mul_le_of_le_one_right (hr 0) (pow_le_one₀ q0 q1 (n:=n))
    rw [pow_succ, ← mul_assoc]
    exact (ratio a _ _ _ _ ha (low n) gap (hr n) (ih.trans h) (step n)).trans
      (mul_le_mul_of_nonneg_right ih q0)

theorem rayApproach (a : ℝ) (L r : ℕ → ℝ) (ha : 0 < a) (low : ∀ i, a ≤ L i)
    (gap : r 0 < 1) (hr : ∀ i, 0 ≤ r i)
    (step : ∀ i, (1+L i)*r (i+1) = r i*(1+L i*r i)) :
    Filter.Tendsto r Filter.atTop (nhds 0) := by
  have q1 : (1+a*r 0)/(1+a) < 1 := (div_lt_iff₀ (by linarith)).mpr (by nlinarith)
  have q0 : 0 ≤ (1+a*r 0)/(1+a) := by have := hr 0; positivity
  have lim := (tendsto_pow_atTop_nhds_zero_of_lt_one q0 q1).const_mul (r 0)
  rw [mul_zero] at lim
  exact squeeze_zero hr (sharpen a L r ha low gap hr step) lim

open InsideKernel.Reconstruction Matrix in
theorem matrixLaw (m : ℕ) :
    Law (fun X : Matrix (Fin m) (Fin m) ℂ => X.trace) := by
  refine (one_law_iff_quantum _).mpr ⟨m, ⟨MonoidHom.id _, fun _ => rfl⟩, fun _ => rfl⟩

open InsideKernel.Reconstruction Matrix in
theorem recordLaw {m : ℕ} {M : Type*} [Monoid M] [StarMul M]
    (A : M →* Matrix (Fin m) (Fin m) ℂ)
    (echo : ∀ w, A (star w) = (A w)ᴴ) :
    Law (fun w => (A w).trace) ∧ (A 1).trace = (m : ℂ) := by
  constructor
  · exact (one_law_iff_quantum _).mpr ⟨m, ⟨A,echo⟩,fun _ => rfl⟩
  · rw [map_one, trace_one, Fintype.card_fin]

theorem transition (A : V →ₗ[ℝ] V) (B : W →ₗ[ℝ] W)
    (pair : ∀ i j, g (b i) (b j) = h (e (b i)) (e (b j)))
    (separate : ∀ x y : W, (∀ z, h x z = h y z) → x = y)
    (intervene : ∀ i j, g (A (b i)) (b j) = h (B (e (b i))) (e (b j)))
    (x : V) : e (A x) = B (e x) := by
  have eq : e.toLinearMap.comp A = B.comp e.toLinearMap := by
    apply b.ext
    intro i
    apply separate
    have obs : (h (e (A (b i)))).comp e.toLinearMap =
        (h (B (e (b i)))).comp e.toLinearMap := by
      apply b.ext
      intro j
      exact (pairExtend b e g h pair _ _).symm.trans (intervene i j)
    intro z
    obtain ⟨v, rfl⟩ := e.surjective z
    exact DFunLike.congr_fun obs v
  exact DFunLike.congr_fun eq x

theorem twoPlanes (p q : ℝ) (hp : p ≤ 1) (hq : q ≤ 1) :
    (p+q)/4 = 1/2 ↔ p = 1 ∧ q = 1 := by
  constructor
  · intro eq
    constructor <;> linarith
  · rintro ⟨rfl,rfl⟩
    norm_num

theorem qubitLimit (u v c : ℝ) (hu : u ≤ 1) (hv : v ≤ 1) :
    4*(u+v+2*c) ≤ (3+c)^2 := by
  nlinarith [sq_nonneg (1-c)]

theorem qubitScale (a b z : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) (hz : -1 ≤ z) :
    0 ≤ 2*(a+b)/(3+z) := by
  exact div_nonneg (by linarith) (by linarith)

theorem symmetryPenalty {n : ℕ} (x a : Fin n → ℝ) (tr : ∑ i, x i = 0) :
    (∑ i, a i*(x i)^2/2) +
      (∑ i, ∑ j, (a i+a j)*x i*x j/4) = ∑ i, a i*(x i)^2/2 := by
  have e0 : ∀ i j, (a i+a j)*x i*x j/4 =
      a i*x i/4*x j + x i*(a j*x j/4) := by intros; ring
  simp only [e0, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul, tr, mul_zero, zero_mul,
    Finset.sum_const_zero, add_zero]

theorem scoreBound (b xy yy q t : ℝ) (hb : b ≤ (1-t)/2)
    (hx : 0 ≤ xy) (hy : 0 ≤ yy) (hq : 0 ≤ q) (ht : 0 ≤ t) :
    b - (xy+yy)/2 - q/2 ≤ 1/2 ∧
    (b - (xy+yy)/2 - q/2 = 1/2 → t = 0 ∧ q = 0) := by
  refine ⟨by linarith, ?_⟩
  intro eq
  constructor <;> linarith

theorem forkGap (s t r : ℝ) (norm : r+3*s=1) :
    (2*s*(1-s)+r^2*t+r*s*t) -
    (2*s*(1-s)+r^2*t/2+r*s*(2-t)/2) = r*(t-2*s)/2 := by
  linear_combination r*t/2 * norm

theorem fromSigns (s t r p q : ℝ) (norm : r+3*s=1)
    (same : p=2*s-3*s^2) (tilt : q=p+r^2*t/2) :
    1-3*p=r^2 ∧ q-p-(1-3*p)*s=r^2*(t-2*s)/2 := by
  have u : 1-3*p=r^2 := by rw [same, show r=1-3*s by linarith]; ring
  exact ⟨u, by rw [u, tilt]; ring⟩

theorem threshold (r t s : ℝ) (hr : 0 < r) :
    0 < r*(t-2*s)/2 ↔ 3*s < 3*t/2 := by
  rw [div_pos_iff_of_pos_right (show (0:ℝ)<2 by norm_num), mul_pos_iff_of_pos_left hr]
  constructor <;> intro h <;> linarith

theorem cubic (a b : ℝ) (norm : 2*a+b=1) :
    (2*a^3+b^3)-(2*a^2+b^2)+2/9 = 2*(b-a)^3/9 := by
  rw [show b=1-2*a by linarith]
  ring

theorem feedback (z w : ℝ) (step : w*(1+(1-z)^2/2+z^2)=z+z^2) :
    (w-z)*(1+(1-z)^2/2+z^2) = z*(1-z)*(3*z-1)/2 := by
  linear_combination step

theorem improveNoise (s : ℝ) (hs : 0 < s) (lo : s < 1/3) :
    0 < (s+s^2)/(2-4*s+6*s^2) ∧ (s+s^2)/(2-4*s+6*s^2) < s := by
  have pos : 0 < 2-4*s+6*s^2 := by nlinarith [sq_nonneg (3*s-1)]
  refine ⟨by positivity, (div_lt_iff₀ pos).mpr ?_⟩
  have h := mul_pos hs (mul_pos (show 0<1-2*s by linarith) (show 0<1-3*s by linarith))
  linarith

end Inside509

#print axioms Inside509.pairExtend
#print axioms Inside509.readExtend
#print axioms Inside509.branchExtend
#print axioms Inside509.treeTest
#print axioms Inside509.observable
#print axioms Inside509.certifyBasis
#print axioms Inside509.coneSplit
#print axioms Inside509.raySquare
#print axioms Inside509.plane
#print axioms Inside509.escape
#print axioms Inside509.positiveLimit
#print axioms Inside509.ratio
#print axioms Inside509.sharpen
#print axioms Inside509.rayApproach
#print axioms Inside509.matrixLaw
#print axioms Inside509.recordLaw
#print axioms Inside509.transition
#print axioms Inside509.twoPlanes
#print axioms Inside509.qubitLimit
#print axioms Inside509.qubitScale
#print axioms Inside509.symmetryPenalty
#print axioms Inside509.scoreBound
#print axioms Inside509.forkGap
#print axioms Inside509.fromSigns
#print axioms Inside509.threshold
#print axioms Inside509.cubic
#print axioms Inside509.feedback
#print axioms Inside509.improveNoise
