# AM2-01–40 — zbiorcze uzgodnienie E3 i DG-01 (2026-12-04)

Zestawienie dziesięciu raportów partii AM2-01-04,05-08,09-12,13-16,17-20,21-24,25-28,29-32,33-36,37-40 (pliki uzgodnienie-DG01-E3-2026-12-04.md w tym katalogu). Liczby dowodów pochodzą z raportów, nie z nowego pełnego audytu wszystkich plików. Próba jednoczesnego pobrania 40 plików przekroczyła limit wywołań; nie przedstawiamy jej jako wykonanego globalnego przeliczenia.

| Partia | Bloki proof według raportów | Stan |
|---|---:|---|
|01–04|42|2+1 merytorycznie|
|05–08|39|05,07,08 — otwarte jednostki; 06 2+1|
|09–12|53|stabilizacja bloków; pełny sceptyczny odbiór otwarty|
|13–16|34|stabilizacja bloków; pełny sceptyczny odbiór otwarty|
|17–20|55|stabilizacja bloków; pełny sceptyczny odbiór otwarty|
|21–24|31|stabilizacja bloków; pełny sceptyczny odbiór otwarty|
|25–28|33|stabilizacja bloków; pełny sceptyczny odbiór otwarty|
|29–32|25|stabilizacja bloków; pełny sceptyczny odbiór otwarty|
|33–36|32|stabilizacja bloków, celowany 2+1 poprawionych jednostek|
|37–40|50|stabilizacja bloków, celowany 2+1 poprawionych jednostek|
|Razem|394|Nie jest to formalny odbiór DG-01|

Najbliższa kolejka: AM2-05 siedem przeniesionych dowodów (uzgodnienie świadectwa AM1 i sceptyczny odczyt), AM2-07 nowa uwaga o jednostajnej zbieżności Neumanna (sceptyczny odczyt), AM2-08 nowy dowód równoważności topologii (1/2, drugi odczyt i sceptyczny). Następnie uzgodnić wszystkie tezy, definicje, uwagi i zależności zmienione poza proof, wykorzystując historyczne audyty, bez ponawiania niezmienionych jednostek. Pełny sceptyczny odbiór rozdziałów 09–40 nie wynika automatycznie z celowanego odczytu nowych dowodów.

## E3

Rejestr example_detail_audit.json (blob 9b34180c606c728c66911e2a3cefbfc9581dd0e4) wykazuje 250/250 formalnych przykładów merytorycznie sprawdzonych, 40/40 rozdziałów. Wpisy formalne E3: 02,03,04,05,06,07,10,12,19,24,32,33,38 (13); E0: pozostałe 27. E0 nie oznacza braku audytu przykładów. AM2-19 ma zmienione własne źródło; pozostałe 12 E3 ma niezmienione własne bloby, ale co najmniej jedną różnicę w pierwotnych dependency_blobs. Dla 36 rozdziałów występuje co najmniej jedna różnica w pierwotnych zależnościach (część już wyjaśniona w raportach o zmianach wizualizacji, nie oznacza 36 błędów). Nie nadawać aktualnego PASS bez wspólnego technicznego potwierdzenia.

Bezpośrednio porównano sześć zmienionych własnych źródeł z blobami rejestru E: 16 (5/5 przykładów, 1/1 listing, 2/2 rysunki bez zmian; 1 dowód poprawiony), 19 (brak formalnych przykładów i rysunków, 1 dowód poprawiony), 34 (4/4 przykłady, 1/1 listing, 3/3 rysunki bez zmian; 2 dowody poprawione), 35 (8/9 przykładów identycznych, dziewiąty różni się wyłącznie odsyłaczem RTPC-05 -> RTPC-03; sprawdzony próg alfa>1, oszacowanie pochodnej i całka 2+1/(alfa-1); 3/3 listingi, 7/7 rysunków bez zmian), 37 (11/11 przykładów, 4/4 listingi, 1/1 rysunek, 5/5 dowodów bez zmian; doprecyzowanie wprowadzenia), 39 (16/16 przykładów, 2/2 listingi, 6/6 rysunków bez zmian; dwa odsyłacze w dowodach). Własne bloby pozostałych 34 wpisów E są zgodne.

## Odbiór końcowy

1. Domknąć 05,07,08 oraz pozostałe zmiany poza proof i zależności. 2. Uzgodnić pełny sceptyczny zakres wszystkich rozdziałów na aktualnych źródłach. 3. Zweryfikować nowy CI na konkretnym commicie i porównać bloby całej książki oraz zależności. 4. Obejrzeć aktualny PDF, odsyłacze, log i indeks. 5. Rzeczywista kontrola WebGL, interakcji i osadzenia w czytniku dla rozdziałów z listingami. 6. Dopiero wtedy formalne E3 i DG-01. Wcześniejszy techniczny odbiór PDF z run 47338501694 jest historyczny.

Globalny rejestr M przed uzgodnieniem: 21 in_progress (01–08,28–40), 19 pending (09–27), 0 verified. Wpisy pending nie odpowiadają stanowi raportów partii. Uaktualnić dowody bez przyznawania verified. Bez zmian TeX, nowych przykładów i nowego CI w tym kroku.
