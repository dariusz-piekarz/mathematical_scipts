import Mathlib.LinearAlgebra.Basis.VectorSpace

/-! Draft translation of LA-01, `thm:lin-istnienie-bazy-zorn`. -/

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_hamel_basis_exists_and_extends :
    (∀ S : Set V, LinearIndepOn K id S →
      ∃ (I : Type v) (basis : Module.Basis I K V), S ⊆ Set.range basis) ∧
    (∃ I : Type v, Nonempty (Module.Basis I K V)) := by
  have hextend (S : Set V) (hindependent : LinearIndepOn K id S) :
      ∃ (I : Type v) (basis : Module.Basis I K V), S ⊆ Set.range basis := by
    refine ⟨_, Module.Basis.extend hindependent, ?_⟩
    rw [Module.Basis.range_extend]
    exact hindependent.subset_extend (Set.subset_univ S)
  obtain ⟨I, basis, _⟩ := hextend ∅ (linearIndepOn_empty K id)
  exact ⟨hextend, ⟨I, ⟨basis⟩⟩⟩

#print axioms la01_hamel_basis_exists_and_extends
