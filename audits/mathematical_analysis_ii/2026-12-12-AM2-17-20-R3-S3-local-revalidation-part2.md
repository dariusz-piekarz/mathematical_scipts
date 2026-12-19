# AM2-17–20 — lokalna rewalidacja DK-01, część 2 (12.12.2026)

Właściciel: AM2-DK01-R3S3-2026-12-11. Aktualny AGENTS.md c986033eb86f74a4a31aa0442d92f5ed8ac9d6d1, plan AM2 a55050d216e845f646a65615cd7925a3d2198a55 i raport części 1 zgodne z punktem wznowienia. Odczytano aktualne źródło AM2-17, wiersze 1–1243; ponowne liczenie przykładów i wykonywanie kodu/rysunków pominięto zgodnie z §5.1. Zgłoszenie 1008–1018 przyjęte z części 1, nie liczone ponownie.

Blob diagnostyczny 5507706c575403165fc160a952ad7afb9d95403a; blob naprawczy 57db09b58576d719c63f6906b9207b0adab727d1; końcowy a3438196ae2da3c2fdefa338a5742c3b6cfb962f, commit 69e0700cdfc6916b1fcb6677350480c21853ae52. Historyczny odbiór 14 dowodów i 5 przykładów: AM2-17-20-uzgodnienie-jednostek-i-zaleznosci-2026-12-04.md, blob 3350c885f03d46ac2c88ba4f39f3422752af026e. Nie zmieniano formalnych E0/in_progress.

| Zakres diagnostyczny | R3 | S3 | Kontrola |
|---|---|---|---|
| 13–38 | PASS | PASS | Jawna grupa permutacji i brakująca równość symetrii, normy iloczynu i czynników |
| 39–67 | PASS | PASS | Wieloliniowe A, wszystkie argumenty, minimalna stała; zupełność wyłącznie F, niezależne oszacowanie ograniczoności bez zupełności |
| 68–82 | PASS | PASS | Uzupełniono m, E,F i ciało w sformułowaniu; domknięcie przez ewaluację granicy |
| 83–111 | PASS | PASS | Uzupełniono wspólne ciało i przestrzenie, izometria i odwrotność |
| 112–174 | PASS | PASS | Typ Φ_r, B, k=1 osobno, normy i wieloliniowość |
| 175–199 | PASS | PASS | L^0=F, otoczenie V, definicja iterowanej pochodnej i klasy C^m |
| 200–238 | PASS | PASS | Wyraźny warunek istnienia D^3f(p) dla obu wzorów i rozróżnienie operatora od jego obrazu |
| 239–265 | PASS | PASS | Współrzędne punktu i kierunków, izometria euklidesowa |
| 266–297 | PASS | PASS | Dziedzina różnicy mieszanej, obszar i kolejności całkowania, ciągłość operatorowa |
| 298–314 | PASS | PASS | Rząd m≥2, ewaluacja ustalonych wektorów, symetria pierwszych dwóch i ostatnich m−1 |
| 315–368 | PASS | PASS | V, A,B,R, q_t, t>0 i s,r∈[0,1], M=0 osobno, nierówność przyrostu |
| 369–405 | PASS | PASS | Lokalna iteracja, z∈V i permutacje ostatnich argumentów |
| 406–436 | PASS | PASS | S_k, rzut kontrakcyjny, rozkład na obraz i jądro |
| 437–448 | PASS | PASS | Realizacja przez wielomian E→F, p∈E |
| 449–471 | PASS | PASS | Jawne rozróżnienie k=1 od k≥2 i warunek istnienia D²f(p) |
| 472–543 | PASS | PASS | Algebraiczne iloczyny nad K, n=0, bazy i odwracalność, symetryzacja nad R/C |
| 544–569 | PASS | PASS | n,q,k dodatnie, współczynniki skalarne, wymiar i izometria w przypadku jednowymiarowym |
| 570–585 | PASS | PASS | Hilbert nad R, forma i operator o nieskończonym rzędzie, f:E→R |
| 586–623 | PASS | PASS | Jawny rzeczywisty E, infimum po skończonych przedstawieniach, Hahn–Banach, norma tensora prostego |
| 624–654 | PASS | PASS | Linearyzacja, X, przedłużenie i odwracalność z gęstości |
| 655–661 | PASS | PASS | X^*, formy skalarne, niezmienniczość względem permutacji |
| 662–724 | PASS | PASS | P:X→X, obraz Y, norma ilorazowa, T i B, obustronna izometria |
| 725–779 | PASS | PASS | Typy S,T, Dg∘f i Df, pochodna złożenia i ciągłość |
| 780–838 | PASS | PASS | Krzywe skalarne i wektorowe, jawna reguła H_f przed użyciem, zakres krzywej afinicznej |
| 839–881 | PASS | PASS | j=0,…,m, m−j powtórzeń, norma reszty, pusta suma |
| 882–900 | PASS | PASS | Rzeczywista algebra Banacha, ciągła trójliniowość i symetryzacja |
| 901–943 | PASS | PASS | Polaryzacja, liczność J, pusta suma, kontrprzykład bez symetrii |
| 944–962 | PASS | PASS | Kolejność pochodnych mieszanych, indeksy i standardowa baza |
| 963–1007 | PASS | PASS | Typ tablicy, izomorfizm i jego odwrotność, indukcja C^m |
| 1019–1040 | PASS | PASS | n,m ustalone przed U, α∈N_0^n, współczynnik m!/α! |
| 1041–1067 | PASS | PASS | Prostokąt w U, oba znaki h,k, punkty pośrednie |
| 1068–1113 | PASS | PASS | Dziedzina q, Df(0), porządek pochodnych, argument przez punktową symetrię |
| 1114–1157 | PASS | PASS | Podpis: koło jednostkowe, r i θ, kod bez wykonywania |
| 1158–1167 | PASS | PASS | Pierwsze pochodne w otoczeniu, drugie w p, H_f∈M_n(R) |
| 1168–1186 | PASS | PASS | Kolumny h,k, macierz a forma, q funkcji współrzędnych |
| 1187–1199 | PASS | PASS | Dziedzina funkcji, macierz i forma kwadratowa |
| 1200–1234 | PASS | PASS | Podpis dwóch form, I_2, macierze Hessego |
| 1235–1256 | PASS | PASS | I otwarty, także pusty, t∈I i j=1,…,m, ewaluacja |

Po lokalnej korekcie odczytano zmienione sformułowania i argumenty. 13 lokalnych operacji redakcyjnych; listy label/ref/eqref/atlasref, begin/end, bloki TikZ i listingów porównane przed zapisem i zachowane. 36 wystąpień ref/eqref, 22 różnych celów, wszystkie istnieją w aktualnych AM2-15–18. 12/12 różnych atlasref istnieje w RTPC-18, LA-08/10/11; zweryfikowano zakres sformułowań, w szczególności niezerowość k! nad R/C i użycie algebraicznej linearyzacji. RTPC-18 prop:multi-banach15 zakłada zupełne F, lokalny argument AM2-17 jawnie oddziela od tego kryterium ciągłości. Bloby zależności: AM2-15 50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac, AM2-16 8616b2a5f08b3069255c4002af7d06c8ef7041bf, RTPC-18 44acc2d775ceb867b197cd140b1cb2be25278cc7, LA-08 54e1301ee07faa6487020d5dc782dd4ab7f96266, LA-10 4914539f93225e5a5af56eb6e6d122787408a420, LA-11 569958d13750da3a2c9b71d2fb2a898e44127988. Nie jest to produkcyjny resolver.

Wpływ na odebrane AM2-18 (blob 2b379ccb347a4134b74dba32e96bb8d3051a77ab): użycia ma2:prop:line-higher, ma2:cor:multiindex-diagonal i ma2:def:hessian nadal zgodne; doprecyzowano wyłącznie jawne typy i kwantyfikację, zachowano tezy i etykiety. Nie ponawiano odczytu całego AM2-18.

Stan: 38 nowych lokalnie potwierdzonych zgłoszeń, 39/39 w AM2-17, 60/197 w partii, 405/1377 w kampanii. Naprawy 542/1377, diagnostyka 40/40, CI/PDF 16/40 (historyczne wejścia). Rejestry M/E i nowe CI pozostają do rozliczenia po zakończeniu partii. Pozostałe 137 zgłoszeń: 91 w AM2-19 i 46 w AM2-20. Następnie uzgodnienie odsyłaczy i rejestrów, CI/PDF, naprawy 129 zgłoszeń AM2-21–24; scalenie DG dopiero przy 38–40.
