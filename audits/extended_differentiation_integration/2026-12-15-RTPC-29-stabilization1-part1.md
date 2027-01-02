# RTPC-29 — pierwsza stabilizacja, partia 1 (15.12.2026)

Podstawa 68df1a026b4dab0fa6ef83bc36340504b36fe8ea, blob 9a1b9fc470290c26f1a53bba02f01607712654c8; po lokalnej naprawie sekcji 2 blob 1e6b1e6470d0a614f98abbd60143ded922a25e71. Zakres: wyłącznie sekcje 1–2. Sekcja 1 i sekcje 3–4 identyczne znakowo. Odczyt po audycie naprawczym, nie powtórzenie osobnego R3/S3.

| Jednostka | R3 | S3 | Pierwsza stabilizacja |
|---|---|---|---|
| Kontekst i dwie generalizacje | PASS | PASS | Czysta: rzeczywisty integrator skalarny działa także na zespolone X, w drugim przypadku skalar z ciała X; parowanie nie jest domyślnym iloczynem dwóch wektorów. |
| rtpc:def:vector-rs-ks | PASS | PASS | Czysta: oba warunki z kwantyfikatorami, średnica i drobność, wspólny podział przez minimum cechowań i Cousina, dowolność epsilon, pusty podział dla a=b. |
| rtpc:thm:vector-rs-bv i dowód | PASS | PASS | Czysta: nowe znaczniki należą do starej komórki, teleskopowanie i ograniczenie przez moduł ciągłości razy wariację, wspólne rozdrobnienie, Cauchy w normie i niezależność granicy od znaczników; stałe cechowanie eta/2 wymusza średnicę mniejszą od eta. Przypadek V=0 i a=b poprawny. |
| rtpc:thm:bochner-ks i dowód | PASS po naprawie | PASS po naprawie | Brak jawnego uzgodnienia miary RTPC-10 i RTPC-11. Dodano tożsamość dystrybuant przy prawostronnej ciągłości i zgodność uzupełnień. Reszta: proste przybliżenia, suma błędów <4 epsilon, dodatnia dominacja, rozkład Jordana, silna mierzalność względem obu części i ich całkowalność poprawne. Nie liczono tej jednostki jako czystej. |
| Akapit o słabych całkach | PASS po naprawie | PASS po naprawie | Dodano cztery jawne odsyłacze oraz uzupełnienie miary i typ f. Warunki Pettisa nie implikują normowej zbieżności sum bez dodatkowego uzasadnienia; nie zadeklarowano nierówności klas całkowalności. Nie liczono jako czystej. |

Właściciele odczytani na przypiętej podstawie: RTPC-04 9341c0b1629f30630e736782dd10edd5a5bb6bdc (cechowanie, Cousin), RTPC-10 6a2152541a224046b85a11986d38876408edacd7 (miara ze znakiem), RTPC-11 033bdc2e4f1d4d6936d24a9a4348c540cba36b8d (dystrybuanta i skalarna KS), RTPC-22 0fd7a8e40ecd2149f495e405b1580a33b9b29aff (Bochner), RTPC-23 39db9c77e4311609e37f6a24a9940400621965af (Birkhoff), RTPC-24 46d373f8d6d110f224173456cf8a666173ca177d (Dunford), RTPC-25 88cbd3ebd86ad248036ba46e53c5c93a6ec53868 (Pettis), RTPC-26 e1ffa1d80de8b2ad35a55ed10821a7b672377bc7 (Gelfand). Definicje i założenia zgodne z zastosowaniami. W zakresie sekcji 1–2 nie ma samodzielnych przykładów ani rachunków o funkcji przykładu: sumy, rozdrobnienia, przybliżenia i oszacowania są częściami dowodów, a nie odrębnymi przykładami E3. Pozostały zakres E3 nieodebrany.

Kontrola statyczna: niezmienione etykiety, środowiska i tekst poza sekcją 2; brak dodatkowej kompilacji. Bilans pierwszej czystej stabilizacji: 3/13 jednostek, 1/9 dowodów. Dwie poprawione jednostki wymagają pierwszego czystego odczytu. Nie resetowano sekcji 1.

**RTPC-29 — Następnie:** czysty odczyt dwóch jednostek sekcji 2 oraz pierwsza stabilizacja początku sekcji 3 (całka względem miary wektorowej i konstrukcja miary Stieltjesa). Cztery jednostki, trzy dowody. Bez ponawiania sekcji 1.
