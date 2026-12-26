# AL — globalny audyt zależności AL-21–27 i Frobenius (07.12.2026)

Odczyt AL-21–27: 9e4fccfa2722b0aafd40d00c1c21aedb940c83ae. Wszystkie 27 blobów AL potwierdzono ponownie na 62efb38c0ce00a8241188771c558199a81d0f463. E3/DG-01 27/27 i zgodność reviewed_blob potwierdzono wcześniej na a4cd3e202827363706d404930c53bf6b103c6da7.

| Rozdział | Dowody | Jawne odsyłacze dowodowe |
|---|---:|---:|
| AL-21 | 7 | 9 |
| AL-22 | 7 | 13 |
| AL-23 | 9 | 23 |
| AL-24 | 6 | 7 |
| AL-25 | 10 | 14 |
| AL-26 | 6 | 13 |
| AL-27 | 10 | 6 |
| Razem | 55 | 85 |

Braki i odsyłacze do przodu: zero. Osiem własnych odwołań do równań ręcznie rozliczono: AL-24 (2), AL-25 (1), AL-26 (2), AL-27 (3); żadne nie zakłada dowodzonej tezy. AL-21 → AL-22 → AL-23 i AL-11 → AL-24/25 → AL-26/27 zachowują kolejność przesłanek. Łącznie AL-01–27: 353 dowody, 453 jawne odsyłacze dowodowe, zero wykrytych braków i zależności do przodu. Cykl AL-08/10 dotyczy zapowiedzi konstrukcji, nie dowodu. Kontrola niejawnych zależności nie jest automatycznie zakończona.

## Frobenius
Odczyt 5637e0db5749365ec918cc3d78d339c4066023b0: katalog 716 rozdziałów, 36 różnych źródeł wybranych tematycznie (AL, AA, TG, AT, OP, teoria sterowania); nie pełnotekstowy odczyt 716 rozdziałów. Wyszukiwanie GitHub na gałęzi domyślnej nie zwróciło wyników, nie stanowi dowodu nieobecności.
- AL-21, thm:lin19-frobenius, jest właścicielem konstrukcji postaci kanonicznej i jednoznaczności. AL-22 i AL-23 stosują wynik.
- AA-17, aa:tw:pid-structure i aa:tw:smith-normal-form, podaje ogólniejszą klasyfikację modułów i postać Smitha; wiersze 584–586 kierują do AL-21. Brak drugiej konstrukcji postaci Frobeniusa w sprawdzonych źródłach.
- Teoria sterowania 01, thm:lin22-kernel, wykorzystuje thm:lin19-frobenius i thm:lin21-hom-cyclic w obliczeniu wymiaru przestrzeni przeplatań, nie powtarza dowodu Frobeniusa.
- AA-19, TG-10, TG-15 dotyczą endomorfizmu/automorfizmu Frobeniusa, nie postaci kanonicznej macierzy.
- Zachować AL-21. Postać Smitha AL-21 jest szczególnym przypadkiem AA-17; CRT AL-22 szczególnym przypadkiem AA-09. Ewentualne skrócenie wymaga zachowania samodzielności skryptu i etykiet.

## Pozostałe powtórzenia i terminologia
DG-04 vs AL-24–26: 21 wspólnych tytułów, 15 identycznych znormalizowanych środowisk (AL-24: 3, AL-25: 3, AL-26: 9), dodatkowo Plücker. Normalizacja usuwa etykiety, białe znaki i zastępuje ref/eqref znacznikiem. Właściciele do uzgodnienia z DG-03/04 i AA-09/17/18. Nie usuwać dowodów automatycznie.
Przeskanowano 27 źródeł AL pod kątem projektyw-, włożeni-, wkladani-, seskwilini-, sesquilin-, immersj- oraz samodzielnego dual. Jedna usterka prozy: AL-24, wiersz 659, „Otrzymaliśmy immersję.” → „Otrzymaliśmy zanurzenie.” Pozostałe dopasowania dual są etykietami i odsyłaczami technicznymi, zachować. To kontrola wybranych form, nie pełen audyt notacji.
TeX niezmieniony. CI/PDF nie ponawiano. Otwarte: poprawka terminologiczna i odbiór techniczny, uzgodnienie duplikatów, domknięcie zależności niejawnych i dalsza kontrola notacji.
