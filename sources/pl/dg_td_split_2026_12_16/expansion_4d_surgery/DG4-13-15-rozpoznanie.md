# DG4-13/15 — rozpoznanie materiału P0 (2026-12-20)

Podstawa odczytu: `5e30df69ed4f1645b1edabd2091d70824ae6a7ac`. Podstawa integracji: `0693609646d7c34e9ab8f046c80da780c673e14f` (delta HA-19 i AZ1-44/50, bez wpływu na zbadane źródła DG/TD). Kontynuacja §10 planu lokalnego po izolowanym odbiorze TD4-15–19. Rozpoznanie na poziomie źródeł i etykiet, nie nowy audyt cudzych rozdziałów. Odczytano katalog, plan globalny, standardy, rejestry M/E i kanoniczny, 24 źródła TeX oraz sześć lokalnych manifestów/raportów. Nie otwieramy ponownie audytów TD4.

## Mapa treści i rzeczywiste braki

| Materiał | Pokrycie i decyzja |
|---|---|
| GW-28, 409–508 (`sec:tg-sw-basic`, `thm:tg-sw-taubes`) | Klasy podstawowe tylko dla wersji wymiaru zero; niezerowanie dla kanonicznej i sprzężonej struktury przy b₂⁺ > 1, znak klasy wyznacznikowej i przeszkoda PSC. Zachować właściciela DG4-09/11/12; w DG4-13 przypomnieć precyzyjnie przez odsyłacz. Nie ma tu ogólnego sformułowania nierówności adjunkcji. |
| GW-28, 750–789; GW-33, 623–654 | Użycie nierówności adjunkcyjnych w wymiernej kontrakcji i obliczeniu klas K3. Nie jest to dowód ogólnej nierówności. |
| GW-29, 637–993; GW-30, 1051–1206 | Ściany, komory i model zmiany komory. Zachować w DG4-11/12: nie rozszerzać przypadku b₁=0 na twierdzenia, które nie wymagają tego założenia. |
| GW-32, 69–115, 464–680 | Klasa kanoniczna konfiguracji Parka, adjunkcja dla konkretnej sfery, mała perturbacja przy c²>0 i dokładna komora Taubesa–Li–Liu. Wykorzystać jako zastosowanie i ostrzeżenie o komorach, nie kopiować rachunków Parka. Właściciel konstrukcji TD4-12. |
| ALG-06, 486–579, 991–1095; ALG-07/08 | Wzór adjunkcji dla krzywej algebraicznej, Castelnuovo, przykłady K3 i krzywych wyjątkowych, minimalność algebraiczna. ALG zachowuje dowody i klasyfikację; DG4 rozróżnia gładkie/symplektyczne zanurzenie od holomorficznego. |
| ALG-09, 585–717; ALG-10, TOP-29 | Geometria Kählerowska, Chern/charakterystyka Eulera i Hodge. Nie kopiować ogólnej teorii. |
| TOP-11, 4198–4853 i 5299–koniec; DG-16/17 | Samoprzecięcie przez klasę Eulera wiązki normalnej, orientacje i forma przecięcia; wybrać TOP-11 jako kanoniczne źródło formalizmu topologicznego. |
| TD4-16, 499–653 i 936–1285 | Suma gładka: χ oraz σ; dowód sumy symplektycznej Gompfa z wyraźnie przyjętym twierdzeniem o otoczeniu. Nie powtarzać sklejenia, rozwinąć jedynie konsekwencje kanoniczne i minimalność. |
| TD4-17, 2352–3014 i sekcja transformacji logarytmicznej | Powierzchnie E(n), K3, sekcja, klasa kanoniczna oraz względna minimalność rozwłóknienia. Nie utożsamiać względnej minimalności z minimalnością całkowitego X. |
| R28/R34/R36 i rejestr archiwalny | Rozkład 4D i spinory, instantony/Donaldson oraz pomost do SW i knot surgery. Nie zidentyfikowano tu samodzielnego wykładu DG4-13/15 w odczytanym zakresie. Zachować istniejące etykiety, migrować u właścicieli zgodnie z mapą r31_36_gt22_34. |

## Kolejność i granice zakresu

**DG4-13** (wyłączny przydział kontynuacja DG/TD):
1. Kontekst, parowania i klasa kanoniczna, zgodna struktura dostosowana do powierzchni. Wzór adjunkcji symplektycznej z dowodem przez rozkład stycznej i normalnej (także ujemny kwadrat i genus zero). Jest to fundament używany również w DG4-15.
2. Klasy podstawowe i oczekiwany wymiar; przy torsji odróżniać strukturę Spin^c od klasy wyznacznikowej. Nierówność SW w bezpiecznym standardowym zakresie: zamknięta spójna zorientowana 4-rozmaitość, b₂⁺>1, powierzchnia gładka zamknięta spójna zorientowana, dodatniego rodzaju, klasa nietorsyjna i kwadrat ≥0. Głębokie twierdzenie przyjąć jako zewnętrzne, dokładnie wskazać źródło i wersję odpowiadającą niezmiennikom wymiaru zero. Dla b₂⁺=1 odrębnie ustalić komory, nie przenosić automatycznie wersji b₂⁺>1. Dla ujemnego kwadratu twierdzenie Ozsvátha–Szabó wymaga odpowiedniej wersji założeń (np. SW simple type w Cor. 1.7); sam wymiar zero jednej struktury nie oznacza typu prostego całej rozmaitości.
3. Minimalny rodzaj: wyprowadzenie ograniczeń z właściwą orientacją, rozróżnienie powierzchni spójnych i niespójnych; osobno twierdzenie Thoma w wersji symplektycznej. Wykorzystać już istniejące klasy K3/E(n), bez ponownego rachunku. Nie wstawiać opcjonalnych nowych przykładów bez zgody.

**DG4-15** (następny po przygotowaniu i odebraniu DG4-13):
1. Zgodne J, orientacja, pseudoholomorficzne krzywe: odsyłać do definicji, lematu i wzoru z DG4-13; tylko konsekwencje wymiaru 4. GSK/GAZ zachowują ogólne Cauchy–Riemann, transwersalność i teorię przestrzeni moduli.
2. Sfery wyjątkowe i minimalność symplektyczna, rozróżnienie z algebraiczną i gładką, niezerowanie Taubesa (GW-28), przypadek b₂⁺=1 tylko na udokumentowanej komorze (GW-32); nie twierdzić, że dowolna klasa o kwadracie −1 ma reprezentanta sferycznego.
3. Suma symplektyczna wzdłuż powierzchni genus g: z TD4-16 i tożsamości K²=2χ+3σ wyprowadzić K_Z²=K_1²+K_2²+8(g−1); nie utożsamiać wzoru liczbowego z pełną klasą kanoniczną (dane sklejenia/rim tori). Pełny wzór dla wybranych klas sklejonych wymaga ustalenia konkretnego zakresu i źródła.
4. Usher, *Minimality and symplectic sums*, Theorem 1.1: dla powierzchni symplektycznych równego dodatniego rodzaju i przeciwnych kwadratów osobno rozliczyć sferę wyjątkową rozłączną z powierzchnią, przypadek wiązki S² z powierzchnią jako sekcją, pozostałe przypadki. Wynik zewnętrzny; nie stosować do sum po sferach.

### Zweryfikowane wejścia bibliograficzne
- T. Perutz, *Smooth 4-manifolds and the Seiberg–Witten equations*, §28, Thm. 28.3–28.4, [tekst](https://web.ma.utexas.edu/users/perutz/GaugeTheory/FullCourse.pdf), standardowa nierówność dla nieujemnego samoprzecięcia i kontekst twierdzenia Thoma. Wymaga sprawdzenia konkretnego sformułowania przed wpisaniem do TeX.
- P. Ozsváth i Z. Szabó, *The symplectic Thom conjecture*, Ann. of Math. 151 (2000), 93–124, [arXiv:math/9811087v2](https://arxiv.org/abs/math/9811087v2): Thm. 1.1, Cor. 1.7 i Remark 1.10 (ujemne samoprzecięcie i komory), Thm. 3.1 (kanoniczna struktura i komora). Nie deklarowano dowodu tych głębokich wyników.
- M. Usher, *Minimality and symplectic sums*, IMRN 2006, 49857, [arXiv:math/0606543v3](https://arxiv.org/abs/math/0606543v3), Thm. 1.1. Sprawdzono rzeczywiste trzy przypadki, nie tylko abstrakt.

## Stan dowodów historycznych
Nie przenosimy statusów ani nie rozpoczynamy audytów źródeł innych właścicieli. Rejestry odczytane na podstawie `5e30df69ed4f1645b1edabd2091d70824ae6a7ac`.

| Źródło | Sygnał M/E | Zgodność lub ograniczenie |
|---|---|---|
| algebraic_geometry/06-powierzchnie-algebraiczne-przeciecia-rozdmuchania-i-szczegolne.tex | verified / E3 | dowody na innym blobie — nie przenosimy automatycznie |
| algebraic_topology/29-topologia-gladkich-zespolonych-odmian-projektowych-twierdzenia.tex | verified / E3 | oba zapisane bloby zgodne |
| graph_and_knot_theory/28-wprowadzenie-do-teorii-seiberga-wittena-i-zastosowan-w-wymiarz.tex | pending / E0 | brak formalnego odbioru w badanych rejestrach |
| graph_and_knot_theory/29-analityczne-podstawy-teorii-seiberga-wittena-przestrzenie-modu.tex | pending / E0 | brak formalnego odbioru w badanych rejestrach |
| graph_and_knot_theory/30-analiza-seiberga-wittena-od-lokalnego-przekroju-do-niezmiennik.tex | pending / E0 | brak formalnego odbioru w badanych rejestrach |
| graph_and_knot_theory/32-niezmienniki-seiberga-wittena-i-egzotycznosc-rozmaitosci-parka.tex | pending / E0 | brak formalnego odbioru w badanych rejestrach |
| graph_and_knot_theory/33-chirurgia-wzdluz-wezla-i-niezmienniki-czterorozmaitosci.tex | pending / E0 | brak formalnego odbioru w badanych rejestrach |
| algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex | verified / E3 | oba zapisane bloby zgodne |

Mapę sprawdzonych źródeł i blobów zapisano w `expansion.json` w obiekcie `recognition_dg4_13_15`. Pilot przyrostowy: odczyt ręczny przypiętych źródeł, bez deklarowania wykonania pełnego CLI lub PASS pilotażu, bez zmian globalnych rejestrów.
