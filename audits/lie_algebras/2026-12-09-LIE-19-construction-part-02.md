# LIE-19 — tworzenie materiału, sekcja 3 (09.12.2026)

Właściciel LIE-owner. Źródło: `drafts/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex`; commit b9396134fbe051ca12737205893f77a2b61bd3b6, blob 8e94a13fe277d7085bf759d855f938066278bfde, poprzedni blob 2107d1508336c6520af9dc9ef11b1acca4d61354. Zachowano sekcje 1–2 bez zmian (usunięto tylko końcowy komentarz zapowiadający nową partię); dodano sekcję 3 i dwie etykiety. Zakres 3/5.

## Dowód

Rozkład d=A+B z jawnym typem A^p,B^p; naprzemienność obu składników z poprzedniego twierdzenia. Indeksowanie od zera, X_S lista dopełnienia w porządku rosnącym, wskaźnik warunku. Jawne wyznaczenie pozycji po pominięciach i wstawieniu nawiasu.

1. A A: dwa wybory i<j, wykładniki i+j−1 oraz i+j. Tożsamość działania daje działanie nawiasu, kasowane przez B A z wyborem pierwszej pozycji.
2. A B i pozostałe B A: rozłączne indeksy i,j,k. Różnica wykładników −1+2(1_{k<i}+1_{k<j}), zatem przeciwne znaki, identyczne argumenty.
3. B B z rozłącznymi parami: po odwróceniu wyborów suma czterech wskaźników w obu wykładnikach łącznie 4, znaki równe; naprzemienność f daje przeciwną wartość po zamianie dwóch pierwszych argumentów.
4. B B z nawiasem zagnieżdżonym: i<j<k, trzy wykładniki i+j+k−1, i+j+k, i+j+k+1. Wspólna wartość f na sumie [[x_i,x_j],x_k]−[[x_i,x_k],x_j]+[[x_j,x_k],x_i] w pierwszym argumencie; suma znika przez Jacobiego.

Podział wyczerpuje wszystkie wyrazy. Stopnie ujemne: zerowa dziedzina, stopień 0: dowód z sekcji 2. Znikanie na rozpinających iloczynach zewnętrznych. Bez założeń o wymiarze i charakterystyce.

## R3/S3 w trakcie pisania

| Jednostka | R3 | S3 |
|---|---|---|
| lie:thm:ce-square-zero | dowolny całkowity stopień; n<0, n=0 i n≥1; wyczerpujący podział sum i Jacobiego | dziedzina i przeciwdziedzina złożenia, kontekst K,g,M |
| Rozkład A^p,B^p, X_S i reguły pozycji | dobrze określone z poprzedniego dowodu, puste listy i sumy | typy, indeksy, wskaźniki i kolejność |
| Cztery grupy wyrazów | kontrola wszystkich możliwości, znaków, tożsamości modułu, naprzemienności i Jacobiego | warunki rozłączności i porządku indeksów, wykładniki, liczba argumentów |
| lie:def:ce-complex | warunek kompleksu z udowodnionej równości | przestrzenie i różniczki oraz ciało bazowe |

Wstępna kontrola kombinatoryczna JS niezależnie od formuł wskaźnikowych obliczyła pozycje przez filtrowanie list indeksów dla n=1..12: 454 par AA, 4095 trójek AB/BA, 18018 uporządkowanych wyborów rozłącznych par BB, 1365 trójek Jacobiego, łącznie 23932 kontroli grup, zero niezgodności. To test parzystości, nie dowód ogólny ani formalny audyt. BB liczy każdą kolejność wyboru osobno. Nie dodano testu do repozytorium.

Kontrola statyczna: 253 wiersze z końcowym znakiem nowej linii, 3 sekcje, 2 jawne dowody, 7 unikalnych etykiet, 11/11 celów ref/eqref i 1/1 kwalifikowanych atlasref istnieje w odczytanych źródłach, środowiska zbilansowane. 4/4 zależności zgodne: 185d0df723aa0fea74bfe9782bbe824f105e7e2c; 3a92b587b657eb784db0c6d2c47bf63244fa4994; 569958d13750da3a2c9b71d2fb2a898e44127988; 4fe69a4bc445672fa8591f1b0e91f0e5fe16f7b1. Nie uruchomiono P2, CI/PDF, nie rozliczono DK-01, E3, DG-01 ani stabilizacji; żadnych zmian aktywnych rozdziałów i rejestrów. Nie dodano przykładów ani pomostu CE–Ext.

Następnie sekcje 4–5: Z^n, B^n, H^n, H^0/H^1/H^2, zgodność H^1 z LIE-11, naturalność i zanikanie powyżej skończonego wymiaru.
