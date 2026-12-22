import Neutral
noncomputable section
open Neutral Finset Function
namespace Boundary
variable {n N : ℕ}

def delta (a b : Fin n) (f : Wave n N) : Wave n N :=
  fun c => (∑ i, unit (pos i) a b f c) - (∑ j, unit (neg j) b a f c)

def inner (f g : Wave n N) : ℂ := ∑ c, star (f c) * g c

def change (i : Site N) (a b : Fin n) (c : Config n N) : Config n N :=
  update c i (Equiv.swap a b (c i))

theorem invol (i : Site N) (a b : Fin n) : Involutive (change i a b) := by
  intro c
  simp [change]

theorem adj (i : Site N) (a b : Fin n) (f g : Wave n N) :
    inner (unit i a b f) g = inner f (unit i b a g) := by
  rw [inner,inner]
  apply Fintype.sum_equiv (invol i a b).toPerm
  intro c
  change _ = star (f (change i a b c)) * unit i b a g (change i a b c)
  by_cases h : c i = a
  · simp [unit,change,h,show update c i a = c by rw [← h,update_eq_self]]
  · have t : Equiv.swap a b (c i) ≠ b := by
      exact fun e => h ((Equiv.swap a b).injective (e.trans (Equiv.swap_apply_left a b).symm))
    simp [unit,change,h,t]

theorem charge_adj (a b : Fin n) (f g : Wave n N) :
    inner (delta a b f) g = inner f (delta b a g) := by
  have l (site : Fin N → Site N) (u v : Fin n) :
      (∑ c, (∑ i, star (unit (site i) u v f c)) * g c) =
        ∑ c, star (f c) * ∑ i, unit (site i) v u g c := by
    simp only [sum_mul,mul_sum]
    conv_lhs => rw [Finset.sum_comm]
    conv_rhs => rw [Finset.sum_comm]
    exact Finset.sum_congr rfl fun i _ => adj (site i) u v f g
  simp only [inner,delta,star_sub,star_sum,sub_mul,mul_sub,Finset.sum_sub_distrib,l]

def lap (f : Wave n N) : Wave n N := fun c => ∑ a, ∑ b, delta b a (delta a b f) c

theorem energy (f : Wave n N) :
    (inner f (lap f)).re = ∑ a, ∑ b, ∑ c, ‖delta a b f c‖^2 := by
  have e : inner f (lap f) = ∑ a, ∑ b, inner (delta a b f) (delta a b f) := by
    simp only [charge_adj]
    simp only [inner,lap,Finset.mul_sum]
    conv_lhs => rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro a _
    rw [Finset.sum_comm]
  rw [e]
  have g (x : ℂ) : (star x * x).re = ‖x‖^2 := by
    rw [mul_comm,Blind.sq,Complex.ofReal_re]
  simp only [inner,Complex.re_sum,g]

def tradeR (i j : Fin N) (f : Wave n N) : Wave n N :=
  fun c => f (update (update c (neg i) (c (neg j))) (neg j) (c (neg i)))

def pairR (i j : Fin N) (f : Wave n N) : Wave n N :=
  fun c => if c (pos j) = c (neg i) then
    (∑ a, f (update (update c (neg i) a) (pos j) a)) / (n : ℂ) else 0

theorem carrierR (i j : Fin N) (f : Wave n N) (c : Config n N) :
    (∑ a, unit (neg j) a (c (neg i)) f (update c (neg i) a)) =
      if j = i then (n : ℂ) * f c else tradeR i j f c := by
  by_cases e : j = i
  · subst j
    simp [unit]
  · simp [unit,e,tradeR]

theorem partnerR (hn : 0 < n) (i j : Fin N) (f : Wave n N) (c : Config n N) :
    (∑ a, unit (pos j) (c (neg i)) a f (update c (neg i) a)) =
      (n : ℂ) * pairR i j f c := by
  have nz : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  have h : pos j ≠ neg i := by simp [pos,neg]
  by_cases e : c (pos j) = c (neg i)
  · simp only [unit,update_of_ne h,e,ite_true,pairR]
    field_simp
  · simp [unit,e,pairR]

def rowL (i : Fin N) (f : Wave n N) : Wave n N :=
  fun c => (n : ℂ)*f c + ∑ j ∈ univ.erase i, trade i j f c - (n : ℂ)*∑ j, pair i j f c
def rowR (i : Fin N) (f : Wave n N) : Wave n N :=
  fun c => (n : ℂ)*f c + ∑ j ∈ univ.erase i, tradeR i j f c - (n : ℂ)*∑ j, pairR i j f c

theorem left (hn : 0 < n) (i : Fin N) (f : Wave n N) (c : Config n N) :
    (∑ a, delta a (c (pos i)) f (update c (pos i) a)) = rowL i f c := by
  simp only [delta,Finset.sum_sub_distrib,rowL]
  congr 1
  · rw [Finset.sum_comm]
    simp only [carrier]
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i),ite_eq_left (rfl : i=i)]
    congr 1
    exact Finset.sum_congr rfl fun j hj => ite_eq_right (Finset.ne_of_mem_erase hj)
  · rw [Finset.sum_comm]
    simp only [partner hn,Finset.mul_sum]

theorem right (hn : 0 < n) (i : Fin N) (f : Wave n N) (c : Config n N) :
    -(∑ b, delta (c (neg i)) b f (update c (neg i) b)) = rowR i f c := by
  simp only [delta,Finset.sum_sub_distrib,rowR,neg_sub]
  congr 1
  · rw [Finset.sum_comm]
    simp only [carrierR]
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ i),ite_eq_left (rfl : i=i)]
    congr 1
    exact Finset.sum_congr rfl fun j hj => ite_eq_right (Finset.ne_of_mem_erase hj)
  · rw [Finset.sum_comm]
    simp only [partnerR hn,Finset.mul_sum]

def defect (f : Wave n N) : Wave n N := fun c => (∑ i, rowL i f c) + ∑ i, rowR i f c

theorem total (hn : 0 < n) (f : Wave n N) : lap f = defect f := by
  funext c
  change (∑ a, ∑ b, ((∑ i, unit (pos i) b a (delta a b f) c) -
    ∑ i, unit (neg i) a b (delta a b f) c)) = _
  simp only [Finset.sum_sub_distrib,defect]
  rw [sub_eq_add_neg]
  congr 1
  · simp only [unit]
    conv_lhs =>
      enter [2,a]
      rw [Finset.sum_comm]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    simpa using left hn i f c
  · rw [Finset.sum_comm]
    conv_lhs =>
      enter [1,2,b]
      rw [Finset.sum_comm]
    rw [Finset.sum_comm,← Finset.sum_neg_distrib]
    apply Finset.sum_congr rfl
    intro i _
    simpa [unit] using right hn i f c

theorem test (hn : 0 < n) (f : Wave n N) :
    0 ≤ (inner f (defect f)).re ∧ ((inner f (defect f)).re = 0 ↔ closed f) := by
  rw [← total hn,energy]
  refine ⟨by positivity,?_⟩
  constructor
  · intro h a b c
    have s := (Finset.sum_eq_zero_iff_of_nonneg (by intros; positivity)).mp h a (Finset.mem_univ a)
    have t := (Finset.sum_eq_zero_iff_of_nonneg (by intros; positivity)).mp s b (Finset.mem_univ b)
    have u := (Finset.sum_eq_zero_iff_of_nonneg (by intros; positivity)).mp t c (Finset.mem_univ c)
    simpa [delta,sub_eq_zero] using u
  · intro h
    have z (a b : Fin n) (c : Config n N) : delta a b f c = 0 :=
      sub_eq_zero.mpr (h a b c)
    simp [z]

end Boundary

#print axioms Boundary.invol
#print axioms Boundary.adj
#print axioms Boundary.charge_adj
#print axioms Boundary.energy
#print axioms Boundary.carrierR
#print axioms Boundary.partnerR
#print axioms Boundary.left
#print axioms Boundary.right
#print axioms Boundary.total
#print axioms Boundary.test
