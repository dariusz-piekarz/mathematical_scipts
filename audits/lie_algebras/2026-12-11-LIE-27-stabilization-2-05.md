# LIE-27 — druga stabilizacja, grupa 5/5 i domknięcie rundy (11.12.2026)

LIE-owner; migawka 0bd85231c9703a55e78f1bd2a0c02faa255ad09b; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex, blob 529363acdb346e009dc490e226074c33fd4d2047 bez zmian. Odrębny odczyt 5333–5565 (233 wiersze z końcowym pustym, 1 dowód, 6 jednostek według stabilization-1-05). Plan lokalny i zasady AGENTS sprawdzono; standardy, plan globalny, inwentaryzacja i rejestry szczegółowości/przykładów zgodne po blobach z poprzednią partią.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| 5333–5346, kontekst konsekwencji | PASS | PASS | Algebra półprosta nad C i rozkład trójkątny, grupa formalnych charakterów, dominująca całkowita lambda i stopnie kompleksu. Znaki stopni Eulera nie zależą od normalizacji poszczególnych zanurzeń. |
| 5347–5403, charakterystyka Eulera | PASS | PASS | Rozszerzenie indeksacji przez C_{-1}=L i D_0 jako augmentację; jawnie wprowadzone B_{-1}=L oraz B_k=ker D_k, B_N=0 i im D_k=B_{k-1} także w skrajnych stopniach. Przynależność jąder i L do O; korestrykcja D_k na obraz daje krótkie ciągi dokładne. Addytywność charakteru i teleskopowanie z właściwymi znakami, pozostaje wyłącznie ch B_{-1}; skończona suma po W i ograniczenie długości przez liczbę inwersji. |
| 5405–5442, działanie pierścienia grupowego | PASS | PASS | Addytywne zanurzenie Z[P] przez przedłużenie zerem; przesunięcie zachowuje nośnik w skończonej unii stożków xi-Q_+. Rozszerzenie liniowe przez skończone sumy, zgodność składania przesunięć z dodawaniem wag, jedynka, rozdzielność i zgodność ze zwykłym mnożeniem na Z[P]. Nie wymaga mnożenia dwóch dowolnych nieskończonych charakterów. |
| 5443–5516, funkcja tworząca i wzór Weyla | PASS | PASS | Q_Phi oznacza skończony iloczyn w Z[P], nie kratę. Współczynniki Verma to partycje Kostanta, B_N ma nośnik w -Q_+, a przedłużenie przez zero zgodne z przesunięciami o P także na dopełnieniu P. Tożsamość Q_Phi B_N=e^0 i przemienność działania dają Q_Phi ch M(xi)=e^xi. Całkowitość rho i niezmienniczość P względem W zapewniają dopuszczalność argumentów. Zastosowanie e^rho Q_Phi do charakterystyki Eulera, skończoność nośnika L i sumy po W pozwalają wrócić do Z[P]. Wyznacznik daje znak długości, alternant i mianownik Weyla dają żądaną tożsamość. Kanoniczny wynik i niezależny dowód pozostają w LIE-15; lokalne wyprowadzenie nie używa wzoru Weyla jako przesłanki. |
| 5517–5541, wzór Kostanta | PASS | PASS | Porównanie współczynników w dowolnej wadze całkowitej, także niewystępującej w L; w dot lambda - mu = w(lambda+rho)-(mu+rho), skończoność W i zerowanie partycji poza Q_+. Zgodność z właścicielem w LIE-17. |
| 5543–5565, związek z CE | PASS | PASS | Rozróżnienie różniczek łańcuchowych i kołańcuchowych, d²=0 nie daje dokładności. Odrębne dowody dokładności kompleksu względnego przez PBW, projekcji Casimira, rozszczepienia i znaków; brak utożsamiania BGG z kompleksem CE o dowolnych współczynnikach. |

Brak nowych defektów R3/S3 i koniecznych zmian. 21/21 różnych jawnych celów ref (11 lokalnych, 10 zewnętrznych); odczytano ich sformułowania i potwierdzono zgodność pięciu blobów właścicieli z pierwszą stabilizacją:
- LIE-13: dec2c032ad114e5119a1e1f56224bc9791876515 (1 cel);
- LIE-14: 9701535887b55b1c76f65f20bda54bd4ddfcb965 (3 cele);
- LIE-15: d6d882df0d94dba70ce6d55a0580a25b9aef8e10 (1 cel);
- LIE-17: e568b6d885c1c6ec65603f7f79d3b70ffd549618 (3 cele);
- LIE-19: cd88310719b98fd2386f6784a38ce08e8b934d7b (2 cele).

Kontrola statyczna JS: 5565 wierszy z końcowym pustym, 56/56 unikatowych etykiet, 50 dowodów całości, 1 dowód partii, stos środowisk i bilans klamer partii PASS.

## Domknięcie drugiej rundy

Uzgodniono nagłówki, zakresy, liczbę dowodów i zakończenia 13 wcześniejszych raportów stabilization-2-01,02,03a–c,04a–h z bieżącym źródłem. Wszystkie dotyczą tego samego bloba 529363acdb346e009dc490e226074c33fd4d2047. Zakresy 1–546, 548–1046, 1048–1885, 1887–2395, 2397–2937, 2939–3407, 3409–3814, 3816–4136, 4138–4436, 4437–4674, 4675–4874, 4875–5118, 5119–5332, 5333–5565. Osiem brakujących wierszy 547,1047,1886,2396,2938,3408,3815,4137 jest pustych, co sprawdzono w bieżącym źródle. Pełne pokrycie 5565/5565, dowody grup 5+5+16+23+1=50, 14 raportów drugiej rundy wraz z niniejszym. Suma raportowanych jednostek R3/S3 w drugiej rundzie: 110. Obie rundy domknięte, 2/2; sceptyczny odbiór nierozpoczęty. Bez aktywacji, nowych przykładów i zmian formalnych rejestrów; globalny resolver, archiwa, CLI, P2, CI/PDF otwarte.

Następnie sceptyczny odbiór 2+1 grupy 1/5 — próby obalenia tez o kategorii O, przypadki graniczne, kontrola założeń i zależności (5 dowodów, 1–546), bez powtarzania stabilizacji.
