# DT-25 — odbiór techniczny rozdziału, 04.12.2026

Matematyczne 2+1 PASS: distribution_theory_ch25_kontrolny_2026-12-04.md. Aktualny blob cc6cd37bfc047d52917768d55132c699ae19d21d. Zależności DT-09 (19604981bfd7bdb9f377169abf13b134244628d9), DT-11 (f98dda3812c594d9ed423cae9899c85c06e1c9f1), DT-24 (4ca5266db90c42893873bc17bd14dc7890e701c5) niezmienione względem audytu i commita 4ae493c7907016ea509267385691578da77480b5.

- CI rozdziału: 47355320966, job 145118167875, PASS; kompilacja samodzielna i końcowy log PASS. DT/HA 47355320961 PASS; Polish mathematical terminology 47355320797 PASS.
- Globalna bramka standardów 47358040745 PASS, na commicie 4ae493c7907016ea509267385691578da77480b5, z identycznymi blobami DT-25 i trzech zależności. Wcześniejsza blokada AM1-25 już nie blokuje odbioru.
- Artefakt 15853075749 (dt25-draft-pdf) pobrany i rozpakowany. Wszystkie 17 stron samodzielnego PDF wyrenderowano i obejrzano. Brak widocznych kolizji, ucięć wzorów i uszkodzonych znaków. Diagramy na s. 2, 11 i 12 czytelne i prawidłowo umieszczone. Krótka strona 17 jest zakończeniem rozdziału. Końcowy log nie zawiera niezdefiniowanych odsyłaczy, powielonych etykiet, undefined control sequence, overfull hbox, missing character ani duplicate destination.
- Aktualny books/pl/distribution_theory.tex zawiera aktywny input DT-25 z licznikiem sekcji 24 oraz DT-26; nie trzeba aktywować rozdziału ponownie.
- Ograniczenie: artefakt jest samodzielnym PDF, nie pełnym skryptem DT. Zewnętrzne atlasref sprawdzono źródłowo (6/6), ale nie zweryfikowano ich aktywnych połączeń i układu DT-25 w finalnym PDF całej książki. Próba odczytu historycznego bloba bezpośrednio przez ref dc1ec8b77c53e34fec9aaffd2bd25dc60cd40241 zwróciła 404; dowód kompilacji pochodzi z przypisanego do tego commita CI i potwierdzonego artefaktu. Źródło i zależności są zgodne z aktualnym audytem.

**CI rozdziału, globalna bramka, kontrola wizualna samodzielnego PDF — PASS.** Ostatni krok formalnego odbioru: sprawdzenie pełnego PDF DT i połączeń atlasref. Bez zmian TeX, bez powtarzania audytów matematycznych lub E3.
