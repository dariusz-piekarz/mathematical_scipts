import Mathlib.Data.Fin.Embedding
import Mathlib.Data.Fintype.EquivFin
import Mathlib.Data.Fintype.Sum
import Mathlib.LinearAlgebra.Dimension.StrongRankCondition
import Mathlib.LinearAlgebra.LinearIndependent.Lemmas

/-! Draft translations of basis extension and Steinitz exchange in LA-01. -/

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

theorem la01_steinitz_exchange {m r : ℕ}
    (generators : Fin m → V) (independent : Fin r → V)
    (hspan : Submodule.span K (Set.range generators) = ⊤)
    (hindependent : LinearIndependent K independent) :
    r ≤ m ∧ ∃ (positions : Fin r ↪ Fin m) (replacement : Fin m → V),
      (∀ i, replacement (positions i) = independent i) ∧
      (∀ j ∉ Set.range positions, replacement j = generators j) ∧
      Submodule.span K (Set.range replacement) = ⊤ := by
  classical
  let family := Sum.elim independent generators
  obtain ⟨selected, hcontains, hselected, hselectedSpan⟩ :
      ∃ selected : Set (Fin r ⊕ Fin m),
        Set.range Sum.inl ⊆ selected ∧
        LinearIndepOn K family selected ∧ Submodule.span K (family '' selected) = ⊤ :=
    la01_extend_independent_from_generators generators independent hspan hindependent

  -- The selected basis has at most as many vectors as the original generators.
  obtain ⟨ι, indices, hinjective, hsameSpan, hbasisIndependent⟩ :=
    exists_linearIndependent' K generators
  letI : Fintype ι := Fintype.ofInjective indices hinjective
  let basis : Module.Basis ι K V :=
    Module.Basis.mk hbasisIndependent (by rw [hsameSpan, hspan])
  have hcardSelected : Fintype.card selected ≤ m := by
    calc
      Fintype.card selected ≤ Fintype.card ι :=
        basis.card_le_card_of_linearIndependent hselected
      _ ≤ m := by simpa using Fintype.card_le_of_injective indices hinjective

  -- Leave enough generator positions unused by this basis for the replacements.
  let selectedIndices : Fin r ⊕ {j : Fin m // Sum.inr j ∈ selected} ≃ selected :=
    { toFun := Sum.elim (fun i => ⟨Sum.inl i, hcontains ⟨i, rfl⟩⟩)
        (fun j => ⟨Sum.inr j, j.property⟩)
      invFun := fun
        | ⟨Sum.inl i, _⟩ => Sum.inl i
        | ⟨Sum.inr j, hj⟩ => Sum.inr ⟨j, hj⟩
      left_inv := by rintro (i | j) <;> rfl
      right_inv := by rintro ⟨i | j, hj⟩ <;> rfl }
  have hcardParts :
      Fintype.card selected = r + Fintype.card {j : Fin m // Sum.inr j ∈ selected} := by
    simpa only [Fintype.card_sum, Fintype.card_fin] using
      (Fintype.card_congr selectedIndices).symm
  have hroom : r ≤ Fintype.card {j : Fin m // Sum.inr j ∉ selected} := by
    rw [Fintype.card_subtype_compl (fun j : Fin m => Sum.inr j ∈ selected), Fintype.card_fin]
    omega
  let extra : Fin r ↪ {j : Fin m // Sum.inr j ∉ selected} :=
    (Fin.castLEEmb hroom).trans (Fintype.equivFin _).symm.toEmbedding
  let positions : Fin r ↪ Fin m := extra.trans ⟨Subtype.val, Subtype.val_injective⟩
  let replacement (j : Fin m) : V :=
    if h : j ∈ Set.range positions then independent (Classical.choose h) else generators j
  have hreplace (i : Fin r) : replacement (positions i) = independent i := by
    have hi : positions i ∈ Set.range positions := ⟨i, rfl⟩
    simpa only [replacement, dif_pos hi] using
      congrArg independent (positions.injective (Classical.choose_spec hi))
  have hkeep (j : Fin m) (hj : j ∉ Set.range positions) : replacement j = generators j := by
    simp only [replacement, dif_neg hj]

  have hsubset : family '' selected ⊆ Set.range replacement := by
    rintro _ ⟨i, hi, rfl⟩
    cases i with
    | inl i => exact ⟨positions i, hreplace i⟩
    | inr j =>
      refine ⟨j, hkeep j ?_⟩
      rintro ⟨i, rfl⟩
      exact (extra i).property hi
  have hrm : r ≤ m := by simpa using Fintype.card_le_of_injective positions positions.injective
  refine ⟨hrm, positions, replacement, hreplace, hkeep, top_unique ?_⟩
  rw [← hselectedSpan]
  exact Submodule.span_mono hsubset

#print axioms la01_extend_independent_from_generators
#print axioms la01_steinitz_exchange
