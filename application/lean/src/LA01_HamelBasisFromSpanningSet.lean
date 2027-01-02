import Mathlib.LinearAlgebra.Basis.VectorSpace

/-! Draft translation of LA-01, `thm:lin-baza-z-generatorow-zorn`. -/

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_hamel_basis_from_spanning_set (S : Set V)
    (hspan : Submodule.span K S = ⊤) :
    (∀ S₀ : Set V, S₀ ⊆ S → LinearIndepOn K id S₀ →
      ∃ (I : Type v) (basis : Module.Basis I K V),
        S₀ ⊆ Set.range basis ∧ Set.range basis ⊆ S) ∧
    (∃ (I : Type v) (basis : Module.Basis I K V), Set.range basis ⊆ S) := by
  have hchoose (S₀ : Set V) (hsubset : S₀ ⊆ S) (hindependent : LinearIndepOn K id S₀) :
      ∃ (I : Type v) (basis : Module.Basis I K V),
        S₀ ⊆ Set.range basis ∧ Set.range basis ⊆ S := by
    exact ⟨_, Module.Basis.extendLe hindependent hsubset hspan.ge,
      Module.Basis.subset_extendLe hindependent hsubset hspan.ge,
      Module.Basis.extendLe_subset hindependent hsubset hspan.ge⟩
  obtain ⟨I, basis, _, hsubset⟩ := hchoose ∅ (Set.empty_subset S) (linearIndepOn_empty K id)
  exact ⟨hchoose, ⟨I, basis, hsubset⟩⟩

#print axioms la01_hamel_basis_from_spanning_set
