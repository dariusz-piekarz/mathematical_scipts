# TD4-15 — izolowany odbiór techniczny i przygotowanie aktywacji

17.12.2026 • wejścia odczytano na `da59788c0a396e6724d1c8493b28144a46b2d64b`.
Aktualny kandydat źródła: `aed90f83dfb718f807ef12c991e8924746fd3394`; poprzedni blob odczytu S3/R3: `a3d0866dc0614714a53291066671b9e056de48ef`.

## Odbiór lokalny (rzeczywiście wykonany)

- Wszystkie sześć blobów zależności zapisanych w [E3/DG-01](TD4-15-E3-DG01.md) zgodne. Rozbieżność historycznego statusu LA27 rozliczona dla konsumenta w [S3/R3](TD4-15-S3-R3.md); bez zmiany statusu właściciela.
- [Recepta](preview_td4_15.py), [metryka wejść i wyniku](TD4-15-preview-receipt.json): dokładna preambuła aktywnego mastera DG (blob `032f7312468b17391d7219f6505833eb9cdaa47d`), drukowa definicja atlasref z istniejącego mastera LA, niezmieniony kanoniczny blok listingów. Numer 15 ustawiony w podglądzie, a nie w produkcji.
- Rzeczywisty pdflatex 1.40.26 (TeX Live 2025/dev/Debian), latexmk 4.86; lokalny niekompletny format i mapa fontów odtworzone w prywatnym katalogu TEXMF z zainstalowanych zasobów. Bez zmian infrastruktury repozytorium i bez obchodzenia kontroli logów. Nie jest to identyczne środowisko produkcyjnego workflow.
- Pierwsze wyrenderowanie ujawniło przepełnienie o 9.56264 pt w nagłówku stwierdzenia `prop:td4-torus-round-trace`. Jedyna delta źródła: skrócenie nazwy „Ślad transformacji o prymitywnym kierunku” do „Ślad chirurgii torusa”. Warunek prymitywności (q,r) nadal bez zmian w treści; wszystkie kwantyfikatory, konkluzje, dowody i etykiety identyczne. Odczyt zmiany potwierdza równoważność; nie ma podstawy do powtórnego audytu matematycznego.
- Końcowy latexmk zakończony kodem 0; dwa przebiegi pdflatex po korekcie, stabilne AUX i odsyłacze, brak Overfull, błędów, ostrzeżeń o nierozpoznanych/zdublowanych etykietach i brakujących znakach; PDF 13 stron A4. SHA256 PDF: `7b0bdc88f883cefa4b3e7ead6b77c64e650c20879add77f63a7a8fd886eb7ae6`; log: `7de9bc7119acbf59b44420471a22ecb0a0439e6738127a80f1fb66a5bf4cdec1`, AUX: `57a48e30af5e60440169969ef14f80712a7a60b56ae277dae987e0a4a99a40fa`, FLS: `671a6eb0e9463aae819999f79d7b28ea49f9701d76f5c26ac539076ecc9759ca`.
- Wizualnie sprawdzono 13/13 wyrenderowanych stron, z odczytem granic bloków tekstowych i kontrolą łączności akapitów, nagłówków, wzorów i odsyłaczy; brak ucięć i przepełnień, brak „??” w ekstrakcji tekstu. P1–4: dane brzegowe, grupa i sygnatura; P5–8: przykłady i spin; P9–11: parzystość, włókna i specjalne otoczenia; P12–13: uchwyty i konkluzje.
- 23 unikatowe etykiety, 18/18 lokalnych odsyłaczy, 9/9 jednoznacznych par **rozdział katalogowy + etykieta** (TOP-04, TOP-06, TOP-11 i LA-27), odczytane w rzeczywistych źródłach. To kontrola celowana; drukowy atlasref wytwarza opis, nie sprawdza działania pełnego resolvera Atlasu.

Uruchomienie z katalogu repozytorium:
```bash
python sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/preview_td4_15.py --root . --out /tmp/td4-15-preview
```
Wymaga działającego TeX Live, latexmk i pdfinfo. Nie zmienia aktywnego mastera ani rejestrów.

## Integracja docelowa — blokada konstrukcyjna, nie defekt rozdziału

Aktualny `catalog/books.json` rejestruje wspólny DG/TD z 20 rozdziałami oraz GT i AT; brak TD4/DG4 jako aktywnych książek. Brak TD4-15 w global_inventory, M/E i rejestrze kanonicznym. Nie można nadać formalnego PASS dla nieistniejącego tomu ani dopisywać pojedynczego rozdziału do niewłaściwego właściciela.

| Etap aktywacji | Status |
|---|---|
| Uzgodnienie zakresów TD4-01–14 z zabezpieczonymi R31–36 i GT22–34; pozostawienie GT/AT do czasu atomowego odbioru | otwarte, mapa etap 9 istnieje |
| Ustalenie identyfikatora książki, ścieżek rozdziałów, kolejności i stabilnych aliasów; TD4-19 po TD4-03, TD4-15/16/17 przed TD4-10 zgodnie z planem | otwarte |
| Włączenie TD4-15 z blobem `aed90f83dfb718f807ef12c991e8924746fd3394` bez duplikacji źródeł; dodanie mastera preferującego wspólne standardy, drukowego atlasref | przygotowane wejście |
| Katalog, inwentaryzacja, manifest, topic/aliasy, rejestry M/E i kanoniczny, kolejka, integracja aplikacji i testy zgodności | aktualizować atomowo wraz z masterem; brak fikcyjnych wpisów |
| Najmniejszy odpowiedni CI i PDF docelowego tomu, produkcyjny resolver, rzeczywiste zależności/nowe regresje | centralny odbiór na przypiętym kandydacie; nie ponawiać odebranej matematyki |
| Formalizacja E3/DG-01/DK-01 w wymaganych rejestrach | dopiero po uzyskaniu odpowiednich dowodów |

**Wynik:** merytorycznie zakończony, izolowany podgląd i kontrola celów zakończone. TD4-15 przekazany do wspólnej kolejki aktywacji TD4; nie blokuje przygotowywania dalszego materiału P0. Nie uruchomiono produkcyjnego workflow, nie wykonano globalnego resolvera, nie zmieniono katalogu ani formalnych rejestrów. Następny zakres właściciela: TD4-16 — suma wzdłuż powierzchni, sumy symplektyczne i chirurgia Luttingera, wcześniej rozpoznanie istniejących GT33, GT31 i ALG06–10.
