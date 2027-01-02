# LIE-27 — pierwsza stabilizacja, grupa 5/5 i domknięcie rundy (11.12.2026)

LIE-owner; migawka 88ed43897ef00a62bb97e008c7e0f2d66de8d148; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex, blob 529363acdb346e009dc490e226074c33fd4d2047 bez zmian. Odrębny odczyt 5333–5565 (233 wiersze z końcowym pustym, jeden dowód, sześć jednostek). AGENTS i plan lokalny odczytane w zakresie stabilizacji; bloby standardów i rejestrów sprawdzone względem poprzedniej partii.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| 5333–5346, kontekst konsekwencji | PASS | PASS | Algebra półprosta nad C, rozkład trójkątny, A, lambda, N i stopnie kompleksu; znaki Eulera niezależne od znaków zanurzeń. |
| 5347–5403, charakterystyka Eulera | PASS | PASS | C_{-1}=L, augmentacja, B_{-1}=L, B_N=0, dokładność i przynależność do O; korestrykcja różniczki; teleskopowanie z właściwymi znakami, skończoność W i zakres długości. |
| 5405–5442, działanie pierścienia grupowego | PASS | PASS | Zanurzenie addytywne przez przedłużenie zerem; przesunięcie zachowuje nośnik w skończonej unii stożków; skończona kombinacja, aksjomaty działania i zgodność z mnożeniem na Z[P]. Nie założono iloczynu dwóch nieskończonych charakterów. |
| 5443–5516, funkcja tworząca i wzór Weyla | PASS | PASS | Q_Phi jest elementem pierścienia, nie kratą; współczynniki Verma i B_N, przedłużenie przez zero zgodne z przesunięciami; rho i w dot lambda całkowite; przemienność działania, skończoność nośnika L, wyznacznik i alternant, mianownik Weyla. Kanoniczny wynik i niezależny dowód pozostają w LIE-15; lokalne wyprowadzenie nie zakłada wzoru charakterów jako przesłanki. |
| 5517–5541, wzór Kostanta | PASS | PASS | Porównanie współczynników w dowolnej wadze całkowitej, przesunięcie o rho, skończoność sumy i zerowanie partycji poza Q_+, także wagi niewystępujące. |
| 5543–5564, związek z CE | PASS | PASS | Rozróżnienie różniczki łańcuchowej i kołańcuchowej, d²=0 nie daje dokładności; osobne dowody PBW, projekcji Casimira, rozszczepienia i znaków; brak utożsamienia kompleksów o dowolnych współczynnikach. |

Brak nowych defektów i koniecznych zmian. 21/21 różnych jawnych celów ref (11 lokalnych, 10 zewnętrznych); odczytano sformułowania i potwierdzono zgodność pięciu blobów właścicieli z repair-04d-05-partial:
- LIE-13: dec2c032ad114e5119a1e1f56224bc9791876515 (1 cel);
- LIE-14: 9701535887b55b1c76f65f20bda54bd4ddfcb965 (3 cele);
- LIE-15: d6d882df0d94dba70ce6d55a0580a25b9aef8e10 (1 cel);
- LIE-17: e568b6d885c1c6ec65603f7f79d3b70ffd549618 (3 cele);
- LIE-19: cd88310719b98fd2386f6784a38ce08e8b934d7b (2 cele).

Kontrola statyczna JS: 56 unikatowych etykiet, 50 dowodów całości, jeden dowód partii, 5565 wierszy, stos środowisk i bilans klamer partii PASS.

## Domknięcie pierwszej rundy

Odczytano 13 poprzednich raportów stabilization-1-01,02,03a–c,04a–h. Suma dowodów grup: 5+5+16+23+1=50. Zakresy 1–546, 548–1046, 1048–2937, 2939–5332, 5333–5565; osiem pominiętych w raportach wierszy (547,1047,1886,2396,2938,3408,3815,4137) sprawdzono jako puste. Porównano zakresy 1–1885, 1887–2937, 2939–3407, 3409–3814, 3816–4136 na commitach odpowiednio 98135c0, 3007c96, a786f40, 3ff190b, cc13131 z bieżącym źródłem: 5/5 identycznych zakresów. Późniejsze partie audytowano już na aktualnym blobie. Wcześniejsze korekty językowe udokumentowane lokalnie w raportach bez zmiany matematycznej.

Pierwsza stabilizacja domknięta: 5/5 grup, 50/50 dowodów, pełne pokrycie źródła, 14 raportów łącznie z niniejszym. Pełne rundy 1/2. Druga stabilizacja i sceptyczny odbiór nierozpoczęte. Bez aktywacji, nowych przykładów i zmian formalnych rejestrów. Pełny resolver, archiwa, CLI, P2, CI/PDF otwarte. Następnie druga stabilizacja grupy 1/5 — definicja kategorii O, ograniczenia wag, skończone wymiary przestrzeni wagowych, noetherowskość i abelowość (5 dowodów).
