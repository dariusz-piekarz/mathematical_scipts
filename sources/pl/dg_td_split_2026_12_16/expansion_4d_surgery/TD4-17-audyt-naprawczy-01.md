# TD4-17 — pojedynczy audyt naprawczy, partia 1 (2026-12-18)

- Właściciel: kontynuacja DG/TD, wyłącznie TD4-17; baza `b2fd4e15f854f397ba8881df4b56aacf818771d2`.
- Źródło: `c3db459effb0e6bb54287a9d7569d4d157316adc` → `85f85a469a40dd8fb378c5f3984021c0b36c4b67`.
- Zakres: rozdział od wiersza 1 do początku sekcji „Rozwłóknienia rodzaju jeden” (nowe wiersze 1–2094); sekcje 1–6, 33 jednostki, 20 dowodów, 5 przykładów oraz tekst ciągły. To jedna rozpoczęta runda naprawcza, nie nowa stabilizacja.
- Zmiany: 57 dodatkowych wierszy, bez nowych jednostek i przykładów; 57/57 etykiet zachowanych. Sekcje 7–10 identyczne bajtowo jako tekst źródłowy.

## Rozliczenie jednostek
Poniższa tabela dokumentuje odczyt naprawczy i naprawy, nie formalne E3, DG-01, S3/R3.

| Etykieta | Wynik kontroli naprawczej |
|---|---|
| `def:td4-lefschetz` | Lokalny model i orientacje, rozłączność wartości krytycznych, zakres bez minimalności; wyjaśniono użycie cyklu przed definicją. |
| `st:td4-lefschetz-regular` | Właściwość nad regularną bazą, izolacja i skończoność krytycznych punktów, spójność bazy. |
| `def:td4-mapping-class` | Doprecyzowano topologię C∞ i składowe łukowe względem izotopii. |
| `st:td4-geometric-monodromy` | Prawe odwrotne operatory, kompaktowość obrazu drogi, niezależność izotopii, kolejność składania. |
| `st:td4-vanishing-cycle` | Dwa brzegi, dysk i jawna kontrakcja pierścienia: określono dziedzinę R, h, kąt i Q oraz znaczenie cyklu. |
| `st:td4-lefschetz-exterior` | Właściwa submersja z brzegiem, styczność podniesień; dodano jednolity wybór kołnierzy. |
| `cor:td4-lefschetz-collapse` | Zgodność obu sklejeń po u/v, zwartość i Hausdorff. |
| `def:td4-positive-dehn` | Profil stały w otoczeniach końców i jawne zanurzenie pierścienia; gładkość przedłużenia. |
| `st:td4-dehn-well-defined` | Interpolacja profili i otoczeń, orientacja, sprzężenie; względny przypadek wymaga przeniesienia ustalonych kołnierzy. |
| `thm:td4-positive-local-monodromy` | Iloczyn uv, porównanie trywializacji, ds=-dx/(2L), dodatni znak. |
| `st:td4-lefschetz-homology` | Znaki przecięć i przyrost kąta; porównano konwencję z TOP-26. |
| `cor:td4-lefschetz-separating` | Brzeg części, komplementarny cykl, prymitywność, N²=0. |
| `prz:td4-torus-dehn-matrices` | Przeliczenie A, B, AB, (AB)^2, (AB)^3=-I, (AB)^6=I. |
| `def:td4-distinguished-paths` | Proste łuki, wnętrza rozłączne, jawnie kompensowany obrót mapy lokalnej. |
| `st:td4-boundary-factorization` | Kolejność chronologiczna i algebraiczna, sprzężenie transportu, regularny dysk. |
| `def:td4-hurwitz` | Obie operacje i sprzężenie w grupie. |
| `st:td4-hurwitz-factorization` | Sprawdzono iloczyny i zmianę krzywych; konwencja odwraca chronologię. |
| `prz:td4-hurwitz-torus` | Przeliczono B⁻¹AB, BC=AB i BA≠AB. |
| `def:td4-fiber-framing` | Normalna rama i znak względnej liczby obrotów. |
| `thm:td4-lefschetz-handle` | Indeks Morse'a 2, względny pas z bocznymi ścianami, początkowy brzeg i stała rama y; jawne oszacowanie H i znak -1. Oddzielono GW-22 (szczególny przypadek S³). |
| `thm:td4-disk-handlebody` | Rozłączne pasy i lokalne bloki, produkt w kołnierzu, przypadek m=0; doprecyzowano zachowanie wyróżnionego włókna. Cytat o Steinie uzupełniono o erratę. |
| `cor:td4-close-sphere` | Torus odwzorowania i zgodność [x,1]=[h(x),0]; trywializacja, orientacja sklejenia. |
| `def:td4-lefschetz-section` | Różniczka i identyfikacja normalnej wiązki z pionową. |
| `st:td4-section-boundary-twist` | Kierunek obrotu i stopień -k względem drugiego brzegu; jawna podstawa twierdzenia o jądrze zaklejenia. |
| `thm:td4-disk-homology` | Względne grupy przez trójkę i wycinanie, L(e_i)=δ_i, rozszczepienie wolnego ilorazu, χ; zachowanie wyróżnionego włókna z poprawionego modelu. |
| `thm:td4-lefschetz-euler` | Mayer–Vietoris, regularne pasy, monodromia brzegu bez wkładu do χ, także m=0. |
| `def:td4-vanishing-normal-closure` | Zmiana orientacji i drogi bazowej, normalne domknięcie. |
| `thm:td4-lefschetz-disk-pi1` | Van Kampen przy dołączaniu uchwytów, identyfikacja F przez kołnierz; surjekcja. |
| `thm:td4-lefschetz-sphere-pi1` | Wypchnięcie także nieiniektywnych homomorfizmów, centralność meridianu, jawny iloraz; doprecyzowano indukowany homomorfizm inkluzji. |
| `cor:td4-lefschetz-section-pi1` | Transport zachowujący sekcję, meridian ogranicza jej dysk; przypadek N=G. |
| `prz:td4-disk-torus-one-cycle` | Grupa Z, H1 i H2 po Z, χ=1, niedomykalność regularnym produktem. |
| `prz:td4-disk-separating-cycle` | Dwa komutatory, produkt wolny Z²*Z², H1=Z⁴, H2=Z², χ=-1. |
| `prz:td4-hopf-torus-no-section` | Meridian ±1 z van Kampena, grupa Z, brak sekcji przez π2, niezależny rachunek produktu. |

## Tekst ciągły i źródła
Sprawdzono kolejno model u v i orientację włókna, ograniczenie do dysku, działanie na homologii i kohomologii, achiralny znak, nawinięcie na pierścieniu, wybór i numerację dróg, interpretację Hurwitza, orientacje ramy, porównanie z Kirby'm, sklejenie i sekcję, charakterystykę Eulera i grupę podstawową, zależność meridianu od trywializacji i wzory na liczby Bettiego. Cały zakres czytany w jednym odczycie naprawczym. Kontrola konkretnych zmienionych sformułowań nie nadaje formalnego statusu.

Zweryfikowano D. Auroux, *Mapping class group factorizations and symplectic 4-manifolds: Some open problems*, §1, B. Farb/D. Margalit, *A Primer on Mapping Class Groups*, stw. 3.19 i §4.2.5, Baykur–Korkmaz–Monden, *Sections of surface bundles and Lefschetz fibrations*, §2.1, oraz Akbulut–Ozbagci, errata, Geometry & Topology 5 (2001), 939–945. Oryginał zawierał problemy konwencji obramowania w §3–4; nie polegamy na nich, a użyty rachunek względnego -1 został sprawdzony bezpośrednio. Przywołanie GW-22 odróżniono od ogólnego śladu DG-19. Porównano dokładne sformułowania TOP-26, DG-18, DG-19 oraz GW-22; wszystkie 24 przypięte bloby niezmienione.

Kontrola statyczna źródła na końcu: 57 etykiet (bez duplikatów), 111/111 lokalnych i 33/33 kwalifikowanych wystąpień odsyłaczy, środowiska zbilansowane, nawiasy klamrowe sprawdzone w przejrzanym zakresie, brak naruszeń szukanej terminologii. Rachunki macierzowe potwierdzono mnożeniem macierzy. Bez CI/PDF, resolvera produkcyjnego i formalizacji. Zastrzeżenie: tymczasowe cele TD4-15/16 wymagają wspólnej aktywacji.

## Następny krok
Dokończyć tę samą rundę naprawczą w sekcjach 7–10: 23 jednostki, 17 dowodów, 2 przykłady, tekst ciągły. Nie ponawiać sekcji 1–6 bez rzeczywistej potrzeby wynikającej ze zmienionej zależności. Następnie jeden wspólny E3/DG-01 i jeden wspólny S3/R3.
