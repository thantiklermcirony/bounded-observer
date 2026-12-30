import InsideKernel.Law

namespace History417

theorem recover (t : ℤ) (xs : Multiset ℤ) :
    (xs.map (fun x => t-x)).map (fun x => t-x) = xs := by
  simp [Multiset.map_map]

theorem nextGap (t : ℤ) (old xs ys : Multiset ℤ)
    (h : old + xs.map (fun x => t-x) = old + ys.map (fun x => t-x)) :
    xs = ys := by
  have h' := congrArg (Multiset.map (fun x => t-x)) (add_left_cancel h)
  simpa only [recover] using h'

theorem code {A : Type*} (t : ℤ) (enc : Multiset ℤ → A)
    (now after : A → Multiset ℤ) (x y : Multiset ℤ)
    (hx : after (enc x) = now (enc x) + x.map (fun i => t-i))
    (hy : after (enc y) = now (enc y) + y.map (fun i => t-i))
    (h : enc x = enc y) : x = y := by
  rw [h, hy] at hx
  exact nextGap t (now (enc y)) x y hx.symm

end History417

#print axioms History417.recover
#print axioms History417.nextGap
#print axioms History417.code
