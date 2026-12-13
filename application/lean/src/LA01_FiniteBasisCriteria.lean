import Mathlib.Data.Fin.Embedding
import Mathlib.Data.Fintype.EquivFin
import Mathlib.LinearAlgebra.Dimension.OrzechProperty
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-! Draft translation of LA-01, `cor:lin-baza-kryteria`. -/

open Module

universe u v w

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V] [FiniteDimensional K V]

theorem la01_finite_basis_criteria :
    let n := finrank K V
    (∀ (I : Type w) (family : I → V),
      LinearIndependent K family → Nonempty (I ↪ Fin n)) ∧
    (∀ (m : ℕ) (generators : Fin m → V),
      Submodule.span K (Set.range generators) = ⊤ → n ≤ m) ∧
    (∀ (family : Fin n → V),
      (LinearIndependent K family ∨ Submodule.span K (Set.range family) = ⊤) →
      LinearIndependent K family ∧ Submodule.span K (Set.range family) = ⊤) := by
  intro n
  refine ⟨?_, ?_, ?_⟩
  · intro I family hindependent
    obtain ⟨finiteIndices⟩ := Cardinal.lt_aleph0_iff_fintype.mp
      hindependent.lt_aleph0_of_finiteDimensional
    letI : Fintype I := finiteIndices
    have hcard : Fintype.card I ≤ n := hindependent.fintype_card_le_finrank
    exact ⟨(Fintype.equivFin I).toEmbedding.trans (Fin.castLEEmb hcard)⟩
  · intro m generators hspan
    have hcard := finrank_range_le_card (R := K) generators
    change finrank K (Submodule.span K (Set.range generators)) ≤ Fintype.card (Fin m) at hcard
    have hdimension : finrank K (Submodule.span K (Set.range generators)) = n :=
      (congrArg (fun W : Submodule K V => finrank K W) hspan).trans (finrank_top K V)
    rw [hdimension, Fintype.card_fin] at hcard
    exact hcard
  · intro family hfamily
    have hcard : Fintype.card (Fin n) = finrank K V := by simp [n]
    rcases hfamily with hindependent | hspan
    · exact ⟨hindependent, hindependent.span_eq_top_of_card_eq_finrank' hcard⟩
    · exact ⟨linearIndependent_of_top_le_span_of_card_eq_finrank hspan.ge hcard, hspan⟩

#print axioms la01_finite_basis_criteria
