# Globalny audyt spójności notacji GMK – R3/S3 (bez edycji źródeł)

## Podstawa i metoda
- Manifest `global-audit-baseline.sha256`: SHA-256 `ebe48dc9230f6b788d7356f0f47a196a429150b554d161197c7de4515d6f66ea`. Wszystkie wpisy zweryfikowane przez `sha256sum -c`. Wyłącznie 63 pliki bezpośrednio w katalogu, nie kopie w podkatalogu published.
- Kolejność z dokumentu składającego `/tmp/gmk-formal-build6061/podglad-01-51-INV01-EL10-ATLAS.tex`: 01–20, EL01–10, 21–30, INV01, 31–51, atlas.
- Kontekst: wcześniejsze niezależne sekcyjne R3/S3 wszystkich rozdziałów, aktualny odczyt przedmów i granic części oraz regexowo-kontekstowy przegląd notacji i terminologii na aktualnym komplecie. Odczyt standardu `/tmp/gmk-production/docs/pl/standardy_terminologiczne.md`. Nie jest to ponowienie wszystkich dowodów na niezmienionych danych.
- Inwentarz aktualnego tomu: 1030 unikalnych etykiet LaTeX, 1546 wystąpień odsyłaczy ref/eqref/pageref/autoref, 0 duplikatów etykiet, 0 odsyłaczy do brakujących etykiet (skan źródłowy, nie skład PDF). 49 różnych etykiet zewnętrznych w texttt, 74 ich wystąpienia; wszystkie znalezione w lokalnych źródłach Atlasu `/tmp/atlas-glr-iter6/chapters/pl`. To potwierdza istnienie, nie zastępuje indywidualnie wykonanych wcześniej sprawdzeń treści referentów.

## Konkretne poprawki

### A. Terminologia obowiązkowa
1. Krzywizna **sekcyjna**, spójnie z DG-14 (równanie i definicja `def:krzywizna-sekcyjna`), nie „przekrojowa”. Wszystkie 21 wystąpień z fleksją, w tym podpisy: EL01:269 (3), GMK28:132 (1), GMK43:257 (2),443 (1), GMK46:3 (1), GMK50:214 (1),225 (3), GMK51:112 (2),125 (1),159 (1),162 (1), atlas:87,89,105,121 (4). Odpowiednio przekrojowej → sekcyjnej, przekrojową → sekcyjną, przekrojowa → sekcyjna; nie zmieniać geometrycznych „przekrojów” stożka ani hiperpłaszczyzn.
2. EL04:104: „żadna relacja liniowa, po rzucie …” → „w równości liniowej … po rzucie … współczynniki muszą się zerować”, zgodnie z kontekstem niezależności.
3. EL10:69: „relacja liniowa \(a(u-cw)+b(v-\eta ew)=0\)” → „równość \(a(u-cw)+b(v-\eta ew)=0\)”.
4. GMK45:334: „ewentualna relacja liniowa między czterema zerująca sumę współczynników” → „ewentualna równość liniowa między czterema z sumą współczynników równą zeru”.
5. GMK38:184: „obie mapy na klasach są ciągłe” → „oba odwzorowania na klasach są ciągłe” (T i T⁻¹ indukują odwzorowania, nie mapy rozmaitości).
6. GMK17:130: „przeciwobrazach otwartych map” → „przeciwobrazach otwartych dziedzin map” (przeciwobraz dziedziny przez krzywą). GMK43:331 „surjektywności na niepustą otwartą mapę” → „surjektywności na niepustą otwartą dziedzinę mapy”; GMK35:171 „gładką mapą po wyborze tej bazy” pozostaje dopuszczalne jako lokalna mapa współrzędnych, lecz „gładką mapą współrzędnych” precyzyjniej. GMK37:278 „Przykładowa mapa odpowiada dualizacji …” lepiej „Rysunek przedstawia dualizację …” lub „Użyte współrzędne afiniczne odpowiadają dualizacji …”, zależnie od zamierzonego referentu. Nie zmieniać poprawnych „mapa afiniczna”, „mapa stereograficzna”, „mapa gnomoniczna” ani map-digramów atlasu.
7. GMK31:439: „tożsamość macierzy symetrycznych przez polaryzację” → „równość macierzy symetrycznych przez polaryzację” (równość form przekłada się na równość macierzy, nie identycznościowe odwzorowanie). GMK21:268 „tożsamość długości” → „równość długości” (dwie liczby). Pojęcia identyczność / odwzorowanie identycznościowe stosowane do funkcji i jednostki grupy, tożsamość do relacji algebraiczno-trygonometrycznych są poza tym konsekwentne.
8. GMK17:53,130 i GMK34:293: literalne `Lebesgue\\'a` (LaTeX akcentuje a, tworząc Lebesgueá) → `Lebesgue'a` lub typograficzne `Lebesgue’a`.
9. GMK34:293: jawne całki po miarze `d\\lambda_{n-1}(y)` (2 razy) → `\\mathrm d\\lambda_{n-1}(y)` zgodnie z standardem całek Lebesgue'a. Nie zmieniać `d\\lambda` w GMK17, gdy oznacza różniczkę długości geograficznej.

### B. Pierwsze użycia i granice zakresów
10. GMK33:42: `E\mathbin{\triangle}B` zdefiniować przy pierwszym użyciu jako różnicę symetryczną `(E\setminus B)\cup(B\setminus E)`; GMK34:293 powtórzyć krótko lub przywołać definicję. Symbol \(\triangle\) występuje także jako trójkąt w polach, ale infix w kontekście zbiorów jest odrębnym poprawnym znaczeniem.
11. GMK28:25 i EL07:29 lokalne \(\lambda\) oznaczają współczynnik konforemny, nie miarę Lebesgue'a; to nie błąd (typ i wzór jawne), lecz dla uniknięcia kolizji z \(\lambda_2\) można użyć lokalnego \(\rho\) / \(\Lambda\) w tych fragmentach. Nie zastępować mechanicznie wszystkich lambd.
12. W całym tomie notacja \(m(\angle ABC)\) i skrót \(m\angle ABC\) są zgodne, ponieważ GMK01:674 jawnie definiuje skrót. GMK01–10 stosują stopnie, GMK11–20/EL stosują radiany oraz boki kątowe a,b,c z czynnikiem R; GMK21–29 mierzą radiany i długości z normalizacją K=−1; GMK30 reintrodukuje metrykę z K,R i miary we wspólnej konwencji radianów. GMK25:17,21 jawnie rozpoczyna skrót w części hiperbolicznej. Nie przenosić automatycznie a,b,c między częściami, ale skrót sam nie jest błędem.
13. Pole: GMK07:21 \(P(E)=\lambda_2(E)\), GMK17, EL07, GMK28 i GMK30 wyraźnie odróżniają własną miarę riemannowską od miary Lebesgue'a we współrzędnych; GMK33/34 używają odpowiednio \(\lambda_2,\lambda_n\) w ustalonej ramie. \(P(\triangle ABC)\) konsekwentnie służy obszarowi trójkąta; nie znaleziono legacy \(P(ABC)\) w tekście. \(\Delta\) występuje tylko jako przyrost współrzędnej w GMK17 i wyróżniony współczynnik inwersji INV01:97, bez znaczenia pola. \(\delta\) to lokalna miara kąta/czwarty kąt, niedomiar hiperboliczny albo parametr; konteksty rozłączne.
14. Forma Minkowskiego w GMK24, 43, 46, 51 ma znak czasowy ujemny (−,+,…,+); w absolutach CK Q_K dla K<0 jest przeciwnym znakiem po jawnej zmianie skali (GMK51: §62.4). Różnice oznaczeń B/\(\mathcal B\) są lokalnie wprowadzone. Formuły d_H i krzywizny R(X,Y)Z zachowują ustaloną kolejność i znaki, z DG14; GMK30:13 jawnie \(\mathrm{Scal}=2K\) w wym.2, GMK42/43/51 odnoszą Scal do funkcji krzywizny skalarnej, a R² jest czynnikiem skalowania. Brak sprzeczności scalar/scale.
15. \(\sqcup\) tylko EL01:147,149 i GMK47:42,44,188 z definicją sumy rozłącznej zbiorów. Nie zastępować sum algebraicznych \(\oplus\) ani zwykłej sumy \(\cup\) mechanicznie. Właściwe odróżnienie.
16. Atlas §5 delta: Aⁿ_k/Pⁿ_k, sens torsora, regularny lokalny fragment oraz opis CAT(K) i metryki Cayleya zweryfikowane na przypiętej wersji. Brak ponownego błędu merytorycznego.

## Negatywne wyniki skanów
- Brak „niewyrodzony”; liczne poprawne „niezdegenerowany”. Brak literalnego `quad_` / `quadr_+` / `\quadr` (istniejące `\quad+` to poprawna komenda odstępu i znak plus).
- Brak „unia” w znaczeniu sumy, „karta” w znaczeniu chart, „włóknienie” zamiast rozwłóknienie, niepożądanej samodzielnej angielskiej nazwy dual (pojedyncze komentarze kodu rysunku są angielskie i nie stanowią polskiego tekstu).
- Brak zakazanych szyków najwyższej wagi, form kardynał, sekwencyjny, pierwszo-/drugoprzeliczalny, form presheaf, rozszczepienia wielomianu i innych zabronionych terminów dla tych tematów w aktualnym tomie.
- Brak „twierdzenie Tales”/„twierdzenie Pitagoras”; poprawne dopełniacze Talesa/Pitagorasa, Pappusa i Desargues'a. `\label` i klucze odsyłaczy zachować.

## Pokrycie 63 plików w kolejności składu

| Druk | Plik | Wiersze | Etykiety/refs | Główny kontekst kontroli |
|---:|---|---:|---:|---|
| 1 | 01-punkty-proste-odcinki-i-katy.tex | 845 | 15/5 | m(∠), m∠, stopnie, punkty/wektory, łuk |
| 2 | 02-prostopadlosc-rownoleglosc-i-odleglosc-od-prostej.tex | 553 | 5/2 | stopnie, prostopadłość, rzut, odległość |
| 3 | 03-trojkaty-i-przystawanie.tex | 1273 | 23/9 | trójkąt niezdegenerowany, m(∠), miary, symediany |
| 4 | 04-konstrukcje-symetralne-dwusieczne-i-styczne.tex | 422 | 8/9 | konstrukcje i okrąg, oznaczenia odcinków |
| 5 | 05-punkty-i-okregi-trojkata.tex | 572 | 13/21 | a,b,c długości, I,J,O |
| 6 | 06-podobienstwo-proporcje-i-pitagoras.tex | 699 | 16/6 | podobieństwo, stopnie i funkcje, potęga |
| 7 | 07-pola-i-zaleznosci-metryczne.tex | 553 | 12/23 | P(△), λ₂, miary kątów |
| 8 | 08-ceva-menelaos-i-uklady-prostych.tex | 492 | 8/15 | P(△), stosunki skierowane, m(∠) |
| 9 | 09-wielokaty-i-czworokaty.tex | 1171 | 23/24 | wielokąty, obszar/pole, stopnie |
| 10 | 10-okregi-i-czworokaty.tex | 1388 | 25/38 | K(O,r), długość łuku, P, stopnie/radiany w sektorach |
| 11 | 11-sfera-wielkie-kola-luki-i-katy.tex | 876 | 16/6 | S(O,R), d_S, kąty w radianach |
| 12 | 12-prostopadlosc-i-odleglosc-od-wielkiego-kola.tex | 873 | 20/18 | R, d_S, biegun i rzut |
| 13 | 13-trojkaty-sferyczne-i-przystawanie.tex | 1344 | 19/37 | a,b,c kątowe, niezdegenerowanie |
| 14 | 14-konstrukcje-na-sferze.tex | 739 | 10/37 | R, konstrukcje, okręgi geodezyjne |
| 15 | 15-punkty-i-okregi-trojkata-sferycznego.tex | 872 | 14/31 | a,b,c i punkty szczególne, antypody |
| 16 | 16-trygonometria-sferyczna-i-trojkat-polarny.tex | 994 | 18/40 | a,b,c kątowe, sin/cos, polarność |
| 17 | 17-pola-i-zaleznosci-metryczne-na-sferze.tex | 1030 | 16/33 | P, miara sferyczna, λ geograficzna |
| 18 | 18-ceva-menelaos-i-uklady-prostych-sferycznych.tex | 902 | 16/58 | stosunki sinusów ze znakiem, α itd. |
| 19 | 19-wielokaty-i-czworokaty-sferyczne.tex | 396 | 16/33 | P, rzut gnomoniczny, wnętrza |
| 20 | 20-okregi-i-czworokaty-sferyczne.tex | 645 | 23/42 | R, promienie geodezyjne, Ptolemeusz, potęga |
| 21 | EL01-przestrzen-i-metryka-eliptyczna.tex | 270 | 14/10 | q, E_R, d_el, sqcup, R |
| 22 | EL02-proste-prostopadlosc-i-model-dyskowy.tex | 318 | 18/16 | proste eliptyczne, biegun/polarna, chart |
| 23 | EL03-trojkaty-eliptyczne-i-przystawanie.tex | 324 | 13/35 | a,b,c≤π/2, znak ε, wybrane łuki |
| 24 | EL04-konstrukcje-eliptyczne.tex | 112 | 5/18 | q, l_n, konstrukcje, długości |
| 25 | EL05-srodki-i-okregi-trojkata-eliptycznego.tex | 264 | 9/14 | cztery środki, wybrane obwody |
| 26 | EL06-trygonometria-i-polarnosc-eliptyczna.tex | 267 | 11/31 | sin/cos, znak, polarność |
| 27 | EL07-pola-i-zaleznosci-metryczne-eliptyczne.tex | 269 | 12/42 | P, miara ilorazowa, R² |
| 28 | EL08-ceva-menelaos-i-symediany-eliptyczne.tex | 368 | 15/37 | stosunki skierowane, Ceva, symediany |
| 29 | EL09-wielokaty-i-czworokaty-eliptyczne.tex | 293 | 15/30 | mapa gnomoniczna, obszary/znaki |
| 30 | EL10-okregi-styczne-i-czworokaty-eliptyczne.tex | 341 | 15/23 | promienie, potęga, styczne i Ptolemeusz |
| 31 | 21-trzy-modele-i-pomiar-hiperboliczny.tex | 449 | 14/14 | d_D/d_H/d_K, konformalność, ρ, −1 |
| 32 | 22-proste-rownoleglosc-i-odbicia-hiperboliczne.tex | 433 | 19/23 | proste i równoległość, modele |
| 33 | 23-okregi-horocykle-i-hipercykle.tex | 497 | 19/25 | okrąg/horocykl/hipercykl, P |
| 34 | 24-hiperboloida-i-forma-minkowskiego.tex | 423 | 16/19 | Minkowski, H, znaki formy |
| 35 | 25-trojkaty-i-trygonometria-hiperboliczna.tex | 557 | 19/46 | m∠ rad, a,b,c długości −1 |
| 36 | 26-dwusieczne-symetralne-i-okregi-trojkata-hiperbolicznego.tex | 403 | 16/39 | incircle/excircle, B, normy |
| 37 | 27-srodkowe-wysokosci-i-wspolpekowosc-hiperboliczna.tex | 438 | 18/33 | środkowe, współpękowość, stosunki |
| 38 | 28-pole-i-niedomiar-katowy-hiperboliczny.tex | 405 | 14/21 | P(△), δ niedomiar, R² |
| 39 | 29-trojkaty-idealne-wielokaty-i-parkietaze.tex | 1001 | 29/39 | idealne punkty, m∠, P |
| 40 | 30-porownanie-trzech-geometrii.tex | 575 | 15/134 | K, R, Scal, wspólne jednostki i P |
| 41 | INV01-geometria-inwersyjna-i-mobiusa.tex | 501 | 31/40 | Δ lokalny współczynnik, C-hat, dwustosunek, Möbius |
| 42 | 31-przestrzen-afiniczna-i-przeksztalcenia.tex | 448 | 20/12 | torsor, wektory i podobieństwa |
| 43 | 32-trojkat-afiniczny-wspolrzedne-barycentryczne.tex | 417 | 20/30 | barycentryczne i iloczyny odcinków |
| 44 | 33-wyznacznik-pola-i-stozkowe.tex | 3173 | 32/24 | λ₂, znaki form, klasyfikacja równań/zbiorów |
| 45 | 34-figury-i-przeksztalcenia-afiniczne.tex | 786 | 35/24 | λ_n, ranga, transformacje, objętość |
| 46 | 35-przestrzen-rzutowa-i-prosta-w-nieskonczonosci.tex | 261 | 16/2 | RPⁿ, klasy, mapy, wymiary |
| 47 | 36-perspektywa-i-dualnosc-rzutowa.tex | 355 | 17/12 | V/V*, anihilator, projekcja centrum |
| 48 | 37-twierdzenia-desarguesa-i-pappusa.tex | 285 | 10/11 | incydencje, nazwy Desargues/Pappus |
| 49 | 38-dwustosunek-i-czworka-harmoniczna.tex | 338 | 18/17 | dwustosunek konwencja, infinity, harmoniczna |
| 50 | 39-przeksztalcenia-i-ramy-rzutowe.tex | 381 | 19/21 | PGL, ramy, sprzężenie |
| 51 | 40-stozkowe-kwadryki-i-biegunowosc.tex | 774 | 21/13 | Q, biegunowość, jednorodność |
| 52 | 41-dysk-beltramiego-kleina.tex | 357 | 15/29 | CK, q, Lorentz, dwustosunek |
| 53 | 42-program-erlangenski.tex | 319 | 15/13 | działania, stabilizator, Scal |
| 54 | 43-geometrie-modelowe-jednorodne.tex | 468 | 19/26 | jednorodność, O/PO, Lorentz, tensory |
| 55 | 44-klasyfikacja-izometrii-i-podobienstw.tex | 489 | 19/14 | orientacja, identyczność, podobieństwa |
| 56 | 45-klasyfikacja-izometrii-sferycznych.tex | 558 | 15/7 | O(n+1), anty/sferyczne, znaki |
| 57 | 46-klasyfikacja-izometrii-hiperbolicznych.tex | 394 | 17/18 | O⁺(1,n), PSL, −1, λ |
| 58 | 47-klasyfikacja-izometrii-eliptycznych.tex | 309 | 16/23 | PO, sqcup, znak liftu |
| 59 | 48-grupy-symetrii-figur-i-przeksztalcenia-rzutowe.tex | 371 | 20/22 | PGL, stabilizatory, klasyfikacja |
| 60 | 49-metryki-ilorazowe-submersje-i-przestrzenie-jednorodne.tex | 255 | 11/12 | orbit distance, submersja, Hopf/FS, Grassmann |
| 61 | 50-koneksje-niezmiennicze-na-przestrzeniach-jednorodnych.tex | 250 | 8/12 | Nomizu, T/R, Ad, LC |
| 62 | 51-przestrzenie-symetryczne-i-geometrie-cayleya-kleina.tex | 332 | 13/19 | symetrie, CK, K/R, Scal |
| 63 | dodatek-mapa-geometrii.tex | 344 | 1/9 | mapy klas/metod, terminologia i delta §5 |

Pokrycie: 63/63. Audyt: usterki lokalne powyżej wymagają poprawy, żadna nie wymaga zmiany przyjętych wzorów metrycznych. Bez modyfikacji źródeł.

## Uzupełnienia z równoległego skanu koordynatora (zweryfikowane kontekstowo)
- 19 form „projektywizacja/projektywna”. Dla samych podprzestrzeni zamiast „projektywizacja” używać **przestrzeń rzutowa** lub **zbiór klas rzutowych** (36:244: „Przestrzeń rzutowa tego dwuwymiarowego anihilatora”; 37:189: „przestrzenią rzutową jądra”; 40:146: „przestrzeń rzutową dwuwymiarowej podprzestrzeni”; 48:223: „równość odpowiadających im podprzestrzeni rzutowych”). Dla przejścia od macierzy do przekształcenia rzutowego pisać „indukowane przekształcenie rzutowe” albo „przejście do klas rzutowych” (39:266; 41:266 ×3,285,292 ×3,302; 43:206,208). Szczególnie w 41:292 „homomorfizm indukowania przekształceń rzutowych”, jego jądro, ograniczenie do O⁺. W atlasie:204,221 (×3), „geometria rzutowa różniczkowa”, „w rzutowej”, „klasa rzutowa koneksji” (zachować pojęcie wspólnych nieparametryzowanych geodezyjnych). Nie zastąpić wszystkiego „rzutem”, gdyż myli to projekcję z centrum z przejściem do przestrzeni klas.
- GMK43:225 (drukowany 54), końcowe L(γ)=∫√B(γ′,γ′) nie ma dziedziny ani dt. Dla każdej drogi γ:[a,b]→Hⁿ kawałkami gładkiej zapisać L(γ)=∫_a^b √{B(γ′(t),γ′(t))} dt. To integracja długości Riemanna (nie wymaga symbolu dλ).
- GMK34:293 (drukowany 45), druga całka po y w rachunku ścinania: dodać ∫_{ℝ^{n−1}} zamiast nieokreślonej ∫. Obie różniczki dλ zgodnie z pkt A9.
- GMK46:170 „włączając identyczność” semantycznie poprawne, opcjonalnie „w tym odwzorowanie identycznościowe”. GMK38:323 „włączyć do reprezentantów” oznacza wchłonięcie niezerowych współczynników przez skalowanie reprezentantów; precyzyjniej „przeskalować reprezentanty przez te współczynniki”.
- GMK01:39: koordynator odnotował urwane zdanie „…pięciu postulatów z pierwszej księgi}, używając współ” w kandydacie. W przypiętej podstawie (sha256sum −c nadal PASS) widnieje już pełne „używając współczesnego języka.” Zatem poprawka potrzebna tylko, jeśli inny kandydat nadal ma ucięcie; nie zmieniać naprawionej podstawy. Zweryfikować ponownie przy integracji.

Globalna rewalidacja: niezależny odczyt 60 zmian / 22 plików PASS matematycznie i notacyjnie; dwie dodatkowe formy „krzywiznę przekroju” ujednolicono na krzywiznę sekcyjną (EL01, GMK28). Techniczna zmiana dwóch akapitów odsyłaczy DG13 w GMK51 usuwa przepełnienie; matematyka bez zmian.\n