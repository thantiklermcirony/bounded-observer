import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Window
open Finset Real ComplexConjugate
noncomputable section

/- A late event is a subset of clock labels. Strip r is tested after the
   prescribed evolution for that strip. Disjointness enters via total mass. -/

variable {ι ρ : Type*}

def mass (J : Finset ι) (p : ι → ℝ) := ∑ i ∈ J, p i

def hit (J : Finset ι) (p : ι → ℝ) (P : ι → ρ → ℝ) (r : ρ) :=
  ∑ i ∈ J, p i * P i r

theorem restriction (J L : Finset ι) (p : ι → ℝ) (P : ι → ρ → ℝ)
    (sub : J ⊆ L) (hp : ∀ i ∈ L, 0 ≤ p i) (hP : ∀ i ∈ L, ∀ r, 0 ≤ P i r)
    (r : ρ) : hit J p P r ≤ hit L p P r :=
  sum_le_sum_of_subset_of_nonneg sub (fun i hi _ => mul_nonneg (hp i hi) (hP i hi r))

theorem strip_average (J : Finset ι) (p : ι → ℝ) (P : ι → ρ → ℝ)
    (ε : ℝ) (hp : ∀ i ∈ J, 0 ≤ p i) (r : ρ)
    (good : ∀ i ∈ J, 1 - ε ≤ P i r) :
    (1-ε) * mass J p ≤ hit J p P r := by
  rw [mass,mul_sum,hit]
  apply sum_le_sum
  intro i hi
  rw [mul_comm]
  exact mul_le_mul_of_nonneg_left (good i hi) (hp i hi)

theorem packing (S : Finset ρ) (m : ρ → ℝ) (w ε : ℝ)
    (total : ∑ r ∈ S, m r ≤ 1)
    (good : ∀ r ∈ S, (1-ε)*w ≤ m r) :
    (S.card : ℝ)*(1-ε)*w ≤ 1 := by
  have t := (sum_le_sum good).trans total
  rw [sum_const,nsmul_eq_mul] at t
  rwa [mul_assoc]

theorem late_event (J : Finset ι) (S : Finset ρ) (p : ι → ℝ)
    (P : ι → ρ → ℝ) (m : ρ → ℝ) (ε : ℝ)
    (total : ∑ r ∈ S, m r ≤ 1)
    (stationary : ∀ r ∈ S, hit J p P r ≤ m r)
    (good : ∀ r ∈ S, (1-ε)*mass J p ≤ hit J p P r) :
    (S.card : ℝ)*(1-ε)*mass J p ≤ 1 :=
  packing S m _ ε total (fun r hr => (good r hr).trans (stationary r hr))

theorem late_pointwise (J : Finset ι) (S : Finset ρ) (p : ι → ℝ)
    (P : ι → ρ → ℝ) (m : ρ → ℝ) (ε : ℝ)
    (total : ∑ r ∈ S, m r ≤ 1)
    (stationary : ∀ r ∈ S, hit J p P r ≤ m r)
    (hp : ∀ i ∈ J, 0 ≤ p i) (good : ∀ i ∈ J, ∀ r ∈ S, 1-ε ≤ P i r) :
    (S.card : ℝ)*(1-ε)*mass J p ≤ 1 :=
  late_event J S p P m ε total stationary (fun r hr =>
    strip_average J p P ε hp r (fun i hi => good i hi r hr))

/-- Strip-dependent drift and individual, probability-weighted excess losses. -/
theorem robust (J : Finset ι) (S : Finset ρ) (p : ι → ℝ)
    (P e : ι → ρ → ℝ) (m δ : ρ → ℝ) (ε : ℝ)
    (total : ∑ r ∈ S, m r ≤ 1)
    (stationary : ∀ r ∈ S, hit J p P r ≤ m r + δ r)
    (hp : ∀ i ∈ J, 0 ≤ p i)
    (good : ∀ i ∈ J, ∀ r ∈ S, 1-ε ≤ P i r + e i r) :
    (S.card : ℝ)*(1-ε)*mass J p ≤
      1 + (∑ r ∈ S, δ r) + ∑ i ∈ J, p i * ∑ r ∈ S, e i r := by
  have point (r : ρ) (hr : r ∈ S) :
      (1-ε)*mass J p ≤ (m r + δ r) + hit J p e r := by
    have h := strip_average J p (fun i s => P i s + e i s) ε hp r
      (fun i hi => good i hi r hr)
    simp only [hit,mul_add,sum_add_distrib] at h
    exact h.trans (add_le_add_left (stationary r hr) _)
  have q := sum_le_sum point
  simp only [sum_const,nsmul_eq_mul,sum_add_distrib] at q
  have eq : ∑ r ∈ S, hit J p e r = ∑ i ∈ J, p i * ∑ r ∈ S, e i r := by
    simp only [hit,mul_sum]
    rw [sum_comm]
  rw [eq] at q
  linarith only [q,total]

theorem squared_leak (x y d : ℝ) (h : x^2 + y^2 = 1) (hy : |y| ≤ d) :
    1-d^2 ≤ x^2 := by
  linarith only [h,sq_le_sq' (abs_le.mp hy).1 (abs_le.mp hy).2]

theorem twenty_eight {w : ℝ}
    (h : 28 * (1 - (5 / 1000000000 : ℝ)^2) * w ≤ 1) : w < 0.035715 := by
  norm_num at h
  linarith

/- Product time labels. Equal times retain their multiplicities. -/
variable {γ σ : Type*} [Fintype γ] [DecidableEq γ]

def ph (x : ℝ) : ℂ := Complex.exp (↑x * Complex.I)

theorem ph_add (x y : ℝ) : ph (x+y) = ph x * ph y := by
  rw [ph, ph, ph, Complex.ofReal_add,add_mul,Complex.exp_add]

theorem ph_zero : ph 0 = 1 := by simp [ph]

theorem ph_neg (x : ℝ) : ph (-x) = conj (ph x) := by
  rw [ph, ph, ← Complex.exp_conj, map_mul,Complex.conj_ofReal,Complex.conj_I,
    Complex.ofReal_neg,neg_mul,mul_neg]

theorem ph_pi : ph π = -1 := Complex.exp_pi_mul_I

def offset (Δ : γ → ℝ) (j : γ) (q : Bool) : ℝ := if q then π/Δ j else 0

def time (Δ : γ → ℝ) (v : γ → Bool) : ℝ := ∑ j, offset Δ j (v j)

theorem characteristic (Δ : γ → ℝ) (x : ℝ) :
    ∑ v : γ → Bool, ph (x * time Δ v) =
      ∏ j, ∑ q : Bool, ph (x * offset Δ j q) := by
  rw [Fintype.prod_sum (fun j q => ph (x * offset Δ j q))]
  apply sum_congr rfl
  intro v _
  simp only [ph, time, mul_sum, Complex.ofReal_sum,sum_mul,Complex.exp_sum]

theorem half_turn (Δ : γ → ℝ) (j : γ) (hp : 0 < Δ j) :
    ∑ v : γ → Bool, ph (Δ j * time Δ v) = 0 := by
  rw [characteristic]
  apply prod_eq_zero (mem_univ j)
  rw [Fintype.sum_bool]
  have eq : Δ j * (π / Δ j) = π := by field_simp
  simp only [offset,ite_true,Bool.false_eq_true,ite_false,eq, mul_zero,ph_pi,ph_zero,
    neg_add_cancel]

theorem gap_zero (Δ : γ → ℝ) {x : ℝ} (ne : x ≠ 0)
    (cover : ∃ j, Δ j = |x|) : ∑ v : γ → Bool, ph (x * time Δ v) = 0 := by
  obtain ⟨j,h⟩ := cover
  have m := half_turn Δ j (h.symm ▸ abs_pos.mpr ne)
  rw [h] at m
  rcases lt_or_gt_of_ne ne with hn|hp
  · rw [abs_of_neg hn] at m
    simp only [neg_mul,ph_neg,← map_sum,map_eq_zero] at m
    exact m
  · rwa [abs_of_pos hp] at m

theorem gap_shift (Δ : γ → ℝ) {x : ℝ} (ne : x ≠ 0)
    (cover : ∃ j, Δ j = |x|) (s : ℝ) :
    ∑ v : γ → Bool, ph (x * (time Δ v + s)) = 0 := by
  simp only [mul_add,ph_add,← sum_mul,gap_zero Δ ne cover,zero_mul]

variable [DecidableEq σ]

def Covers (Δ : γ → ℝ) (E : σ → ℝ) : Prop :=
  ∀ i j, i ≠ j → ∃ k, Δ k = |E i - E j|

def allGaps (E : σ → ℝ) (a : σ × σ) : ℝ :=
  if a.1 = a.2 then 1 else |E a.1 - E a.2|

theorem allGaps_pos {E : σ → ℝ} (h : Function.Injective E) (a : σ × σ) :
    0 < allGaps E a := by
  unfold allGaps
  split
  · exact zero_lt_one
  · rename_i g
    exact abs_pos.mpr (sub_ne_zero.mpr (h.ne g))

theorem allGaps_cover (E : σ → ℝ) : Covers (allGaps E) E := by
  intro i j d
  exact ⟨(i,j),by simp [allGaps,d]⟩

theorem orthogonal {Δ : γ → ℝ} {E : σ → ℝ} (h : Function.Injective E)
    (g : Covers Δ E) (s : ℝ) (i j : σ) :
    ∑ v : γ → Bool, ph ((E i - E j)*(time Δ v+s)) =
      if i = j then (Fintype.card (γ → Bool) : ℂ) else 0 := by
  split
  · rename_i eq
    simp [eq,ph_zero]
  · rename_i ne
    exact gap_shift Δ (sub_ne_zero.mpr (h.ne ne)) (g i j ne) s

variable [Fintype σ]

def wave (E : σ → ℝ) (z : σ → ℂ) (t : ℝ) : ℂ := ∑ i, z i * ph (E i * t)

omit [DecidableEq σ] in
theorem wave_product (E : σ → ℝ) (z : σ → ℂ) (t : ℝ) :
    (↑(‖wave E z t‖^2) : ℂ) =
    ∑ i, ∑ j, z i * conj (z j) * ph ((E i - E j) * t) := by
  rw [← Complex.normSq_eq_norm_sq,← Complex.mul_conj,wave,map_sum,sum_mul_sum]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  rw [map_mul,sub_mul,sub_eq_add_neg,ph_add,ph_neg]
  ring

theorem parseval {Δ : γ → ℝ} {E : σ → ℝ} (h : Function.Injective E)
    (g : Covers Δ E) (s : ℝ) (z : σ → ℂ) :
    ∑ v : γ → Bool, ‖wave E z (time Δ v + s)‖^2 =
      (Fintype.card (γ → Bool) : ℝ) * ∑ i, ‖z i‖^2 := by
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum,Complex.ofReal_mul,Complex.ofReal_sum,
    Complex.ofReal_natCast,mul_sum]
  simp only [wave_product]
  rw [sum_comm]
  apply sum_congr rfl
  intro i _
  rw [sum_comm]
  simp only [← mul_sum,orthogonal h g, mul_ite,mul_zero]
  simp only [sum_ite_eq,mem_univ,ite_true,Complex.mul_conj,Complex.normSq_eq_norm_sq]
  ring

theorem frame {Δ : γ → ℝ} {E : σ → ℝ} (h : Function.Injective E)
    (g : Covers Δ E) (s : ℝ) (z : σ → ℂ) :
    ∑ v : γ → Bool, ‖wave E z (time Δ v + s)‖^2 / (Fintype.card (γ → Bool) : ℝ) =
      ∑ i, ‖z i‖^2 := by
  simp only [div_eq_mul_inv, ← sum_mul, parseval h g]
  have hn : (Fintype.card (γ → Bool) : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  field_simp

theorem finite_spectrum {E : σ → ℝ} (h : Function.Injective E) (s : ℝ) (z : σ → ℂ) :
    ∑ v : σ × σ → Bool, ‖wave E z (time (allGaps E) v + s)‖^2 /
      (Fintype.card (σ × σ → Bool) : ℝ) = ∑ i, ‖z i‖^2 :=
  frame h (allGaps_cover E) s z

/- A spatial strip can contain any finite number of orthogonal outcomes.
   Joint probabilities are used so that labels with mass zero need no inverse. -/
variable {χ : Type*} [Fintype χ]

def strip (z : χ → σ → ℂ) : ℝ := ∑ x, ∑ i, ‖z x i‖^2

def joint (Δ : γ → ℝ) (E : σ → ℝ) (z : χ → σ → ℂ) (s : ℝ) (v : γ → Bool) : ℝ :=
  ∑ x, ‖wave E (z x) (time Δ v + s)‖^2 / (Fintype.card (γ → Bool) : ℝ)

theorem stationary {Δ : γ → ℝ} {E : σ → ℝ} (h : Function.Injective E)
    (g : Covers Δ E) (z : χ → σ → ℂ) (s : ℝ) :
    ∑ v, joint Δ E z s v = strip z := by
  unfold joint strip
  rw [sum_comm]
  exact sum_congr rfl (fun x _ => frame h g s (z x))

theorem event_mass {Δ : γ → ℝ} {E : σ → ℝ} (h : Function.Injective E)
    (g : Covers Δ E) (z : χ → σ → ℂ) (s : ℝ) (J : Finset (γ → Bool)) :
    ∑ v ∈ J, joint Δ E z s v ≤ strip z := by
  rw [← stationary h g z s]
  apply sum_le_sum_of_subset_of_nonneg (subset_univ _)
  exact fun _ _ _ => sum_nonneg fun _ _ => by positivity

theorem clock_limit {Δ : γ → ℝ} {E : σ → ℝ} (h : Function.Injective E)
    (g : Covers Δ E) (S : Finset ρ) (z : ρ → χ → σ → ℂ) (s : ρ → ℝ)
    (J : Finset (γ → Bool)) (p : (γ → Bool) → ℝ) (ε : ℝ)
    (total : ∑ r ∈ S, strip (z r) ≤ 1)
    (good : ∀ r ∈ S, (1 - ε) * mass J p ≤ ∑ v ∈ J, joint Δ E (z r) (s r) v) :
    (S.card : ℝ)*(1-ε)*mass J p ≤ 1 :=
  packing S (fun r => strip (z r)) _ ε total fun r hr =>
    (good r hr).trans (event_mass h g (z r) (s r) J)

theorem physical_window {Δ : γ → ℝ} {E : σ → ℝ} (h : Function.Injective E)
    (g : Covers Δ E) (S : Finset ρ) (z : ρ → χ → σ → ℂ) (s : ρ → ℝ)
    (J : Finset (γ → Bool)) (p : (γ → Bool) → ℝ)
    (total : ∑ r ∈ S, strip (z r) ≤ 1) (size : S.card = 28)
    (good : ∀ r ∈ S, (1-(5/1000000000 : ℝ)^2) * mass J p ≤
      ∑ v ∈ J, joint Δ E (z r) (s r) v) : mass J p < 0.035715 := by
  have q := clock_limit h g S z s J p _ total good
  apply twenty_eight
  simpa only [size,Nat.cast_ofNat] using q

/-- Common trace-distance allowance across all strips. -/
theorem weighted (J : Finset ι) (S : Finset ρ) (p : ι → ℝ)
    (P : ι → ρ → ℝ) (m : ρ → ℝ) (e : ι → ℝ) (ε : ℝ)
    (total : ∑ r ∈ S, m r ≤ 1)
    (stationary : ∀ r ∈ S, hit J p P r ≤ m r)
    (hp : ∀ i ∈ J, 0 ≤ p i)
    (good : ∀ i ∈ J, ∀ r ∈ S, 1-ε ≤ P i r + e i) :
    (S.card : ℝ)*(1-ε)*mass J p ≤ 1 + (S.card : ℝ)*∑ i ∈ J, p i*e i := by
  have q := robust J S p P (fun i _ => e i) m (fun _ => 0) ε total
    (fun r hr => by simpa only [add_zero] using stationary r hr) hp good
  simp only [sum_const,nsmul_eq_mul,mul_zero,add_zero] at q
  rw [mul_sum]
  convert! q using 2
  exact sum_congr rfl (fun _ _ => by ring)

/- Actual time and spatial separation for the packet. -/

def shift (r : Fin 28) : ℝ := -74 * r.val / 27
def lo (r : Fin 28) : ℝ := 1+√2*(74+shift r)-0.501
def hi (r : Fin 28) : ℝ := 1+√2*(76+shift r)+0.501

theorem speed : (7:ℝ)/5 < √2 := by
  have h := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
  nlinarith [sqrt_nonneg 2]

theorem shifted_inside (r : Fin 28) (t : ℝ) (ht : t ∈ Set.Icc (74:ℝ) 76) :
    t + shift r ∈ Set.Icc (0:ℝ) 76 := by
  have hu : (r.val:ℝ) ≤ 27 := by exact_mod_cast Nat.le_of_lt_succ r.isLt
  have hl : 0 ≤ (r.val:ℝ) := Nat.cast_nonneg _
  unfold shift
  constructor <;> linarith only [hu,hl,ht.1,ht.2]

theorem packet_inside (r : Fin 28) (t x : ℝ) (ht : t ∈ Set.Icc (74:ℝ) 76)
    (hs : |x-1-√2*(t+shift r)| ≤ 0.501) : x ∈ Set.Icc (lo r) (hi r) := by
  have a := mul_le_mul_of_nonneg_left ht.1 (sqrt_nonneg 2)
  have b := mul_le_mul_of_nonneg_left ht.2 (sqrt_nonneg 2)
  unfold lo hi
  constructor <;> linarith only [a,b,(abs_le.mp hs).1,(abs_le.mp hs).2]

theorem strips_separated {r s : Fin 28} (h : r < s) : hi s < lo r := by
  have d : (r.val:ℝ)+1 ≤ s.val := by exact_mod_cast Nat.succ_le_of_lt h
  have z := mul_le_mul_of_nonneg_left d (sqrt_nonneg 2)
  unfold lo hi shift
  linarith only [speed,z]

theorem instants_separated {r s : Fin 107} (h : r < s) :
    1+√2*(76*r.val/106)+0.501 < 1+√2*(76*s.val/106)-0.501 := by
  have d : (r.val:ℝ)+1 ≤ s.val := by exact_mod_cast Nat.succ_le_of_lt h
  have z := mul_le_mul_of_nonneg_left d (sqrt_nonneg 2)
  have h' : (141:ℝ)/100 < √2 := by
    have hs := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)
    nlinarith [sqrt_nonneg 2]
  linarith only [h',z]

theorem clock_dimension {N : ℕ}
    (h : 107 * (1-(5/1000000000 : ℝ)^2) ≤ (N:ℝ)) : 107 ≤ N := by
  have d : (106:ℝ) < N := by linarith
  exact Nat.succ_le_of_lt (by exact_mod_cast d : (106:ℕ) < N)

theorem trace_budget (m : Fin 107 → ℝ) {N : ℕ}
    (total : ∑ i, m i ≤ (N:ℝ)) (good : ∀ i, 1-(5/1000000000 : ℝ)^2 ≤ m i) :
    107 ≤ N := by
  apply clock_dimension
  have q := (sum_le_sum (s := univ) (fun i _ => good i)).trans total
  simpa only [sum_const,nsmul_eq_mul,card_univ,Fintype.card_fin,Nat.cast_ofNat] using q

omit [DecidableEq σ] in
theorem wave_cap (E : σ → ℝ) (z : σ → ℂ) (t : ℝ) :
    ‖wave E z t‖^2 ≤ (Fintype.card σ : ℝ)*∑ i, ‖z i‖^2 := by
  have c := Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul univ
    (f := fun _ : σ => (1:ℝ)) (g := fun i => ‖z i‖^2) (r := fun i => ‖z i‖)
    (fun _ _ => zero_le_one) (fun _ _ => sq_nonneg _)
    (fun _ _ => by simp)
  have q := norm_sum_le univ (fun i => z i * ph (E i * t))
  simp only [norm_mul,ph,Complex.norm_exp_ofReal_mul_I,mul_one] at q
  apply (pow_le_pow_left₀ (norm_nonneg _) q 2).trans
  simpa only [sum_const,card_univ,nsmul_eq_mul,mul_one] using c

omit [DecidableEq σ] in
theorem spectral_dimension (E : σ → ℝ) (z : Fin 107 → χ → σ → ℂ)
    (times : Fin 107 → ℝ) (total : ∑ r, strip (z r) ≤ 1)
    (good : ∀ r, 1-(5/1000000000 : ℝ)^2 ≤
      ∑ x, ‖wave E (z r x) (times r)‖^2) : 107 ≤ Fintype.card σ := by
  apply trace_budget (fun r => (Fintype.card σ : ℝ)*strip (z r))
  · rw [← mul_sum]
    exact mul_le_of_le_one_right (Nat.cast_nonneg _) total
  · intro r
    apply (good r).trans
    rw [strip,mul_sum]
    exact sum_le_sum fun x _ => wave_cap E (z r x) (times r)

/- A narrow window cannot contain a normalized label law if it lies
   inside an open half turn of even one nonzero frequency difference. -/
theorem arc_projection (J : Finset ι) (p t : ι → ℝ) (d c R : ℝ)
    (hp : ∀ i ∈ J, 0 ≤ p i) (hd : 0 ≤ d) (hR : d*R ≤ π)
    (window : ∀ i ∈ J, |t i - c| ≤ R) :
    mass J p * Real.cos (d*R) ≤
      (∑ i ∈ J, (↑(p i) : ℂ) * ph (d*(t i-c))).re := by
  rw [mass, sum_mul,Complex.re_sum]
  apply sum_le_sum
  intro i hi
  rw [Complex.mul_re,Complex.ofReal_re,Complex.ofReal_im,zero_mul,sub_zero,
    ph,Complex.exp_ofReal_mul_I_re]
  apply mul_le_mul_of_nonneg_left _ (hp i hi)
  have h := mul_le_mul_of_nonneg_left (window i hi) hd
  have e : |d*(t i - c)| ≤ d*R := by rwa [abs_mul,abs_of_nonneg hd]
  have k := Real.cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) hR e
  rwa [Real.cos_abs] at k

theorem half_turn_required (J : Finset ι) (p t : ι → ℝ) (d c R : ℝ)
    (hp : ∀ i ∈ J, 0 ≤ p i) (hd : 0 ≤ d) (hr : 0 ≤ R)
    (window : ∀ i ∈ J, |t i - c| ≤ R) (unit : mass J p = 1)
    (zero : ∑ i ∈ J, (↑(p i) : ℂ)*ph (d*t i) = 0) :
    π ≤ d*(2*R) := by
  by_contra! small
  have h : d*R < π/2 := by linarith
  have z := arc_projection J p t d c R hp hd (by linarith [pi_pos]) window
  have y : 0 < Real.cos (d*R) :=
    Real.cos_pos_of_mem_Ioo ⟨by linarith [mul_nonneg hd hr,pi_pos],h⟩
  simp only [mul_sub] at z
  simp only [sub_eq_add_neg,ph_add,← mul_assoc,← sum_mul,
    zero,zero_mul,Complex.zero_re,unit,one_mul] at z
  linarith

theorem fringe (x : ℝ) : ‖1 + ph x‖^2 = 2 + 2 * Real.cos x := by
  have f : ph x * conj (ph x) = 1 := by
    rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, ph, Complex.norm_exp_ofReal_mul_I]
    simp
  have d : (1 + ph x) * conj (1 + ph x) = 2 + ph x + conj (ph x) := by
    rw [map_add,map_one]
    linear_combination f
  rw [Complex.mul_conj,Complex.normSq_eq_norm_sq] at d
  have g := congrArg Complex.re d
  simp only [Complex.ofReal_re,Complex.add_re,Complex.conj_re,ph,
    Complex.exp_ofReal_mul_I_re] at g
  norm_num at g
  unfold ph
  linarith

theorem two_energy_bound (J : Finset ι) (p t : ι → ℝ) (d c R : ℝ)
    (hp : ∀ i ∈ J, 0 ≤ p i) (hd : 0 ≤ d) (hR : d*R ≤ π)
    (window : ∀ i ∈ J, |t i - c| ≤ R)
    (cap : ∀ x y : ℂ, ∑ i ∈ J, p i * ‖x + y * ph (d*t i)‖^2 ≤ ‖x‖^2 + ‖y‖^2) :
    mass J p * (1 + Real.cos (d*R)) ≤ 1 := by
  have q := cap 1 (ph (-(d*c)))
  have a : ‖ph (-(d*c))‖ = 1 := Complex.norm_exp_ofReal_mul_I _
  rw [a,norm_one] at q
  have g : mass J p * (2 + 2 * Real.cos (d*R)) ≤ 1^2 + 1^2 := by
    apply le_trans _ q
    rw [mass,sum_mul]
    apply sum_le_sum
    intro i hi
    rw [← ph_add,show -(d*c)+d*t i = d*(t i - c) by ring,fringe]
    apply mul_le_mul_of_nonneg_left _ (hp i hi)
    have h := mul_le_mul_of_nonneg_left (window i hi) hd
    have e : |d*(t i - c)| ≤ d*R := by rwa [abs_mul,abs_of_nonneg hd]
    have k := Real.cos_le_cos_of_nonneg_of_le_pi (abs_nonneg _) hR e
    rw [Real.cos_abs] at k
    linarith
  linarith

theorem antipodal_cost (x y : ℂ) (a : ℝ) :
    ‖x+y*ph a‖^2 + ‖x+y*ph (-a)‖^2 + 2 * Real.cos a * ‖x-y‖^2 =
      2 * (1+Real.cos a) * (‖x‖^2 + ‖y‖^2) := by
  have f : ph a * conj (ph a) = 1 := by
    rw [Complex.mul_conj,Complex.normSq_eq_norm_sq,ph,Complex.norm_exp_ofReal_mul_I]
    simp
  have h : ph a + conj (ph a) = 2 * (↑(Real.cos a) : ℂ) := by
    rw [Complex.add_conj,ph,Complex.exp_ofReal_mul_I_re,Complex.ofReal_mul,Complex.ofReal_ofNat]
  apply Complex.ofReal_injective
  rw [ph_neg]
  simp only [Complex.ofReal_add, Complex.ofReal_mul, Complex.ofReal_ofNat,
    Complex.ofReal_one, ← Complex.normSq_eq_norm_sq,← Complex.mul_conj,
    map_add,map_sub,map_mul,starRingEnd_apply,star_star]
  simp only [starRingEnd_apply] at f h
  linear_combination 2*y*star y*f + (x*star y+y*star x)*h

theorem endpoints_attain (x y : ℂ) (a : ℝ) (ha : 0 ≤ Real.cos a) :
    (‖x+y*ph a‖^2 + ‖x+y*ph (-a)‖^2) / (2 * (1 + Real.cos a)) ≤
    ‖x‖^2 + ‖y‖^2 := by
  rw [div_le_iff₀ (by positivity : 0 < 2*(1+Real.cos a))]
  linarith only [antipodal_cost x y a,show 0 ≤ 2*Real.cos a*‖x-y‖^2 by positivity]

end
end Window

#print axioms Window.restriction
#print axioms Window.strip_average
#print axioms Window.packing
#print axioms Window.late_event
#print axioms Window.late_pointwise
#print axioms Window.robust
#print axioms Window.squared_leak
#print axioms Window.twenty_eight
#print axioms Window.ph_add
#print axioms Window.ph_zero
#print axioms Window.ph_neg
#print axioms Window.ph_pi
#print axioms Window.characteristic
#print axioms Window.half_turn
#print axioms Window.gap_zero
#print axioms Window.gap_shift
#print axioms Window.allGaps_pos
#print axioms Window.allGaps_cover
#print axioms Window.orthogonal
#print axioms Window.wave_product
#print axioms Window.parseval
#print axioms Window.frame
#print axioms Window.finite_spectrum
#print axioms Window.stationary
#print axioms Window.event_mass
#print axioms Window.clock_limit
#print axioms Window.physical_window
#print axioms Window.weighted
#print axioms Window.speed
#print axioms Window.shifted_inside
#print axioms Window.packet_inside
#print axioms Window.strips_separated
#print axioms Window.instants_separated
#print axioms Window.clock_dimension
#print axioms Window.trace_budget
#print axioms Window.wave_cap
#print axioms Window.spectral_dimension
#print axioms Window.arc_projection
#print axioms Window.half_turn_required
#print axioms Window.fringe
#print axioms Window.two_energy_bound
#print axioms Window.antipodal_cost
#print axioms Window.endpoints_attain
