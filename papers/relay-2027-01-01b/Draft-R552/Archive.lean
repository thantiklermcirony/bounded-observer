import Relative

namespace Inside552
open InsideKernel.Reconstruction Inside547 Finset
open scoped ComplexOrder
noncomputable section

variable {M : Type*} [Monoid M] [StarMul M] {S : Multiset M → ℝ}
variable {I J : Type} [Fintype I] [Fintype J] {k l : ℕ}

/-- A finite count on a list. One entry may occur several times. -/
def score (S : Multiset M → ℝ) (σ : I → Equiv.Perm (Fin k)) (a : I → Fin k → M)
    (c : I → ℤ) : ℝ :=
  ∑ i, ∑ j, (c i : ℝ) * c j * S (bag (σ i) (σ j) (a i) (a j))

/-- Test only lists with nonnegative multiplicity. -/
def Plain (S : Multiset M → ℝ) : Prop :=
  ∀ (k : ℕ) {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin k)) (a : I → Fin k → M)
    (c : I → ℤ), (∀ i, 0 ≤ c i) → 0 ≤ score S σ a c

def Negative (S : Multiset M → ℝ) : Prop :=
  ∃ (k : ℕ) (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M), S (bag σ τ a b) < 0

theorem joined (h : Cosine S) (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M)
    (π ρ : Equiv.Perm (Fin l)) (x y : Fin l → M) :
    S (bag (blockPerm σ π) (blockPerm τ ρ) (blockPath a x) (blockPath b y)) =
    S (bag σ τ a b + bag π ρ x y) := by
  obtain ⟨F,hF,m⟩ := cosine_character h
  have u := take_average hF m (blockPerm σ π) (blockPerm τ ρ) (blockPath a x) (blockPath b y)
  have v := m (bag σ τ a b + bag π ρ x y)
  rw [E_block,E_block] at u
  rw [Multiset.map_add,← bag_rev,← bag_rev,hF.2,hF.2,
    bag_character hF,bag_character hF,bag_character hF,bag_character hF] at v
  exact mul_left_cancel₀ (by norm_num : (2:ℝ) ≠ 0) (u.trans v.symm)

theorem weighted (h : Cosine S) (v : Multiset M) (π : J → Equiv.Perm (Fin l))
    (x : J → Fin l → M) (d : J → ℤ) :
    (∑ u, ∑ w, (d u : ℝ) * d w * S (v + bag (π u) (π w) (x u) (x w))) =
      S v * score S π x d := by
  let A := fun u w => (d u : ℝ) * d w * S (v + bag (π u) (π w) (x u) (x w))
  have e (u w : J) : A u w + A w u =
      2 * (S v * ((d u : ℝ) * d w * S (bag (π u) (π w) (x u) (x w)))) := by
    unfold A
    have q := h.2 v (bag (π u) (π w) (x u) (x w))
    rw [← bag_rev] at q
    linear_combination (d u : ℝ) * d w * q
  have g : (∑ u, ∑ w, A u w) + (∑ u, ∑ w, A w u) = 2 * (S v * score S π x d) := by
    simp only [← sum_add_distrib,e,score,mul_sum]
  rw [sum_comm (f := fun u w => A w u)] at g
  change (∑ u, ∑ w, A u w) = _
  linarith

theorem multiply (h : Cosine S) (σ : I → Equiv.Perm (Fin k)) (a : I → Fin k → M)
    (π : J → Equiv.Perm (Fin l)) (x : J → Fin l → M) (c : I → ℤ) (d : J → ℤ) :
    score S (fun t : I × J => blockPerm (σ t.1) (π t.2))
      (fun t => blockPath (a t.1) (x t.2)) (fun t => c t.1 * d t.2) =
    score S σ a c * score S π x d := by
  simp only [score, Fintype.sum_prod_type,joined h,Int.cast_mul]
  rw [sum_mul]
  refine sum_congr rfl fun i _ => ?_
  rw [sum_comm,sum_mul]
  refine sum_congr rfl fun j _ => ?_
  have te := weighted h (bag (σ i) (σ j) (a i) (a j)) π x d
  unfold score at te
  rw [mul_assoc,← te]
  simp only [mul_sum]
  exact sum_congr rfl fun u _ => sum_congr rfl fun v _ => by ring

/-- The unsigned total and signed contrast of one and the same list. -/
inductive Seen (S : Multiset M → ℝ) : ℝ → ℝ → Prop where
  | make {k : ℕ} {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin k))
      (a : I → Fin k → M) (c : I → ℤ) :
      Seen S (score S σ a (fun i => |c i|)) (score S σ a c)

variable {x y p q : ℝ}

theorem seen_product (h : Cosine S) (u : Seen S x y) (v : Seen S p q) :
    Seen S (x*p) (y*q) := by
  cases u with
  | @make k I _ σ a c =>
    cases v with
    | @make l J _ π b d =>
      have z := Seen.make (S := S) (fun t : I × J => blockPerm (σ t.1) (π t.2))
        (fun t => blockPath (a t.1) (b t.2)) (fun t => c t.1 * d t.2)
      simp only [abs_mul, multiply h] at z
      rw [← multiply h σ a π b (fun i => |c i|) (fun i => |d i|)]
      exact z

theorem copies (h : Cosine S) (u : Seen S x y) (v : Seen S p q) (n : ℕ) :
    Seen S (x*p^n) (y*q^n) := by
  induction n with
  | zero => simpa using u
  | succ n ih =>
    rw [pow_succ,pow_succ,← mul_assoc,← mul_assoc]
    exact seen_product h ih v

theorem seen_total (w : Plain S) (u : Seen S x y) : 0 ≤ x := by
  cases u with
  | make σ a c => exact w _ σ a _ fun i => abs_nonneg _

theorem seen_split (w : Plain S) (u : Seen S x y) : 0 ≤ x+y := by
  cases u with
  | make σ a c =>
    have hp := w _ σ a (fun i => |c i| + c i)
      (fun i => by have := neg_le_abs (c i); linarith)
    have hm := w _ σ a (fun i => |c i| - c i)
      (fun i => sub_nonneg.mpr (le_abs_self _))
    have e : score S σ a (fun i => |c i| + c i) + score S σ a (fun i => |c i| - c i) =
        2 * (score S σ a (fun i => |c i|) + score S σ a c) := by
      simp only [score,← sum_add_distrib,mul_sum,Int.cast_add,Int.cast_sub]
      exact sum_congr rfl fun i _ => sum_congr rfl fun j _ => by ring
    linarith

theorem marker (h : Cosine S) (neg : Negative S) :
    ∃ p q : ℝ, Seen S p q ∧ p < q := by
  obtain ⟨k,σ,τ,a,b,hb⟩ := neg
  let π := fun t : Bool => if t then σ else τ
  let u := fun t : Bool => if t then a else b
  let d := fun t : Bool => if t then (1:ℤ) else -1
  refine ⟨_,_,Seen.make π u d,?_⟩
  have e : S (bag τ σ b a) = S (bag σ τ a b) := by
    rw [bag_rev,cosine_rev h]
  simp [score,d,π,u,e]
  linarith

theorem finite_bound (h : Cosine S) (w : Plain S) (u : Seen S x y) (v : Seen S p q)
    (b : p < q) (n : ℕ) : -(x*(p/q)^n) ≤ y := by
  have qq : 0 < q := lt_of_le_of_lt (seen_total w v) b
  have h1 := seen_split w (copies h u v n)
  rw [div_pow,← mul_div_assoc,← neg_div,div_le_iff₀ (pow_pos qq n)]
  linarith

theorem inferred (h : Cosine S) (w : Plain S) (neg : Negative S)
    (u : Seen S x y) : 0 ≤ y := by
  obtain ⟨p,q,v,b⟩ := marker h neg
  have hp := seen_total w v
  have hq : 0 < q := lt_of_le_of_lt hp b
  have lt : p/q < 1 := (div_lt_one hq).mpr b
  have ht := tendsto_pow_atTop_nhds_zero_of_lt_one (div_nonneg hp hq.le) lt
  have g := le_of_tendsto' ((ht.const_mul x).neg) (finite_bound h w u v b)
  simpa using g

theorem counts (h : Short S) (w : Plain S) (neg : Negative S) : Counts S := by
  intro k I _ σ a c _
  exact inferred (extend_short h) w neg (Seen.make σ a c)

theorem quantum_plain {n : ℕ} (T : QuantumWeb M n) :
    Plain (fun s => (record T s).re) := by
  intro k I _ σ a c _
  have pos : 0 ≤ Q (fun g => (T.act g).trace) σ a (fun i => ((c i : ℝ) : ℂ)) :=
    T.law.listed k σ a _
  have r := (Complex.nonneg_iff.mp pos).1
  unfold score
  rw [equal_scores (record_character T) (record_matches T)]
  simpa only [Q,Complex.re_sum,Complex.star_def,Complex.conj_ofReal,
    ← Complex.ofReal_mul,Complex.re_ofReal_mul,record_single] using r

theorem plain_and_reverse (neg : Negative S) :
    Short S ∧ Plain S ↔
      ∃ (n : ℕ) (T : QuantumWeb M n), ∀ s, S s = (record T s).re := by
  constructor
  · rintro ⟨h,w⟩
    exact (count_and_reverse S).mp ⟨h,counts h w neg⟩
  · intro e
    refine ⟨((count_and_reverse S).mpr e).1,?_⟩
    obtain ⟨n,T,u⟩ := e
    rw [show S = (fun s => (record T s).re) from funext u]
    exact quantum_plain T

theorem quiet (h : ¬Negative S) : Plain S := by
  intro k I _ σ a c hc
  apply sum_nonneg
  intro i _
  apply sum_nonneg
  intro j _
  have e : 0 ≤ S (bag (σ i) (σ j) (a i) (a j)) :=
    le_of_not_gt fun t => h ⟨k,σ i,σ j,a i,a j,t⟩
  exact mul_nonneg (mul_nonneg (by exact_mod_cast hc i) (by exact_mod_cast hc j)) e

theorem alternatives (h : Short S) :
    Plain S ↔ ¬ Negative S ∨
      ∃ (n : ℕ) (T : QuantumWeb M n), ∀ s, S s = (record T s).re := by
  by_cases t : Negative S
  · simp only [not_true_eq_false,t,false_or]
    exact ⟨fun w => (plain_and_reverse t).mp ⟨h,w⟩,
      fun e => ((plain_and_reverse t).mpr e).2⟩
  · exact iff_of_true (quiet t) (.inl t)

theorem seen_power {F : Multiset M → ℂ} (hf : Character F) (σ τ : Equiv.Perm (Fin k))
    (a b : Fin k → M) (n : ℕ) :
    ∃ (l : ℕ) (π ρ : Equiv.Perm (Fin l)) (x y : Fin l → M),
      F (bag π ρ x y) = (F (bag σ τ a b))^(n+1) := by
  induction n with
  | zero => exact ⟨k,σ,τ,a,b,by simp⟩
  | succ n ih =>
    obtain ⟨l,π,ρ,x,y,g⟩ := ih
    refine ⟨l+k,blockPerm π σ,blockPerm ρ τ,blockPath x a,blockPath y b,?_⟩
    rw [pow_succ,← g,bag_character hf,bag_character hf,bag_character hf,E_block]

theorem nonnegative_character {F : Multiset M → ℂ} (hf : Character F)
    (hf' : ∀ s, (F s).re = S s) (h : ¬Negative S)
    (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M) :
    0 ≤ F (bag σ τ a b) := by
  apply powers_real
  intro n
  cases n with
  | zero => simp
  | succ n =>
    obtain ⟨l,π,ρ,x,y,g⟩ := seen_power hf σ τ a b n
    rw [← g,hf']
    exact le_of_not_gt fun t => h ⟨l,π,ρ,x,y,t⟩

theorem dip (h : Short S) (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M)
    (hd : 0 < D S (bag σ τ a b) (bag σ τ a b)) : Negative S := by
  let z := bag σ τ a b
  let d := D S z z
  let r := (Real.sqrt d : ℂ) * Complex.I
  have dp : 0 < d := hd
  have rn : r ≠ 0 := mul_ne_zero (by exact_mod_cast (Real.sqrt_pos.mpr dp).ne') Complex.I_ne_zero
  have rs : r^2 = -(d : ℂ) := by
    unfold r
    rw [mul_pow,Complex.I_sq,← Complex.ofReal_pow,Real.sq_sqrt dp.le]
    ring
  let F := fun s => (S s : ℂ) + D S s z / r
  have hf : Character F := by
    refine ⟨?_,fun x y => pivot_mul (extend_short h) x y z rs rn⟩
    simp [F,D,h.1]
  have hf' : ∀ s, (F s).re = S s := by
    intro s
    simp [F,r,Complex.div_re]
  by_contra t
  have hz : 0 ≤ F z := nonnegative_character hf hf' t σ τ a b
  have he := (Complex.nonneg_iff.mp hz).2
  have eq : (d:ℂ)/r = -r := by
    apply (div_eq_iff rn).mpr
    rw [neg_mul,← sq,rs,neg_neg]
  symm at he
  change ((S z : ℂ) + (d:ℂ)/r).im = 0 at he
  rw [eq] at he
  simp [r] at he
  exact (Real.sqrt_pos.mpr dp).ne' he

/-- A single repeated comparison below the square of its individual score. -/
def Dip (S : Multiset M → ℝ) : Prop :=
  ∃ (k : ℕ) (σ τ : Equiv.Perm (Fin k)) (a b : Fin k → M),
    S (bag σ τ a b + bag σ τ a b) < S (bag σ τ a b)^2

theorem dip_and_reverse (lo : Dip S) :
    Short S ∧ Plain S ↔
      ∃ (n : ℕ) (T : QuantumWeb M n), ∀ s, S s = (record T s).re := by
  obtain ⟨k,σ,τ,a,b,u⟩ := lo
  constructor
  · rintro ⟨h,w⟩
    have g := dip h σ τ a b (by unfold D; linarith)
    exact (plain_and_reverse g).mp ⟨h,w⟩
  · intro e
    have h := ((count_and_reverse S).mpr e).1
    have g := dip h σ τ a b (by unfold D; linarith)
    exact (plain_and_reverse g).mpr e

def Lists (S : Multiset M → ℝ) : Prop :=
  ∀ (k : ℕ) {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin k)) (a : I → Fin k → M),
    0 ≤ ∑ i, ∑ j, S (bag (σ i) (σ j) (a i) (a j))

theorem list_iff : Lists S ↔ Plain S := by
  constructor
  · intro t l J _ π b v hv
    let L := (i : J) × Fin (v i).toNat
    have g := t l (fun s : L => π s.1) (fun s => b s.1)
    have he : ∀ i : J, ((v i).toNat : ℝ) = (v i : ℝ) := by
      intro i
      exact_mod_cast Int.toNat_of_nonneg (hv i)
    unfold score
    change 0 ≤ ∑ i : (j : J) × Fin (v j).toNat, ∑ j : (k : J) × Fin (v k).toNat,
      S (bag (π i.1) (π j.1) (b i.1) (b j.1)) at g
    simpa only [Fintype.sum_sigma, sum_const,card_univ,Fintype.card_fin,
      nsmul_eq_mul,he,mul_sum,mul_assoc] using g
  · intro t l J _ π b
    simpa only [score,Int.cast_one,one_mul] using
      t l π b (fun _ => 1) (fun _ => by norm_num)

theorem unsigned_reconstruction (trigger : Negative S ∨ Dip S) :
    Short S ∧ Lists S ↔
      ∃ (n : ℕ) (T : QuantumWeb M n), ∀ s, S s = (record T s).re := by
  rw [list_iff]
  exact trigger.elim plain_and_reverse dip_and_reverse

def half (s : Multiset M) : ℝ := (1/2 : ℝ)^s.card

theorem half_short : Short (half (M := M)) := by
  constructor
  · simp [half]
  · intro x y _
    simp only [half,Multiset.card_add,Multiset.card_map,pow_add]
    ring

theorem half_quiet : ¬ Negative (half (M := M)) := by
  rintro ⟨k,σ,τ,a,b,h⟩
  unfold half at h
  exact (not_lt_of_ge (by positivity)) h

theorem half_fails :
    ¬ ∃ (n : ℕ) (T : QuantumWeb M n), ∀ s, half s = (record T s).re := by
  rintro ⟨n,T,h⟩
  have hh := h {(1 : M)}
  rw [read_size] at hh
  simp only [half,Multiset.card_singleton,pow_one] at hh
  cases n with
  | zero => norm_num at hh
  | succ n =>
    rw [Nat.cast_succ] at hh
    linarith [Nat.cast_nonneg (α:=ℝ) n]

end
end Inside552

#print axioms Inside552.joined
#print axioms Inside552.weighted
#print axioms Inside552.multiply
#print axioms Inside552.seen_product
#print axioms Inside552.copies
#print axioms Inside552.seen_total
#print axioms Inside552.seen_split
#print axioms Inside552.marker
#print axioms Inside552.finite_bound
#print axioms Inside552.inferred
#print axioms Inside552.counts
#print axioms Inside552.quantum_plain
#print axioms Inside552.plain_and_reverse
#print axioms Inside552.quiet
#print axioms Inside552.alternatives
#print axioms Inside552.seen_power
#print axioms Inside552.nonnegative_character
#print axioms Inside552.dip
#print axioms Inside552.dip_and_reverse
#print axioms Inside552.list_iff
#print axioms Inside552.unsigned_reconstruction
#print axioms Inside552.half_short
#print axioms Inside552.half_quiet
#print axioms Inside552.half_fails
