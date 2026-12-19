# Rozszerzenie DG4/TD4 i chirurgii — etap 11

17.12.2026 • przypięta baza `f6711a72280e9ab74b51b9fcd1dccf4ee23241d8`.

Użytkownik rozszerzył zakres wcześniejszego refaktoru. Główny [plan lokalny](../../../../docs/pl/plan_geometrii_i_topologii_rozniczkowej.md) zawiera nowe numery i priorytety; plan globalny ma odpowiadający wpis. [Mapa rozszerzeń](expansion.json) wiąże 22 proponowane rozdziały z istniejącymi źródłami i lukami. P0: 7 rozdziałów, P1: 12, P2: 3 (odroczone). Dotychczasowe robocze identyfikatory pozostają bez zmian. Nieaktywny kandydat [TD4-15](TD4-15-chirurgie-torusow.tex) jest pierwszą nową partią, a nie samym konspektem.

## TD4-15: zakres wykonany

- Trywializacja wiązki normalnej, orientacje brzegowe, prymitywne nachylenie, realizacja liniowa, przedłużenie dyfeomorfizmu zachowującego meridian (twierdzenie tylko dla sklejeń liniowych).
- Wypchnięcie grupy podstawowej przez epimorfizm grupy brzegu na grupę wklejanej części; normalne domknięcie jednej relacji, abelianizacja; bez założenia injektywności grupy peryferyjnej.
- Równość χ i σ; jawne wejście zewnętrzne: addytywność sygnatury Nowikowa (także GT33 272–283), dowód zerowej formy części z brzegiem; kontrola b2± tylko przy określonych hipotezach; brak wniosku o parzystości.
- Przykłady T⁴ (ta sama krotność, różne H1) i torusa w S⁴ (całkowita sfera homologii dla |p|=1 bez wniosku o jednospójności).
- 410 linii, 9 jednostek, 6 środowisk proof, 10 etykiet; pięć odsyłaczy lokalnych ma cele. Kontrola mechaniczna nawiasów i środowisk bez błędów; nie jest to audyt matematyczny ani pełny resolver/kompilacja.

## Otwarte po etapie 11 (historyczne)

Spin i parzystość formy po sklejeniu, regularne włókna i specjalne obramowania, uchwyty okrągłe, Luttinger i wzory gauge wymagają dalszej pracy, z dokładnym rozliczeniem istniejących GT33, R36, DG4-14 i TD4-16/17. Dalszy etap: TD4-15 uzupełnić, następnie jeden audyt naprawczy, jeden E3/E4 i DG-01 oraz jeden S3/R3; kompilacja i resolver przy aktywacji. Priorytet źródłowy P0 poprzedza dalszą rozbudowę P1/P2. Katalog i rejestry audytów pozostają niezmienione.

## Etap 12 — TD4-15, 17.12.2026

Uzupełniono szkic do 968 wierszy, 22 jednostek i 12 środowisk dowodowych. Nowe części: struktury spin i ich znak brzegowy, parzystość formy i kontrprzykład z 2-torsją, model włókna wielokrotnego, standardowe otoczenia cusp/fishtail (wyniki zewnętrzne), uchwyty okrągłe i ich ślad pięciowymiarowy. Zakończono jeden [odczyt naprawczy](TD4-15-audyt-naprawczy.md). Następnie jeden wspólny E3/DG-01, jeden S3/R3. Nie aktywowano źródła, nie uruchomiono CI/PDF ani resolvera, nie zmieniono formalnych rejestrów. Właściciel zakresu: kontynuacja DG/TD, wyłączny przydział TD4-15 do odbioru.

## Etap 13 — TD4-15, wspólny E3/DG-01 (17.12.2026)

[Raport](TD4-15-E3-DG01.md): 22 jednostki, 12 dowodów, 4 przykłady i rachunki w tekście; 1068 wierszy. Uzupełniono uzasadnienia meridianu, formy części z brzegiem, nakryć spinowych oraz wzory odwrotności, bez zmiany konkluzji. Dziewięć celów odsyłaczy rozpoznano w przypiętych źródłach. LA27: historyczny reviewed_blob różni się od aktualnego, odnotowano rozbieżność. Formalne E3/DG-01, S3/R3, CI/PDF i resolver otwarte. Następnie jeden wspólny S3/R3.

## Etap 14 — TD4-15, wspólny S3/R3 (17.12.2026)

[Raport](TD4-15-S3-R3.md): 22/22 jednostki w S3 i R3 po korektach, 1141 wierszy, 12 dowodów, 23 zachowane etykiety, 18 lokalnych odsyłaczy i 9 atlasref. Uściślono obiekty i hipotezy chirurgii, formy przecięcia, struktur spinowych, mapę trywializacji modelu wielokrotnego oraz nieskręcony uchwyt okrągły. Delta LA27 kompatybilna z użytymi kontraktami (porównanie historycznego i aktualnego blobu); formalny status właściciela niezmieniony. Brak produkcyjnej aktywacji i zmian rejestrów; odbiór techniczny pozostaje otwarty. Następnie przygotowanie aktywacji, następnie TD4-16.

## Etap 15 — TD4-15, izolowany odbiór techniczny (17.12.2026)

[Raport](TD4-15-odbior-techniczny.md), [recepta](preview_td4_15.py), [metryka](TD4-15-preview-receipt.json): latexmk PASS (2 końcowe przebiegi), kontrola PDF 13/13 stron, lokalne odsyłacze 18/18 i kwalifikowane cele 9/9. Jedyna techniczna poprawka — skrócenie nagłówka bez zmiany matematyki. TD4 nie jest jeszcze aktywnym tomem; przygotowano kolejność i warunki jego atomowej aktywacji, bez formalnego awansu i bez produkcyjnego CI/resolvera. TD4-15 przekazany do wspólnej kolejki aktywacji; następnie przygotowanie TD4-16.

## Etap 16 — TD4-16, przygotowanie (17.12.2026)

[Źródło](TD4-16-sumy-wzdluz-powierzchni-i-chirurgia-luttingera.tex) i [rozpoznanie](TD4-16-rozpoznanie.md): sześć sekcji, 1280 wierszy, 20 jednostek, 15 dowodów, dwa przykłady. Ogólny model sumy, π₁/H₁ i Mayer–Vietoris, χ/σ (również dla niezerowych przeciwnych samoprzecięć), torusy obrzeżne, suma symplektyczna Gompfa i zakres twierdzenia McCarthy'ego–Wolfsona, pełny lokalny model Luttingera z konwencją meridianu i rachunkiem T⁴. 11/11 lokalnych odsyłaczy i 9/9 różnych kwalifikowanych celów rozpoznanych źródłowo; cele TD4-15 tymczasowe do aktywacji. Właściciel: kontynuacja DG/TD, wyłączny zakres TD4-16. Bez aktywacji, audytów, CI/PDF/resolvera i formalnych statusów. Następnie jeden audyt naprawczy TD4-16.

## Etap 17 — TD4-16, audyt naprawczy (17.12.2026)

[Raport](TD4-16-audyt-naprawczy.md): 20 jednostek i 15 dowodów, 1469 wierszy, 21 zachowanych etykiet. Doprecyzowano definicję i izotopijny reprezentant Luttingera, zgodność normalnych modeli, twierdzenie McCarthy’ego–Wolfsona, jądro torusów obrzeżnych oraz argumenty topologiczne i oba przykłady; bez nowych jednostek. 15/15 lokalnych ref, 14/14 różnych kwalifikowanych celów (TD4-15 roboczy). Wszystkie 16 poprzednich źródeł bez zmiany, dodano odsyłacze DG15 i TOP07. Nieaktywny szkic, bez CI/PDF, resolvera i formalnych statusów. Następnie jeden wspólny E3/DG-01.

## Etap 18 — TD4-16, wspólny E3/DG-01 (17.12.2026)

[Raport](TD4-16-E3-DG01.md): 20 jednostek, 15 dowodów, 2/2 przykłady i 12 bloków rachunków/konstrukcji w tekście ciągłym. 1567 wierszy, 21 zachowanych etykiet. E3 i DG-01 rozliczone osobno; bez ponawiania arytmetyki przykładów. Uzupełniono klasyfikację wiązek, gładkość pierwiastka polarnego, rzeczywistą klasę Thoma, zgodne J, oba pullbacki szyjki, znak generatora MW i centrowanie w Luttingerze. 16/16 lokalnych ref i 16/16 różnych kwalifikowanych celów (TD4-15 we wspólnej aktywacji). 18 poprzednich źródeł bez zmiany, nowa zależność AT13. Bez formalnych statusów ani CI/PDF i resolvera. Następnie jeden S3/R3 TD4-16.

## Etap 19 — TD4-16, wspólny S3/R3 (17.12.2026)

[Raport](TD4-16-S3-R3.md): 20/20 S3 i 20/20 R3, sześć sekcji tekstu ciągłego, 1668 wierszy, 15 dowodów i 2 zachowane przykłady, 21 zachowanych etykiet, 18/18 lokalnych ref i 16/16 różnych kwalifikowanych celów. Uściślono hipotezy i dziedziny, punkty bazowe, formę względną, dane sumy, metryki i skalowanie, warunki MW i reprezentanty Luttingera. 19 zależności bez zmian; zgodność delty z poprzednim E3/DG-01, bez powtarzania ich odczytów. Brak aktywacji i zmian formalnych rejestrów; następnie izolowany podgląd techniczny TD4-16 i kolejka aktywacji TD4.

## Etap 20 — TD4-16, izolowany odbiór techniczny (17.12.2026)

[Raport](TD4-16-odbior-techniczny.md), [recepta](preview_td4_16.py), [metryka](TD4-16-preview-receipt.json): latexmk PASS (2 końcowe przebiegi), kontrola wizualna PDF 16/16 stron, 21/21 AUX, 18/18 lokalnych ref, 16/16 różnych kwalifikowanych celów (2 robocze TD4-15). 19 zależności zgodnych, źródło niezmienione (`db92bd7d0336471335c365e6b3b731da5fe60e69`); bez powtórnej matematyki i globalnego CI/resolvera. Wspólna aktywacja TD4-15/16 oraz formalizacja nadal otwarte, przydział merytoryczny TD4-16 zwolniony. Następnie TD4-17 (P0): rozpoznanie rozwłóknień Lefschetza, monodromii i powierzchni eliptycznych.

## Etap 21 — terminologia TD4-15/16 i rozpoznanie TD4-17

[Delta](TD4-15-16-delta-terminologiczna.md), [rozpoznanie](TD4-17-rozpoznanie.md). TD4-15/16: poprawiono pięć i trzy wystąpienia zgodnie z obowiązującym standardem „rozwłóknienie”, z jednorazową lokalną kontrolą i izolowanym latexmk PASS; 13 i 16 stron, sześć zmienionych stron obejrzanych, pozostałe 23 identyczne pikselowo. Bloby `e09e6f3267e4b3143cd05e653d547217deb6932d`, `21583003c5ade726c9691d1a839eb0f56e7788ce`; wcześniejsze dowody zachowane, produkcyjna aktywacja nadal otwarta. TD4-17: rozpoznano źródła TOP07/19/26/27/29, GT22/24/25/31/33/34, ALG05/06/08/10, DG18/19, R36 oraz TD4-15/16. Właściciel: kontynuacja DG/TD, wyłącznie TD4-17. Następnie przygotowanie rozdziału, zaczynając od lokalnego modelu i monodromii.

## Etap 22 — TD4-17, przygotowanie części 1

[Źródło](TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex), [punkt wznowienia](TD4-17-przygotowanie-01.md): 726 wierszy, 13 jednostek, 9 dowodów, trzy sekcje, jeden przykład torusa. Definicja dodatniego rozwłóknienia, Ehresmann, transport geometryczny, lokalny dysk i cykl zanikający, iloraz włókna, trywializacja dopełnienia modelu, dobrze określony skręt Dehna, jawne sklejenie monodromii i znak Picarda–Lefschetza. 14/14 lokalnych ref i 3/3 kwalifikowanych celów sprawdzone źródłowo; bez audytu, formalnego statusu, aktywacji i CI/PDF. Następnie faktoryzacje, drogi wyróżnione i model uchwytu z obramowaniem względnym −1.

## Etap 23 — TD4-17, przygotowanie części 2 (18.12.2026)

[Źródło](TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex), [punkt wznowienia](TD4-17-przygotowanie-02.md): łącznie 1469 wierszy, 24 jednostki, 15 dowodów, 5 sekcji, 2 przykłady; delta 743 wiersze, 11 jednostek i 6 dowodów. Drogi wyróżnione, relacja monodromii nad sferą, ruchy Hurwitza (z macierzowym przykładem), obramowanie włóknowe, jawny rachunek znaku −1 uchwytu, realizacja nad dyskiem i domknięcie nad sferą, sekcja i potęga skrętu brzegowego. 28/28 lokalnych ref i 6/6 kwalifikowanych celów sprawdzone źródłowo (GW-22 jest identyfikatorem kanonicznym grafów i węzłów). Bez ponawiania części 1 i bez formalnych audytów, aktywacji lub CI/PDF. Następnie Euler, grupa podstawowa nad dyskiem i sferą, kontrola sekcji i meridianu.

## Etap 24 — TD4-17, przygotowanie części 3 (18.12.2026)

[Źródło](TD4-17-rozwloknienia-lefschetza-monodromia-i-powierzchnie-eliptyczne.tex), [punkt wznowienia](TD4-17-przygotowanie-03.md): łącznie 2037 wierszy, 33 jednostki, 20 dowodów, 6 sekcji, 5 przykładów; delta 568 wierszy, 9 jednostek, 5 dowodów i trzy przykłady. Homologia względna i Euler nad dyskiem, Euler nad zamkniętą bazą, grupa podstawowa nad dyskiem oraz sferą z dodatkową centralną klasą meridianu, przypadek sekcji i kryterium jednospójności. Przykłady: jeden cykl na torusie, rozdzielający cykl rodzaju dwa, regularne rozwłóknienie Hopfa razy okrąg bez sekcji. 44/44 lokalnych i 13/13 kwalifikowanych odsyłaczy źródłowo; 20 poprzednich blobów rozpoznania bez zmian, cztery nowe źródła TOP. Bez ponawiania poprzednich części, formalnych audytów, aktywacji i CI/PDF. Następnie rozwłóknienia rodzaju jeden i E(n).

## Punkt wznowienia — etap 31 (18.12.2026)
[Raport TD4-17](TD4-17-odbior-techniczny.md): po zakończeniu audytu naprawczego i wspólnych odczytów E3/DG-01 oraz S3/R3 (etapy 25–30 w planie lokalnym) izolowany latexmk PASS, 38 stron, 57 AUX, 129 lokalnych ref, 34 kwalifikowane wystąpienia, 24 przypięte zależności zgodne. Rozdziały TD4-15–17 oczekują wspólnej aktywacji i formalnych statusów. Następnie TD4-18 (P0) — rozpoznanie materiału.
