# LIE-26 — pierwsza stabilizacja: domknięcie grupy 1 i odczyt grupy 3 (10.12.2026)

Właściciel LIE-owner. Migawka 0d56bad363bcace96c5aac2064a5f2740b67bc89. Źródło drafts/pl/lie_algebras/26-algebry-afiniczne-petli-witta-virasoro.tex, blob przed 4749d394bdb88758740d4eb39ba2ec4fced35c9c, po 292d49653ee926c2ea4f0dcd50af4f7351db00f1. Odczyt dwóch naprawionych jednostek grupy 1 (23–62, 212–260) oraz grupy 3 (638–1252 wejścia, po naprawach 638–1269). Grupy 1–2 i 4–5 zachowane bajtowo. Nie powtarzano 15 czystych odczytów z raportu 01a.

| Jednostka / wiersze wejściowe | R3 | S3 | DG-01 i wynik |
|---|---|---|---|
| Laurent 23–62 | PASS | PASS | Liczność przed użyciem, skończoność nośnika, współczynniki iloczynu, łączność przez trójindeksową sumę, dwuliniowość i element neutralny; czysty |
| lie:prop:loop-degree-derivation 212–260 | PASS | PASS | Jawne x i f, skończone rozwinięcia, d_0 na tensorach prostych, Leibniz i równanie (n-m)x_n=0, niezerowe przestrzenie własne; czysty |
| Kontekst 641–691 | PASS | defekt naprawiony | Jawny nawias przed użyciem, zgodność utożsamienia stopnia zero; dodatniość wymiaru, baza rzeczywista i zespolona; ponowny odczyt |
| lie:lem:affine-highest-root 693–780 | PASS | defekt naprawiony | N_0 i ad przed użyciem; M stabilne względem f_i, e_i, t, normalizator jest podalgebrą; M=s, dominacja wszystkich korzeni, jednoznaczność i dodatnie a_i, q=0 w ciągu korzeniowym; ponowny odczyt |
| Normalizacja 782–810 | PASS | PASS | Niezerowe h_theta i f_theta, jednowymiarowość przeciwnych przestrzeni, niezdegenerowanie parowania, B(e_theta,f_theta)=1; przebudowa modelu; czysty |
| H, funkcjonały, A 812–834 | PASS | defekt naprawiony | Izomorfizm toralnej i jej obrazu oraz kontekst formy B; H abelowa, delta i przedłużenia jednoznaczne, A_ij=alpha_j(H_i); ponowny odczyt |
| lie:thm:untwisted-affine-matrix 836–938 | PASS | defekt naprawiony | Typ i zakres v_i; wpisy, symetryzator, dodatnia półokreśloność, rząd, spójność z dodatnim wektorem, pierwotność i niezależność realizacji; ponowny odczyt |
| lie:thm:affine-loop-generators 940–1027 | PASS | PASS | Relacje dla i,j dodatnich, mieszanych i 0, centralny składnik +c, ideały V_m i generowanie przez stopnie ±1, doskonałość s, c,d w H; czysty |
| lie:lem:affine-loop-ideals 1029–1147 | PASS | defekt naprawiony | Określono m oraz operator ad h i identyczność przed użyciem, doprecyzowano argument o niezerowym wielomianie i jednoelementowym S. Rozdzielanie wag i niezerowy komutator do H w obu przypadkach poprawne; ponowny odczyt |
| lie:thm:untwisted-affine-isomorphism 1149–1208 | PASS | PASS | Własność uniwersalna, surjekcja, ker rho zawarty w r, obraz r przecina H tylko w 0 dzięki pierwszemu zawieraniu, lemat wymusza odwrotne zawieranie; iloraz i jednoznaczność; czysty |
| lie:cor:untwisted-affine-roots 1210–1246 | PASS | PASS | Pełna lista wag, niezerowość, krotności 1 i ell, krata oraz delta; czysty |
| Ograniczenie zakresu 1248–1252 | PASS | PASS | Tylko nieskręcona konstrukcja z najwyższego korzenia; czysty |

Grupy 1–2: 17/17 jednostek, 7/7 dowodów czysto. Pięć jednostek S3 grupy 3 z lokalnymi poprawkami w 9 miejscach. Zero nowych defektów R3. Pięć pozostałych jednostek, w tym 3 dowody, przeszło czysty odczyt; ich fragmenty niezmienione, korekty konwencji nie zmieniają zastosowań. Grupa 3 nie jest jeszcze czysta w całości. Pierwsza stabilizacja: 2/5 grup, 22/41 jednostek, 10/20 dowodów. Pełne rundy 0/2. Kolejny krok: czysty odczyt pięciu naprawionych jednostek (3 dowody), potem grupy 4–5.

## Zależności i kontrola statyczna

- chapters/pl/lie_algebras/01-macierze-cartana-uklady-korzeni-i-grupy-weyla.tex: 00d7ba943406312085218c36b25ec1664bbd7e42
- chapters/pl/lie_algebras/02-algebry-liego-twierdzenia-engela-i-liego.tex: 185d0df723aa0fea74bfe9782bbe824f105e7e2c
- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 60631c157127233a44827c472ed5f17fa94b1344
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex: 4914539f93225e5a5af56eb6e6d122787408a420
- drafts/pl/lie_algebras/19-kohomologia-chevalleya-eilenberga.tex: cd88310719b98fd2386f6784a38ce08e8b934d7b
- drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex: 874dc9a53b47c5ff7da00e20798862e61823222a
- drafts/pl/lie_algebras/24-wolne-i-gradowane-algebry-liego.tex: 3734c30e487ae00a694d1b50faf1248debc34ab4
- drafts/pl/lie_algebras/25-algebry-kaca-moodyego.tex: ea3399199936356d087948cc7cd398e89395a12d

11/11 blobów zgodnych. 66/66 ref/eqref, 2/2 atlasref znalezionych w kontrolowanych plikach. 40 unikatowych etykiet, brak kolizji z kontrolowanymi zależnościami; stos środowisk i klamry poprawne. Brak pełnego resolvera, pełnej kontroli archiwów i checkoutu wykonawczego (P2 otwarte; scan z oryginalnego modułu nie uruchomiono). CI/PDF nie uruchamiano przed odbiorem matematycznym. Bez aktywacji i zmian formalnych rejestrów.
