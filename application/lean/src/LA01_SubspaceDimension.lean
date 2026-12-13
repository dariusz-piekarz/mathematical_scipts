import Mathlib.LinearAlgebra.FiniteDimensional.Basic

/-! Draft translation of LA-01, `thm:lin-wymiar-podprzestrzeni`. -/

open Module

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_subspace_dimension [FiniteDimensional K V] (W : Submodule K V) :
    FiniteDimensional K W ∧
      finrank K W ≤ finrank K V ∧
      (finrank K W = finrank K V ↔ W = ⊤) := by
  refine ⟨inferInstance, W.finrank_le, ?_⟩
  constructor
  · exact Submodule.eq_top_of_finrank_eq
  · rintro rfl
    exact finrank_top K V

#print axioms la01_subspace_dimension
