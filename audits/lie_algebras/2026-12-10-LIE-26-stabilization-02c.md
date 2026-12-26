# LIE-26 — druga stabilizacja grup 4–5 i domknięcie rundy (10.12.2026)

Właściciel LIE-owner. Migawka a7cd439cef1494dd21c8941799124d41836f0c5b; źródło drafts/pl/lie_algebras/26-algebry-afiniczne-petli-witta-virasoro.tex, blob 14e272903e489cd17c496f6e70ac4f75dfcd7bfa. Grupa 3 już odebrana w 02b; nie powtarzano jej audytu. Odrębny drugi odczyt grup 4–5, wiersze 1271–2022, 14 jednostek, 7 dowodów, po zakończeniu pierwszej rundy w 01d.

| Jednostka / wiersze | R3 | S3 | DG-01 — wynik |
|---|---|---|---|
| Kontekst i lie:def:laurent-derivation 1274–1295 | PASS | PASS | R, formalna pochodna i L przywołane z pierwszej sekcji; liniowość nad C, dziedzina, przeciwdziedzina, Leibniz dla wszystkich par; bez rozszerzenia centralnego. |
| lie:prop:laurent-derivation-lie 1297–1347 | PASS | PASS | Podprzestrzeń endomorfizmów zawiera zero; wyrazy mieszane z dwukrotnego Leibniza kasują się po odjęciu. D,E,F mają jawny typ; sześć par wyrazów w trzech komutatorach Jacobiego znosi się. |
| lie:thm:laurent-all-derivations 1349–1427 | PASS | PASS | Leibniz na monomach wszystkich całkowitych stopni rozciąga się przez dwuliniowość i skończoność rozwinięć. Przemienność R uzasadnia mnożenie derywacji przez a. D(1)=0, D(t)=a, osobne indukcje dla dodatnich i ujemnych potęg, D(t^-1)=-t^-2 a z odwracalności t. Ocena w t daje jednoznaczność; liniowość i surjektywność jawne. |
| lie:def:witt-algebra 1429–1448 | PASS | PASS | W jest algebrą Liego, elementy kaligraficzne L_m są derywacjami, odróżnionymi od podprzestrzeni stopniowych pętli. |
| lie:thm:witt-bracket 1450–1501 | PASS | PASS | Przenumerowanie i pomnożenie monomów przez -1 daje bazę. Kompozycje dają k(n+k) oraz k(m+k); różnica k(n-m) zgadza się z (m-n)L_(m+n) także dla k=0 i m=n. Równość na bazie wystarcza; gradacja z bazy i nawiasu. |
| lie:thm:witt-loop-action 1503–1595 | PASS | PASS | Własność uniwersalna tensora zastosowana do dwuliniowego odwzorowania (x,f)->x tensor D(f); jednoznaczność. Leibniz dla D daje derywację nawiasu L na tensorach prostych, dwuliniowość przenosi ją na L. Liniowość rho i zgodność komutatorów na tensorach prostych; cel jest algebrą Liego. Znak rho(L_0)=-d_0 poprawny. |
| Zakończenie 1597–1600 | PASS | PASS | Odróżniono algebrę Witta od wzoru wymiarowego Witta. |
| Kontekst CE 1605–1624 | PASS | PASS | W, trywialny lewy moduł C, Z², B², H², pełne algebraiczne kołańcuchy oraz konwencja nawiasu i delty jawne przed użyciem. |
| lie:def:virasoro-cocycle 1626–1650 | PASS | PASS | q:Z->C; skończone rozwinięcia argumentów wyznaczają jednoznacznie dwuliniową formę nu; definicja nie zakłada jeszcze warunku kocyklu. |
| lie:prop:virasoro-cocycle 1652–1727 | PASS | PASS | Nieparzystość q, charakterystyka zero i baza dają naprzemienność. Cykliczny warunek CE dla trywialnego modułu ma poprawny znak; poza sumą stopni zero wszystkie składniki znikają, w przeciwnym przypadku p=-m-n, część liniowa znika i rozwinięcie (m-n)(m+n)^3=m^4+2m^3n-2mn^3-n^4 daje część sześcienną zero. Kobrzeg miałby q(m)=-2m a(L_0); m=1,2 dają sprzeczność. |
| lie:def:virasoro-algebra 1729–1755 | PASS | PASS | Zewnętrzna suma prosta, obrazy tylko jako podprzestrzenie, nawias i mapy i_V, pi_V jawne; osobny wektor centralny, brak błędnego założenia, że przekrój jest homomorfizmem. |
| lie:prop:virasoro-extension 1757–1826 | PASS | PASS | Hipotezy konstrukcji LIE-20: algebra Liego, trywialny moduł, kocykl, bez skończonego wymiaru. Centralność jądra bezpośrednio z nawiasu. Liniowy przekrój s_0 i jego kocykl nu jawnie obliczone; niezerowa klasa wyklucza rozszczepienie. Baza z sumy prostej, znaki i współczynnik 1/12 zgodne. |
| lie:thm:witt-h2 1828–2012 | PASS | PASS | Dla m!=0 a(L_m)=psi(L_0,L_m)/m i a(L_0)=-psi(L_1,L_-1)/2, zatem phi=psi-partial a ma wymagane zera; dowolne wartości na bazie wyznaczają funkcjonał bez ograniczenia nośnika. Warunek CE na (0,m,n) daje (m+n)phi=0. b_0=b_1=b_-1=0, b_-m=-b_m. Trójka (m,1,-m-1) daje (m-1)b_(m+1)=(m+2)b_m; przypadek m=1 pozostawia b_2 dowolne, m=-2,-1,0 bez dodatkowych warunków. Indukcja m>=2 daje b_m=b_2(m³-m)/6, pozostałe indeksy przez antysymetrię. lambda=2b_2, pełny warunek CE z już udowodnionej własności nu, odwrotna implikacja przez liniowość Z²; niezerowa klasa gwarantuje jednoznaczność lambda. |
| Ograniczenie zakresu 2014–2022 | PASS | PASS | Kohomologia algebraiczna z ustalonym trywialnym modułem jednowymiarowym i równoważnością zachowującą mapy; brak twierdzenia o uniwersalności. |

Nowe defekty R3=0, S3=0, DG-01=0. Bez zmian źródła, przykładów i etykiet. Druga stabilizacja 5/5 grup, 41/41 jednostek i 20/20 dowodów, pełne rundy 2/2 (01a–d, 02a–c). Sceptyczny odczyt nadal odrębny i otwarty.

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

11/11 blobów zgodnych z 02b; 66/66 unikatowych ref/eqref (115 wystąpień) znaleziono w źródle i kontrolowanych zależnościach, 2 kwalifikowane atlasref zachowane na zgodnych blobach LA-10. 40 unikatowych etykiet, brak kolizji z kontrolowanymi zależnościami; stos środowisk i bilans klamer poprawne. Kontrola odczytowa, nie pełny resolver ani uruchomienie produkcyjnych narzędzi pilotażu. Brak checkoutu wykonawczego, pełny skan archiwów, CI/PDF/P2 pozostają otwarte. Bez aktywacji i zmian formalnych rejestrów.

Następnie sceptyczny odbiór grup 1–2 (17 jednostek, 7 dowodów), potem grupa 3 i grupy 4–5 wraz ze stykami. Integracja LIE-18–25 osobno.
