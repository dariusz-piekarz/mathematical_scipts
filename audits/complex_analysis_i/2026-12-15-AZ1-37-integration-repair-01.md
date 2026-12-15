# AZ1-37 — odbiór integracyjny, korekta terminologii i CI

15.12.2026. PR #76, head 70c94b7db3d7f5f153807839512ea3415719c91f, drzewo scalania b46162d1a34cb4742b21d23325ec0e704ee66eac.

- Routing PDF 49592952794: tylko complex_analysis_i; RTPC 49592952762: validation skipped. Manifest/migracje 49592952804 PASS.
- CI/PDF 49592952794: kompilacja i stabilność AUX/TOC PASS, lecz workflow nie obejmował dedykowanego testu AZ1-37 ani etykiety rozdziału 37; bez formalnego odbioru.
- Produkcyjny resolver 49592953141, artefakt 16903919450, scoped-pr.json: references.passed=true, blocking=[], changed_documents=[AZ1-37]. Bramka terminologiczna FAIL: embedding-context w.562 i 573 (włączenie). Bez awansu całościowej bramki.

## Korekta i kontrola delty
Stary blob b355eedcf9b376340550511042050872235b4c1e; nowy e8d4fdfb483b4feb7833b5ef88b1ee69b1172503. Dokładnie dwie zmiany w źródle: „naturalne włączenie” → „naturalną inkluzję”, „Włączenie ... różnowartościowe” → „Inkluzja ... różnowartościowa”. Odwzorowanie iota w ciągu dokładnym jest naturalną inkluzją O(U) do M(U); zmiana zachowuje dziedzinę, przeciwdziedzinę, działanie, różnowartościowość i C-liniowość. Kontrola obu zmienionych fragmentów: bez zmiany matematyki, etykiet, odsyłaczy i liczby wierszy. Pokrycie 2+1 pozostaje merytoryczne, E3/DG-01 formalnie otwarte. Brak nowych przykładów.

Aktualizacja manifestu (sha256 0a5d07a312538cfa4112eed9db26210fac11f35a693e4ab3b03e5b8daa005ba5, 32913 B), wskaźników w trzech rejestrach i workflow AZ I: test ch37, kontrola etykiety rozdziału 37, nazwa przebiegu/artefaktu. Rejestr formalny pozostaje bez awansów. Wymagany odbiór nowego przebiegu oraz PDF i formalizacja czterech rejestrów; bez ponawiania matematyki i kompilowania niezwiązanych skryptów.
