import AtlasLaw

noncomputable section
open Set Filter
open scoped Topology

namespace RolleBound

variable {g f d : ℝ → ℝ} {a b s : ℝ}

/-- A finite family of zeros leaves one distinct derivative zero in
    each gap. Keep the bracketing information for the two outer gaps. -/
theorem gaps (dg : ∀ x, HasDerivAt g (f x) x)
    (N : Finset ℝ) (zeros : ∀ x ∈ N, g x = 0) :
    ∃ T : Finset ℝ, N.card ≤ T.card + 1 ∧
      ∀ y ∈ T, f y = 0 ∧ y ∉ N ∧ (∃ x ∈ N, x < y) ∧ (∃ z ∈ N, y < z) := by
  classical
  have cont : Continuous g := continuous_iff_continuousAt.mpr fun x => (dg x).continuousAt
  induction N using Finset.induction_on_max with
  | empty => exact ⟨∅, by simp, by simp⟩
  | insert z N hz ih =>
    by_cases hn : N.Nonempty
    · have sub : N ⊆ insert z N := Finset.subset_insert _ _
      obtain ⟨T, size, ok⟩ := ih fun x hx => zeros x (sub hx)
      have mx := N.max'_mem hn
      have l := hz _ mx
      obtain ⟨u, hu, du⟩ := exists_hasDerivAt_eq_zero (f' := f) l cont.continuousOn
        ((zeros _ (sub mx)).trans (zeros z (Finset.mem_insert_self _ _)).symm)
        (fun x _ => dg x)
      have out : u ∉ T := by
        intro e
        obtain ⟨v,hv,uv⟩ := (ok u e).2.2.2
        exact (not_lt.mpr (N.le_max' v hv)) (hu.1.trans uv)
      refine ⟨insert u T, ?_, ?_⟩
      · have zn : z ∉ N := fun e => (lt_irrefl _) (hz z e)
        rw [Finset.card_insert_of_notMem zn, Finset.card_insert_of_notMem out]
        omega
      · intro v hv
        rcases Finset.mem_insert.mp hv with rfl | hv
        · refine ⟨du, ?_, ⟨_, sub mx, hu.1⟩, ⟨z, Finset.mem_insert_self _ _, hu.2⟩⟩
          exact fun e => (Finset.mem_insert.mp e).elim hu.2.ne
            (fun m => (not_lt.mpr (N.le_max' _ m)) hu.1)
        · obtain ⟨dv, vo, ⟨x,hx,xv⟩, ⟨w,hw,vw⟩⟩ := ok v hv
          refine ⟨dv, ?_, ⟨x,sub hx,xv⟩, ⟨w,sub hw,vw⟩⟩
          exact fun e => (Finset.mem_insert.mp e).elim (vw.trans (hz _ hw)).ne vo
    · rw [Finset.not_nonempty_iff_eq_empty.mp hn]
      exact ⟨∅, by simp, by simp⟩

/-- If the derivative has at most L distinct roots in the open interval,
    its primitive has at most L+1 roots on the closed interval. At saturation
    every interior root of the primitive is simple. -/
theorem count (df : ∀ x, HasDerivAt f (d x) x) {L : ℕ}
    (cap : ∀ S : Finset ℝ, (∀ x ∈ S, x ∈ Ioo a b ∧ d x = 0) → S.card ≤ L)
    (T : Finset ℝ) (ok : ∀ x ∈ T, x ∈ Icc a b ∧ f x = 0) :
    T.card ≤ L + 1 ∧
      (L + 1 ≤ T.card → ∀ x ∈ T, x ∈ Ioo a b → d x ≠ 0) := by
  classical
  obtain ⟨S,size,roots⟩ := gaps df T fun x hx => (ok x hx).2
  have cert : ∀ x ∈ S, x ∈ Ioo a b ∧ d x = 0 := by
    intro x hx
    obtain ⟨dx,_,⟨y,hy,yx⟩,⟨z,hz,xz⟩⟩ := roots x hx
    exact ⟨⟨lt_of_le_of_lt (ok y hy).1.1 yx, lt_of_lt_of_le xz (ok z hz).1.2⟩,dx⟩
  have bound := cap _ cert
  refine ⟨by omega, ?_⟩
  intro full x hx inside zero
  have out : x ∉ S := fun e => (roots x e).2.1 hx
  have too := cap (insert x S) (by
    intro y hy
    rcases Finset.mem_insert.mp hy with rfl | hy
    · exact ⟨inside,zero⟩
    · exact cert y hy)
  rw [Finset.card_insert_of_notMem out] at too
  omega

/-- Every zero is a nondegenerate local extremum. The two signs then
    have disjoint open neighborhoods covering the entire interval. -/
theorem sign (cont : Continuous g)
    (touch : ∀ x ∈ Icc a b, g x = 0 → deriv g x = 0 ∧ deriv (deriv g) x ≠ 0)
    (pos : ∃ x ∈ Icc a b, 0 < g x) : ∀ x ∈ Icc a b, 0 ≤ g x := by
  let U := interior {x | 0 ≤ g x}
  let V := interior {x | g x ≤ 0}
  have above : ∀ x, 0 < g x → x ∈ U := by
    intro x hx
    exact mem_interior_iff_mem_nhds.mpr
      ((cont.continuousAt.eventually (eventually_gt_nhds hx)).mono fun _ h => h.le)
  have below : ∀ x, g x < 0 → x ∈ V := by
    intro x hx
    exact mem_interior_iff_mem_nhds.mpr
      ((cont.continuousAt.eventually (eventually_lt_nhds hx)).mono fun _ h => h.le)
  have cover : Icc a b ⊆ U ∪ V := by
    intro x hx
    rcases lt_trichotomy (g x) 0 with neg | zero | pos'
    · exact Or.inr (below x neg)
    · obtain ⟨first, second⟩ := touch x hx zero
      rcases second.lt_or_gt with neg | pos'
      · have h : ∀ᶠ y in 𝓝 x, g y ≤ g x :=
          isLocalMax_of_deriv_deriv_neg neg first cont.continuousAt
        rw [zero] at h
        exact Or.inr (mem_interior_iff_mem_nhds.mpr h)
      · have h : ∀ᶠ y in 𝓝 x, g x ≤ g y :=
          isLocalMin_of_deriv_deriv_pos pos' first cont.continuousAt
        rw [zero] at h
        exact Or.inl (mem_interior_iff_mem_nhds.mpr h)
    · exact Or.inl (above x pos')
  intro y hy
  by_contra! neg
  obtain ⟨x,hx,px⟩ := pos
  obtain ⟨z,hz,hu,hv⟩ := isPreconnected_Icc U V isOpen_interior isOpen_interior cover
    ⟨x,hx,above x px⟩ ⟨y,hy,below y neg⟩
  have u : ∀ᶠ w in 𝓝 z, 0 ≤ g w := mem_interior_iff_mem_nhds.mp hu
  have v : ∀ᶠ w in 𝓝 z, g w ≤ 0 := mem_interior_iff_mem_nhds.mp hv
  have flat : g =ᶠ[𝓝 z] (fun _ => (0 : ℝ)) := by
    filter_upwards [u,v] with w h k using le_antisymm k h
  exact (touch z hz flat.eq_of_nhds).2 (by simpa using flat.deriv.deriv_eq)

/-- A rise in the derivative from left to right forces at least one
    positive endpoint value when the outer gaps have no critical point. -/
theorem endpoint (dg : ∀ x, HasDerivAt g (f x) x) (cf : Continuous f)
    (rise : f a < f b) {u v : ℝ} (au : a < u) (vb : v < b)
    (gu : g u = 0) (gv : g v = 0)
    (left : ∀ x ∈ Ico a u, f x ≠ 0) (right : ∀ x ∈ Ioc v b, f x ≠ 0) :
    0 < g a ∨ 0 < g b := by
  have cont : Continuous g := continuous_iff_continuousAt.mpr fun x => (dg x).continuousAt
  rcases lt_or_ge (f a) 0 with neg | nn
  · left
    obtain ⟨x,hx,ex⟩ := exists_hasDerivAt_eq_slope g f au cont.continuousOn (fun y _ => dg y)
    by_contra! low
    have fx : 0 ≤ f x := by
      rw [ex,gu]
      exact div_nonneg (sub_nonneg.mpr low) (sub_nonneg.mpr au.le)
    obtain ⟨z,hz,ez⟩ := intermediate_value_Icc hx.1.le cf.continuousOn
      (show (0:ℝ) ∈ Icc (f a) (f x) from ⟨neg.le, fx⟩)
    exact left z ⟨hz.1,lt_of_le_of_lt hz.2 hx.2⟩ ez
  · right
    obtain ⟨x,hx,ex⟩ := exists_hasDerivAt_eq_slope g f vb cont.continuousOn (fun y _ => dg y)
    by_contra! low
    have fx : f x ≤ 0 := by
      rw [ex,gv,sub_zero]
      exact div_nonpos_of_nonpos_of_nonneg low (sub_nonneg.mpr vb.le)
    obtain ⟨z,hz,ez⟩ := intermediate_value_Icc hx.2.le cf.continuousOn
      (show (0:ℝ) ∈ Icc (f x) (f b) from ⟨fx, nn.trans rise.le⟩)
    exact right z ⟨lt_of_lt_of_le hx.1 hz.1,hz.2⟩ ez

/-- The weighted derivative already supplies differentiability of f.
    At a zero of f the positive weight preserves nondegeneracy. -/
theorem unweight (dd : ∀ x, HasDerivAt (fun y => Real.exp (s*y) * f y) (d x) x) :
    Continuous f ∧ ∀ x, f x = 0 → d x ≠ 0 → deriv f x ≠ 0 := by
  let w := fun y : ℝ => Real.exp (s*y)
  have dw : Differentiable ℝ w := by unfold w; fun_prop
  have nz : ∀ x, w x ≠ 0 := fun x => (Real.exp_pos _).ne'
  have df : Differentiable ℝ f := by
    have aux : Differentiable ℝ (w * f) := fun x => (dd x).differentiableAt
    have cancel : (w * f) / w = f := by
      ext x
      simp only [Pi.div_apply, Pi.mul_apply, mul_div_cancel_left₀ _ (nz x)]
    exact cancel ▸ aux.div dw nz
  refine ⟨df.continuous, ?_⟩
  intro x root nonzero flat
  have prod := (dw x).hasDerivAt.mul (df x).hasDerivAt
  have eq := (dd x).unique prod
  exact nonzero (by simpa only [root,flat,mul_zero,add_zero] using eq)

/-- A bound for distinct zeros of the weighted derivative on one open
    interval certifies the sign and exact contact set on its closure.
    Equal endpoint values and an assigned interval length are unnecessary. -/
theorem nonnegative (N : Finset ℝ) (ne : N.Nonempty)
    (dg : ∀ x, HasDerivAt g (f x) x)
    (dd : ∀ x, HasDerivAt (fun y => Real.exp (s*y) * f y) (d x) x)
    (cap : ∀ S : Finset ℝ, (∀ x ∈ S, x ∈ Ioo a b ∧ d x = 0) →
      S.card ≤ 2 * N.card - 2)
    (nodes : ∀ x ∈ N, x ∈ Ioo a b ∧ g x = 0 ∧ f x = 0)
    (rise : f a < f b) :
    ∀ x ∈ Icc a b, 0 ≤ g x ∧ (g x = 0 ↔ x ∈ N) := by
  classical
  have nonempty := Finset.card_pos.mpr ne
  have cont : Continuous g := continuous_iff_continuousAt.mpr fun x => (dg x).continuousAt
  have der : deriv g = f := funext fun x => (dg x).deriv
  obtain ⟨cf,simple⟩ := unweight dd
  have bounds (Y : Finset ℝ) (ok : ∀ x ∈ Y, x ∈ Icc a b ∧ f x = 0) :=
    count dd cap Y fun x hx => ⟨(ok x hx).1,by rw [(ok x hx).2, mul_zero]⟩
  have base : ∀ x ∈ N, x ∈ Icc a b ∧ f x = 0 :=
    fun x hx => ⟨Ioo_subset_Icc_self (nodes x hx).1, (nodes x hx).2.2⟩
  -- A further contact, including an endpoint, gives an extra gap.
  have contact : ∀ x ∈ Icc a b, g x = 0 ↔ x ∈ N := by
    intro x hx
    refine ⟨?_,fun h => (nodes x h).2.1⟩
    intro zero
    by_contra extra
    have inc : ∀ y ∈ insert x N, y ∈ Icc a b ∧ g y = 0 := by
      intro y hy
      rcases Finset.mem_insert.mp hy with rfl | hy
      · exact ⟨hx,zero⟩
      · exact ⟨(base y hy).1,(nodes y hy).2.1⟩
    obtain ⟨S,sz,roots⟩ := gaps dg (insert x N) fun y hy => (inc y hy).2
    have dis : Disjoint S N := Finset.disjoint_left.mpr fun y hy m =>
      (roots y hy).2.1 (Finset.mem_insert_of_mem m)
    have many := (bounds (S ∪ N) (by
      intro y hy
      rcases Finset.mem_union.mp hy with h | h
      · obtain ⟨hy',_,⟨u,hu,uy⟩,⟨v,hv,yv⟩⟩ := roots y h
        exact ⟨⟨(inc u hu).1.1.trans uy.le, yv.le.trans (inc v hv).1.2⟩, hy'⟩
      · exact base y h)).1
    rw [Finset.card_insert_of_notMem extra] at sz
    rw [Finset.card_union_of_disjoint dis] at many
    omega
  -- The original nodes and the derivative zeros between them exhaust
  -- the entire budget. This also rules out flat contacts.
  obtain ⟨T,size,roots⟩ := gaps dg N fun x hx => (nodes x hx).2.1
  have dis : Disjoint T N := Finset.disjoint_left.mpr fun y hy => (roots y hy).2.1
  have full : 2 * N.card - 2 + 1 ≤ (T ∪ N).card := by
    rw [Finset.card_union_of_disjoint dis]
    omega
  have valid : ∀ x ∈ T ∪ N, x ∈ Icc a b ∧ f x = 0 := by
    intro x hx
    rcases Finset.mem_union.mp hx with h | h
    · obtain ⟨hx',_,⟨u,hu,ux⟩,⟨v,hv,xv⟩⟩ := roots x h
      exact ⟨⟨(base u hu).1.1.trans ux.le,xv.le.trans (base v hv).1.2⟩,hx'⟩
    · exact base x h
  have touch : ∀ x ∈ Icc a b, g x = 0 → deriv g x = 0 ∧ deriv (deriv g) x ≠ 0 := by
    intro x hx zero
    have m := (contact x hx).mp zero
    have nd := (bounds _ valid).2 full x (Finset.mem_union_right _ m) (nodes x m).1
    rw [der]
    exact ⟨(base x m).2, simple x (base x m).2 nd⟩
  have all : ∀ x ∈ Icc a b, f x = 0 → x ∈ T ∪ N := by
    intro x hx zero
    by_contra out
    have more := (bounds (insert x (T ∪ N)) (by
      intro y hy
      rcases Finset.mem_insert.mp hy with rfl | hy
      · exact ⟨hx,zero⟩
      · exact valid y hy)).1
    rw [Finset.card_insert_of_notMem out] at more
    omega
  have mn := N.min'_mem ne
  have mx := N.max'_mem ne
  have lo := (nodes _ mn).1
  have hi := (nodes _ mx).1
  have left : ∀ x ∈ Ico a (N.min' ne), f x ≠ 0 := by
    intro x hx zero
    have m := all x ⟨hx.1,(hx.2.trans lo.2).le⟩ zero
    rcases Finset.mem_union.mp m with t | t
    · obtain ⟨u,hu,ux⟩ := (roots x t).2.2.1
      exact (not_lt.mpr (N.min'_le _ hu)) (ux.trans hx.2)
    · exact (not_lt.mpr (N.min'_le _ t)) hx.2
  have right : ∀ x ∈ Ioc (N.max' ne) b, f x ≠ 0 := by
    intro x hx zero
    have m := all x ⟨(hi.1.trans hx.1).le,hx.2⟩ zero
    rcases Finset.mem_union.mp m with t | t
    · obtain ⟨v,hv,xv⟩ := (roots x t).2.2.2
      exact (not_lt.mpr (N.le_max' _ hv)) (hx.1.trans xv)
    · exact (not_lt.mpr (N.le_max' _ t)) hx.1
  have pos : ∃ x ∈ Icc a b, 0 < g x := by
    rcases endpoint dg cf rise lo.1 hi.2 (nodes _ mn).2.1 (nodes _ mx).2.1 left right with l | r
    · exact ⟨a,left_mem_Icc.mpr (lo.1.trans lo.2).le,l⟩
    · exact ⟨b,right_mem_Icc.mpr (lo.1.trans lo.2).le,r⟩
  exact fun x hx => ⟨sign cont touch pos x hx, contact x hx⟩

end RolleBound

#print axioms RolleBound.gaps
#print axioms RolleBound.count
#print axioms RolleBound.sign
#print axioms RolleBound.endpoint
#print axioms RolleBound.unweight
#print axioms RolleBound.nonnegative

