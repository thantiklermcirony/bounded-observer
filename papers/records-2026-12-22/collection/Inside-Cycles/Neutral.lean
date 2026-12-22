import Bath
noncomputable section
open Finset Function

namespace Neutral
variable {n N : ℕ}

abbrev Site (N : ℕ) := Fin N ⊕ Fin N
abbrev Config (n N : ℕ) := Site N → Fin n
abbrev Wave (n N : ℕ) := Config n N → ℂ

abbrev pos (i : Fin N) : Site N := Sum.inl i
abbrev neg (i : Fin N) : Site N := Sum.inr i

def unit (i : Site N) (a b : Fin n) (f : Wave n N) : Wave n N :=
  fun c => if c i = a then f (update c i b) else 0

def closed (f : Wave n N) : Prop :=
  ∀ a b : Fin n, ∀ c : Config n N,
    (∑ i, unit (pos i) a b f c) = ∑ j, unit (neg j) b a f c

def trade (i j : Fin N) (f : Wave n N) : Wave n N :=
  fun c => f (update (update c (pos i) (c (pos j))) (pos j) (c (pos i)))

def pair (i j : Fin N) (f : Wave n N) : Wave n N :=
  fun c => if c (neg j) = c (pos i) then
    (∑ a, f (update (update c (pos i) a) (neg j) a)) / (n : ℂ) else 0

theorem carrier (i j : Fin N) (f : Wave n N) (c : Config n N) :
    (∑ a, unit (pos j) a (c (pos i)) f (update c (pos i) a)) =
      if j = i then (n : ℂ) * f c else trade i j f c := by
  by_cases e : j = i
  · subst j
    simp [unit]
  · simp [unit,e,trade]

theorem partner (hn : 0 < n) (i j : Fin N) (f : Wave n N) (c : Config n N) :
    (∑ a, unit (neg j) (c (pos i)) a f (update c (pos i) a)) =
      (n : ℂ) * pair i j f c := by
  have nz : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  have h : neg j ≠ pos i := by simp [neg,pos]
  by_cases e : c (neg j) = c (pos i)
  · simp only [unit,update_of_ne h,e,ite_true,pair]
    field_simp
  · simp [unit,e,pair]

def signal (i : Fin N) (f : Wave n N) : Wave n N :=
  (∑ j, pair i j f) - f

def swaps (i : Fin N) (f : Wave n N) : Wave n N :=
  ∑ j ∈ univ.erase i, trade i j f

/-- On every globally neutral wave, a sum of local comparisons
equals the sum of exchanges on just one side divided by n. -/
theorem bridge (hn : 0 < n) (i : Fin N) (f : Wave n N) (h : closed f) :
    (n : ℂ) • signal i f = swaps i f := by
  funext c
  have q := Finset.sum_congr (s₁ := univ) (s₂ := univ) rfl
    (fun a _ => h a (c (pos i)) (update c (pos i) a))
  conv_lhs at q => rw [Finset.sum_comm]
  conv_rhs at q => rw [Finset.sum_comm]
  simp only [carrier,partner hn,← Finset.mul_sum] at q
  rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i)] at q
  simp only [ite_true] at q
  rw [Finset.sum_congr (s₁ := univ.erase i) (s₂ := univ.erase i) rfl
    (fun j hj => ite_eq_right (Finset.ne_of_mem_erase hj))] at q
  simp only [signal,swaps,Pi.smul_apply,smul_eq_mul,Pi.sub_apply,Finset.sum_apply,mul_sub]
  exact sub_eq_iff_eq_add'.mpr q.symm


end Neutral

#print axioms Neutral.carrier
#print axioms Neutral.partner
#print axioms Neutral.bridge
