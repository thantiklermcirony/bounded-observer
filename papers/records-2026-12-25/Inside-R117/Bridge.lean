import Mathlib.Data.Fintype.Card
import Mathlib.Tactic.Choose
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Polynomial.Derivative
import Mathlib.Algebra.Polynomial.Degree.TrailingDegree
import Mathlib.Algebra.Polynomial.Degree.Domain
import Mathlib.RingTheory.Coprime.Lemmas
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

/- R117. Energy ledgers on one lattice. Coefficients are exact real numbers. -/
namespace BO117
open Polynomial

theorem chain {A B : ℝ[X]} (R : ℕ → ℝ[X]) (n : ℕ)
    (h : ∀ j < n, R j * A = R (j+1) * B) :
    R 0 * A ^ n = R n * B ^ n := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ, pow_succ, ← mul_assoc, ih (fun j hj => h j (by omega))]
    calc
      _ = R n * A * B^n := by ring
      _ = _ := by rw [h n (by omega)]; ring

theorem forced_power {A B R S : ℝ[X]} {n : ℕ}
    (h : R * A^n = S * B^n) (cop : IsCoprime B A) :
    B^n ∣ R := by
  have hh : IsCoprime (B^n) (A^n) := cop.pow
  apply hh.dvd_of_dvd_mul_right
  exact ⟨S, by rw [h,mul_comm]⟩

noncomputable def width (p : ℝ[X]) : ℕ := p.natDegree - p.natTrailingDegree

theorem width_mul {p q : ℝ[X]} (hp : p ≠ 0) (hq : q ≠ 0) :
    width (p*q) = width p + width q := by
  unfold width
  rw [natDegree_mul hp hq, natTrailingDegree_mul hp hq]
  have := natTrailingDegree_le_natDegree p
  have := natTrailingDegree_le_natDegree q
  omega

theorem width_pow {p : ℝ[X]} (hp : p ≠ 0) (n : ℕ) :
    width (p^n) = n * width p := by
  induction n with
  | zero => simp [width]
  | succ n ih =>
    rw [pow_succ, width_mul (pow_ne_zero _ hp) hp, ih, Nat.succ_mul]

theorem needed_span {p B : ℝ[X]} {n : ℕ}
    (hb : B ≠ 0) (hp : p ≠ 0) (hd : B^n ∣ p) :
    n * width B ≤ width p := by
  obtain ⟨q,rfl⟩ := hd
  have hq : q ≠ 0 := fun e => hp (by rw [e,mul_zero])
  rw [width_mul (pow_ne_zero _ hb) hq,width_pow hb]
  exact Nat.le_add_right _ _

noncomputable def kill (k : ℕ) (p : ℝ[X]) : ℝ[X] :=
  X * derivative p - C (k:ℝ) * p

theorem kill_coeff (k j : ℕ) (p : ℝ[X]) :
    (kill k p).coeff j = p.coeff j * ((j:ℝ) - (k:ℝ)) := by
  cases j with
  | zero => simp [kill]; ring
  | succ j =>
    rw [kill, coeff_sub, coeff_X_mul, coeff_derivative, coeff_C_mul]
    push_cast
    ring

theorem kill_div {p B : ℝ[X]} {n : ℕ} (d : B^(n+1) ∣ p) (k : ℕ) :
    B^n ∣ kill k p := by
  obtain ⟨q,rfl⟩ := d
  rw [kill, derivative_mul, derivative_pow, Nat.add_sub_cancel, pow_succ]
  refine ⟨X*(C ((n+1:ℕ):ℝ)*derivative B*q + B*derivative q) - C (k:ℝ)*B*q, ?_⟩
  ring

theorem kill_subset (p : ℝ[X]) (k : ℕ) :
    (kill k p).support ⊆ p.support.erase k := by
  intro j hj
  rw [mem_support_iff,kill_coeff] at hj
  rw [Finset.mem_erase,mem_support_iff]
  exact ⟨fun e => hj (by simp [e]), fun e => hj (by simp [e])⟩

theorem kill_leaves_term {p : ℝ[X]} (hp : p ≠ 0)
    (hw : 0 < width p) : kill p.natDegree p ≠ 0 := by
  have hn : p.natTrailingDegree ≠ p.natDegree := by unfold width at hw; omega
  have hc := mem_support_iff.mp (natTrailingDegree_mem_support_of_ne_zero hp)
  have hs : (p.natTrailingDegree:ℝ) ≠ (p.natDegree:ℝ) := by exact_mod_cast hn
  intro he
  have hh := kill_coeff p.natDegree p.natTrailingDegree p
  rw [he, coeff_zero] at hh
  exact (mul_ne_zero hc (sub_ne_zero.mpr hs)) hh.symm

theorem sparse_power {B : ℝ[X]} (hb : B ≠ 0) (hw : 0 < width B)
    (n : ℕ) (p : ℝ[X]) (hp : p ≠ 0) (hd : B^n ∣ p) :
    n+1 ≤ p.support.card := by
  induction n generalizing p with
  | zero =>
    exact Finset.card_pos.mpr ⟨_, natDegree_mem_support_of_ne_zero hp⟩
  | succ n ih =>
    have w := needed_span hb hp hd
    have hpos : 0 < width p := lt_of_lt_of_le (Nat.mul_pos (by omega) hw) w
    have hl := ih _ (kill_leaves_term hp hpos) (kill_div hd p.natDegree)
    have hu := Finset.card_le_card (kill_subset p p.natDegree)
    rw [Finset.card_erase_of_mem (natDegree_mem_support_of_ne_zero hp)] at hu
    omega

theorem exact_repair_budget {A B : ℝ[X]} (R : ℕ → ℝ[X]) (n : ℕ)
    (cop : IsCoprime B A) (hb : B ≠ 0) (hw : 0 < width B) (hr : R 0 ≠ 0)
    (h : ∀ j < n, R j * A = R (j+1) * B) :
    n * width B ≤ width (R 0) ∧ n + 1 ≤ (R 0).support.card := by
  have hp := forced_power (chain R n h) cop
  exact ⟨needed_span hb hr hp, sparse_power hb hw n _ hr hp⟩

/- Equal splitting of the clock bins in an exact dyadic test. -/
theorem port_balance {u w a b : ℝ} (h : a ≠ b)
    (he : a*u+b*w = a*w+b*u) : u = w := by
  have hh : (a-b)*(u-w) = 0 := by nlinarith
  exact sub_eq_zero.mp ((mul_eq_zero.mp hh).resolve_left (sub_ne_zero.mpr h))

theorem positive_residues {m : ℕ} (p : ℕ → ℕ → ℝ)
    (base : p 0 0 = 1)
    (split : ∀ h < m, ∀ j < 2^h, p (h+1) j + p (h+1) (j+2^h) = p h j)
    (balance : ∀ h < m, ∀ j < 2^h, p (h+1) j = p (h+1) (j+2^h)) :
    ∀ h ≤ m, ∀ j < 2^h, 0 < p h j := by
  intro h
  induction h with
  | zero =>
    intro _ j hj
    rw [pow_zero] at hj
    have h0 : j = 0 := by omega
    rw [h0,base]
    norm_num
  | succ h ih =>
    intro hm j hj
    have hu : h < m := hm
    rw [pow_succ] at hj
    by_cases small : j < 2^h
    · linarith [split h hu j small,balance h hu j small,ih hu.le j small]
    · have b : j-2^h < 2^h := by omega
      have r := split h hu (j-2^h) b
      have q := balance h hu (j-2^h) b
      rw [Nat.sub_add_cancel (by omega)] at r q
      linarith [ih hu.le _ b]

theorem many_levels {m d : ℕ} (p : ℕ → ℕ → ℝ)
    (base : p 0 0 = 1)
    (split : ∀ h < m, ∀ j < 2^h, p (h+1) j + p (h+1) (j+2^h) = p h j)
    (balance : ∀ h < m, ∀ j < 2^h, p (h+1) j = p (h+1) (j+2^h))
    (bin : Fin d → ℕ)
    (hit : ∀ i, 0 < p m i → ∃ x, bin x = i) : 2^m ≤ d := by
  have hi (i : Fin (2^m)) : ∃ x, bin x = i.val :=
    hit i (positive_residues p base split balance m (le_refl m) i i.isLt)
  choose f hf using hi
  have inj : Function.Injective f := by
    intro a b h
    apply Fin.ext
    rw [← hf a, ← hf b,h]
  simpa using Fintype.card_le_of_injective f inj

theorem pair_deficit (x s y : ℝ) (hx : 0 ≤ x) (hx' : x ≤ 1)
    (hs : 2/3 ≤ s) (hs' : s ≤ 1) (hy : s ≤ y)
    (he : y^2 = 1 - (1-s^2)*x) :
    (1-s)*((3*x+x^2)/4) ≤ 1-y := by
  have h0 : 4*(1-s^2) ≤ (y+s)*(1+y) := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hy) (show 0 ≤ 1+y+2*s by linarith)]
  have h1 : 4*(y-s) ≤ (1-x)*(1+y) := by
    apply le_of_mul_le_mul_right _ (show 0 < y+s by linarith)
    nlinarith only [he, mul_le_mul_of_nonneg_left h0 (sub_nonneg.mpr hx')]
  have h2 : ((3+x)/4)*(1+y) ≤ 1+s := by linarith
  apply le_of_mul_le_mul_right _ (show 0 < 1+y by linarith)
  nlinarith only [he, mul_le_mul_of_nonneg_left h2
    (show 0 ≤ (1-s)*x from mul_nonneg (sub_nonneg.mpr hs') hx)]

theorem deficit_pays (x s y c : ℝ) (hx : 0 ≤ x) (hx' : x ≤ 1)
    (hs : 2/3 ≤ s) (hs' : s ≤ 1) (hy : s ≤ y)
    (he : y^2 = 1 - (1-s^2)*x)
    (hc : c ≤ (3*x+x^2)/4) :
    (1-s)*c ≤ 1-y :=
  (mul_le_mul_of_nonneg_left hc (sub_nonneg.mpr hs')).trans
    (pair_deficit x s y hx hx' hs hs' hy he)

theorem mean_floor {m : ℕ} (cost err : ℕ → ℝ) (e b : ℝ) (he : 0 ≤ e)
    (h : ∀ i < m, e*(1-cost i) ≤ err i)
    (budget : ∑ i ∈ Finset.range m, cost i ≤ b) :
    e*((m:ℝ)-b) ≤ ∑ i ∈ Finset.range m, err i := by
  have hs := Finset.sum_le_sum (s := Finset.range m)
    (fun i hi => h i (Finset.mem_range.mp hi))
  rw [← Finset.mul_sum, Finset.sum_sub_distrib,Finset.sum_const,
    Finset.card_range,nsmul_eq_mul,mul_one] at hs
  exact (mul_le_mul_of_nonneg_left (sub_le_sub_left budget _) he).trans hs


/- The projected component along the setting and the unchanged transverse norm. -/
theorem invariant (u x n c s : ℝ) (hc : c^2 - s^2 = 1) :
    (c*u + s*x)^2 - (s*u + c*x)^2 - n = u^2 - x^2 - n := by
  linear_combination (u^2-x^2)*hc

theorem positive_pair (z t : ℝ) (hz : -1 < z) (hz' : z < 1)
    (ht : -1 < t) (ht' : t < 1) : 0 < 1 + t*z := by
  nlinarith [mul_pos (sub_pos.mpr hz') (sub_pos.mpr ht'),
    mul_pos (show 0 < 1+z by linarith) (show 0 < 1+t by linarith)]

theorem bounded_update (z t : ℝ) (hz : -1 < z) (hz' : z < 1)
    (ht : -1 < t) (ht' : t < 1) :
    -1 < (z+t)/(1+t*z) ∧ (z+t)/(1+t*z) < 1 := by
  have hp := positive_pair z t hz hz' ht ht'
  constructor
  · apply (lt_div_iff₀ hp).mpr
    nlinarith [mul_pos (show 0 < 1+z by linarith) (show 0 < 1+t by linarith)]
  · apply (div_lt_iff₀ hp).mpr
    nlinarith [mul_pos (sub_pos.mpr hz') (sub_pos.mpr ht')]

theorem normalized_step (z t c u : ℝ) (hc : c ≠ 0) (hu : u ≠ 0)
    (hz : 1+t*z ≠ 0) :
    (c*t*u+c*(z*u))/(c*u+c*t*(z*u)) = (z+t)/(1+t*z) := by
  rw [show c*u+c*t*(z*u) = c*u*(1+t*z) by ring]
  field_simp
  ring

theorem polar_loop (a b : ℝ) :
    (1+(a*b)^2)^2-(a-a*b*b)^2-(b+a*b*a)^2 =
    (1+(a*b)^2)*(1-a^2)*(1-b^2) := by ring

theorem loop_readout (q t : ℝ) (h : t^2*(1+q)^2 = 4*q) :
    2*q*(2-t^2) = t^2*(1+q^2) := by
  linear_combination -h

theorem half_contrast (q : ℝ) (h : (1+q)^2 = 16*q) :
    (1:ℝ)/2 - (2*q/(1+q^2))/4 = 13/28 ∧
    (1:ℝ)/2 + (2*q/(1+q^2))/4 = 15/28 := by
  have h1 : 2*q/(1+q^2) = 1/7 := by
    apply (div_eq_iff (show (1:ℝ)+q^2 ≠ 0 by nlinarith [sq_nonneg q])).mpr
    nlinarith
  rw [h1]
  constructor <;> norm_num

/- Finite energy distributions with real shifts. The term of least energy
   is separated off. The inverse of the port table is allowed signed rows. -/
open Finset
noncomputable def blend {ι : Type} [Fintype ι] (w : ℝ) (p a : ι → ℝ)
    (f : ℝ → ℝ) (x : ℝ) : ℝ := w * f x + ∑ i, p i * f (x - a i)

theorem first_shift {ι : Type} [Fintype ι] (w : ℝ) (p a : ι → ℝ)
    (hw : w ≠ 0) (ha : ∀ i, 0 < a i) (R T : ℝ → ℝ) (D : Finset ℝ)
    (hs : ∀ x, T x ≠ 0 → x ∈ D) (b s : ℝ)
    (hp : R b ≠ 0) (low : ∀ x < b, R x = 0)
    (eq : ∀ x, blend w p a T x = R (x - s)) : b + s ∈ D := by
  classical
  have hlt : ∀ x < b+s, T x = 0 := by
    intro x hx
    by_contra ht
    let L := D.filter (fun y => T y ≠ 0)
    have hl : x ∈ L := mem_filter.mpr ⟨hs x ht, ht⟩
    have hn : L.Nonempty := ⟨x, hl⟩
    let y := L.min' hn
    have hy : y ∈ L := min'_mem L hn
    have hyx : y ≤ x := min'_le L x hl
    have hy0 := (mem_filter.mp hy).2
    have hb : ∀ i, T (y - a i) = 0 := by
      intro i
      by_contra h
      have hm : y - a i ∈ L := mem_filter.mpr ⟨hs _ h,h⟩
      have hh : y ≤ y - a i := min'_le L _ hm
      linarith [ha i]
    have h := eq y
    rw [low _ (by linarith)] at h
    simp [blend,hb] at h
    exact (mul_ne_zero hw hy0) (mul_eq_zero.mpr h)
  apply hs
  intro h
  have hb (i) := hlt (b+s-a i) (by linarith [ha i])
  have hh := eq (b+s)
  simp [blend,hb,h] at hh
  exact hp hh.symm

theorem sumset_budget {ι α β : Type} [Fintype ι] [Fintype α] [Fintype β]
    (w : ℝ) (p a : ι → ℝ) (hw : w ≠ 0) (ha : ∀ i, 0 < a i)
    (R : ℝ → ℝ) (D : Finset ℝ) (b : ℝ) (hp : R b ≠ 0)
    (low : ∀ x < b, R x = 0) (s : α → ℝ) (uniq : Function.Injective s)
    (F : β → ℝ → ℝ) (supp : ∀ j x, F j x ≠ 0 → x ∈ D)
    (c : α → β → ℝ)
    (inverse : ∀ i x, ∑ j, c i j * blend w p a (F j) x = R (x - s i)) :
    Fintype.card α ≤ D.card := by
  classical
  have hit (i : α) : b + s i ∈ D := by
    let T := fun x => ∑ j, c i j * F j x
    apply first_shift w p a hw ha R T D _ b (s i) hp low
    · intro x
      rw [← inverse i x]
      simp only [blend,T,mul_add,Finset.mul_sum,Finset.sum_add_distrib]
      congr 1
      · apply sum_congr rfl
        intros
        ring
      · rw [sum_comm]
        apply sum_congr rfl
        intros
        apply sum_congr rfl
        intros
        ring
    · intro x h
      by_contra hn
      have hz (j) : F j x = 0 := by
        by_contra hf
        exact hn (supp j x hf)
      simp [T,hz] at h
  let f : α → D := fun i => ⟨b+s i,hit i⟩
  have inj : Function.Injective f := by
    intro i j h
    apply uniq
    exact add_left_cancel (congrArg Subtype.val h : b+s i = b+s j)
  simpa using Fintype.card_le_of_injective f inj

/- After resolving energy, each allowed translation covers at most mass L. -/
theorem translated_cap {α β : Type} [Fintype α] [Fintype β]
    (p : α → ℝ) (q : β → ℝ) (cover : α → β → ℝ) (L : ℝ)
    (hq : ∀ j, 0 ≤ q j) (norm : ∑ j, q j = 1)
    (cap : ∀ j, ∑ i, p i * cover i j ≤ L) :
    ∑ i, ∑ j, q j * (p i * cover i j) ≤ L := by
  rw [Finset.sum_comm]
  simp only [← Finset.mul_sum]
  calc
    _ ≤ ∑ j, q j * L := Finset.sum_le_sum
      (fun j _ => mul_le_mul_of_nonneg_left (cap j) (hq j))
    _ = L := by rw [← Finset.sum_mul,norm,one_mul]

theorem top_mass {α : Type} (p : α → ℝ) (A B : Finset α)
    (hp : ∀ i, 0 ≤ p i) (hsize : B.card ≤ A.card)
    (h : ∀ i ∈ A, ∀ j ∉ A, p j ≤ p i) :
    ∑ j ∈ B, p j ≤ ∑ i ∈ A, p i := by
  classical
  by_cases hsub : B ⊆ A
  · exact sum_le_sum_of_subset_of_nonneg hsub (fun i _ _ => hp i)
  have hn : (B \ A).Nonempty := Finset.sdiff_nonempty.mpr hsub
  obtain ⟨k,hk,hmax⟩ := Finset.exists_max_image (B \ A) p hn
  have hc : (B \ A).card ≤ (A \ B).card := by
    have ha := Finset.card_sdiff_add_card_inter A B
    have hb := Finset.card_sdiff_add_card_inter B A
    rw [Finset.inter_comm B A] at hb
    omega
  have hle : ∑ j ∈ B \ A, p j ≤ ∑ i ∈ A \ B, p i := by
    calc
      _ ≤ ∑ _j ∈ B \ A, p k := sum_le_sum (fun j hj => hmax j hj)
      _ ≤ ∑ _i ∈ A \ B, p k := by
        rw [sum_const,sum_const]
        exact nsmul_le_nsmul_left (hp k) hc
      _ ≤ _ := sum_le_sum fun i hi => h i (mem_sdiff.mp hi).1 k (mem_sdiff.mp hk).2
  have split (U V : Finset α) :
      (∑ i ∈ U \ V, p i) + ∑ i ∈ U ∩ V, p i = ∑ i ∈ U, p i := by
    have hdiff : U \ V = U \ (U ∩ V) := by
      ext x
      simp only [mem_sdiff,mem_inter]
      tauto
    rw [hdiff]
    exact Finset.sum_sdiff Finset.inter_subset_left
  have hb := split B A
  have ha := split A B
  rw [Finset.inter_comm B A] at hb
  linarith

end BO117

#print axioms BO117.chain
#print axioms BO117.forced_power
#print axioms BO117.width_mul
#print axioms BO117.width_pow
#print axioms BO117.needed_span
#print axioms BO117.kill_coeff
#print axioms BO117.kill_div
#print axioms BO117.kill_subset
#print axioms BO117.kill_leaves_term
#print axioms BO117.sparse_power
#print axioms BO117.exact_repair_budget
#print axioms BO117.port_balance
#print axioms BO117.positive_residues
#print axioms BO117.many_levels
#print axioms BO117.pair_deficit
#print axioms BO117.deficit_pays
#print axioms BO117.mean_floor
#print axioms BO117.invariant
#print axioms BO117.positive_pair
#print axioms BO117.bounded_update
#print axioms BO117.normalized_step
#print axioms BO117.polar_loop
#print axioms BO117.loop_readout
#print axioms BO117.half_contrast
#print axioms BO117.first_shift
#print axioms BO117.sumset_budget
#print axioms BO117.translated_cap
#print axioms BO117.top_mass
