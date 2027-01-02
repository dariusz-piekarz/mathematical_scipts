# AZ2-09 — przygotowanie materiałowe (02.01.2027)

- Właściciel: AZ2-owner, wyłączny aktywny przydział na AZ2-09.
- Baza wznowienia: `9d0d78d7d60151c07d94daecf3fc80938c441430`. Rodzic zapisu: `4e0f5f6b68d55a2518be556780c560d98f8574cc`.
- Źródło: `drafts/pl/complex_analysis_ii/09-twierdzenie-riemanna-rocha-i-zadane-czesci-glowne.tex`, blob `ffc8f44823d0773e22f8aa89851cc35db79662d1`, 899 wierszy.
- Etap: przygotowanie, nie formalny audyt ani aktywacja. Plan lokalny zatwierdzony.

## Inwentaryzacja i decyzje

W aktualnych źródłach AZ2-01–08 nie było rozdziału AZ2-09. ALG-04 (tw:rr-euler, tw:rr) pozostaje właścicielem algebraicznego twierdzenia Riemanna–Rocha, a tw:mittag-curve dotyczy analityfikacji krzywej rzutowej; tw:residue-general obejmuje dowolną zwartą spójną powierzchnię Riemanna. AZ1-37 pozostaje właścicielem planarnego Mittag-Lefflera; AZ1-49 zawiera funkcje eliptyczne, których konstrukcji nie powielamy. AZ2-06 dostarcza dzielników, iniekcji do Picarda i warunkowo określonego stopnia, AZ2-07 wymiaru różniczek, AZ2-08 analitycznej dualności i ciągu punktowego. Nowy zakres to analityczne domknięcie teorii dla abstrakcyjnej zwartej powierzchni, nie powtórzenie algebraicznego dowodu. Kwerenda bieżących plików i indeksu wyszukiwania nie jest dowodem wyczerpania całej historii Git.

## Zakres szkicu

1. Charakterystyka Eulera; przyrost punktowy, skręcenia dodatnie i ujemne.
2. Niezerowy meromorficzny przekrój, izomorfizm Picarda, pełna postać wiązkowa i dzielnikowa RR, stopień kanoniczny oraz znikanie.
3. Wewnętrzne części główne przekrojów jako ilorazy kiełków, kryterium sum residuów i zbiór rozwiązań. Dowód wykorzystuje gładką funkcję odcinającą, globalną formę Dolbeaulta, Stokesa na pierścieniach i niezdegenerowanie dualności. Znak w normalizacji AZ2-08: całka beta∧omega = −2πi R_D. Nie utożsamiamy bez znaku z morfizmem łączącym. Nie zakładamy algebraizacji, GAGA ani acykliczności pokrycia.
4. Zwartopowierzchniowy Mittag-Leffler, różniczki pierwszego, drugiego i trzeciego rodzaju, istnienie z zadanymi częściami głównymi i warunkiem sumy residuów.
5. Sfera (baza wielomianów), torus (pojedynczy prosty biegun niemożliwy, podwójny co do możliwości), rodzaj 2 (kanoniczność stopnia 2; model hipereliptyczny z dwoma przypadkami).

## Przypięte bezpośrednie źródła

| ID | Ścieżka | Blob |
| --- | --- | --- |
| AZ2-01 | `drafts/pl/complex_analysis_ii/01-powierzchnie-riemanna.tex` | `e792f462da2ac7adbf29e8196e36826fc8cae4a3` |
| AZ2-04 | `drafts/pl/complex_analysis_ii/04-topologia-powierzchni-zwartych-i-wzor-riemanna-hurwitza.tex` | `ed05976fdabbfd842228586c1fa5730edad4fbf7` |
| AZ2-08 | `drafts/pl/complex_analysis_ii/08-kohomologia-dolbeaulta-i-dualnosc-serrea.tex` | `2380683cf4a70ef3147f0462c9c49e01d8389e8c` |
| AZ2-06 | `drafts/pl/complex_analysis_ii/06-dzielniki-i-holomorficzne-wiazki-liniowe.tex` | `fd09cf8c6cbfc532c3b0f8c3242b0420610b7ec6` |
| AZ2-05 | `drafts/pl/complex_analysis_ii/05-rozniczki-calki-okresy-i-residua.tex` | `79e2d1f0682225ba95bc157ffcaaf84177469afc` |
| AZ2-07 | `drafts/pl/complex_analysis_ii/07-harmonicznosc-metryki-konforemne-i-rozklad-hodgea.tex` | `9a0ef185862d90db1beaf16532e38edccd06eb6c` |
| ALG-04 | `chapters/pl/algebraic_geometry/04-algebra-przemienna-snopy-i-krzywe-algebraiczne.tex` | `35888fbcc5b7415a0c06d763b76573ee37be49d3` |
| TOP-09 | `chapters/pl/algebraic_topology/09-formy-rozniczkowe-orientacja-i-kohomologia-de-rhama.tex` | `192dfb2f4a49c1b71e6f512dd7e37a0343ffd39a` |
| AZ1-37 | `chapters/pl/complex_analysis_i/37-twierdzenie-mittag-lefflera.tex` | `dec4d18fa0481201c25546b3aa5d6a9d85193087` |

AZ2-01–08: lokalne odbiory materialne na wcześniejszych etapach (AZ2-08 przekazany centralnie, bez globalnego PASS); AZ2 nie ma jeszcze pozycji w kanonicznym rejestrze. W rejestrze audit_registry AZ1-37 J/R/CI/PDF/S PASS dla aktualnego bloba; TOP-09 CI/PDF PASS dla aktualnego bloba, S in_progress, J/R unknown; ALG-04 M/E linked i R/CI/PDF/S stale, oczekują formalnego uzgodnienia z aktualnym blobem. Źródłowe kontrakty użyte w tym szkicu odczytano lokalnie; nie zmienia to statusu właściciela. Pozostałe źródła porównawcze nie są nowymi zależnościami dowodowymi.

## Diagnostyka przygotowania

5 sekcji, 4 definicje, 11 wyników z 11 dowodami, 3 przykłady, 2 uwagi; 24/24 unikatowe etykiety, 14/14 lokalnych odsyłaczy i 36/36 kwalifikowanych wystąpień (33 cele, 9 plików) statycznie rozpoznane; parser 37 jednostek, 33877/33877 znaków, 50 odsyłaczy, 0 ostrzeżeń; terminologia/mapy 1/1 bez naruszeń, standardy 0 kandydatów, self-test standardów i map PASS. Statyczna kontrola etykiet nie jest produkcyjnym resolverem. Sprawdzenie terminologii na kopii zakresowej w układzie chapters/pl, nie w katalogu drafts (skrypty ograniczają zakres). Parser izolowany z dostępnej kopii backendu. Brak zmian w poprzednich źródłach, masterach, katalogu i wspólnych rejestrach. Nie uruchomiono formalnych audytów, CI, produkcyjnej kompilacji, PDF ani wspólnego resolvera. Centralne ograniczenia z raportu AZ2-08 pozostają otwarte. Równoległe zmiany innych skryptów zostają zachowane; przed aktualizacją ref porównano rzeczywiste wejścia i użyto niewymuszonej aktualizacji z oczekiwanym rodzicem.

## Następny krok

Jeden audyt naprawczy całego nowego szkicu na blobie `ffc8f44823d0773e22f8aa89851cc35db79662d1` (wszystkie jednostki i tekst ciągły), następnie wspólny E3/DG-01, S3/R3 i lokalny odbiór techniczny. Nie ponawiać odebranych zakresów AZ2-01–08 bez zmian wejść.
