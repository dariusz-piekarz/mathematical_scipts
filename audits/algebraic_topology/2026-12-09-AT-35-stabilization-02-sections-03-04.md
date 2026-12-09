# AT-35 — druga stabilizacja teorii sekcji 3–4

Data 09.12.2026. Baza 276c7c2e93e7fd9e466333ec82dfd812037c7ac8, blob wejściowy i wyjściowy 22a1e4bb8a69f6e11be085de1e03bc4b8a212e8f. Zakres sekcji 3–4 identyczny bajtowo z ecb04e2241a3c24d54dacb28d0ceff7b9142679a (pierwsza stabilizacja i czysty odczyt U30/U33). Odrębny drugi odczyt wszystkich 17 jednostek, 7 dowodów. Bez zmian.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| U18 | PASS | PASS | Model EG, swoboda, ściągalność, prawostronna konwencja e·g=g^{-1}e, BG typu K(G,1). |
| U19 | PASS | PASS | Iloraz diagonalny Hausdorffa, relacja związana z prawym działaniem, oba rzuty schodzą i są ciągłe. |
| U20 | PASS | PASS | Arkusze nakrycia, jednoznaczność g s(u), otwartość nasyconej dziedziny; oba złożenia trywializacji, przypadek pusty i fibracja Serre'a. |
| U21 | PASS | PASS | Stałe współczynniki w R, gradacja, naturalność iloczynu kubkowego i działanie przez p_X^*, pierścień zerowy dla pustej przestrzeni. |
| U22 | PASS | PASS | Niezależność reprezentanta i ciągłość przez iloraz; homotopia nad BG schodzi przez iloczyn otwartej surjekcji z identycznością I, izomorfizm algebr. |
| U23 | PASS | PASS | Trywialne działanie: iloczyn ilorazowego rzutu otwartego. Swobodne działanie: skończone przecięcie otoczeń daje rozłączne translaty; trywializacja b_X o ściągalnym włóknie, dokładność pi_n i bijekcja pi_0. Niezmienniczość singularna nie wymaga struktury CW przestrzeni całkowitej. |
| U24 | PASS | PASS | Składanie odwrotnych translacji i kontrawariancja dają lewe działanie. Punktowy transport L_{g^{-1}}, transport kohomologii L_g^*, odwrotność tego ostatniego daje zgodny z AT-34 lewy moduł. Z[G] przez ograniczenie skalarów; pierwsza ćwiartka daje skończoną filtrację w każdym stopniu, stabilizację dla r>max(p,q+1). Nie użyto ograniczonego twierdzenia AT-12 dla nieskończenie wymiarowego BG. |
| U25 | PASS | PASS | Definicje funktora, kontrawariancji, transformacji naturalnej i reprezentowania zgodne z KAT. |
| U26 | PASS | PASS | Obiekty i morfizmy skończonej kategorii orbit, identyczności i składanie funkcji ekwiwariantnych. |
| U27 | PASS | PASS | Ewaluacja w H i warunek sprzężenia; składanie gk, zmiana reprezentantów przez v w K i w w L daje tę samą warstwę. |
| U28 | PASS | PASS | Warunek h(gx)=gx, niezależność reprezentanta, ciągłość, odwrócona kolejność składania. |
| U29 | PASS | PASS | Kwadrat naturalności z ekwiwariantności f, słaba równoważność obiektowa dokładnie wykrywa wszystkie punkty stałe. |
| U30 | PASS | PASS | Domknięta k-przekątna, ciągłość pary w k-iloczynie, domknięta podprzestrzeń dziedziczy oba warunki CGWH przez ograniczenie testów zwartych. Punkty stałe to przecięcie zbiorów równości. Lokalizacja i zmiana kategorii jawne. |
| U31 | PASS | PASS | Elmendorf dla skończonego G, diagramy kontrawariantne; realizacja i dwie naturalne słabe równoważności, własność dwóch z trzech pozwala zejść do lokalizacji. Nie utożsamiono kategorii przed lokalizacją. |
| U32 | PASS | PASS | Typy obu systemów współczynników i naturalnych transformacji. |
| U33 | PASS | PASS | Wolna grupa na morfizmach; prekompozycja zachowuje identyczność i składanie, poprawione kwantyfikatory H,L,J. |
| U34 | PASS | PASS | Grupa naturalnych transformacji z dodawaniem obiektowym; jawna odwrotność ewaluacji na generatorach, naturalność względem obu morfizmów orbit i transformacji M→M'. |

17/17 jednostek R3/S3 PASS, 7/7 dowodów. Łącznie druga stabilizacja 31/64 (48,4375%). Brak przykładów w tej partii.

Zależności: bezpośrednio odczytano wszystkie 12 różnych celów odsyłaczy: AT-06 e4e8fee73a5edffeaa50fbe308e8e6fb59e60416, AT-07 a186c4026ff3b0f15a9a78bd763bab9709914a7c, AT-12 de5f8ed4ad6ecc3835f94fc97daeb4fb86141844, AT-13 aab968a4e677ea29594378a4d57261ac50772fcf, AT-34 c40d47af6909530992eb90251f72a8f6949217b8, KAT-03 e0042d9d2febf248d7891f9baa1c531ee3cd56bf, KAT-04 b5619456944ea65b1ce239cea3a88baeb19f00a0, KAT-09 ba29509af0b6b3ddb744922bf92aff007e098100. Szczególnie potwierdzono konwencję odwrotności transportu w AT-34 i ograniczenie AT-12 do skończenie wymiarowej bazy. Zachowano dowody zewnętrznych źródeł z pierwszego odczytu (Rezk 4.2, 11.2; Elmendorf tw.1 i wniosek; Miller 67.2; Hatcher 4.21), bez nowego pobierania tych PDF.

Kontrola statyczna: 7 sekcji, 64 unikalne etykiety, brak nierozwiązanych lokalnych ref/eqref, zrównoważone środowiska. Pełny odczyt May I.4 i globalny skan archiwów nadal otwarte. Bez checkoutu, wykonawczego P2, CI/PDF, aktywacji i formalnych awansów. Następnie druga stabilizacja sekcji 5–6.
