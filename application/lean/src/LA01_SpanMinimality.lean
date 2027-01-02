import Mathlib.LinearAlgebra.Span.Basic

/-! Draft translation of LA-01, `thm:lin-span-minimalny`. -/

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_span_isLeast (S : Set V) :
    IsLeast {W : Submodule K V | S ⊆ (W : Set V)} (Submodule.span K S) := by
  refine ⟨Submodule.subset_span, ?_⟩
  intro W hW
  exact Submodule.span_le.mpr hW

theorem la01_span_eq_intersection (S : Set V) :
    (Submodule.span K S : Set V) =
      ⋂ W : {W : Submodule K V // S ⊆ (W : Set V)}, (W.val : Set V) := by
  ext x
  constructor
  · intro hx
    exact Set.mem_iInter.mpr fun W => (la01_span_isLeast S).2 W.property hx
  · intro hx
    exact Set.mem_iInter.mp hx ⟨Submodule.span K S, Submodule.subset_span⟩

#print axioms la01_span_isLeast
#print axioms la01_span_eq_intersection
