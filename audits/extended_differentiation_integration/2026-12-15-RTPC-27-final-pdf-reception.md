# RTPC-27 — odbiór końcowego CI/PDF (15.12.2026)

Uzupełnienie raportu 2026-12-14-RTPC-27-technical-handoff.md; bez ponawiania matematyki. Podstawa ITER6 71ad26fd9ddb8c512e877d096e5be2b0af41c609. Aktualny blob rozdziału 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77. Porównanie eda081524b3c2e5f2345677a2951de081ccf5ef7...71ad26fd9ddb8c512e877d096e5be2b0af41c609: 13 commitów, 12 plików, wyłącznie raporty AT/RTPC i cztery rejestry/inwentaryzacja; żadnych zmian źródeł, preambuł, narzędzi ani workflow. Nie przenosimy wyniku automatycznie na kontrolę zmienionych rejestrów.

## CI/PDF — potwierdzenie wykonawcze
- Run [49406115582](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49406115582), head eda081524b3c2e5f2345677a2951de081ccf5ef7: completed/success; scope 152068649030, validation 152071629295 success.
- Regresje AF/TM, jawna notacja całek RTPC, Compile RTPC, Compile AM2, Compile affected books, Refresh RTPC, Compile RU, Check final seven PDFs, zapis dowodów AM2 i upload: success. Opcjonalne odtworzenie cache AM2 pominięte; wykonano pełną kompilację AM2.
- Artefakt [16817173028](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49406115582/artifacts/16817173028), 13643797 bajtów, SHA256 33776d8259afc6037e87378369536c5f63db35f5f2c935755006914f1db2f6ca zgodny z metadanymi. Pobrano i rozpakowano: 7 PDF, 7 LOG, 7 AUX.
- RTPC PDF: 384 strony, SHA256 b16596d26bc71c9d79912a3e0331171ba7d8d9f13f3d073aeaf9a91a1ddbc2e2; rozdział 27 strony fizyczne 298–352 (drukowane 289–343), wszystkie dziewięć sekcji w zakładkach. Obejrzano renderowane miniatury 55/55 stron pod kątem układu, widocznych przepełnień, nakładania i pustych stron; bez zauważonych defektów układu. To kontrola wizualna układu, nie odczyt każdego znaku w powiększeniu. LOG bez overfull i ostrzeżeń o nierozwiązanych odsyłaczach; sześć underfull poza rozdziałem 27. 300 adnotacji linków w rozdziale (liczba, nie ponowny resolver). Odbiór techniczny zakresu RTPC-27: PASS.
- Niezależny globalny run gradacji 49408376605, job 152076608550: FAIL, 1 naruszenie na 1002 pliki, wyłącznie sources/pl/algebraic_topology_candidate/35-ekwiwariantna-topologia-algebraiczna.tex:2305. Brak nowego defektu RTPC. Nie zmieniano AT-35; globalny wynik pozostaje FAIL.

## Formalizacja
Zachować historyczne dowody merytoryczne z raportu przekazania. Nie uruchomiono ponownej kompilacji, indeksu ani regresji. Nie zmieniono czterech rejestrów ani nie nadano formalnie E3/DG-01 w tym kroku; uzgodnienie wpisów i dowodów centralnie pozostaje otwarte. Nie traktować lokalnego PASS jako pełnego odbioru całej biblioteki.

RTPC-27 — Następnie: uzgodnienie czterech wpisów i formalizacja E3/DG-01 na zgodnych dowodach; następnie kontynuacja RTPC-28 zgodnie z przydziałem. Bez ponawiania odebranych etapów.
