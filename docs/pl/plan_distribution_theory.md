# Plan rozbudowy: Teoria dystrybucji (DT)

Stan bazowy 29.11.2026 po podziale: 21 aktywnych, 5 nowych, 26 docelowo. [Pierwotny plan wspólny](../../catalog/distribution_theory_structure_plan.json); [manifest migracji](../../catalog/distribution_harmonic_split_plan.json).

## Zasady

Zachować etykiety, aliasy, dowody i istniejące źródła. Nie dublować DT, HA, AF, ME ani PDE. Dla aktywnych rozdziałów najpierw sprawdzić pokrycie. Nowe rozdziały aktywować dopiero po opracowaniu materiału. Każdy etap: szczegółowe dowody, notacja, terminologia, odsyłacze, rysunki, kompilacja, kontrola PDF i niezależny audyt kontrolny. Status istniejącego źródła nie oznacza pełnego audytu. Poniższe doprecyzowania zakresu to proponowane kryteria ukończenia wcześniej przyjętych tematów.

## Rozdziały

### Podstawy dystrybucji

#### DT-01 — Przestrzenie funkcji gładkich i przestrzeń Schwartza

**ZWERYFIKOWANY — audyt szczegółowy i kontrolny według standardu DG-01, kompilacja samodzielna, kontrola wizualna 8 stron i integracja DT/HA zakończone.** [CI](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46308930583). Dawny DT-01. [Źródło](../../chapters/pl/distribution_theory/01-przestrzenie-funkcji-gladkich-i-schwartza.tex).

Zachować istniejące wyniki; zweryfikować kompletność i szczegółowość dowodów, przykłady i odsyłacze.

#### DT-02 — Funkcje testowe i ścisłe granice induktywne

**ZWERYFIKOWANY — dwa audyty szczegółowe i audyt kontrolny według standardu DG-01, kompilacja w kontekście DT-01, kontrola wizualna 9 stron oraz integracja DT/HA zakończone.** [CI](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46312317679). Dawny DT-02. [Źródło](../../chapters/pl/distribution_theory/02-funkcje-testowe-i-scisle-granice-induktywne.tex).

Zachować istniejące wyniki; zweryfikować kompletność i szczegółowość dowodów, przykłady i odsyłacze.

#### DT-03 — Dystrybucje i topologie przestrzeni dystrybucji

**ZWERYFIKOWANY — dwa audyty szczegółowe i audyt kontrolny według standardu DG-01, kompilacja w kontekście DT-01–02 i AF, kontrola wizualna 8 stron oraz integracja DT/HA zakończone.** [CI](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46313340181). Dawny DT-03. [Źródło](../../chapters/pl/distribution_theory/03-przestrzen-dystrybucji-i-topologie.tex).

Zachować istniejące wyniki; zweryfikować kompletność i szczegółowość dowodów, przykłady i odsyłacze.

#### DT-04 — Lokalność, nośniki, rząd i sklejanie dystrybucji

**ZWERYFIKOWANY — dwa audyty szczegółowe i audyt kontrolny według standardu DG-01, kompilacja w kontekście DT-01–03 i AF, kontrola wizualna 10 stron oraz integracja DT/HA zakończone.** [CI](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46315619431). Dawny DT-04. [Źródło](../../chapters/pl/distribution_theory/04-lokalnosc-nosniki-i-przedluzanie.tex).

Gładkie partycje jedności, sklejanie dystrybucji, nośnik osobliwy, lokalność rzędu, kryterium przedłużania i struktura dystrybucji jednopunktowych; po poprawkach audytu kontrolnego wymaga ponownej stabilizacji.

#### DT-05 — Pochodne dystrybucyjne i transpozycja operatorów

**ZWERYFIKOWANY — dwa audyty szczegółowe i audyt kontrolny według standardu DG-01, kompilacja w kontekście DT-01–04 i AF, kontrola wizualna 13 stron oraz integracja DT/HA zakończone.** [CI](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46316489647). Dawny DT-05. [Źródło](../../chapters/pl/distribution_theory/05-pochodne-dystrybucyjne-i-transpozycja-operatorow.tex).

Zachować istniejące wyniki; zweryfikować kompletność i szczegółowość dowodów, przykłady i odsyłacze.

#### DT-06 — Dystrybucje o zwartym nośniku

**ZWERYFIKOWANY — dwa audyty szczegółowe i audyt kontrolny według standardu DG-01, kompilacja w kontekście DT-01–05 i AF, kontrola wizualna 6 stron oraz integracja DT/HA zakończone.** [CI](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46317704924). Dawny DT-06. [Źródło](../../chapters/pl/distribution_theory/06-dystrybucje-o-zwartym-nosniku.tex).

Identyfikacja E' z dystrybucjami o zwartym nośniku bez powielania DT-04, topologie słaba-* i silna, zgodność topologii przy ustalonym nośniku, kontrprzykład uciekających delt, charakterystyka rodzin ograniczonych.

#### DT-07 — Splot dystrybucji i regularyzacja

**ZWERYFIKOWANY — dwa audyty szczegółowe i audyt kontrolny według standardu DG-01, kompilacja w kontekście DT-01–06 i AF, kontrola wizualna 14 stron oraz integracja DT/HA zakończone.** [CI](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46318976156). Dawny DT-07. [Źródło](../../chapters/pl/distribution_theory/07-splot-dystrybucji-i-regularyzacja.tex).

Splot przy właściwym dodawaniu nośników: konstrukcja przez iterowane działanie i odcięcia, niezależność, ciągłość na funkcjach testowych, zgodność ze splotem ze zwartym czynnikiem, przemienność, nośniki, pochodne, przykład na półprostej; silna regularyzacja w E'.

#### DT-08 — Skoki, iloczyny dystrybucji i ograniczenia rachunku

**ZWERYFIKOWANY — dwa audyty szczegółowe i audyt kontrolny według standardu DG-01, kompilacja w kontekście DT-01–07 i AF, kontrola wizualna 9 stron oraz integracja DT/HA zakończone.** [CI](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46320597678). Dawny DT-08. [Źródło](../../chapters/pl/distribution_theory/08-skoki-powierzchniowe-i-iloczyny-dystrybucji.tex).

Pochodne funkcji charakterystycznych, dystrybucyjna postać wzoru Gaussa, przykład kuli, drugie pochodne i laplasjan przy skoku, przykłady płaskiej hiperpowierzchni, dokładny rząd pochodnej miary powierzchniowej, przeszkoda algebraiczna dla rozszerzenia mnożenia przez funkcje gładkie.

### Transformacja Fouriera

#### DT-09 — Transformacja Fouriera w przestrzeniach Schwartza i L1

**ZWERYFIKOWANY — matematyczne 2+1, integracja DT/HA, terminologia, kompilacja DT-01–09 z AF i kontrola wizualna 10 stron (78–87) PASS.** [CI](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46323470909). [Raport](../../audits/distribution_theory_ch09_detail_2026-11-30.md). Dawny DT-09. [Źródło](../../chapters/pl/distribution_theory/09-transformacja-fouriera-schwartz-l1.tex).

Iteracje transformacji Fouriera i odbicie, sprzężenie zespolone, transformata iloczynu w przestrzeni Schwartza, wielowymiarowy Gauss z macierzą dodatnio określoną, transformata pochodnych słabych w L1 oraz wewnętrzne odsyłacze do ciągłości translacji w DT-07. Jednostajna ciągłość transformaty w L1, punktowa zbieżność regularyzacji Gaussa w punktach ciągłości oraz norma, gęstość i właściwość obrazu transformacji w C0 z konstrukcją wielomianów o współczynnikach ±1 i nieciągłością odwrotności.

#### DT-10 — Dystrybucje temperowane i ich transformacja Fouriera

**ZWERYFIKOWANY — matematyczne 2+1 z kontrolą równoważności zmian terminologicznych, kompilacja DT-01–10 z AF, bramka notacji i terminologii, kontrola wizualna 15 stron (88–102) PASS.** [CI](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/47298408171). [Raport](../../audits/distribution_theory_ch10_detail_2026-11-30.md). Dawny DT-10. [Źródło](../../chapters/pl/distribution_theory/10-dystrybucje-temperowane-i-fourier.tex).

Kryterium ograniczoności rodzin w słabej-* i silnej topologii, zgodność transformaty dystrybucyjnej z całkową w L1, przesunięcia i modulacje oraz transformaty fal płaskich. Pełna charakterystyka mnożników przestrzeni Schwartza (również konieczność warunku wzrostu) i konstrukcja silnej aproksymacji dystrybucji temperowanych funkcjami testowymi z oszacowaniem O(1/n). Odwracalne liniowe zmiany współrzędnych, transformata wielomianu oraz wzór na transformatę splotu dystrybucji temperowanej z dystrybucją o zwartym nośniku wraz z uzasadnieniem zamiany całki i parowania.

#### DT-11 — Transformacja Fouriera w L2 i twierdzenie Plancherela

**AKTYWNY — matematyczne 2+1 PASS, integracja DT/HA i terminologia PASS; końcowa kompilacja uruchomiona, wynik CI i PDF otwarte. Odrębne REVIEW HA-18.** [Raport](../../audits/distribution_theory_ch11_detail_2026-12-04.md). Dawny DT-11. [Źródło](../../chapters/pl/distribution_theory/11-plancherel-i-zgodnosc-transformat.tex).

Odwracanie przez obcięcia w normie L2 z dokładnymi błędami i podciągami zbieżnymi prawie wszędzie; reguły transformacji unitarnej, kryterium pochodnych słabych i energia gradientu, przykład funkcji sinc należącej do L2, lecz nie do L1.

#### DT-12 — Splot funkcji i nierówność Younga

**ISTNIEJE — audyt pokrycia.** Dawny DT-12. [Źródło](../../chapters/pl/distribution_theory/12-splot-funkcji-i-young.tex).

Pełne uzasadnienie mierzalności i niezależności od reprezentantek w nierówności Younga, ciągłość i zanikanie splotu dla wykładników sprzężonych, algebra Banacha L1 i jej działanie na Lp, ostrość stałej dla jądra L1, transformata splotu L1–L2 i dokładna norma operatora, splot dwóch funkcji L2.

#### DT-13 — Interpolacja zespolona i nierówność Hausdorffa–Younga

**ISTNIEJE — audyt pokrycia.** Dawny DT-13. [Źródło](../../chapters/pl/distribution_theory/13-interpolacja-zespolona-i-hausdorff-young.tex).

Interpolacja norm jednej funkcji i odróżnienie jej od interpolacji operatorów, zgodność przedłużeń na przecięciach przestrzeni, uzasadnienie ciągłości włożeń Schwartza do Lp, odwrotna transformacja i zgodność z całką, dolne oszacowanie normy operatorowej za pomocą funkcji Gaussa oraz ostrość na krańcach p=1,2. Ostra nierówność Babenki–Becknera pozostaje poza zakresem udowodnionych wyników.

#### DT-14 — Transformacja Fouriera miar

**ISTNIEJE — audyt pokrycia.** Dawny DT-14. [Źródło](../../chapters/pl/distribution_theory/14-transformacja-fouriera-miar.tex).

Różniczkowanie transformaty przy istnieniu momentów i oszacowanie Lipschitza; dodatnia określoność transformaty miary dodatniej, związek z funkcją charakterystyczną; odtworzenie gęstości L1 i C0 przy całkowalnej transformacie; splot miary z funkcją L2 i dokładna norma operatorowa. Uzasadnienie niezależności klasy splotu od reprezentantki. Twierdzenie Bochnera nie jest tu dowodzone.

#### DT-15 — Transformacja funkcji radialnych i funkcje Bessela

**ISTNIEJE — audyt pokrycia.** Dawny DT-15. [Źródło](../../chapters/pl/distribution_theory/15-transformacja-fouriera-funkcji-radialnych.tex).

Równanie Bessela, różniczkowanie szeregu i rekurencje; jawne wzory radialne w wymiarach 2 i 3, transformata kuli; transformata miary powierzchniowej sfery i jej zanikanie pomimo osobliwości miary; unitarna inwolucja radialna w ważonej przestrzeni L2, zbieżność obciętych całek w normie.

#### DT-16 — Transformata dystrybucji o zwartym nośniku i twierdzenie Paleya–Wienera–Schwartza

**ISTNIEJE — audyt pokrycia.** Dawny DT-16. [Źródło](../../chapters/pl/distribution_theory/16-transformata-dystrybucji-o-zwartym-nosniku.tex).

Zachowana historyczna etykieta twierdzenia o transformacie rzeczywistej; dowód przez odsyłacz do DT-10. Funkcja podpierająca i oddzielanie od zbioru wypukłego; holomorficzne przedłużenie z dokładnym oszacowaniem przez funkcję podpierającą (zmienne odcięcia); implikacja odwrotna przez przesunięcie konturu i lokalizację nośnika; przypadek kuli, dystrybucje punktowe i przedział.

### Struktura topologiczna i dalsza teoria

#### DT-17 — Przestrzenie Montela i nuklearne

**ISTNIEJE — audyt pokrycia.** Dawny DT-17. [Źródło](../../chapters/pl/distribution_theory/17-montel-i-nuklearnosc.tex).

Zachować istniejące wyniki; zweryfikować kompletność i szczegółowość dowodów, przykłady i odsyłacze.

#### DT-18 — Topologiczne iloczyny tensorowe

**ISTNIEJE — audyt pokrycia.** Dawny DT-18. [Źródło](../../chapters/pl/distribution_theory/18-topologiczne-iloczyny-tensorowe.tex).

Zachować istniejące wyniki; zweryfikować kompletność i szczegółowość dowodów, przykłady i odsyłacze.

#### DT-19 — Twierdzenie o jądrze Schwartza

**ISTNIEJE — audyt pokrycia.** Dawny DT-19. [Źródło](../../chapters/pl/distribution_theory/19-twierdzenie-o-jadrze-schwartza.tex).

Zachować istniejące wyniki; zweryfikować kompletność i szczegółowość dowodów, przykłady i odsyłacze.

#### DT-20 — Induktywne iloczyny tensorowe przestrzeni testowych

**ISTNIEJE — audyt pokrycia.** Dawny DT-20. [Źródło](../../chapters/pl/distribution_theory/20-induktywne-iloczyny-tensorowe.tex).

Zachować istniejące wyniki; zweryfikować kompletność i szczegółowość dowodów, przykłady i odsyłacze.

#### DT-21 — Rozwiązania fundamentalne i twierdzenie Malgrange'a–Ehrenpreisa

**ISTNIEJE — sprawdzić i uzupełnić.** Dawny DT-21. [Źródło](../../chapters/pl/distribution_theory/21-rozwiazania-fundamentalne.tex).

Uzupełnić rozwiązania fundamentalne operatorów o stałych współczynnikach, twierdzenie Malgrange'a–Ehrenpreisa i konsekwencje; uzgodnić pokrycie z PDE.

#### DT-22 — Dystrybucje na rozmaitościach i operacje geometryczne

**AKTYWNY — audyt matematyczny, samodzielna kompilacja i kontrola rysunku zakończone; walidacja integracyjna oczekuje.** [Źródło](../../chapters/pl/distribution_theory/22-dystrybucje-na-rozmaitosciach.tex).

Dystrybucje na rozmaitościach: gęstości, mapy, lokalizacja, podział jedności, nośniki, transport przez dyfeomorfizmy i podstawowe operacje.

#### DT-23 — Zbiory falowe i podstawy analizy mikrolokalnej

**AKTYWNY — audyt szczegółowy i kontrolny, samodzielna kompilacja oraz kontrola PDF zakończone; walidacja integracyjna oczekuje.** [Źródło](../../chapters/pl/distribution_theory/23-zbiory-falowe.tex).

Nośnik osobliwy, zbiór falowy, lokalizacja Fouriera, przykłady, podstawowe kryterium iloczynu; bez rozbudowanej teorii pseudoróżniczkowej.

### Transformacja Laplace'a

#### DT-24 — Transformacja Laplace'a jednostronna i dwustronna

**AKTYWNY — audyt szczegółowy i kontrolny, samodzielna kompilacja, kontrola PDF oraz walidacja integracyjna zakończone.** [Źródło](../../chapters/pl/distribution_theory/24-transformacja-laplacea.tex). [Test integracyjny PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46299720225).

Jednostronna i dwustronna transformacja Laplace'a, obszar zbieżności, holomorficzność, własności, splot i przykłady; krótko Mellin i Hankel z odsyłaczem do DT15.

#### DT-25 — Odwracanie transformacji Laplace'a i całka Bromwicha

**AKTYWNY — audyt szczegółowy i kontrolny, samodzielna kompilacja, kontrola PDF oraz walidacja integracyjna zakończone.** [Źródło](../../chapters/pl/distribution_theory/25-odwracanie-transformacji-laplacea.tex). [Test integracyjny PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46303590890).

Wzór odwrotny, całka Bromwicha z hipotezami, odwracanie Fouriera, przesuwanie konturu i przykłady.

#### DT-26 — Transformacja Laplace'a dystrybucji

**AKTYWNY — audyt szczegółowy i kontrolny, samodzielna kompilacja, kontrola PDF oraz walidacja integracyjna zakończone.** [Źródło](../../chapters/pl/distribution_theory/26-transformacja-laplacea-dystrybucji.tex). [Test integracyjny PASS](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/46306713985).

Transformata Laplace'a dystrybucji o odpowiednim nośniku i wzroście, tłumienie wykładnicze, pochodne, splot, jednoznaczność i przykłady.

## Kolejność

1. DT21 — uzupełnienie rozwiązań fundamentalnych.
2. DT22–23 — rozmaitości i analiza mikrolokalna.
3. DT24–26 — Laplace.
4. Kontrola DT01–20 i uzupełnienie tylko wykrytych luk.

## Uzgodnione ograniczenia

Dawny DT38 (Mellin/Hankel) włączony do DT24. Radon (dawny DT39) odłożony. Podstawy Fouriera pozostają w DT, szeregi i całki osobliwe w HA.


## 28 XII 2026 — końcowy odbiór
26/26 rozdziałów, 302 dowody, 125 przykładów, 533 jednostki R3/S3. Historyczny DG-01/E3 zachowany po lokalnych rewalidacjach §5.1; globalna spójność i CI/PDF PASS (265 stron). [Raport końcowy](../../audits/distribution_theory/2026-12-28-DT-globalny-odbior-koncowy.md). Statusy historyczne powyżej nie zastępują aktualnych blobów i wyników z tego raportu.
