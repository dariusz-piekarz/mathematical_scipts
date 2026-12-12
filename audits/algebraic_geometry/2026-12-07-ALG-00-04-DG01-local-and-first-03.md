# DG-01 — ALG-00 oraz ALG-04, partia 03 (07.12.2026)

Zakres wyłącznie E3/DG-01; nie ponawiano rachunków przykładów.

## ALG-00
Sceptyczny odbiór lokalny §1,9,13 na niezmienionym blobie 5da4153f9802f312fe4c2dc03408e3f5863beace: sprawdzono, czy objaśnienia notacji w §1 są zgodne z dalszymi definicjami, czy nowy tytuł tożsamości Bézouta odpowiada jej treści, oraz czy poprawiona definicja pierwotności i argument o niezerowości zachowują oba kierunki zastosowania lematu Gaussa, także dla ciała i wielomianów stałych. Ponadto sprawdzono użycie pierwszości czynników w dowodzie jednoznaczności rozkładu oraz zgodność etykiet AA-11 (aa:ch:wielomiany, aa:def:fracfield) na blobie 2f2acd42686a863c26294c0dcdf44ccad76a0954. Bez dalszych zmian. Zachowane wcześniejsze odbiory niezmienionych dowodów. Łącznie teoria 2+1: 13/13 sekcji, 33/33 dowodów. Dedykowane CI 47883753097 PASS, potwierdzono istnienie niewygasłego artefaktu algebraic-geometry-alg-00-pdf 16087963385 (407578 bajtów); nie przeprowadzono kontroli wizualnej PDF. Globalna bramka manifestu 47883752728 FAIL (stale manifest). Formalny status DG-01 pozostaje in_progress do odbioru technicznego; E3 historyczne zachowane.

## ALG-04
Ponowny odczyt zmienionych fragmentów §5: sprawdzono argument wyznacznikowy dla skończonych algebr, domknięcie elementów całkowitych, przypadek pustej rodziny ideałów, indukcję dla współmaksymalnych ideałów, zerową liczbę generatorów w lemacie normalizacyjnym Noether, algebraiczność ciała ułamków, przejście do ilorazów i niezerowość ideału maksymalnego w wymiarze jeden. Wcześniejszy wynik o pierwiastku ideału istnieje w ALG-00 (tw:pierwiastek). Bez nowych poprawek w §5; pierwsza czysta stabilizacja §1–5, 24 dowody.

Pierwszy odczyt §6–9 (731 wierszy poprzedniej wersji, pięć bloków proof).
- §6: uzasadnienie nieistnienia ciągłego globalnego kąta, definicja morfizmu presnopów i snopów, własność uniwersalna snopa skojarzonego w przytoczonym przykładzie dwupunktowym, dokładniejszy argument poprawności działań w źdźbłach.
- §7: aksjomaty topologii Zariskiego, ciągłość odwzorowania spektrów, kanoniczna identyfikacja lokalizacji dla równych zbiorów podstawowych, równoważność rodzin i działania po wspólnym rozdrobnieniu, redukcja do spektrum lokalizacji wraz z przypadkiem pustego spektrum. Zweryfikowano rachunek sklejania z potęgami mianowników, skończone podpokrycie i identyfikację źdźbła.
- §8: zgodność ograniczeń z działaniem modułu, definicje iloczynu tensorowego snopów i snopa homomorfizmów, uzasadnienie struktury grupy Picarda przez ewaluację i zgodne izomorfizmy lokalne.
- §9: konwencja schematowa dla krzywych, doprecyzowanie rzutowości i punktu generycznego, niezależność rzędu od parametru oraz zapowiedź definicji dywizora.

Blob po zmianach bdd89185b74e94d3cdd8a32be9a1b58def446ce6 (commit 6919526844d73c32edd72365b39ab992edf5420b), poprzedni e4259021c31b49ed6254d608f794b8daa06c2e74. Zmiany tylko §6–9; 48/48 przykładów, 32/32 uwag, 68/70 dowodów identycznych wobec bezpośrednio poprzedniego źródła, 107/107 etykiet zachowanych. Cele AA-21 aa:tw:transcendence-degree (6ca214b4608359ce02ebbe42c5fb2e8368852f8c) oraz KAT-03 cat:ex:spec-functor (e0042d9d2febf248d7891f9baa1c531ee3cd56bf) istnieją. §6–9 odczyt naprawczy, ponowny czysty odczyt otwarty. TeX innych sekcji niezmieniony. E3 historyczne zachowane; rewalidacja kontekstu i CI/PDF otwarte.

Następnie §10–13 oraz lokalny odbiór §6–9. Nie rozpoczynano dodatkowego globalnego audytu.
