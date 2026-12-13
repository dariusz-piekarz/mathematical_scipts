import Mathlib.LinearAlgebra.LinearIndependent.Lemmas

/-! Draft translation of LA-01, `thm:lin-uzupelnianie-skonczone`. -/

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_extend_independent_from_generators {m r : ℕ}
    (generators : Fin m → V) (independent : Fin r → V)
    (hspan : Submodule.span K (Set.range generators) = ⊤)
    (hindependent : LinearIndependent K independent) :
    let family := Sum.elim independent generators
    ∃ selected : Set (Fin r ⊕ Fin m),
      Set.range Sum.inl ⊆ selected ∧
      LinearIndepOn K family selected ∧ Submodule.span K (family '' selected) = ⊤ := by
  intro family
  have hleft : LinearIndepOn K family (Set.range Sum.inl) :=
    (linearIndepOn_range_iff Sum.inl_injective family).2 hindependent
  obtain ⟨selected, _, hcontains, hspanAll, hselected⟩ :=
    exists_linearIndepOn_extension hleft (Set.subset_univ _)
  refine ⟨selected, hcontains, hselected, top_unique ?_⟩
  rw [← hspan]
  apply Submodule.span_le.2
  rintro _ ⟨j, rfl⟩
  exact hspanAll ⟨Sum.inr j, Set.mem_univ _, rfl⟩

#print axioms la01_extend_independent_from_generators
