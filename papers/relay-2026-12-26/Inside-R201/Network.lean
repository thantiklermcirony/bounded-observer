import ReturnTest
import Average

open Filter Topology ReturnTest
namespace Network
noncomputable section

def OnAxis (D : ℂ → ℂ → ℂ) (E P : ℂ → ℂ) : Prop :=
  AnalyticOnNhd ℂ (fun z => D (E z) (P z)) Set.univ ∧
  ∃ z, ∃ᶠ w in 𝓝[≠] z, D (E w) (P w) = 0

def Wave (x : ℝ) : Prop :=
  ∃ (D : ℂ → ℂ → ℂ) (m : ℝ), 0 < m ∧ RealRoots D ∧
    ((-1 < x ∧ x < 1 ∧ OnAxis D (energy m x) (momentum m x)) ∨
     (x = 1 ∧ OnAxis D (endEnergy m) (endMomentum m)))

def Edge (x : ℝ) : Prop :=
  ∃ (n : ℕ) (j : Fin n) (C A L M O : ℝ) (h : ℕ → ℝ) (w d t b : Fin n → ℝ),
    x = b j ∧ Average.Moments C A h w d t ∧
    (∀ i, 0 < w i) ∧ 0 < L ∧ (∀ i, 2*L ≤ d i) ∧
    (∀ i, L^2*(b i)^2 ≤ (t i-1)^2) ∧ 0 ≤ C ∧
    (∀ r : ℕ, r ≤ 3 → h r = M+O*C^r)

theorem wave_zero {x : ℝ} (h : Wave x) : x = 0 := by
  obtain ⟨D,m,hm,hr,casesH⟩ := h
  rcases casesH with ⟨lo,hi,ha,z,hz⟩ | ⟨_,ha,z,hz⟩
  · exact noRay hm lo hi hr ha isPreconnected_univ (Set.mem_univ z) (Set.mem_univ _) hz
  · exact (noEndpoint hm hr ha isPreconnected_univ (Set.mem_univ z)
      (Set.mem_univ _) hz).elim

theorem edge_zero {x : ℝ} (h : Edge x) : x = 0 := by
  obtain ⟨n,j,C,A,L,M,O,f,w,d,t,b,rfl,hm,hw,hl,hd,ht,hc,hf⟩ := h
  exact Average.vanish hm hw hl hd ht hc hf j

theorem variance {n : ℕ} {w a : Fin n → ℝ}
    (pos : ∀ j, 0 < w j)
    (first : ∑ j, w j*a j = ∑ j, w j)
    (second : ∑ j, w j*(a j)^2 = ∑ j, w j) : ∀ j, a j = 1 := by
  have h : ∑ j, w j*(a j-1)^2 = 0 := by
    calc
      _ = ∑ j, (w j*(a j)^2 - 2*(w j*a j) + w j) := by
        apply Finset.sum_congr rfl
        intro j _
        ring
      _ = 0 := by
        rw [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, first, second]
        ring
  intro i
  by_contra hi
  have hp : 0 < ∑ j, w j*(a j-1)^2 := by
    apply Finset.sum_pos'
    · exact fun j _ => mul_nonneg (pos j).le (sq_nonneg _)
    · exact ⟨i, Finset.mem_univ _, mul_pos (pos i) (sq_pos_of_ne_zero (sub_ne_zero.mpr hi))⟩
  exact (ne_of_gt hp) h

variable {σ : Type} {b : σ → ℝ}

-- a reaction uses the same momenta at two specified dilation scales
inductive Reached (b : σ → ℝ) : σ → Prop
  | wave {i} : Wave (b i) → Reached b i
  | edge {i} : Edge (b i) → Reached b i
  | same {i j} : Reached b i → b i = b j → Reached b j
  | reaction {m n : ℕ} (src : Fin m → σ) (dst : Fin n → σ)
      (v : Fin m → ℝ) (w : Fin n → ℝ) (r : ℝ)
      (known : ∀ i, Reached b (src i))
      (hr : r ≠ 0) (pos : ∀ j, 0 < w j)
      (base : ∑ i, v i = ∑ j, w j)
      (one : ∑ i, v i * Real.exp (r*b (src i)) = ∑ j, w j * Real.exp (r*b (dst j)))
      (two : ∑ i, v i * (Real.exp (r*b (src i)))^2 = ∑ j, w j * (Real.exp (r*b (dst j)))^2)
      (j : Fin n) : Reached b (dst j)

theorem select {i : σ} (reach : Reached b i) : b i = 0 := by
  induction reach with
  | wave h => exact wave_zero h
  | edge h => exact edge_zero h
  | same _ e ih => exact e.symm.trans ih
  | reaction src dst v w r _ hr pos base one two j ih =>
    simp only [ih, mul_zero, Real.exp_zero, one_pow, mul_one, base] at one two
    have h := variance (a := fun k => Real.exp (r*b (dst k))) pos one.symm two.symm j
    rw [Real.exp_eq_one_iff] at h
    exact (mul_eq_zero.mp h).resolve_left hr

theorem connected (all : ∀ i, Reached b i) : ∀ i, b i = 0 :=
  fun i => select (all i)

end
end Network

#print axioms Network.wave_zero
#print axioms Network.edge_zero
#print axioms Network.variance
#print axioms Network.select
#print axioms Network.connected
