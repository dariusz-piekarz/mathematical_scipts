# AZ1-25 — pierwsza stabilizacja, partia 3/3 (sekcja 4) i domknięcie rundy

10.12.2026. Wejście 6c08eb3686dab212db511d1bb84da4db66d6c8be; AGENTS 618c1b2f9e100ef6d42383c81d6e18c3a866d656. Przydział AZ I, szkic AZ1-25, plan i raporty. Ponownie pobrano dokumenty §1, DK-01, pilotaż, rejestry i oba raporty stabilizacyjne. Odrębny odczyt po naprawach: w. 919–1304, blob 8e0d4ffef53e6a087cfc66c2c046a9a17f108344 bez zmian. 14 grup, 2 formalne dowody i argument niezależności map.

| Wiersze | Jednostka | R3 | S3 | Kontrola DG-01 |
|---|---|---|---|---|
| 919–940 | Sfera i mapy | PASS | PASS | Topologia sferyczna, otwarte V0,V∞, współrzędne i ich odwrotności zgodne z AZ1-01/15; zero i nieskończoność rozróżnione. |
| 941–958 | Holomorficzność i automorfizm | PASS | PASS | Ciągłość, lokalne reprezentacje i kwantyfikacja po punktach zgodne z AZ1-15; bijekcja i holomorficzna odwrotność. |
| 959–983 | Konforemność na sferze | PASS | PASS | U,W otwarte, F ciągła, otoczenie N i para map; poprawne dziedziny złożenia, osobna definicja globalna, przypadek pusty. |
| 984–1033 | Niezależność od map | PASS | PASS | N' otwarte przez ciągłość i zawiera p; obrazy leżą we wspólnych dziedzinach. Zmiany współrzędnych to identyczność lub inwersja z niezerową pochodną; pochodna złożenia w punkcie, bez wymagania holomorficzności f na N'. Zamiana ról daje równoważność. |
| 1034–1046 | Holomorficzna bijekcja | PASS | PASS | Trzy warunki równoważności i typ odwrotności. |
| 1047–1069 | 1→2→3 | PASS | PASS | Holomorficzna i różnowartościowa reprezentacja na otwartym A, x∈A; AZ1-09 daje f'(x)≠0, kryterium punktowe. Ciągłość wynika z holomorficzności sferycznej. |
| 1070–1096 | 3→1: holomorficzność F | PASS | PASS | Jawny nowy wybór p,N i map; niezależność map w każdym q∈N oraz lokalność gwarantują różniczkowalność na całym A, nie tylko w jednym punkcie; F ciągła. |
| 1097–1136 | 3→1: odwrotność | PASS | PASS | Lokalna odwrotność g0 z AZ1-09, A0 i B0 otwarte, F(N0)=W0, globalna różnowartościowość zapewnia zgodność. Trzy ciągłe czynniki i holomorficzność reprezentacji g0, W0 pokrywają sferę przez surjekcję; 2→3 stosowane do G. |
| 1137–1165 | Möbius → automorfizm | PASS | PASS | A odwracalna, homeomorfizm i holomorficzne reprezentacje także dla ∞ oraz przeciwobrazu ∞; zgodność map AZ1-04/15. |
| 1166–1188 | Normalizacja | PASS | PASS | Jedyny p z F(p)=∞; T=id dla p=∞, dla skończonego p macierz [[p,1],[1,0]] o det −1, wartości w 0 i ∞ poprawne. Nie potrzeba wymierności F. |
| 1189–1214 | H i funkcja całkowita | PASS | PASS | Złożenie holomorficzne dzięki wspólnej mapie przestrzeni pośredniej i ograniczeniu otoczeń; bijekcja i H⁻¹({∞})={∞}, stąd h:C→C całkowita. |
| 1215–1260 | Lokalna reprezentacja przy ∞ | PASS | PASS | K holomorficzna i różnowartościowa na otwartym otoczeniu zera, K(0)=0, K'(0)≠0; h(1/w) skończona i niezerowa z wyboru N. Dla |z|>1/ρ podstawienie w=1/z, h(z)/z=w/K(w), niezerowa granica. |
| 1261–1289 | Biegun i stopień 1 | PASS | PASS | AZ1-15 stosowalne do h na zewnętrznym pierścieniu, m=1, oraz do h całkowitej. γ≠0, macierz [[γ,δ],[0,1]] odwracalna. F=H∘T⁻¹, grupa z AZ1-04. |
| 1290–1304 | Konsekwencja i zakres | PASS | PASS | Grupa automorfizmów sfery i identyfikacja macierzy przez skalary rozliczona w AZ1-04; brak nieuzasadnionej klasyfikacji automorfizmów właściwych obszarów. |

Bez nowych defektów R3/S3 lub DG-01, bez zmian TeX. Sprawdzono 8/8 lokalnych i 17/17 kwalifikowanych wystąpień odsyłaczy sekcji 4 (13 różnych kwalifikowanych celów).

## Domknięcie pierwszej rundy
Trzy raporty dotyczą identycznego źródła 8e0d4ffef53e6a087cfc66c2c046a9a17f108344, rozłączne zakresy 1–504, 505–918, 919–1304, 17+10+14=41 grup, 8+5+2=15 dowodów formalnych, 4/4 sekcji, 1304/1304 wierszy. Siedem bezpośrednich zależności zgodnych z poprzednimi dowodami: AZ1-01 99a844b81bb8d224104e155350ca3988dcb67e85; AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0; AZ1-03 6a7235de1819226b60878f91af8cbda40b2aefe2; AZ1-04 059e3ade09bfe6f1c89a98e166491d271a61fd65; AZ1-09 a4d65eb2a4b36b2d7c34be313b291b8da818c559; AZ1-10 fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c; AZ1-15 3069de24d94968db4b7f016c192c1badbea7f516. Ponownie rozpoznano 36/36 lokalnych i 46/46 kwalifikowanych wystąpień (26 różnych kwalifikowanych celów). Zagnieżdżenie środowisk poprawne, 23 etykiet unikatowych i niezmienionych; wcześniejsza kontrola kolizji na niezmienionych aktywnych źródłach zachowana. Pełne archiwa, produkcyjny resolver, wykonanie testów i CI/PDF otwarte. Bez nowych przykładów, aktywacji, formalnych awansów i zmian ITER6.

Pierwsza pełna runda 1/2 zakończona. Następnie druga stabilizacja 1/3 — sekcje 1–2 (17 grup, 8 dowodów).
