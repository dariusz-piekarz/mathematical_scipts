# LIE-27 — pierwsza stabilizacja, grupa 2/5 (11.12.2026)

LIE-owner; źródło drafts/pl/lie_algebras/27-kategoria-o-i-rezolucje-bgg.tex. Blob wejściowy eb4eec192637b71d21129426d8bf198735915fb4, po korekcie językowej 2d3cfb4bb7d9d88f948a792d1c4b0374d67d2ff5 (commit 98135c0bc34ee9c776f05784db35d482f24a46ba). Odrębny odczyt 548–1046 (499 wierszy), pięć dowodów i osiem grup jednostek. Standardy i rejestry odczytano w zakresie zadania.

| Wiersze | Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|---|
| 548–570 | Kontekst Verma | PASS | PASS | Własność uniwersalna, generatory dodatnie, anihilator zamknięty na nawias, waga najwyższa. |
| 572–608 | Verma w O | PASS | PASS | Ograniczona wysokość podnoszenia wagi, skończoność wymiarów niezależna od O, wektor zerowy i skończone sumy składowych, iloraz. |
| 610–664 | Obiekty proste | PASS | PASS | Równoważność prostoty kategorialnej i modułowej, najwyższa waga w U(n+)u, własność uniwersalna i jednoznaczność ilorazu, injektywność parametryzacji. |
| 666–719 | Forma i rho | PASS | PASS | Niezdegenerowanie Killinga, rzeczywistość i dodatnia określoność B, baza sprzężona, B^{-1}, rozkład E+iE. |
| 721–802 | Casimir | PASS | PASS | Niezależność tensora, centralność przez regułę komutatora, ortogonalność wag, parowania i znak [e,f], cykliczność. |
| 804–942 | Skończona długość | PASS | PASS po korekcie językowej | Skończoność F_lambda również dla wag zespolonych przez część rzeczywistą równania Casimira; Zorn dla niezerowego modułu skończenie generowanego; ścisłe wzrosty sum wymiarów; flaga b+, ilorazy Verma, obrazy i przeciwobrazy szeregów składu, V=0. |
| 944–975 | Charakter formalny | PASS | PASS | Grupa addytywna funkcji, warunek nośnika, zero, symbole formalne, zgodność z LIE-13. |
| 977–1046 | Addytywność i charakter Verma | PASS | PASS | Dokładność składowych wagowych, PBW na module Verma, zliczanie rodzin wykładników, ograniczenie wysokości, brak nieuprawnionego mnożenia nieskończonych charakterów. |

Jedna korekta językowa: „szeregu prostego modułu Verma” zastąpiono przez „szeregu składu modułu Verma”. Kontekst i argument pozostają identyczne; odczyt po zmianie 920–942 potwierdza, że chodzi o obrazy szeregu z prostymi ilorazami, nie o prostotę samego modułu Verma. Nie zmieniono żadnej hipotezy, tezy, konstrukcji ani odsyłacza. Zgodnie z AGENTS §5.1 korekta językowa bez zmiany znaczenia nie zeruje odczytu stabilizacyjnego. Grupa 1 i grupy 3–5 identyczne tekstowo. Nie było nowych defektów matematycznych.

Kontrola 21/21 różnych ref/eqref, 7 wewnętrznych i 14 zewnętrznych. Odczytano sformułowania 14 zewnętrznych celów; 9/9 blobów zgodnych z repair-02. Zależności:

- chapters/pl/lie_algebras/03-polproste-algebry-liego-forma-killinga-i-kryteria-cartana.tex: 62c47b460862349d6fae32fa07697839883cb791
- chapters/pl/lie_algebras/04-podalgebry-cartana-i-rozklad-korzeniowy.tex: 60631c157127233a44827c472ed5f17fa94b1344
- chapters/pl/lie_algebras/05-reprezentacje-sl2-i-uklady-korzeni.tex: b5b68e3ded6467214fa4012decc77bc2fb960f02
- chapters/pl/lie_algebras/06-generatory-i-relacje-serrea.tex: 503dadfefe755b62e34237a834c4329ce44ce1f1
- chapters/pl/lie_algebras/11-twierdzenie-weyla-i-operator-casimira.tex: 3a92b587b657eb784db0c6d2c47bf63244fa4994
- chapters/pl/lie_algebras/12-moduly-verma-i-klasyfikacja-reprezentacji.tex: 9bc75d67cb910f72920df49aa20a638275be8075
- chapters/pl/lie_algebras/13-charaktery-formalne-reprezentacji.tex: dec2c032ad114e5119a1e1f56224bc9791876515
- chapters/pl/lie_algebras/14-mianownik-weyla.tex: 9701535887b55b1c76f65f20bda54bd4ddfcb965
- drafts/pl/lie_algebras/18-uniwersalna-algebra-obwiednia-pbw.tex: 9bccb2e5bd376fb6e4fb113cdf17f25cdeb9762a

Kontrola statyczna JS: zachowana kolejność wszystkich label/ref/eqref/atlasref, 56/56 unikatowych etykiet, 50/50 dowodów, 5565 wierszy całości, stos środowisk i bilans klamer grupy PASS. Pierwsza stabilizacja 2/5 grup, 10/50 dowodów, pokrycie do wiersza 1046. Pełne rundy nadal 0/2. Bez aktywacji, nowych przykładów i formalnych statusów. Resolver produkcyjny, archiwa, CLI, P2, CI/PDF otwarte. Następnie pierwsza stabilizacja grupy 3, partia 1: działanie przesunięte, długość i porządek Bruhata, zanurzenia Verma.
