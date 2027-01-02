# AP-16 — audyt naprawczy długości i wielomianu Hilberta–Samuela, partia 02

Przydział AP-owner, wyłącznie nieaktywny szkic; AGENTS.md 763afaeca98643e8f8aed77158cfb218cd010b2c. Źródło przed: d6e8012f0784059792d26a33f944b658d950771a; po: a55ec6ba23cf897ef8326be3afa9a343ba60dff8, commit c078a6a45365d9dfc19b1c4493828f6ca02e716f.

| Jednostka | R3 przed | S3 przed | Naprawa / zakres do czystego odczytu |
|---|---|---|---|
| Kontekst długości i addytywności przed ga:def:local-hilbert-samuel | PASS w zakresie skończonym | defekt właściciela i typów | AA-16: przypomnienie pełnej konwencji, ciąg A-modułów, konsekwencja dla ilorazu; zastąpiono zdublowany nieetykietowany dowód odsyłaczem |
| Długość modułu zerowanego przez m | PASS | PASS | podmoduły dokładnie podprzestrzenie nad ciałem reszt, skończone generowanie daje skończony wymiar |
| ga:def:local-hilbert-samuel | PASS | defekt | dziedzina, przeciwdziedzina, potęga zerowa, jawna filtracja ilorazu, zakresy indeksów, noetherowskość i addytywność od zera |
| ga:thm:local-hilbert-samuel-polynomial i dowód | PASS | defekt | kwantyfikatory M i n, gradacja i zmienne, ograniczenie skalarów przez surjekcję, AP-13 z e zmiennymi i parametrem e-1, wielomiany dwumianowe nad Q, jawna stała korekcyjna, przypadki e=0 i M=0 |
| Przejście do P_A | PASS | defekt | usunięto użycie lokalnego e poza dowodem, zastąpione edim A |

Odczyt naprawczy nie jest czystym odczytem po zmianach; powyższe zmienione jednostki wymagają potwierdzenia. Pozostałe jednostki rozdziału niezaliczone w tej partii.

## Zależności i dowody

- AA-16 a814f9d6e56f33f7d7f580702c134fde3919cf07: aa:def:module-length-composition oraz aa:tw:module-length-additivity (razem z dowodem) zgodne znakowo na porównanych zakresach z historycznie odebranym c0ccd6903a604d28fa98c2e536dae5643c2561ef (commit c96672c687e06090df21a7e1722815e7da101a63). Odbiór AA-16 zapisany w audits/abstract_algebra/2026-12-06-AA-16-final-supplement-acceptance.md. CI AA na aktualnym blobie stale według rejestru; nie awansować. Brak nowego właściciela teorii długości.
- AP-13 6f94b4be566c2eaeb61267d2771c7e36b4518936: ga:thm:proj-hilbert-polynomial, skończenie generowany moduł z gradacją nad wielomianami w n+1 zmiennych; stosujemy dla e>=1 z n=e-1.
- AP-14 8cd0d8359d7af5abfa8d8a4205bf11b3764311ad: ga:lem:local-rees-finite, ga:thm:local-graded-surjection, ga:thm:local-artin-rees, ga:lem:local-graded-localization — odczytano tezy i kontekst. Hipotezy pierwszych dwóch spełnione w dowodzie wielomianu; pozostałe zastosowania do rozliczenia w dalszej partii.
- ALG-17: aktualny donor c4b9716fd0896836f5bb5c9699d6e0cd0444fd1d, rejestry DG-01 in_progress i E2, historyczny reviewed_blob 6def4b4e114f9f66318fe819943bca4063ad07af, formalizacja techniczna migracji oczekuje. Nie przenosimy automatycznie PASS; dokładne porównanie jednostek donorów do wykonania przed stabilizacją.

Zachowano wszystkie 12 etykiet, 7 formalnych bloków proof, 1 historyczny przykład; nie zmieniono jego rachunków ani aktywnego ALG. Bez CI/PDF/resolvera, bez formalnych awansów; brak wykonawczego checkoutu do uruchomienia lokalnych CLI, odczyt przez API. Nie aktywowano AP-16, nie modyfikowano PR #54/#58.
Następnie czysty odczyt naprawionej części, audyt R3/S3 lematu o spadku stopnia, łańcuchów ideałów pierwszych i układu parametrów, z weryfikacją AP-14/AP-10 i historycznych blobów ALG-17.