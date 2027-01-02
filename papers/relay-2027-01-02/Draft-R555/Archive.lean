import Relative

namespace Inside553
open InsideKernel.Reconstruction Inside547 Finset
open scoped ComplexOrder
noncomputable section

variable {M : Type*} [Monoid M] [StarMul M] {S r : Multiset M → ℝ}
variable {I J : Type} [Fintype I] [Fintype J] {k : ℕ}

def quad (H : I → I → ℝ) (c : I → ℝ) :=
  ∑ i, ∑ j, c i * c j * H i j

def Pos (H : I → I → ℝ) := ∀ c, 0 ≤ quad H c

def Solid (S : Multiset M → ℝ) : Prop :=
  ∀ (k : ℕ) {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin k)) (a : I → Fin k → M),
    Pos (fun i j => S (bag (σ i) (σ j) (a i) (a j)))

theorem fixed (a b : Fin k → M) :
    bag 1 1 a b = ∑ i, ({star (a i) * b i} : Multiset M) := by
  classical
  have t (i : Fin k) : InsideKernel.Reconstruction.Top 1 i := by
    intro n
    simp
  simp [bag,t,tour,Function.minimalPeriod_id]

omit [Monoid M] [StarMul M] in
theorem spell (X : Multiset M) :
    ∃ n : ℕ, ∃ x : Fin n → M, (∑ i, ({x i} : Multiset M)) = X := by
  induction X using Multiset.induction_on with
  | empty => exact ⟨0,Fin.elim0,by simp⟩
  | cons x X ih =>
    obtain ⟨n,a,h⟩ := ih
    exact ⟨n+1, Fin.cons x a, by simp [Fin.sum_univ_succ,h]⟩

def normed (S : Multiset M → ℝ) (d : ℝ) (X : Multiset M) := S X / d^X.card

def Idle (r : Multiset M → ℝ) : Prop := ∀ X, r (X+{1}) = r X

variable {d : ℝ}

theorem fixed_pos (hd : 0 < d) (h : Solid S) (a : I → J → M) :
    Pos (fun i j => normed S d (∑ t, ({star (a i t) * a j t} : Multiset M))) := by
  classical
  intro c
  let e := Fintype.equivFin J
  have v := h _ (fun _ : I => (1 : Equiv.Perm (Fin (Fintype.card J))))
    (fun i j => a i (e.symm j)) c
  have aux (i j : I) : (∑ t, ({star (a i t) * a j t} : Multiset M)).card = Fintype.card J := by
    simp [Multiset.card_sum]
  have eq (i j : I) : (∑ t, ({star (a i (e.symm t)) * a j (e.symm t)} : Multiset M)) =
      (∑ t, ({star (a i t) * a j t} : Multiset M)) :=
    e.symm.sum_comp (fun t => ({star (a i t) * a j t} : Multiset M))
  simp only [quad,fixed,eq] at v
  simpa only [quad,normed,aux,← mul_div_assoc,← sum_div] using
    (div_nonneg v (by positivity : 0 ≤ d^Fintype.card J))

open Classical in
def clean (x : M) : Multiset M := if x = 1 then 0 else {x}

omit [StarMul M] in
theorem clean_one : clean (1 : M) = 0 := by simp [clean]

omit [StarMul M] [Fintype J] in
theorem padding (hr : Idle r) (w : J → M) (s : Finset J) (B : Multiset M) :
    r ((∑ j ∈ s, clean (w j)) + B) = r ((∑ j ∈ s, {w j}) + B) := by
  classical
  induction s using Finset.induction_on generalizing B with
  | empty => simp
  | @insert j s hj ih =>
    rw [sum_insert hj, sum_insert hj, add_comm (clean _), add_assoc, ih,
      add_comm ({w j} : Multiset M), add_assoc]
    by_cases h : w j = 1
    · rw [h,clean_one,zero_add,add_comm ({1} : Multiset M),← add_assoc,hr]
    · simp [clean,h]

def SelfBag (X : Multiset M) : Multiset M := X.map fun x => star x * x

omit [Monoid M] [StarMul M] in
theorem map_single (w : J → M) (g : M → M) :
    (∑ i, ({w i} : Multiset M)).map g = ∑ i, ({g (w i)} : Multiset M) := by
  have e : (∑ i, ({w i} : Multiset M)).map g =
      (∑ i, ({w i} : Multiset M).map g) :=
    map_sum (Multiset.mapAddMonoidHom g) _ _
  simp [e]

theorem expanded (hr : Idle r) (v : I → M) (w : J → M) :
    r ((∑ i, clean (star (v i))) + ∑ j, clean (w j)) =
    r ((∑ i, ({v i} : Multiset M)).map star + ∑ j, {w j}) := by
  rw [padding hr,add_comm,padding hr,add_comm]
  rw [map_single]

open Classical in
def copies (r : Multiset M → ℝ) (X : I → Multiset M) (i j : I) :=
  if i = j then r (SelfBag (X i)) else r ((X i).map star + X j)

theorem separated (hd : 0 < d) (h : Solid S) (hr : Idle (normed S d))
    (X : I → Multiset M) : Pos (copies (normed S d) X) := by
  classical
  choose n x hx using fun i => spell (X i)
  let J := (i : I) × Fin (n i)
  let a : I → J → M := fun i t => if i = t.1 then x t.1 t.2 else 1
  have block (i : I) (g : M → M) (hg : g 1 = 1) :
      (∑ t : J, clean (g (a i t))) = ∑ j, clean (g (x i j)) := by
    change (∑ t : (i : I) × Fin (n i), clean (g (a i t))) = _
    rw [Fintype.sum_sigma]
    rw [sum_eq_single_of_mem i (mem_univ i)]
    · simp [a]
    · intro j _ ne
      simp [a,Ne.symm ne,hg,clean_one]
  have eq (i j : I) :
      normed S d (∑ t, ({star (a i t) * a j t} : Multiset M)) =
      copies (normed S d) X i j := by
    have rem := padding hr (fun t : J => star (a i t) * a j t) univ 0
    simp only [add_zero] at rem
    rw [← rem]
    by_cases e : i = j
    · subst j
      rw [block i (fun y => star y * y) (by simp)]
      have u := padding hr (fun z => star (x i z) * x i z) univ 0
      simp only [add_zero] at u
      rw [u]
      simp only [copies,ite_true,SelfBag,← hx i,map_single]
    · have drop (t : J) : clean (star (a i t) * a j t) =
          clean (star (a i t)) + clean (a j t) := by
        by_cases p : i = t.1
        · have z : j ≠ t.1 := fun z => e (p.trans z.symm)
          simp [a,z,clean_one]
        · simp [a,p,clean_one]
      simp only [drop,sum_add_distrib]
      rw [block i star (by simp),block j (fun y => y) rfl,expanded hr,hx,hx]
      simp [copies,e]
  have v := fixed_pos hd h a
  simpa only [eq] using v

def entry (r : Multiset M → ℝ) (A B : Multiset M) := r (A.map star + B)

theorem limiting (q e : ℝ) (h : ∀ n : ℕ, 0 ≤ (n:ℝ)^2*q+n*e) : 0 ≤ q := by
  by_contra! neg
  obtain ⟨n,hn⟩ := exists_nat_gt (e / (-q))
  have lt := (div_lt_iff₀ (neg_pos.mpr neg)).mp hn
  have w : ((n:ℝ)+1)*q+e < 0 := by linarith
  have a := mul_neg_of_pos_of_neg (by positivity : 0 < (n:ℝ)+1) w
  have b := h (n+1)
  push_cast at b
  linarith

theorem moment (hd : 0 < d) (h : Solid S) (hr : Idle (normed S d))
    (X : I → Multiset M) :
    Pos (fun i j => entry (normed S d) (X i) (X j)) := by
  classical
  intro c
  let u := normed S d
  let D := fun i => u (SelfBag (X i)) - entry u (X i) (X i)
  apply limiting _ (∑ i, c i * c i * D i)
  intro n
  let U := fun z : I × Fin n => X z.1
  have e (i j : I × Fin n) : c i.1 * c j.1 * copies u U i j =
      c i.1 * c j.1 * entry u (X i.1) (X j.1) +
      if i = j then c i.1 * c i.1 * D i.1 else 0 := by
    by_cases a : i = j
    · subst j
      simp [copies,U,D]
      ring
    · simp [a,copies,U,entry]
  have pos : 0 ≤ ∑ i, ∑ j, c i.1 * c j.1 * copies u U i j :=
    separated hd h hr U (fun i => c i.1)
  simp only [e,sum_add_distrib, sum_ite_eq,mem_univ,ite_true] at pos
  simp only [Fintype.sum_prod_type,sum_const,card_univ,Fintype.card_fin,
    nsmul_eq_mul,← mul_sum] at pos
  simpa only [quad, mul_assoc, sq, u] using pos

def Whole (r : Multiset M → ℝ) : Prop := ∀ X, r (X.map star) = r X

def Repeat (r : Multiset M → ℝ) : Prop :=
  ∀ Y, Y.card ≤ 2 → r (Y+Y) + r (Y+Y.map star) = 2*r Y*r Y

theorem closed_pair (hw : Whole r) (X Y : Multiset M) :
    r (X.map star + Y.map star) = r (X + Y) := by
  rw [← Multiset.map_add,hw]

theorem echoed (Y : Multiset M) : (Y.map star).map star = Y := by
  simp [Multiset.map_map]

theorem lift_self (hm : ∀ X : Fin 4 → Multiset M, Pos (fun i j => entry r (X i) (X j)))
    (hw : Whole r) (hz : r 0 = 1) (hy : Repeat r) : Short r := by
  refine ⟨hz,?_⟩
  intro X Y card
  let u := r (X+Y) + r (X+Y.map star) - 2*r X*r Y
  have t (n : ℝ) : 0 ≤ r (X.map star + X) + n*(2*u) := by
    have v := hm ![Y,Y.map star,0,X] ![n,n,-2*n*r Y,1]
    have eq1 : r (Y.map star + X) = r (X + Y.map star) := by rw [add_comm]
    have eq2 : r (X.map star + Y) = r (X + Y.map star) := by
      rw [← closed_pair hw X (Y.map star), echoed]
    have eq3 : r (Y + X) = r (X + Y) := by rw [add_comm]
    have eq4 : r (Y.map star + Y) = r (Y + Y.map star) := by rw [add_comm]
    simp [quad,entry,Fin.sum_univ_succ,eq1,eq2,eq3,eq4,closed_pair hw,show ∀ Z, r (Z.map star) = r Z from hw,hz] at v
    dsimp [u]
    linear_combination v + 2*n^2 * hy Y card
  have e := t (-(r (X.map star + X)+1) / (2*u))
  by_contra ne
  have hn : 2*u ≠ 0 := mul_ne_zero (by norm_num) (sub_ne_zero.mpr ne)
  rw [div_mul_cancel₀ _ hn] at e
  linarith

theorem local_short (hd : 0 < d) (h : Solid S) (hr : Idle (normed S d))
    (hw : Whole S) (hz : S 0 = 1) (hy : Repeat S) : Short S := by
  have w : Whole (normed S d) := by intro X; simp [normed,hw X]
  have y : Repeat (normed S d) := by
    intro X hX
    simp only [normed,Multiset.card_add,Multiset.card_map,pow_add,← add_div,hy X hX]
    field_simp
  have v := lift_self (moment hd h hr) w (by simp [normed,hz]) y
  refine ⟨hz,?_⟩
  intro X Y hY
  have u := v.2 X Y hY
  simp only [normed,Multiset.card_add,Multiset.card_map,pow_add,← add_div] at u
  field_simp at u
  linarith

/-- Nonnegative readings in odds against a retained bypass event.
The first two channels name the tag. In the other setting acceptance
depends only on the uncoloured list. Rejection vanishes for identical arms. -/
def Flag (H : I → I → ℝ) : Prop :=
  ∃ accept : (I → ℝ) → ℝ, ∀ p q : I → ℝ, (∀ i, 0 ≤ p i) → (∀ i, 0 ≤ q i) →
    0 ≤ quad H p ∧ 0 ≤ quad H q ∧ 0 ≤ accept (p+q) ∧
    ∃ reject : ℝ, 0 ≤ reject ∧
      quad H p + quad H q = accept (p+q) + reject ∧ (p=q → reject=0)

theorem square_split (H : I → I → ℝ) (p q : I → ℝ) :
    quad H (p+q) + quad H (p-q) = 2*(quad H p + quad H q) := by
  simp only [quad,Pi.add_apply,Pi.sub_apply,← sum_add_distrib,mul_sum]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

theorem twice_quad (H : I → I → ℝ) (p : I → ℝ) : quad H (p+p) = 4*quad H p := by
  simp only [quad,Pi.add_apply,mul_sum]
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  ring

theorem flag_iff (H : I → I → ℝ) : Flag H ↔ Pos H := by
  constructor
  · rintro ⟨accept,t⟩ c
    let p := fun i => c i + |c i|
    let q := fun i => |c i|
    have hp (i) : 0 ≤ p i := by dsimp [p]; linarith [neg_le_abs (c i)]
    have hq (i) : 0 ≤ q i := abs_nonneg _
    have hs (i) : 0 ≤ (p+q) i := add_nonneg (hp i) (hq i)
    have hh (i) : 0 ≤ (p+p) i := add_nonneg (hp i) (hp i)
    have hj (i) : 0 ≤ (q+q) i := add_nonneg (hq i) (hq i)
    obtain ⟨_,_,_,x,hx,u,_⟩ := t (p+p) (q+q) hh hj
    obtain ⟨_,_,_,y,_,v,z⟩ := t (p+q) (p+q) hs hs
    rw [twice_quad,twice_quad,add_add_add_comm p p q q] at u
    have e : p-q = c := by ext i; simp [p,q]
    rw [← e]
    linarith [square_split H p q,z rfl]
  · intro h
    refine ⟨fun r => quad H r / 2,?_⟩
    intro p q _ _
    refine ⟨h p,h q,div_nonneg (h (p+q)) (by norm_num),quad H (p-q)/2,div_nonneg (h _) (by norm_num),?_,?_⟩
    · linarith [square_split H p q]
    · rintro rfl; simp [quad]

def Flags (S : Multiset M → ℝ) : Prop :=
  ∀ (k : ℕ) {I : Type} [Fintype I] (σ : I → Equiv.Perm (Fin k)) (a : I → Fin k → M),
    Flag (fun i j => S (bag (σ i) (σ j) (a i) (a j)))

theorem solid_iff : Flags S ↔ Solid S := by
  simp only [Flags,Solid,flag_iff]

theorem representable {n : ℕ} (T : QuantumWeb M n) :
    Solid (fun s => (record T s).re) := by
  intro k I _ σ a c
  have pos : 0 ≤ Q (fun g => (T.act g).trace) σ a (fun i => ((c i : ℝ) : ℂ)) :=
    T.law.listed k σ a _
  have v := (Complex.nonneg_iff.mp pos).1
  unfold quad
  rw [equal_scores (record_character T) (record_matches T)]
  simpa only [Q,Complex.re_sum,Complex.star_def,Complex.conj_ofReal,
    ← Complex.ofReal_mul,Complex.re_ofReal_mul,record_single] using v

def Basic (S : Multiset M → ℝ) (d : ℝ) : Prop :=
  S 0 = 1 ∧ Whole S ∧ Idle (normed S d) ∧ Repeat S

theorem flag_reconstruction (hd : 0 < d) (size : S {1} = d) :
    Basic S d ∧ Flags S ↔
      ∃ (n : ℕ) (T : QuantumWeb M n), ∀ s, S s = (record T s).re := by
  rw [solid_iff]
  constructor
  · rintro ⟨⟨hz,hw,hr,hy⟩,h⟩
    apply from_records (extend_short (local_short hd h hr hw hz hy))
    intro k I _ σ a c _
    exact h k σ a c
  · rintro ⟨n,T,z⟩
    rw [show S = fun s => (record T s).re from funext z] at size ⊢
    have hc := record_cosine T
    refine ⟨⟨hc.1,cosine_rev hc,?_,fun Y _ => hc.2 Y Y⟩,representable T⟩
    intro X
    have e := hc.2 X {1}
    simp only [Multiset.map_singleton,star_one,size] at e
    have eq : (record T (X+{1})).re = (record T X).re * d := by linarith
    simp only [normed,eq,Multiset.card_add,Multiset.card_singleton,pow_succ]
    field_simp

end
end Inside553

#print axioms Inside553.fixed
#print axioms Inside553.spell
#print axioms Inside553.fixed_pos
#print axioms Inside553.clean_one
#print axioms Inside553.padding
#print axioms Inside553.map_single
#print axioms Inside553.expanded
#print axioms Inside553.separated
#print axioms Inside553.limiting
#print axioms Inside553.moment
#print axioms Inside553.closed_pair
#print axioms Inside553.echoed
#print axioms Inside553.lift_self
#print axioms Inside553.local_short
#print axioms Inside553.square_split
#print axioms Inside553.twice_quad
#print axioms Inside553.flag_iff
#print axioms Inside553.solid_iff
#print axioms Inside553.representable
#print axioms Inside553.flag_reconstruction
