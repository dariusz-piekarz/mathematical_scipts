# AZ1-24 — szkic sekcji 1, energia logarytmiczna i istnienie miary równowagi

12.12.2026. Wejście 4ab44b7ed3c87806398eb62ff16f1485df8da840, gałąź az1-integration-2026-12-08. Właściciel AZ I, zakres nieaktywnego szkicu. Rozpoznanie kontynuuje raport materiałowy 01 i raport zamknięcia zmiany Greena. Na przypiętym drzewie nie było AZ1-24. Odczytano dodatkowo wszystkie 5 plików TeX w ścieżkach archiwum migracyjnego (OP-29–33); brak trafień terminów pojemności/energii logarytmicznej, Frostmana, polarności, średnicy transfinitywnej, Wienera. Nie jest to przegląd wszystkich historycznych commitów ani globalny pełnotekstowy audyt wszystkich źródeł. W zakresie wskazanych kandydatów nie znaleziono wcześniejszego właściciela właściwej teorii.

## Właściciele zależności
- ME-22 cc46a9d4b50bf67e0ebc5fe7581157a88255287f: def:narrow-measures-22 i lem:compact-prob-22; zwartość ciągowa P(K) i funkcje testowe ciągłe ograniczone.
- ME-20 72a7b0cd58580c2b23bfeb020cca0fb2004cd96c: thm:finite-metric-regular-20, def:radon-measure-20; skończona miara na C skupiona na K jest Radona, poprzez przecięcie domkniętych aproksymantów z K.
- ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b: thm:mct, dla L_m+c_K.
- ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f: thm:tonelli-12, thm:fubini-12, skończone miary i jądra odpowiednio nieujemne lub ograniczone.
- AZ1-22 8a849fff11c18af19a7ff5006a190be130d9ea8e: az1:def:logarithmic-potential; I(μ)=−∫P_{μ̃} dμ, nie zmieniać konwencji AZ I.

## Utworzony materiał

drafts/pl/complex_analysis_i/24-pojemnosc-logarytmiczna.tex, blob ec10f7e3206bd371e2705720567123e27247afe7. Sekcja 1: 2 definicje, 3 twierdzenia z dowodami, 7 etykiet, 8 wystąpień kwalifikowanych odsyłaczy (8 różnych celów) oraz 1 lokalny odsyłacz. Jądro L=−log|z−w|, wartość +∞ na przekątnej; jawne ograniczenie dolne, mierzalność produktowa i dobrze określona energia rozszerzona. Zależność od potencjału przez Tonellego. Półciągłość z dołu przez ciągłe obcięcia L_m; zbieżność całek produktowych udowodniona bez powielania Stone'a–Weierstrassa (jednostajna ciągłość jądra, skończone pokrycie, Fubini). Definicja stałej Robina i pojemności, osobny przypadek zbioru pustego i pojemności zero. Istnienie miary równowagi przy dodatniej pojemności przez ciąg minimalizujący i ME-22; jednoznaczność pozostaje do późniejszego dowodu. Nie dodano przykładów. Kontrola statyczna etykiet, nawiasów i środowisk PASS; odsyłacze sprawdzone przez odczyt właścicieli, nie uruchamiano resolvera, CI ani kompilacji dla nieaktywnego szkicu. Nie nadano E3, DG-01 ani statusów stabilizacji. Bez zmian aktywnego skryptu, centralnych rejestrów i ITER6.

Następnie: audyt naprawczy sekcji 1 (R3/S3, trzy dowody), po nim rozwinięcie energii i jednoznaczność miary równowagi oraz twierdzenie Frostmana zgodnie z planem.
