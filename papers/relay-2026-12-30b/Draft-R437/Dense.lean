import Mathlib.Topology.Instances.AddCircle.DenseSubgroup

namespace Dense437

-- AddSubgroup.closure is algebraic. The ambient topological closure is
-- taken only in the final line via Mathlib's density theorem for a pair.
theorem closedTimes (good : ℝ → Prop) (a b : ℝ) (ratio : Irrational (a / b))
    (closed : IsClosed {t | good t})
    (add : ∀ s t, good s → good t → good (s+t))
    (neg : ∀ t, good t → good (-t))
    (ha : good a) (hb : good b) (t : ℝ) : good t := by
  let H : AddSubgroup ℝ := {
    carrier := {s | good s}
    zero_mem' := by
      have h := add a (-a) ha (neg a ha)
      rwa [add_neg_cancel] at h
    add_mem' := fun {x y} hx hy => add x y hx hy
    neg_mem' := fun {x} hx => neg x hx
  }
  have hle : AddSubgroup.closure ({a,b} : Set ℝ) ≤ H := by
    rw [AddSubgroup.closure_le]
    exact Set.pair_subset_iff.mpr ⟨ha,hb⟩
  have hsub : (AddSubgroup.closure ({a,b} : Set ℝ) : Set ℝ) ⊆ {s | good s} :=
    fun _ hx => hle hx
  exact closure_minimal hsub closed ((dense_addSubgroupClosure_pair_iff.mpr ratio) t)

-- Two actions may act on different spaces. The continuous map f can be
-- the embedding of the active algebra into the full algebra.
theorem intertwine {E F : Type*} [TopologicalSpace E] [TopologicalSpace F] [T2Space F]
    (U : ℝ → E → E) (V : ℝ → F → F) (f : E → F)
    (uZero : ∀ x, U 0 x = x) (vZero : ∀ y, V 0 y = y)
    (uAdd : ∀ s t x, U (s+t) x = U s (U t x))
    (vAdd : ∀ s t y, V (s+t) y = V s (V t y))
    (uCont : ∀ x, Continuous (fun t => U t x))
    (vCont : ∀ y, Continuous (fun t => V t y)) (hf : Continuous f)
    (a b : ℝ) (ratio : Irrational (a / b))
    (ha : ∀ x, f (U a x) = V a (f x)) (hb : ∀ x, f (U b x) = V b (f x))
    (t : ℝ) (x : E) : f (U t x) = V t (f x) := by
  let good := fun s => ∀ z, f (U s z) = V s (f z)
  have hc : IsClosed {s | good s} := by
    unfold good
    rw [Set.ofPred_forall]
    exact isClosed_iInter (fun z => isClosed_eq (hf.comp (uCont z)) (vCont (f z)))
  have hadd (s r : ℝ) (hs : good s) (hr : good r) : good (s+r) := by
    intro z
    rw [uAdd, hs _, hr _, vAdd]
  have hneg (s : ℝ) (hs : good s) : good (-s) := by
    intro z
    calc
      _ = V (-s) (V s (f (U (-s) z))) := by rw [← vAdd, neg_add_cancel, vZero]
      _ = V (-s) (f (U s (U (-s) z))) := by rw [hs (U (-s) z)]
      _ = _ := by rw [← uAdd, add_neg_cancel, uZero]
  exact closedTimes good a b ratio hc hadd hneg ha hb t x

theorem equalActions {E : Type*} [TopologicalSpace E] [T2Space E]
    (U V : ℝ → E → E) (uZero : ∀ x, U 0 x = x) (vZero : ∀ x, V 0 x = x)
    (uAdd : ∀ s t x, U (s+t) x = U s (U t x))
    (vAdd : ∀ s t x, V (s+t) x = V s (V t x))
    (uCont : ∀ x, Continuous (fun t => U t x))
    (vCont : ∀ x, Continuous (fun t => V t x))
    (a b : ℝ) (ratio : Irrational (a / b)) (ha : U a = V a) (hb : U b = V b) :
    U = V := by
  funext t x
  exact intertwine U V id uZero vZero uAdd vAdd uCont vCont continuous_id
    a b ratio (congrFun ha) (congrFun hb) t x

theorem fixedPoint {E : Type*} [TopologicalSpace E] [T2Space E]
    (U : ℝ → E → E) (uZero : ∀ x, U 0 x = x)
    (uAdd : ∀ s t x, U (s+t) x = U s (U t x))
    (uCont : ∀ x, Continuous (fun t => U t x))
    (x : E) (a b : ℝ) (ratio : Irrational (a / b)) (ha : U a x = x) (hb : U b x = x)
    (t : ℝ) : U t x = x := by
  apply closedTimes (fun s => U s x = x) a b ratio _ _ _ ha hb t
  · exact isClosed_eq (uCont x) continuous_const
  · intro s r hs hr
    rw [uAdd, hr, hs]
  · intro s h
    calc
      _ = U (-s) (U s x) := by rw [h]
      _ = x := by rw [← uAdd, neg_add_cancel, uZero]

end Dense437

#print axioms Dense437.closedTimes
#print axioms Dense437.intertwine
#print axioms Dense437.equalActions
#print axioms Dense437.fixedPoint
