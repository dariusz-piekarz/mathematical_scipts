# LIE-14 — domknięcie stabilizacji i sceptyczny odbiór (09.12.2026)

Przypięty odczyt b0c14b3bf4e7adf5225d8efd01bff14de18f0a25, chapters/pl/lie_algebras/14-mianownik-weyla.tex, blob 9701535887b55b1c76f65f20bda54bd4ddfcb965. Zgodne zależności: 01 b7c0d58b4fd43c8f4153a76b6f66a038e907389a; 04 3e2a5f60f2b4a3abffeff8e221013125df8563a9; 05 7316c39e9fb5d1f93f24a03157fad02509676d0c; 06 ee6d0d9bab3a6159adfc713b98807fda5e1731a3; 10 6acaf291bdbf941ce699c1afdfc920d43e271e8f; 12 9bc75d67cb910f72920df49aa20a638275be8075; 13 dec2c032ad114e5119a1e1f56224bc9791876515.

## Drugi czysty odczyt brakującej jednostki 1–7

R3 PASS, S3 PASS. LIE-04 określa h_alpha przez niezdegenerowane parowanie i niezerowy mianownik; LIE-06 ma dokładnie te same hipotezy i bazę h_i. LIE-10 definiuje P, P_+, wagi fundamentalne i porządek dla tych samych danych. Charakterystyka zero daje jednoznaczną identyfikację liczb całkowitych; porównania wag nie wymagają porządku na K. Wstęp nie twierdzi, że charaktery stanowią bazę algebraiczną. Druga stabilizacja teorii 14/14 na podstawie raportu 02 i tego odczytu.

## Odrębny sceptyczny odczyt

| Wiersze | R3 | S3 | Próba podważenia i wynik |
|---|---|---|---|
| 1–7 | PASS | PASS | Niezerowość g i wspólny kontekst wszystkich wyników; h_alpha nie zależy od wyboru e, f; baza h_i pozwala na rozpoznawanie funkcjonałów. |
| 9–13 | PASS | PASS | Realizacja 05 może użyć bazy korzeni prostych jako bazy korzeni w konstrukcji; współrzędne w bazie wag są całkowite. Porównanie odbić zachodzi po zanurzeniu do E; znak nie pochodzi z porządku K. Działanie na pierścieniu dobrze określone, stabilizator zdefiniowany. |
| 17–20 | PASS | PASS | Teza nie zakłada długości ani swobody działania na wszystkich wagach. |
| 21–31 | PASS | PASS | Zredukowanie wyklucza inną dodatnią wielokrotność alpha_i. Przy zmianie znaku v alpha_j musi być alpha_i. Sprzężenie daje s_i v s_j=v; usunięcie jednego czynnika w u s_j daje zapis krótszy od minimalnego. Działa również dla pustego u. Nie używa wyniku o regularnych orbitach. |
| 33–36 | PASS | PASS | Istnienie dla każdej wagi, jednoznaczność i trywialność stabilizatora tylko dla regularnej; waga zero nie jest objęta drugą tezą. |
| 37–41 | PASS | PASS | Maksimum na skończonej orbicie istnieje; ujemna współrzędna daje ścisły wzrost. Dodatniość parowania z każdym dodatnim korzeniem wymusza zachowanie Phi+ przez w^-1; poprzedni lemat, nie przyszła klasyfikacja, daje w=1. |
| 45–48 | PASS | PASS | Rho początkowo w h*, przynależność do P jest wynikiem, nie założeniem. |
| 49–54 | PASS | PASS | Porównanie s_i rho w h* daje rho(h_i)=1; podwójna baza identyfikuje rho. Całkowitość współrzędnych jest niezbędna i podana. |
| 56–63 | PASS | PASS | Wyznacznik rzeczywistej izometrii, skończona suma, podgrupa addytywna zamiast podpierścienia. |
| 65–68 | PASS | PASS | Baza nad Z, nie nad ciałem; indeksacja przez P_+. |
| 69–79 | PASS | PASS | Dla wagi osobliwej odbicie korzeniowe należy do W (01), wymusza c=-c w Z bez dzielenia w nieznanym pierścieniu. Regularność daje brak powtórzeń i unikatową dominującą wagę; rozłączne nośniki dają niezależność. Zero ma pustą kombinację. |
| 83–90 | PASS | PASS | Wszystkie wykładniki w P, iloczyn skończony. |
| 91–108 | PASS | PASS | Znak każdego generatora i homomorfizm wyznacznika wystarczają. Niepusty podzbiór korzeni ma dodatnią wysokość, więc nie może znieść współczynnika rho. Orbitę nośnika wolno rozpatrywać w całości dzięki antyniezmienniczości. Dla lambda dominującej wcześniejszy dowód 12 daje |W|lambda jako nieujemną kombinację korzeni prostych; dodatnia wysokość przy lambda !=0 wyklucza wszystkie pozostałe orbity. Brak użycia wzoru charakterów. |
| 110–125 | PASS | PASS | Przykład A1/A2: lokalne kraty, D jawnie określone; dane, metoda i rachunki zgodne z raportami 01/02 oraz historycznym DEN-01/02. Pośredni iloczyn i identyfikacja współrzędnych umożliwiają odtworzenie rachunku; domknięcie orbity i trywialny stabilizator uzasadniają kompletność sześciu słów, znak pochodzi z liczby odbić. Nie powtarzano historycznych obliczeń. |
| 127 | PASS | PASS | Niezerowość A_rho wynika z współczynnika 1; L(lambda) z 12, zapowiedź 15 nie stanowi przesłanki. |

Teoria 14/14 po 2+1 (w tym 5/5 dowodów), przykład 1/1 po 1+1. DK-01 merytorycznie PASS (R3 15/15, S3 15/15). Historyczny AA-69 D/P (ch69_iteration_03.md; DEN-01/02, CI 45487432900) zachowany bez przenoszenia formalnych statusów na aktualny LIE-14 (M in_progress, E0). TeX bez zmian. Poprzedni skan 15/15 celów ref i 8 etykiet zachowuje moc na zgodnych blobach; pełny resolver, P2, CI/PDF i formalne E3/DG-01 pozostają otwarte.

## Manifest

Odtworzono SHA-256 i długości UTF-8 wszystkich 17 wpisów manifestu z przypiętego commitu. 16/17 zgodnych, zmieniono tylko LIE-14: 16572 bajtów, SHA-256 6643bb97fa8db98992b5761f1a824a19cd8de71705012f80f410ad59b75e62f5. Nie uruchomiono lokalnego generatora ani wykonawczej walidacji. Odbiór techniczny 10–14 odroczony do sprawdzenia blokady AA; bez dodatkowego CI i ponawiania audytów.
