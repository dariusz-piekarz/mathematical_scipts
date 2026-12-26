# AZ I — centralna formalizacja, partia 7: AZ1-01

13.12.2026. Head e8fc03cf42096983fe24c0bdf368ba59137ff31d, baza 2a8a9ad6b7217631b3b170b13121428ba4c35fc2. Stan wejściowy 10/28 (AZ1-19–28); AM2-17/19/30 rozliczone w partii 6. Pięć przebiegów na tym head success: AZ I 49085550595, RTPC/FSG 49085550591, zwartość 49085550640, gradacja 49085550601, terminologia 49085550635. Zachowano wcześniejszy odbiór PDF 364 stron z artefaktu 16645256999 na zgodnych wejściach; nie ponawiano kompilacji ani oględzin. Nie zmieniano TeX.

## AZ1-01

Aktualny blob 99a844b81bb8d224104e155350ca3988dcb67e85, 294 wiersze. Historyczne stabilization-01/02 oraz skeptical-01: 4 niezmienione dowody, tekst ciągły, definicje; dowód łamanej po usunięciu duplikatu uzyskał targeted-stabilization-01/02 i targeted-skeptical-01 na db2403165f6935daeb4f10a9b096fab5a6232af1. Łącznie 5/5 dowodów, 7 formalnych jednostek teoretycznych. E3: az1:ex:infty-sequence i az1:ex:chordal-nonuniform 2/2 po 1+1, zapisane w stabilization-01/02. Zachowano rewalidacje 2026-12-09-AZ1-01-03-editorial-organization-01.md (identyczne dowody/przykłady), metric-notation-01 (zmiana notacji bez zmiany rachunków), spherical-metric-01 (nazewnictwo i normalizacja) oraz S3-context-types-01 (pełny odczyt rozdziału i jeden lokalny odczyt zmian; aktualny blob). R3/S3 PASS na podstawie tych odczytów, bez ponawiania matematyki.

## Zależności

6/6 rzeczywistych blobów sprawdzone na przypiętym head. GT-08, GT-17, DG-01 identyczne. Trzy zmienione porównane z historycznymi:
- AM1-05 8c2905ea778667102e05d6b495d4121963db1c7a → 62e8f90f134b03e710dbe4d5eb04a4962cb855c5: ma1:thm:complex-field dopisano typ elementu; ma1:def:complex-modulus jawne odwzorowanie C→[0,∞), wzór identyczny; ma1:thm:complex-modulus identyczne sformułowanie. AZ1-01 w.10/12/41: zgodne.
- AM1-19 86d78d009448c7fd734a7bd1c85c22112aa5c95a → dde8ad26b80227af2527d142bc1c42bb00f629a4: ma1:thm:polar-complex jawne typy argumentu, pełny zbiór argumentów i określenie potęg; postać trygonometryczna i de Moivre bez zmiany. AZ1-01 w.43: zgodne.
- AM2-39 d9b5c42a15b74b0d6709deb4d7b4c848a501c39f → 01d2c5c8e7e4066108b1a97d698298e63a45cc65: ma2:thm:line-path-independence identyczne sformułowanie, podargument o łamanej doprecyzowano przez definicję łamanej i jawny zbiór osiągalny A. W dalszym ciągu używa wyłącznie niepustości, otwartości i spójności U, dopuszcza odcinek stały. AZ1-01 w.87: zgodne.

Formalizacja M/DG/DK i E wyłącznie AZ1-01; 11/28 po zapisaniu rejestrów. Kanoniczny rejestr M/E pozostaje linked zgodnie z regułą niedublowania. Pozostałe 17 rozdziałów, pełna historia archiwalna/importerzy, polityka manifestu i bramki końcowe otwarte. Brak zmian ITER6; nie scalano PR.
