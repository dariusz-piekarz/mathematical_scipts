# AT-33–36 — formalizacja końcowa zakresowa (15.12.2026)

Kontynuacja raportu 2026-12-15-AT-32-36-reconciliation.md. Wejście 4e1ce627f02eaf637a8488e6aa61c9645222b7f5; porównanie z 35987b9f6724cbccfe3ca19fa2108fc20205185b: jeden dodatkowy raport RTPC, bez zmian źródeł AT ani rejestrów. Zachowano istniejące CI/resolver 49400451999, kandydat a74c61b4d50545bc5ffe83df03673ee28b2feb79, oraz historyczne lokalne E3, DG-01 i DK-01. Bez ponawiania tych odbiorów.

## Delta zapisanych zależności

| Rozdział | Zmienione cele AT | Zmienione | Niezmienione | Rozliczenie |
|---|---|---:|---:|---:|
| AT-33 | 12, 14, 15, 16, 17, 18, 07, 03, 08 | 9 | 1 | 10/10 |
| AT-34 | 03, 04, 05, 06, 07, 12, 13 | 7 | 6 | 13/13 |
| AT-35 | 04, 05, 06, 07, 12, 13, 16, 17 | 8 | 6 | 14/14 |
| AT-36 | 17, 18 | 2 | 1 | 3/3 |
| Razem | 13 różnych plików | 26 | 14 | 40/40 |

Odczytano stare i aktualne bloby 13 plików; porównano zbiory etykiet (identyczne), używane sformułowania i kontekst odwołań odbiorców. Nie jest to ponowny pełny audyt matematyki ani pełny graf niejawny.

- AT-03: dualność nad ciałem oraz długie ciągi dokładne homologii/kohomologii; zachowane odwzorowania i założenia, doprecyzowane stopnie.
- AT-04: struktura CW, nakrycie uniwersalne i podnoszenie; doprecyzowane warunki niepustości i konteksty.
- AT-05: niezmienniczość homotopijna, kompleks komórkowy i warstwy; zachowany zakres dla skończonych CW.
- AT-06: Whitehead, słaba równoważność, zwarte podkompleksy, HEP; zachowane używane hipotezy. AT-35 jawnie uzasadnia rozszerzenie konstrukcji komórkowej na dowolny CW.
- AT-07: prawo wykładnicze, wiązka jako fibracja Serre’a i długi ciąg homotopii; zachowane warunki i dokładność w niskich stopniach z punktami bazowymi.
- AT-08: Künneth z warunkiem skończonego wymiaru; AT-33 rozlicza ten warunek.
- AT-12: dokładna para, pierwsza ćwiartka, skończony wymiar bazy i naturalność w kontekście komórkowym; AT-34 nie stosuje ograniczonego twierdzenia Serre’a do dowolnego BK, AT-35 korzysta z osobnego zewnętrznego wyniku dla ogólnej bazy BG.
- AT-13: model bar BG, diagonalne lewe działanie, prawe działanie przez odwrotność i nakrycie uniwersalne; konwencje AT-34 i AT-35 zgodne.
- AT-14: operacje Steenroda, wzór Cartana i relacje Adema; zachowane równania i kolejność składania.
- AT-15: naturalność operacji i przykład zawieszenia CP², zgodne z odwołaniem na poziomie rozdziału.
- AT-16: stabilizacja względem zwykłych zawieszeń i element eta rzędu dwa; AT-35 rozróżnia przypadek ekwiwariantny.
- AT-17: stabilna kategoria homotopii widm, reprezentacja kohomologii, iloczyn i teleskop; monoid w Ho(Sp), nie struktura E-infinity; zachowane konwencje zredukowane i X+.
- AT-18: Pontriagin–Thom dla MO/MSO, zachowane izomorfizmy i współkońcowe stopnie k≥2; AT-36 stosuje analogię oraz odrębny wynik dla zespolonych struktur normalnych, bez utożsamiania MO i MU.

Wynik delty: 26/26 PASS. Wraz z 8/8 AT-32: 48/48 zapisanych relacji. Historyczne bloby i świadectwa zachowane.

## PDF

Artefakt 16812924156, run 49400451999, 883 strony. Oględziny w skali przeglądowej wszystkich 125 końcowych stron fizycznych 759–883 oraz kontrola granic bloków tekstowych. Nie stwierdzono widocznych usterek składu.

| Zakres | Strony fizyczne | Liczba |
|---|---|---:|
| AT-32, końcówka | 759–771 | 13 |
| AT-33 | 772–795 | 24 |
| AT-34 | 796–818 | 23 |
| AT-35 | 819–843 | 25 |
| AT-36 | 844–877 | 34 |
| Dodatek A | 878–883 | 6 |
| Razem | 759–883 | 125 |

Wybrano końcowe 125 stron istniejącego artefaktu; zakres obejmuje 106 stron AT-33–36 oraz 19 stron sąsiednich. To odbiór tego artefaktu, nie nowszego PDF PR #67. Nie kompilowano.

## Formalizacja

Cztery rejestry: audit_registry, global_detail_audit, example_detail_audit, global_library_inventory. Zakres zmian ograniczony do wpisów AT-33–36; bieżące mapy zależności, odbiór PDF i raport formalizacji, historyczne E3/DG-01 i DK-01 bez zmian. Plan uzupełniony. Formalizacja zakresowa AT-00–36: 37/37. Nie nadano globalnego PASS.

**AT-00–36 — Następnie:** globalna spójność na podstawie istniejących odbiorów, rozliczenie pełnego grafu niejawnego, archiwów, ręcznej przeglądarki i aktualnego PDF PR #67. Bez ponawiania odebranej matematyki.
