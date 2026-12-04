# AM2-01–03 — drugi odczyt stabilizacyjny przykładów (04.12.2026)

Zakres: odczyt wykonany w poprzedniej iteracji audytu, zapis uzupełniony w bieżącej. Pierwszy odczyt: raport AM2-01-03-audyt-przykladow-E-pierwszy-2026-11-30.md, zapis f572c02b933dccb5de2c686c26edf75cad4a4b07. Drugi odczyt na tych samych trzech blobach: 2+7+3 jawnych przykładów, nieoznaczone uzasadnienie normy euklidesowej, opisy rysunków, uwagi i odsyłacze do kontrprzykładów. Nie zmieniano treści ani liczby przykładów.

| Rozdział | Blob | Odczyt |
|---|---|---|
| AM2-01 | be60dab9dcee873b96a9b8927abfc8a216c0618a | Normy sumy i maksimum, norma euklidesowa, kule jednostkowe, obcięcia ciągu (1/j), Cauchy i brak granicy w c00. |
| AM2-02 | 6dd441091f169d0a96ffa7237ef4f3e580a1b808 | Blok harmoniczny, zbieżność współrzędnościowa, grupowanie par i bloków rosnącej długości, bezwzględna zbieżność w c00, graniczna wartość kryteriów, błąd obcięcia. |
| AM2-03 | 60fd9ab5505de4acd282339162a7d667c006c661 | Szereg naprzemienny, przestawienie o sumie 3S/2, zbieżność bezwarunkowa niebezwzględna w l2, uwagi o niezupełności i przypadku rzeczywistym. |

Kontrola: 50 różnych etykiet, wszystkie lokalne odsyłacze w obrębie 01–03 rozwiązane. Rachunki są wystarczająco szczegółowe, nie ma konieczności nowego przykładu. Wynik drugiego odczytu: czysty.

## Rekonstrukcja zależności pierwszego odczytu

Pierwotne wpisy miały pustą mapę zależności. Nie przypisujemy wstecz nowego odczytu: uzupełniamy jedynie identyfikatory źródeł, porównane bezpośrednio w migawkach f572c02b933dccb5de2c686c26edf75cad4a4b07 i 8b21c38925cb89304af15e55452dfccab3e4e2d6. Zależności przykładów: AM1-06 (zbieżność metryczna, jednoznaczność), AM1-07 (Cauchy i zupełność), AM1-09 (szeregi harmoniczny, kwadratowy, geometryczny i kryteria graniczne), AM2-01 i AM2-02 dla kolejnych rozdziałów. Każdy z tych pięciu blobów identyczny w obu migawkach. Elementarne własności modułu i nierówność Cauchy'ego–Schwarza są standardowymi założeniami rozdziału, nie dodatkowymi zapożyczeniami etykiet. W szczególności sprawdzono w AM1-09 rzeczywisty dowód zbieżności dla całkowitych p≥2 i granice pierwiastków stopnia n. 

Odbiór E3 pozostaje otwarty: konieczne osobne sceptyczne potwierdzenie i odbiór techniczny na zgodnych wejściach.