# AZ2-05 — przygotowanie materiałowe i pełny szkic

Data: 29.12.2026. Właściciel: AZ2-owner. Przydział wyłączny: `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex`, niniejszy raport i plan AZ II. Baza rozpoznania `828135130850fe1d4aa5b02f0a59828a6c252bc1`, uzgodniony rodzic `908cfbbf3bf4eb706a31ffc62a309da124a6edb7`. Źródło wyjściowe `bb689f48091563105df56880d259a7350bce22f0` (805 wierszy).

## Zakres i granice własności

1. Wiązka styczna, kostyczna i kanoniczna: zespolona struktura na rzeczywistej wiązce stycznej, lokalne funkcje przejścia, wiązka kanoniczna bez wprowadzania klasyfikacji wiązek przez dzielniki.
2. Typy form i różniczki meromorficzne: rozkład po zespoleniu, charakterystyka holomorficzności, rząd i zamkniętość.
3. Całkowanie i okresy: dobrze określona całka, pierwotna i kryterium zanikania okresów, parowanie z homologią, baza symplektyczna.
4. Residua, cofanie różniczek i zasada argumentu: definicja i globalne twierdzenie u dotychczasowego właściciela, rachunek przy lokalnym rozgałęzieniu, różniczka logarytmiczna.
5. Różniczki na podstawowych modelach: sfera, torus, model hipereliptyczny obu parzystości.

5 definicji, 5 stwierdzeń, 1 twierdzenie, 7 dowodów, 3 formalne przykłady. Nie wprowadzano RR, Abel–Jacobiego, klasyfikacji dzielników ani dalszych wyników planu.

## Rozliczenie ALG-04

W `ALG-04` na blobie `35888fbcc5b7415a0c06d763b76573ee37be49d3`, sekcja `sec:residue-compact`, znajduje się definicja residuum różniczki, dowód niezależności od mapy i twierdzenie `tw:residue-general` dla każdej zwartej spójnej powierzchni Riemanna (nie tylko krzywej algebraicznej). Dowód opiera się na lokalnych rozwinięciach i dodawaniu całek brzegowych. Nie przenoszono ani nie dublowano twierdzenia, dowodu ani jego wniosku o różniczce logarytmicznej; AZ2-05 korzysta z istniejącego właściciela i dowodzi własnych wyników dotyczących cofania. Brak cyklu zależności merytorycznej.

**Otwarte centralnie:** ALG-04 ma nieaktualny formalny odbiór (statusy na wcześniejszym blobie `ae439f8c70f08db07b339bf94118b71202a7ca52`; E2/DG in_progress, nieaktualne CI/PDF). Potwierdzenie treści nie jest formalnym odbiorem właściciela. Przed aktywacją AZ2-05 uzgodnić utrzymanie własności i doprowadzić odbiór aktualnego ALG-04 do wymaganego poziomu albo centralnie zatwierdzić migrację z aktualizacją dotychczasowych odsyłaczy. Nie zmieniano ALG-04.

## Bezpośrednie zależności

| ID | Ścieżka | Blob | Odbiór |
|---|---|---|---|
| ALG-04 | `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` | otwarty formalnie |
| AZ1-02 | `chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex` | `8d1392addfd1cf0d1d09bc99e1d18166f2df25e0` | E3/DG zgodne; CI/PDF PASS |
| AZ1-05 | `chapters/pl/complex_analysis_i/05-calkowanie-zespolone.tex` | `6222a5802e34522ed653c221130382be4ec78243` | E3/DG zgodne; CI/PDF PASS |
| AZ1-06 | `chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex` | `eab47f367439aabfbadbf3b7351e2b7886b2ed31` | E3/DG zgodne; CI/PDF PASS |
| AZ1-10 | `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex` | `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c` | E3/DG zgodne; CI/PDF PASS |
| AZ1-13 | `chapters/pl/complex_analysis_i/13-szeregi-laurenta.tex` | `94b44aa8876513d99ccc90cfa6c2c690ad460a47` | E3/DG zgodne; CI/PDF PASS |
| AZ1-15 | `chapters/pl/complex_analysis_i/15-funkcje-meromorficzne.tex` | `3069de24d94968db4b7f016c192c1badbea7f516` | E3/DG zgodne; CI/PDF PASS |
| AZ2-01 | `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` | lokalny, przekazany centralnie |
| AZ2-02 | `drafts/pl/complex_analysis_ii/02-odwzorowania-holomorficzne-i-funkcje-meromorficzne.tex` | `15b4a591f3cd4f5d9cc4010a5c45a357dab8cdc3` | lokalny, przekazany centralnie |
| AZ2-04 | `drafts/pl/complex_analysis_ii/04-topologia-powierzchni-zwartych-i-wzor-riemanna-hurwitza.tex` | `ed05976fdabbfd842228586c1fa5730edad4fbf7` | lokalny, przekazany centralnie |
| TOP-03 | `chapters/pl/algebraic_topology/03-algebra-homologiczna-moduly-kompleksy-i-ko-homologie.tex` | `0d9e32a21c87f5f4e3d8f76cef84a17d073f427b` | E3/DG zgodne; CI/PDF PASS |
| TOP-05 | `chapters/pl/algebraic_topology/05-homologia-przestrzeni.tex` | `48b0cbe63af983517b750df1fcc5d74f3963be95` | E3/DG zgodne; CI/PDF PASS |
| TOP-09 | `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` | `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` | E3/DG zgodne; CI/PDF PASS |
| TOP-31 | `chapters/pl/algebraic_topology/31-minimalne-przypomnienie-geometrii-rozniczkowej.tex` | `a75ae46e624483e0dc596c4b51207bfda0f510ef` | E3/DG zgodne; CI/PDF PASS |

14 źródeł: 3 lokalne i 11 aktywnych, w tym 10 z aktualnymi wpisami E3/DG/CI/PDF i wskazany odrębnie ALG-04.

## Kontrole statyczne

- 20/20 unikalnych etykiet; 0 kolizji z 78 etykietami AZ2-01–04 (AZ2-03 `dc396852412749ddc98661b4a34f5a6705fe46c5`).
- 33/33 wystąpień kwalifikowanych, 31 różnych celów, dokładnie jedno wystąpienie etykiety celu u wskazanego właściciela; 0 lokalnych odsyłaczy.
- Parser lexical-0.2 (`5c582c0b7b16ba2f94eb6df56d98e00b826c9b13`): 43 segmenty, 31850/31850 znaków, 0 diagnostyk, self-test 21/21.
- Terminologia: 1 plik, 0 naruszeń; kontrola „mapa” (chart) 0 naruszeń, self-test PASS.
- Izolowany skan standardów matematycznych z pustym zbiorem akceptacji: 0 kandydatów, self-test PASS. Nie jest to pełne CI.
- Wszystkie cztery użyte narzędzia zgodne z blobami bazy.

## Współbieżność i stan rejestrów

Pięć równoległych commitów AP/TL/DG/TD4 (20 ścieżek), bez kolizji ze źródłami właścicieli, standardami, narzędziami, planem ani przydziałem AZ2. Porównano 44/44 rekordów 11 aktywnych właścicieli po zmianie czterech rejestrów; wszystkie identyczne.

- `catalog/audit_registry.json`: `0c30f29954a2c289c222285b7e3d7eb798db18b5`
- `catalog/example_detail_audit.json`: `9db31ccc9d0913a1be8a34703edffda67c802878`
- `catalog/global_detail_audit.json`: `71dc6788bdcec9f5d0ad0df629572840c515cdb2`
- `catalog/global_library_inventory.json`: `be2ab412a7915cdfb3f146d8f8e7ee904f6f29b3`
- `catalog/books.json`: `c1b4040cdd46ffe8803b9b950fed3f8ff5a6a056`; AZ II nadal nieaktywny.

Nie zmieniono AZ2-01–04, katalogu, rejestrów, właścicieli ani źródeł wspólnych; nie nadano formalnych statusów. CI, finalna kompilacja/PDF i wykonawczy resolver otwarte.

**Następnie:** pełny audyt naprawczy AZ2-05 na blobie `bb689f48091563105df56880d259a7350bce22f0`.
