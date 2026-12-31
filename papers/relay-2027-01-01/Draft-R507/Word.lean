import InsideKernel.Law
import Mathlib.LinearAlgebra.Trace

open InsideKernel.Reconstruction Matrix
open scoped ComplexOrder

namespace Word507

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ} {d : ℕ}

def gap (W : M → ℂ) (x y : M) : ℂ :=
  W (star x * x) - W (star x * y) - (W (star y * x) - W (star y * y))

def seed (W : M → ℂ) (p : M) : Prop :=
  W p = 1 ∧ gap W (star p) p = 0 ∧ gap W (p * p) p = 0

variable (Q : QuantumWeb M d) (h : ∀ x, (Q.act x).trace = W x)

include h

theorem faithful (x y : M) : gap W x y = 0 ↔ Q.act x = Q.act y := by
  have e : gap W x y =
      ((Q.act x - Q.act y)ᴴ * (Q.act x - Q.act y)).trace := by
    simp only [gap, ← h, map_mul, Q.echo, conjTranspose_sub, sub_mul, mul_sub, trace_sub]
    abel
  rw [e, trace_conjTranspose_mul_self_eq_zero_iff, sub_eq_zero]

theorem reversible (g : M) : gap W (star g * g) 1 = 0 ↔
    (Q.act g)ᴴ * Q.act g = 1 ∧ Q.act g * (Q.act g)ᴴ = 1 := by
  rw [faithful Q h, map_mul, Q.echo, map_one]
  exact ⟨fun e => ⟨e, (Matrix.mul_eq_one_comm_of_equiv (Equiv.refl _)).mp e⟩, And.left⟩

theorem sized : W 1 = d := by
  rw [← h, map_one, trace_one, Fintype.card_fin]

omit h in
theorem count (P : Matrix (Fin d) (Fin d) ℂ) (e : P * P = P) :
    P.trace = (P.rank : ℂ) := by
  let b := Pi.basisFun ℂ (Fin d)
  have proj : IsIdempotentElem (Matrix.toLin b b P) := by
    change Matrix.toLin b b P ∘ₗ Matrix.toLin b b P = Matrix.toLin b b P
    rw [← Matrix.toLin_mul, e]
  rw [Matrix.rank_eq_finrank_range_toLin P b b, ← ((LinearMap.isProj_range_iff_isIdempotentElem _).mpr proj).trace, trace_toLin_eq]

theorem identify (p : M) : seed W p ↔
    (Q.act p)ᴴ = Q.act p ∧ Q.act p * Q.act p = Q.act p ∧ (Q.act p).rank = 1 := by
  rw [seed, ← h, faithful Q h, faithful Q h, Q.echo, map_mul]
  constructor
  · rintro ⟨t,a,b⟩
    rw [count _ b] at t
    exact ⟨a,b,by exact_mod_cast t⟩
  · rintro ⟨a,b,r⟩
    exact ⟨by rw [count _ b, r, Nat.cast_one],a,b⟩

theorem arrived (x : M) : W (star x * x) = 0 ↔ Q.act x = 0 := by
  rw [← h, map_mul, Q.echo, trace_conjTranspose_mul_self_eq_zero_iff]

theorem disjoint (x y : M) : W ((x * star x) * (y * star y)) = 0 ↔
    (Q.act x)ᴴ * Q.act y = 0 := by
  rw [← h, map_mul, map_mul, map_mul, Q.echo, Q.echo, ← mul_assoc, trace_mul_cycle]
  rw [← trace_conjTranspose_mul_self_eq_zero_iff (A := (Q.act x)ᴴ * Q.act y)]
  simp only [conjTranspose_mul, conjTranspose_conjTranspose, mul_assoc]

theorem phase (x y z : M) : W ((x * star x) * (y * star y) * (z * star z)) =
    ((Q.act x * (Q.act x)ᴴ) * (Q.act y * (Q.act y)ᴴ) * (Q.act z * (Q.act z)ᴴ)).trace := by
  simp only [← h, map_mul, Q.echo]

omit h in
theorem lawToRecords (law : Law W) : ∃ (n : ℕ) (A : QuantumWeb M n),
    W 1 = n ∧ (∀ g, (A.act g).trace = W g) ∧
    (∀ p, seed W p ↔ (A.act p)ᴴ = A.act p ∧ A.act p * A.act p = A.act p ∧
        (A.act p).rank = 1) ∧
    (∀ x y, W ((x * star x) * (y * star y)) = 0 ↔ (A.act x)ᴴ * A.act y = 0) := by
  obtain ⟨n,A,e⟩ := (one_law_iff_quantum W).mp law
  exact ⟨n,A,sized A e,e,identify A e,disjoint A e⟩

omit h

variable {K V : Type*} [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

def grow (step : Submodule K V → Submodule K V) (S : Submodule K V) : ℕ → Submodule K V
  | 0 => S
  | n+1 => step (grow step S n)

variable (step : Submodule K V → Submodule K V) (S : Submodule K V)

omit [FiniteDimensional K V] in
theorem terminal {k : ℕ} (stable : grow step S k = grow step S (k+1)) (n : ℕ) :
    grow step S (k+n) = grow step S k := by
  induction n with
  | zero => rfl
  | succ n ih => rw [← Nat.add_assoc, grow, ih]; exact stable.symm

theorem firstEscape (inc : ∀ T, T ≤ step T) (initial : S ≠ ⊥)
    (B : Submodule K V) {t : ℕ}
    (before : ∀ k < t, grow step S k ≤ B) (escape : ¬ grow step S t ≤ B) :
    t ≤ Module.finrank K B := by
  have growth (k : ℕ) (hk : k < t) : grow step S k < grow step S (k+1) := by
    refine lt_of_le_of_ne (inc _) ?_
    intro e
    apply escape
    have eq := terminal step S e (t-k)
    rw [Nat.add_sub_of_le hk.le] at eq
    rw [eq]
    exact before k hk
  have ranks (k : ℕ) (hk : k ≤ t) : k+1 ≤ Module.finrank K (grow step S k) := by
    induction k with
    | zero =>
      have p := Submodule.finrank_lt_finrank_of_lt (bot_lt_iff_ne_bot.mpr initial)
      simp only [finrank_bot] at p
      exact p
    | succ k ih =>
      have p := Submodule.finrank_lt_finrank_of_lt (growth k hk)
      exact Nat.succ_le_of_lt (lt_of_le_of_lt (ih (by omega)) p)
  cases t with
  | zero => exact Nat.zero_le _
  | succ t => exact le_trans (ranks t (by omega)) (Submodule.finrank_mono (before t (by omega)))

theorem splitSize (a b : ℕ) (ha : 1 ≤ a) (hb : 1 ≤ b) :
    a*(a+1) + b*(b+1) ≤ (a+b)*(a+b-1) + 2 := by
  have small := Nat.mul_le_mul_left (a-1) hb
  have h := Nat.sub_add_cancel ha
  have e := Nat.sub_add_cancel (show 1 ≤ a+b by omega)
  have u : (a-1)*b + b = a*b := by rw [← Nat.succ_mul, Nat.succ_eq_add_one, h]
  have v : (a+b)*(a+b-1) + (a+b) = (a+b)*(a+b) := by rw [← Nat.mul_succ, Nat.succ_eq_add_one, e]
  nlinarith

theorem boundedCrossing (inc : ∀ T, T ≤ step T) (initial : S ≠ ⊥)
    (B : Submodule K V) {t a b : ℕ} (ha : 1 ≤ a) (hb : 1 ≤ b)
    (size : 2 * Module.finrank K B ≤ a*(a+1)+b*(b+1))
    (before : ∀ k < t, grow step S k ≤ B) (escape : ¬ grow step S t ≤ B) :
    t ≤ (a+b)*(a+b-1)/2 + 1 := by
  have le := firstEscape step S inc initial B before escape
  have split := splitSize a b ha hb
  omega

theorem signedCycle (u v r c : ℝ) (size : u^2 + v^2 = r)
    (mean : c ≠ 0) : r * c^2 - (c*u)^2 > 0 ↔ v ≠ 0 := by
  rw [← size, show (u^2 + v^2)*c^2 - (c*u)^2 = (c*v)^2 by ring]
  exact ⟨fun h h0 => by simp [h0] at h, fun h => sq_pos_of_ne_zero (mul_ne_zero mean h)⟩

theorem orientation (q : ℝ) (z : ℂ) (w : z.im ≠ 0)
    (eqn : (1-(q:ℂ))*z + (q:ℂ)*star z = z) : q = 0 := by
  have e := congrArg Complex.im eqn
  simp [Complex.mul_im] at e
  apply (mul_eq_zero.mp (show q*z.im = 0 by linarith)).resolve_right w

inductive Probe (α : Type*) where
  | leaf : α → Probe α
  | pair : Probe α → Probe α → Probe α

def products (xs ys : List M) : List M :=
  xs.flatMap (fun x => ys.map (fun y => x * y))

def words : Probe M → List M
  | .leaf x => [x * star x]
  | .pair s t => products (words s) (words t) ++ products (words t) (words s)

def summed (Q : QuantumWeb M d) (xs : List M) : Matrix (Fin d) (Fin d) ℂ :=
  (xs.map Q.act).sum

def table (Q : QuantumWeb M d) : Probe M → Matrix (Fin d) (Fin d) ℂ
  | .leaf x => Q.act x * (Q.act x)ᴴ
  | .pair s t => table Q s * table Q t + table Q t * table Q s

def compare (W : M → ℂ) (s t : Probe M) : ℂ :=
  ((products (words s) (words t)).map W).sum

theorem appending (xs ys : List M) : summed Q (xs ++ ys) = summed Q xs + summed Q ys := by
  simp [summed]

theorem multiplying (xs ys : List M) : summed Q (products xs ys) = summed Q xs * summed Q ys := by
  induction xs with
  | nil => simp [summed, products]
  | cons x xs ih =>
    have aux : summed Q (ys.map (fun y => x * y)) = Q.act x * summed Q ys := by
      clear ih
      induction ys with
      | nil => simp [summed]
      | cons y ys hys =>
        simp only [summed, List.map_cons, List.sum_cons, map_mul, mul_add] at hys ⊢
        rw [hys]
    rw [show products (x :: xs) ys = ys.map (fun y => x*y) ++ products xs ys by rfl,
      appending, aux, ih]
    simp [summed, add_mul]

theorem allWords (s : Probe M) : summed Q (words s) = table Q s := by
  induction s with
  | leaf x => simp [summed, words, table, Q.echo]
  | pair s t hs ht => rw [words, appending, multiplying, multiplying, hs, ht, table]

include h in
theorem totals (xs : List M) : (xs.map W).sum = (summed Q xs).trace := by
  induction xs with
  | nil => simp [summed]
  | cons x xs ih =>
    simp only [summed, List.map_cons, List.sum_cons, trace_add, h] at *
    rw [ih]

include h in
theorem allComparisons (s t : Probe M) : compare W s t = (table Q s * table Q t).trace := by
  rw [compare, totals Q h, multiplying, allWords, allWords]

theorem lawToMixed (law : Law W) : ∃ (n : ℕ) (A : QuantumWeb M n),
    W 1 = n ∧ (∀ g, (A.act g).trace = W g) ∧
    (∀ g, W (star g * g) = 0 ↔ A.act g = 0) ∧
    (∀ s t, compare W s t = (table A s * table A t).trace) := by
  obtain ⟨n,A,e⟩ := (one_law_iff_quantum W).mp law
  exact ⟨n,A,sized A e,e,arrived A e,allComparisons A e⟩

theorem fixedParts {E : Type*} [AddCommGroup E] (T : E →+ E)
    (pos : E → Prop) (mass : E → ℝ) (x a b : E)
    (positive : ∀ y, pos y → pos (T y)) (tp : ∀ y, mass (T y) = mass y)
    (fix : T x = x) (pa : pos a) (pb : pos b) (split : a-b=x)
    (unique : ∀ u v, pos u → pos v → u-v=x → mass u+mass v=mass a+mass b → u=a ∧ v=b) :
    T a = a ∧ T b = b := by
  apply unique _ _ (positive a pa) (positive b pb)
  · rw [← map_sub, split, fix]
  · rw [tp, tp]

theorem projectPositive {E : Type*} [Zero E] (P neg : E → E)
    (pos : E → Prop) (ip : E → E → ℝ)
    (orth : ∀ x y, P y = y → ip x y = ip (P x) y)
    (closed : ∀ x, P (neg (P x)) = neg (P x))
    (part : ∀ z, ip z (neg z) = -ip (neg z) (neg z))
    (nonneg : ∀ z, pos (neg z))
    (dual : ∀ z w, pos z → pos w → 0 ≤ ip z w)
    (definite : ∀ z, ip z z ≤ 0 → z = 0)
    (test : ∀ z, neg z = 0 → pos z) (x : E) (hx : pos x) : pos (P x) := by
  have h0 := dual x _ hx (nonneg (P x))
  rw [orth _ _ (closed x), part] at h0
  exact test _ (definite _ (neg_nonneg.mp h0))

theorem swapWitness (p q r err : ℝ) (sum : err = p + q - 2*r)
    (a b c δ : ℝ) (hp : |p-a| ≤ δ) (hq : |q-b| ≤ δ) (hr : |r-c| ≤ δ) :
    |err - (a+b-2*c)| ≤ 4*δ := by
  rw [abs_le] at hp hq hr ⊢
  constructor <;> linarith

theorem missingSign (a b c ε : ℝ) (coordinate : c ≤ ε) (plus : a+b+c ≤ ε)
    (valid : 0 ≤ a*(1/2)^2+b*(1/2)+c) : a-b+c ≤ 9*ε := by
  linarith

theorem correction (m d ε b : ℝ) (hm : 1 < m) (hb : 0 ≤ b) (cost : b ≤ 10*d*ε) :
    (m+1)*b/(m-1+b) ≤ 10*(m+1)*d*ε/(m-1+10*d*ε) := by
  rw [div_le_div_iff₀ (by linarith) (by linarith)]
  have h0 : 0 ≤ (m+1)*(m-1)*(10*d*ε-b) := by
    exact mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
  linarith

theorem occupied {n r : ℕ} (P : Matrix (Fin n) (Fin n) ℂ)
    (X : Fin r → Matrix (Fin n) (Fin n) ℂ) (c : Fin r → ℂ)
    (idem : P*P=P) (support : ∀ i, X i * P = X i)
    (span : ∃ b : Fin r → ℂ, P = ∑ i, b i • X i)
    (solve : ∀ i, ∑ j, (X i * X j).trace * c j = (X i).trace) :
    ∑ j, (X j).trace * c j = (P.rank : ℂ) := by
  obtain ⟨b, hb⟩ := span
  rw [← count P idem]
  calc
    _ = ∑ j, (X j * P).trace * c j := by simp only [support]
    _ = ∑ j, ∑ i, b i * ((X i * X j).trace * c j) := by
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [trace_mul_comm, hb, Finset.sum_mul, trace_sum, Finset.sum_mul]
      simp only [smul_mul_assoc, trace_smul, smul_eq_mul, mul_assoc]
    _ = P.trace := by
      rw [Finset.sum_comm, hb, trace_sum]
      simp only [← Finset.mul_sum, solve, trace_smul, smul_eq_mul]

end Word507

#print axioms Word507.faithful
#print axioms Word507.reversible
#print axioms Word507.sized
#print axioms Word507.count
#print axioms Word507.identify
#print axioms Word507.arrived
#print axioms Word507.disjoint
#print axioms Word507.phase
#print axioms Word507.lawToRecords
#print axioms Word507.terminal
#print axioms Word507.firstEscape
#print axioms Word507.splitSize
#print axioms Word507.boundedCrossing
#print axioms Word507.signedCycle
#print axioms Word507.orientation
#print axioms Word507.appending
#print axioms Word507.multiplying
#print axioms Word507.allWords
#print axioms Word507.totals
#print axioms Word507.allComparisons
#print axioms Word507.lawToMixed
#print axioms Word507.fixedParts
#print axioms Word507.projectPositive
#print axioms Word507.swapWitness
#print axioms Word507.missingSign
#print axioms Word507.correction
#print axioms Word507.occupied
