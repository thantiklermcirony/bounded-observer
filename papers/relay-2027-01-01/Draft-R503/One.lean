import InsideKernel.Tensor
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Module

open InsideKernel.Reconstruction

namespace One503

variable {C : Type*} [Ring C] [Algebra ℝ C] [StarRing C] [StarModule ℝ C]
variable {S : C →ₗ[ℝ] ℝ} {A B : StarSubalgebra ℝ C}

structure Faith (S : C →ₗ[ℝ] ℝ) : Prop where
  cyc : ∀ a b, S (a * b) = S (b * a)
  echo : ∀ a, S (star a) = S a
  pos : ∀ a, a ≠ 0 → 0 < S (star a * a)

def Across (A B : StarSubalgebra ℝ C) : Prop :=
  ∀ a ∈ A, ∀ b ∈ B, a * b = b * a

def Spans (A B : StarSubalgebra ℝ C) : Prop :=
  ∀ x : C, x ∈ Submodule.span ℝ {z | ∃ a ∈ A, ∃ b ∈ B, z = a*b}

def Seen (S : C →ₗ[ℝ] ℝ) (A B : StarSubalgebra ℝ C) : Prop :=
  ∃ x ∈ A, ∃ y ∈ B, star x = -x ∧ star y = -y ∧ S (x*y) ≠ 0

def Aligned (A B : StarSubalgebra ℝ C) : Prop :=
  ∃ J ∈ A, J ∈ B ∧ J*J = -1 ∧ star J = -J

omit [StarModule ℝ C] in
theorem zero (H : Faith S) {d : C} (h : S (star d * d) = 0) : d = 0 := by
  by_contra h0
  exact absurd h (H.pos d h0).ne'

theorem turn (gen : Spans A B) {z : C}
    (ca : ∀ a ∈ A, z*a=a*z) (cb : ∀ b ∈ B, z*b=b*z) (x : C) : z*x=x*z := by
  induction gen x using Submodule.span_induction with
  | mem y h =>
    obtain ⟨a, ha, b, hb, rfl⟩ := h
    rw [← mul_assoc, ca a ha, mul_assoc, cb b hb, mul_assoc]
  | zero => simp
  | add a b _ _ ha hb => rw [mul_add, add_mul, ha, hb]
  | smul c a _ h => rw [mul_smul_comm, smul_mul_assoc, h]

omit [StarModule ℝ C] in
theorem represent (H : Faith S) [FiniteDimensional ℝ C] (P : Submodule ℝ C) (hP : ∀ x ∈ P, star x ∈ P)
    (g : C →ₗ[ℝ] ℝ) : ∃ j ∈ P, ∀ x ∈ P, S (j * x) = g x := by
  refine riesz_aux ((LinearMap.mul ℝ C).compr₂ S) P (fun j hj h => zero H ?_) g
  rw [H.cyc]
  exact h (star j) (hP j hj)

/-- Whatever in `B` changes sign under the echo, and is seen from `A`, leaves a mark inside `A`. -/
theorem mark (H : Faith S) (comm : Across A B) [FiniteDimensional ℝ C] {y : C} (hy : y ∈ B) (hs : star y = -y) :
    ∃ j ∈ A, star j = -j ∧ (∀ a ∈ A, j * a = a * j) ∧ ∀ x ∈ A, S (j * x) = S (x * y) := by
  obtain ⟨j, hj, key⟩ := represent H A.toSubalgebra.toSubmodule (fun x hx => star_mem (s := A) hx)
    (S.comp (LinearMap.mulRight ℝ y))
  change j ∈ A at hj
  replace key : ∀ x ∈ A, S (j * x) = S (x * y) := key
  refine ⟨j, hj, ?_, fun a ha => ?_, key⟩
  · have hd : star j + j ∈ A := add_mem (star_mem hj) hj
    have h0 : ∀ x ∈ A, S ((star j + j) * x) = 0 := fun x hx => by
      have e : S (star j * x) = - S (x * y) := by
        rw [← H.echo, star_mul, star_star, H.cyc, key _ (star_mem hx), ← H.echo, star_mul, star_star,
          hs, H.cyc, mul_neg, map_neg]
      rw [add_mul, map_add, e, key x hx, neg_add_cancel]
    have := zero H (d := star j + j) (by rw [H.cyc]; exact h0 _ (star_mem hd))
    exact eq_neg_of_add_eq_zero_left this
  · have hd : j * a - a * j ∈ A := sub_mem (mul_mem hj ha) (mul_mem ha hj)
    have h0 : ∀ x ∈ A, S ((j * a - a * j) * x) = 0 := fun x hx => by
      have e1 : S (j * a * x) = S (a * x * y) := by rw [mul_assoc, key _ (mul_mem ha hx)]
      have e2 : S (a * j * x) = S (a * x * y) := by
        rw [mul_assoc, H.cyc, mul_assoc, key _ (mul_mem hx ha), mul_assoc, H.cyc, mul_assoc,
          ← comm x hx y hy, ← mul_assoc]
      rw [sub_mul, map_sub, e1, e2, sub_self]
    exact sub_eq_zero.mp (zero H (by rw [H.cyc]; exact h0 _ (star_mem hd)))

theorem factor (H : Faith S) [FiniteDimensional ℝ C] (hU : Undivided A)
    {a b : C} (ha : a ∈ A) (sb : star b = b) (cb : ∀ x ∈ A, x*b = b*x) :
    S (a*b)*S 1 = S a * S b := by
  obtain ⟨j, hj, key⟩ := riesz_aux ((LinearMap.mul ℝ C).compr₂ S) A.toSubalgebra.toSubmodule
    (fun j hj h => zero H (by rw [H.cyc]; exact h (star j) (star_mem (s := A) hj)))
    (S.comp (LinearMap.mulRight ℝ b))
  change j ∈ A at hj
  replace key : ∀ x ∈ A, S (j * x) = S (x * b) := key
  have sj : star j = j := by
    have hd : star j - j ∈ A := sub_mem (star_mem hj) hj
    have h0 : ∀ x ∈ A, S ((star j - j) * x) = 0 := fun x hx => by
      have e : S (star j * x) = S (x * b) := by
        rw [← H.echo, star_mul, star_star, H.cyc, key _ (star_mem hx), ← H.echo, star_mul,
          star_star, sb, H.cyc]
      rw [sub_mul, map_sub, e, key x hx, sub_self]
    exact sub_eq_zero.mp (zero H (by rw [H.cyc]; exact h0 _ (star_mem hd)))
  have cj : ∀ a ∈ A, j * a = a * j := fun a ha => by
    have hd : j * a - a * j ∈ A := sub_mem (mul_mem hj ha) (mul_mem ha hj)
    have h0 : ∀ x ∈ A, S ((j * a - a * j) * x) = 0 := fun x hx => by
      have e1 : S (j * a * x) = S (a * x * b) := by rw [mul_assoc, key _ (mul_mem ha hx)]
      have e2 : S (a * j * x) = S (a * x * b) := by
        rw [mul_assoc, H.cyc, mul_assoc, key _ (mul_mem hx ha), mul_assoc, H.cyc, mul_assoc,
          ← cb x hx, ← mul_assoc]
      rw [sub_mul, map_sub, e1, e2, sub_self]
    exact sub_eq_zero.mp (zero H (by rw [H.cyc]; exact h0 _ (star_mem hd)))
  obtain ⟨r, rfl⟩ := hU j hj sj cj
  have val : ∀ x ∈ A, S (x * b) = r * S x := fun x hx => by
    rw [← key x hx, smul_mul_assoc, one_mul, map_smul, smul_eq_mul]
  have h1 := val 1 (one_mem A)
  rw [one_mul] at h1
  rw [val a ha, h1]; ring

theorem localUnit (H : Faith S) [FiniteDimensional ℝ C] (comm : Across A B)
    (hU : Undivided A) (sees : Seen S A B) :
    ∃ J ∈ A, J*J = -1 ∧ star J = -J ∧ ∀ a ∈ A, J*a=a*J := by
  obtain ⟨x,hx,y,hy,_,sy,h⟩ := sees
  obtain ⟨j,hj,sj,cj,key⟩ := mark H comm hy sy
  have j0 : j ≠ 0 := by
    intro hz
    apply h
    rw [← key x hx, hz, zero_mul, map_zero]
  have one0 : (1 : C) ≠ 0 := fun h => j0 (by rw [← mul_one j, h, mul_zero])
  have S1 : 0 < S 1 := by
    have := H.pos 1 one0
    rwa [star_one, one_mul] at this
  obtain ⟨r, hr⟩ := hU (j * j) (mul_mem hj hj) (by rw [star_mul, sj, neg_mul_neg]) fun a ha => by
    rw [mul_assoc, cj a ha, ← mul_assoc, cj a ha, mul_assoc]
  have hr0 : r < 0 := by
    have := H.pos j j0
    rw [sj, neg_mul, hr, map_neg, map_smul, smul_eq_mul] at this
    nlinarith
  set q := (Real.sqrt (-r))⁻¹ with hq
  have hqq : q * q * r = -1 := by
    have h1 : Real.sqrt (-r) * Real.sqrt (-r) = -r := Real.mul_self_sqrt (by linarith)
    have h2 : Real.sqrt (-r) ≠ 0 := (Real.sqrt_pos.mpr (by linarith)).ne'
    rw [hq]; field_simp; nlinarith
  have hJJ : (q • j) * (q • j) = -1 := by
    rw [smul_mul_smul_comm, hr, smul_smul, hqq, neg_one_smul]
  have sJ : star (q • j) = -(q • j) := by rw [star_smul, sj, smul_neg, star_trivial]
  have cJ : ∀ a ∈ A, (q • j) * a = a * (q • j) := fun a ha => by
    rw [smul_mul_assoc, mul_smul_comm, cj a ha]
  have hJ : q • j ∈ A := SMulMemClass.smul_mem q hj
  exact ⟨q • j,hJ,hJJ,sJ,cJ⟩

omit [StarModule ℝ C] in
theorem shiftTrace (H : Faith S) {w z : C} {r : ℝ} (hr : 0 < r)
    (hw : ∀ x, w*x=x*w) (sw : star w = w)
    (h : w+w = star z*z + r • (1:C)) :
    Faith (S.comp (LinearMap.mulLeft ℝ w)) := by
  constructor
  · intro a b
    change S (w*(a*b)) = S (w*(b*a))
    rw [← mul_assoc, H.cyc (w*a), ← mul_assoc, ← hw b, mul_assoc]
  · intro a
    change S (w*star a) = S (w*a)
    rw [← H.echo (w*star a), star_mul, star_star, sw, hw]
  · intro a ha
    change 0 < S (w*(star a*a))
    have h1 := mul_pos hr (H.pos a ha)
    have h2 : 0 ≤ S (star (a*star z) * (a*star z)) := by
      by_cases hh : a*star z = 0
      · rw [hh, mul_zero, map_zero]
      exact (H.pos _ hh).le
    rw [star_mul, star_star, ← mul_assoc, H.cyc _ (star z), ← mul_assoc,
      ← mul_assoc, mul_assoc (star z*z)] at h2
    have e := congrArg (fun v : C => S (v*(star a*a))) h
    change S ((w+w)*(star a*a)) = S ((star z*z+r • (1:C))*(star a*a)) at e
    rw [add_mul, add_mul, smul_mul_assoc, one_mul, map_add, map_add, map_smul,
      smul_eq_mul] at e
    linarith

omit [StarModule ℝ C] in
theorem reweight (H : Faith S) (s1 : 0 < S 1) {J K : C}
    (cJ : ∀ a, J*a=a*J) (cK : ∀ a, K*a=a*K)
    (sJ : star J = -J) (sK : star K = -K) (hJ : J*J = -1)
    (proj : S (K*K) = S (K*J)) (sc : ∃ t : ℝ, K*K=t • (1:C))
    (hne : J ≠ K) : Faith (S.comp (LinearMap.mulLeft ℝ (1+J*K))) := by
  obtain ⟨t, ht⟩ := sc
  have e : star (J-K)*(J-K) = 1 + J*K + K*J - K*K := by
    rw [star_sub, sJ, sK, sub_mul, mul_sub, mul_sub, neg_mul, hJ]
    noncomm_ring
  have h : 0 < 1+t := by
    have hp := H.pos (J-K) (sub_ne_zero.mpr hne)
    rw [e, map_sub, map_add, map_add, cJ K, ← proj, ht, map_smul, smul_eq_mul] at hp
    apply pos_of_mul_pos_left _ s1.le
    nlinarith
  refine shiftTrace H (z := J-K) h (fun a => ?_) ?_ ?_
  · rw [add_mul, mul_add, one_mul, mul_one, mul_assoc, cK a, ← mul_assoc, cJ a, mul_assoc]
  · rw [star_add, star_one, star_mul, sJ, sK, neg_mul_neg, cK J]
  · rw [e, cK J, ht, add_smul, one_smul]
    abel

theorem agreement (H : Faith S) [FiniteDimensional ℝ C] (s1 : 0 < S 1)
    (comm : Across A B) (gen : Spans A B) (ua : Undivided A) (ub : Undivided B)
    (witness : ∀ R : C →ₗ[ℝ] ℝ, Faith R → Seen R A B) :
    Aligned A B := by
  obtain ⟨J, ja, jj, sj, cj⟩ := localUnit H comm ua (witness S H)
  have cJ := turn gen cj (fun b hb => comm J ja b hb)
  obtain ⟨K, kb, sk, ck, key⟩ := mark H (A := B) (B := A)
    (fun y hy x hx => (comm x hx y hy).symm) ja sj
  have cK := turn gen (fun a ha => (comm a ha K kb).symm) ck
  by_cases eq : J=K
  · exact ⟨J,ja,eq.symm ▸ kb,jj,sj⟩
  have sc := ub (K*K) (mul_mem kb kb) (by rw [star_mul, sk, neg_mul_neg])
    (fun a ha => by rw [mul_assoc, cK a, ← mul_assoc, cK a, mul_assoc])
  obtain ⟨x,hx,y,hy,_,sy,bad⟩ := witness _ (reweight H s1 cJ cK sj sk jj (key K kb) sc eq)
  change S ((1+J*K)*(x*y)) ≠ 0 at bad
  have zJ : star (J*y) = J*y := by rw [star_mul, sj, sy, neg_mul_neg, cJ y]
  have zK : star (K*y) = K*y := by rw [star_mul, sk, sy, neg_mul_neg, cK y]
  have fJ := factor H ua (mul_mem ja hx) zJ (fun a ha => by
    rw [← mul_assoc, ← cJ a, mul_assoc, comm a ha y hy, mul_assoc])
  have fK := factor H ua (mul_mem ja hx) zK (fun a ha => by
    rw [← mul_assoc, ← cK a, mul_assoc, comm a ha y hy, mul_assoc])
  have equal : S ((J*x)*(J*y)) = S ((J*x)*(K*y)) := by
    apply mul_right_cancel₀ s1.ne'
    rw [fJ, fK, key y hy, cJ y]
  have e1 : (J*x)*(J*y) = -(x*y) := by
    rw [← mul_assoc, mul_assoc J x J, ← cJ x, ← mul_assoc, jj, neg_one_mul, neg_mul]
  have e2 : (J*x)*(K*y) = (J*K)*(x*y) := by
    rw [← mul_assoc, mul_assoc J x K, ← cK x, ← mul_assoc, mul_assoc (J*K)]
  rw [e1,e2,map_neg] at equal
  exfalso
  apply bad
  rw [add_mul, one_mul, map_add, ← equal, add_neg_cancel]

def Visible (A B : StarSubalgebra ℝ C) : Prop :=
  ∃ u ∈ A, ∃ v ∈ B, star u = -u ∧ star v = -v ∧
    ∀ R : C →ₗ[ℝ] ℝ, Faith R → ∃ a ∈ A, ∃ b ∈ B,
      star a = a ∧ star b = b ∧ R ((u*v)*(a*b)) ≠ 0

theorem exchange (H : Faith S) (comm : Across A B)
    {u a w : C} (ha : a ∈ A) (hw : w ∈ B) :
    S ((u*a+a*u)*w) = 2 * S (u*a*w) := by
  have he : S (a*u*w) = S (u*a*w) := by
    rw [mul_assoc, H.cyc a, mul_assoc, ← comm a ha w hw, mul_assoc]
  rw [add_mul, map_add, he, two_mul]

theorem visibleSeen (H : Faith S) (comm : Across A B)
    (vis : Visible A B) : Seen S A B := by
  obtain ⟨u,hu,v,hv,su,sv,test⟩ := vis
  obtain ⟨a,ha,b,hb,sa,sb,h⟩ := test S H
  have h1 := exchange H comm (u := u) ha (add_mem (mul_mem hv hb) (mul_mem hb hv))
  have rev : Across B A := fun x hx y hy => (comm y hy x hx).symm
  have h2 := exchange H rev (u := v) hb (mul_mem hu ha)
  refine ⟨u*a+a*u, add_mem (mul_mem hu ha) (mul_mem ha hu),
    v*b+b*v, add_mem (mul_mem hv hb) (mul_mem hb hv), ?_, ?_, ?_⟩
  · rw [star_add, star_mul, star_mul, su, sa, neg_mul, mul_neg, add_comm, neg_add]
  · rw [star_add, star_mul, star_mul, sv, sb, neg_mul, mul_neg, add_comm, neg_add]
  · rw [h1, H.cyc (u*a), h2, H.cyc (v*b)]
    rw [mul_assoc u v, ← mul_assoc v a, ← comm a ha v hv, mul_assoc a, ← mul_assoc u] at h
    exact mul_ne_zero (by norm_num) (mul_ne_zero (by norm_num) h)

theorem whole (H : Faith S) (comm : Across A B) (gen : Spans A B)
    (same : Aligned A B) : Held S A B := by
  obtain ⟨J, ja, jb, jj, sj⟩ := same
  refine ⟨H.cyc,H.echo,H.pos,comm,?_⟩
  let L := Submodule.span ℝ {x : C | ∃ a ∈ A, ∃ b ∈ B, star a = a ∧ star b = b ∧ x = a * b}
  have double : ∀ x : C, x+star x ∈ L := by
    intro x
    induction gen x using Submodule.span_induction with
    | mem y h =>
      obtain ⟨a, ha, b, hb, rfl⟩ := h
      have h1 : (a+star a)*(b+star b) ∈ L := by
        apply Submodule.subset_span
        exact ⟨_,add_mem ha (star_mem ha),_,add_mem hb (star_mem hb),
          by rw [star_add, star_star, add_comm],by rw [star_add, star_star, add_comm],rfl⟩
      have h2 : (J*(a-star a))*(J*(b-star b)) ∈ L := by
        apply Submodule.subset_span
        refine ⟨_,mul_mem ja (sub_mem ha (star_mem ha)),_,mul_mem jb (sub_mem hb (star_mem hb)),?_,?_,rfl⟩
        · rw [star_mul,star_sub,star_star,sj,mul_neg,← neg_mul,neg_sub,
            comm _ (sub_mem ha (star_mem ha)) J jb]
        · rw [star_mul,star_sub,star_star,sj,mul_neg,← neg_mul,neg_sub,
            comm J ja _ (sub_mem hb (star_mem hb))]
      have hh := sub_mem h1 h2
      have e : (a+star a)*(b+star b) - (J*(a-star a))*(J*(b-star b)) =
          (a*b+star (a*b))+(a*b+star (a*b)) := by
        rw [star_mul, ← comm _ (star_mem ha) _ (star_mem hb),
          ← mul_assoc _ J (b-star b), mul_assoc J _ J, comm _ (sub_mem ha (star_mem ha)) J jb,
          ← mul_assoc J J, jj]
        noncomm_ring
      rw [e, ← two_smul ℝ] at hh
      have ht := L.smul_mem (2⁻¹:ℝ) hh
      rw [smul_smul, inv_mul_cancel₀ (by norm_num : (2:ℝ) ≠ 0), one_smul] at ht
      exact ht
    | zero => simp
    | add a b _ _ ha hb =>
      rw [star_add, add_add_add_comm]
      exact add_mem ha hb
    | smul c a _ h =>
      rw [star_smul, star_trivial, ← smul_add]
      exact L.smul_mem c h
  intro x hx
  have h := double x
  rw [hx, ← two_smul ℝ] at h
  have ht := L.smul_mem (2⁻¹:ℝ) h
  rw [smul_smul, inv_mul_cancel₀ (by norm_num : (2:ℝ) ≠ 0), one_smul] at ht
  exact ht

theorem oneQuestion (H : Faith S) [FiniteDimensional ℝ C] (s1 : 0 < S 1)
    (comm : Across A B) (gen : Spans A B) (ua : Undivided A) (ub : Undivided B)
    (vis : Visible A B) : Aligned A B ∧ Held S A B := by
  have h := agreement H s1 comm gen ua ub (fun _ h => visibleSeen h comm vis)
  exact ⟨h,whole H comm gen h⟩

def State (p : C →ₗ[ℝ] ℝ) : Prop :=
  p 1 = 1 ∧ (∀ a, p (star a) = p a) ∧ ∀ a, 0 ≤ p (star a*a)

def Agrees (A B : StarSubalgebra ℝ C) (p q : C →ₗ[ℝ] ℝ) : Prop :=
  ∀ a ∈ A, ∀ b ∈ B, star a = a → star b = b → p (a*b) = q (a*b)

def Resolves (A B : StarSubalgebra ℝ C) (z : C) : Prop :=
  ∀ p q : C →ₗ[ℝ] ℝ, State p → State q → Agrees A B p q →
    p z = 1 → q z = -1 → False

omit [StarModule ℝ C] in
theorem sector (H : Faith S) (s1 : 0 < S 1) {z : C}
    (sz : star z = z) (zz : z*z = 1) (hz : S z = 0) :
    ∃ p : C →ₗ[ℝ] ℝ, State p ∧ p z = 1 ∧
      ∀ x : C, p x = (S x + S (z*x)) / S 1 := by
  let p := (S 1)⁻¹ • (S.comp (LinearMap.mulLeft ℝ (1+z)))
  have hp : ∀ x : C, p x = (S x + S (z*x)) / S 1 := by
    intro x
    change (S 1)⁻¹ * S ((1+z)*x) = _
    rw [add_mul, one_mul, map_add, div_eq_mul_inv, mul_comm]
  have ht : star (1+z) = 1+z := by rw [star_add, star_one, sz]
  refine ⟨p, ⟨?_, ?_, ?_⟩, ?_, hp⟩
  · rw [hp, mul_one, hz, add_zero, div_self s1.ne']
  · intro x
    rw [hp, hp, H.echo, ← H.echo (z*star x), star_mul, star_star, sz, H.cyc x]
  · intro a
    have h : 0 ≤ S (star (a*(1+z)) * (a*(1+z))) := by
      by_cases hh : a*(1+z) = 0
      · rw [hh,mul_zero,map_zero]
      exact (H.pos _ hh).le
    have d : (1+z)*(1+z) = (1+z)+(1+z) := by
      rw [add_mul, one_mul, mul_add, zz, mul_one]
      abel
    rw [star_mul, ht, ← mul_assoc, H.cyc _ (1+z), ← mul_assoc,
        ← mul_assoc, d, mul_assoc, add_mul, map_add] at h
    have hh : 0 ≤ S ((1+z)*(star a*a)) := by linarith
    rw [add_mul, one_mul, map_add] at hh
    rw [hp]
    exact div_nonneg hh s1.le
  · rw [hp, zz, hz, zero_add, div_self s1.ne']

theorem noOpposites (H : Faith S) [FiniteDimensional ℝ C] (s1 : 0 < S 1)
    (comm : Across A B) (gen : Spans A B) (ua : Undivided A) (ub : Undivided B)
    {u v : C} (hu : u ∈ A) (hv : v ∈ B) (su : star u = -u) (sv : star v = -v)
    (uu : u*u = -1) (vv : v*v = -1) :
    Resolves A B (u*v) ↔ Aligned A B ∧ Held S A B := by
  have sz : star (u*v) = u*v := by rw [star_mul, su, sv, neg_mul_neg, comm u hu v hv]
  have zz : (u*v)*(u*v) = 1 := by
    rw [← mul_assoc, mul_assoc u v u, ← comm u hu v hv, ← mul_assoc, uu,
      neg_one_mul, neg_mul, vv, neg_neg]
  constructor
  · intro res
    apply oneQuestion H s1 comm gen ua ub
    refine ⟨u,hu,v,hv,su,sv,?_⟩
    intro R hr
    by_contra miss
    push Not at miss
    have ht : 0 < R 1 := by
      have k : (1:C) ≠ 0 := fun bad => by rw [bad,map_zero] at s1; exact lt_irrefl _ s1
      have g := hr.pos 1 k
      rwa [star_one, one_mul] at g
    have h0 := miss 1 (one_mem A) 1 (one_mem B) (star_one C) (star_one C)
    rw [one_mul, mul_one] at h0
    obtain ⟨p,ps,pp,pe⟩ := sector hr ht sz zz h0
    obtain ⟨q,qs,qq,qe⟩ := sector hr ht (z := -(u*v))
      (by rw [star_neg, sz]) (by rw [neg_mul_neg, zz]) (by rw [map_neg,h0,neg_zero])
    rw [map_neg] at qq
    refine res p q ps qs ?_ pp (by linarith)
    intro a ha b hb sa sb
    rw [pe,qe,neg_mul,map_neg,miss a ha b hb sa sb,neg_zero]
  · rintro ⟨_,hold⟩ p q _ _ agree ep eq
    have same : ∀ x : C, star x = x → p x = q x := by
      intro x hx
      have hspan := hold.overlaps x hx
      clear hx
      induction hspan using Submodule.span_induction with
      | mem y h =>
        obtain ⟨a,ha,b,hb,sa,sb,rfl⟩ := h
        exact agree a ha b hb sa sb
      | zero => rw [map_zero,map_zero]
      | add a b _ _ ha hb => rw [map_add,map_add,ha,hb]
      | smul c a _ h => rw [map_smul,map_smul,h]
    linarith [same (u*v) sz]

def Fixed (p u : C) : Prop := p*u=p ∨ p*u= -p

def Fine (A : StarSubalgebra ℝ C) (p u : C) : Prop :=
  ∀ x ∈ A, star x = x → x*x = 1 → x*u=u*x → x*p=p*x → Fixed p x

theorem productNonzero (H : Faith S) [FiniteDimensional ℝ C]
    (comm : Across A B) (ua : Undivided A) {p q : C} (pa : p ∈ A) (qb : q ∈ B)
    (ps : star p = p) (qs : star q = q) (pp : p*p=p) (qq : q*q=q)
    (pn : p ≠ 0) (qn : q ≠ 0) : S (p*q) ≠ 0 := by
  have hp := H.pos p pn
  have hq := H.pos q qn
  rw [ps,pp] at hp
  rw [qs,qq] at hq
  have e := factor H ua pa qs (fun a ha => comm a ha q qb)
  intro h
  rw [h,zero_mul] at e
  exact (mul_pos hp hq).ne e

theorem localFixed {p u j : C} (fine : Fine A p u) (ja : j ∈ A) (hu : u ∈ A)
    (sj : star j = -j) (su : star u = -u) (jj : j*j= -1) (uu : u*u= -1)
    (cj : j*u=u*j) (cp : j*p=p*j) (pu : p*u=u*p) : Fixed p (j*u) := by
  apply fine (j*u) (mul_mem ja hu)
  · rw [star_mul,su,sj,neg_mul_neg,cj]
  · rw [← mul_assoc, mul_assoc j u j, ← cj, ← mul_assoc, jj, neg_one_mul,
        neg_mul, uu, neg_neg]
  · rw [← mul_assoc u j u, ← cj]
  · rw [mul_assoc j u p, ← pu, ← mul_assoc, cp, mul_assoc]

theorem oneFilter (H : Faith S) [FiniteDimensional ℝ C] (s1 : 0 < S 1)
    (comm : Across A B) (gen : Spans A B) (ua : Undivided A) (ub : Undivided B)
    {u v p q : C} (hu : u ∈ A) (hv : v ∈ B) (su : star u = -u) (sv : star v = -v)
    (uu : u*u = -1) (vv : v*v = -1) (pa : p ∈ A) (qb : q ∈ B)
    (ps : star p = p) (qs : star q = q) (pp : p*p=p) (qq : q*q=q)
    (pn : p ≠ 0) (qn : q ≠ 0) (pu : p*u=u*p) (qv : q*v=v*q)
    (fineA : Fine A p u) (fineB : Fine B q v) :
    Fixed (p*q) (u*v) ↔ Aligned A B ∧ Held S A B := by
  constructor
  · intro f
    have h : Aligned A B := by
      apply agreement H s1 comm gen ua ub
      intro R hr
      refine ⟨p*u,mul_mem pa hu,q*v,mul_mem qb hv,?_,?_,?_⟩
      · rw [star_mul,su,ps,neg_mul,pu]
      · rw [star_mul,sv,qs,neg_mul,qv]
      · have nz := productNonzero hr comm ua pa qb ps qs pp qq pn qn
        rw [← mul_assoc, mul_assoc p u q, comm u hu q qb, ← mul_assoc, mul_assoc (p*q)]
        rcases f with e|e
        · rwa [e]
        · rwa [e,map_neg,neg_ne_zero]
    exact ⟨h,whole H comm gen h⟩
  · rintro ⟨⟨j,ja,jb,jj,sj⟩,_⟩
    have a := localFixed fineA ja hu sj su jj uu (comm u hu j jb).symm (comm p pa j jb).symm pu
    have b := localFixed fineB jb hv sj sv jj vv (comm j ja v hv) (comm j ja q qb) qv
    have e : (p*(j*u))*(q*(j*v)) = -((p*q)*(u*v)) := by
      rw [← mul_assoc, mul_assoc p (j*u) q, comm _ (mul_mem ja hu) q qb,
          ← mul_assoc p q (j*u), mul_assoc (p*q) (j*u) (j*v), ← mul_assoc (j*u) j v, mul_assoc j u j,
          comm u hu j jb, ← mul_assoc j j u, jj, neg_one_mul, neg_mul, mul_neg]
    unfold Fixed
    rcases a with a|a <;> rcases b with b|b <;> rw [a,b] at e
    · exact Or.inr (by rw [← neg_neg ((p*q)*(u*v)), ← e])
    · rw [mul_neg,neg_inj] at e
      exact Or.inl e.symm
    · rw [neg_mul,neg_inj] at e
      exact Or.inl e.symm
    · rw [neg_mul_neg] at e
      exact Or.inr (by rw [← neg_neg ((p*q)*(u*v)), ← e])

end One503

#print axioms One503.zero
#print axioms One503.turn
#print axioms One503.represent
#print axioms One503.mark
#print axioms One503.factor
#print axioms One503.localUnit
#print axioms One503.shiftTrace
#print axioms One503.reweight
#print axioms One503.agreement
#print axioms One503.exchange
#print axioms One503.visibleSeen
#print axioms One503.whole
#print axioms One503.oneQuestion
#print axioms One503.sector
#print axioms One503.noOpposites
#print axioms One503.productNonzero
#print axioms One503.localFixed
#print axioms One503.oneFilter
