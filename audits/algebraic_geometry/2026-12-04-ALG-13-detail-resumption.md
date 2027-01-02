# ALG-13 — wznowienie odbioru DG-01, 04.12.2026

Źródło kanoniczne: `chapters/pl/algebraic_geometry/13-snopy-quasi-koherentne-i-koherentne.tex`, blob `44ac7483436a703d5ae47484fd490f0f18094269`. Poprzedni raport: [29.11.2026](2026-11-29-ALG-13-detail-reopen.md), blob `513d9afb8ec2d890228284db39e419a641135216`.

## Kontrola różnic i zakres

Porównano oba pełne źródła, każde 2587 wierszy. Różni je dokładnie 7 wierszy (429, 745, 775, 2109, 2112, 2121, 2239): zastąpienie odpowiednich odmian „włączenie” przez „zanurzenie”. Nie zmieniają obiektów, wzorów, hipotez, argumentacji ani celów odsyłaczy. Nie przenosimy historycznego CI na nowy blob.

W tej iteracji odczytano pełne sekcje 1, 4, 5 (14067, 12298, 22668 znaków; 6 dowodów i 2 przykłady). Sekcje 2, 3, 6 były przedmiotem kontroli IX; ich wcześniejszy wynik zachowano wyłącznie w zakresie udokumentowanej równoważności zmian językowych.

- Sekcja 1: dobrze określona lokalizacja, ograniczenie snopa modułu do dowolnego otwartego afinicznego bez błędnego użycia dowodzonej równoważności, identyfikacja źdźbeł, skończone pokrycie, lokalizacja jądra różnic ograniczeń, naturalność obu izomorfizmów równoważności; przypadki pustych otwartych.
- Sekcja 4: redukcja do afinicznej bazy, quasi-rozdzieloność i quasi-zwartość przecięć bez założenia ich afiniczności, skończony opis jądra i dokładna lokalizacja, zgodność na bazie. Kontrprzykład: rozłączna suma Spec(k[t]/(t^n)), rozdzieloność, brak quasi-zwartości, niezerowa lokalizacja nieskończonego iloczynu mimo zerowych lokalizacji czynników.
- Sekcja 5: konstrukcja kanonicznego morfizmu projekcji, skończona lokalna wolność bez płaskości morfizmu, przypadek afiniczny przez jawne odwrotne homomorfizmy, konstrukcja porównania zmiany bazy przez sprzężenia, płaskość i skończone iloczyny, zgodność ograniczeń oraz izomorfizm na źdźbłach. Kontrprzykład D(t) ∪ D(x): obliczenie sekcji k[t,x], niepłaskość specjalizacji t=0, włókno D(x), niesurjektywność k[x] → k[x,x^{-1}].

Nie znaleziono nowych usterek matematycznych w kontrolowanych jednostkach. Bez zmian TeX.

## Zależności i kontrola statyczna

Sprawdzono obecność wszystkich 17 różnych celów atlasref w aktualnych źródłach, ich rozdziały i odpowiadające definicje lub tezy. Aktualne bloby:
- ALG-04: 9b3bac7e71811d42190796d7a2b146ab56b8bdcf
- ALG-11: 93aa8bd601ce0de241ef7d63188e5ee7eb4566fc
- ALG-12: 7169351caa4cf73b17920bc909b0e9f07e80fc1e
- AA-13: f31233ac5cb0be578c1127610033d9b73c5a0ffb
- AA-18: f8a1f1824e4a4a1e73c115ac9c79fbb8cec251e7

Kontrola statyczna: 27 różnych etykiet, 45 rozwiązanych lokalnych odsyłaczy, środowiska poprawnie zagnieżdżone, 15 dowodów, 4 jawne przykłady w całym rozdziale. Brak trafień ograniczonego skanu czterech zakazanych wyrażeń (nie zastępuje globalnego walidatora).

## Stan odbioru

Domknięto zaległy zakres sekcji 1, 4, 5 z kontroli IX, ale nie jest to pierwszy pełny niezależny czysty audyt 2+1: odczyt obejmował tylko trzy sekcje. Licznik 0/3. Następny etap: pełny czysty odczyt wszystkich sześciu sekcji i istotnych zależności na aktualnym blobie, odrębna ocena wszystkich przykładów (w tym obliczeń nieoznaczonych), następnie stabilizacja i sceptyczne potwierdzenie, CI i PDF. Nie nadano E3 ani DG-01. ALG-14 bez integracji.
