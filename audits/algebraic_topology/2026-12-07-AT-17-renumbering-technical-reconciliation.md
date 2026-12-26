# AT-17 — odbiór techniczny migracji i uzgodnienie dowodów historycznych

Stan źródła: 7a6c03c19f1485df0d26797194e0df2232786dc5; globalne CI na 3a7d5c4de577a191d1e7d975a8c27482854993d4.

- Globalne CI 47923312919 PASS: 219 testów AT, 7 testów audytora zależności, 675 etykiet, 796 odsyłaczy, 0 błędów, 0 identycznych akapitów między rozdziałami. Pełny PDF 490 stron, artefakt 16105894189. Nie przeprowadzono wizualnego odbioru stron.
- CI migracji 47923312902 PASS; struktura kolejnej integracji 47923466708 PASS, PDF tego przebiegu niepotwierdzony w chwili zapisu.
- Dwa ostrzeżenia „dual” w AT-08 (linie 696, 1528) pochodzą wyłącznie z historycznej etykiety thm:field-hom-dual w argumentach ref. Poprawiono maskowanie identyfikatorów w audytorze, bez zmian TeX; ponowne CI otwarte.
- Potwierdzono wszystkie trzy zewnętrzne odsyłacze lokalne AT-17: thm:whitehead w AT-06, thm:HA-rep-v8 i thm:stable-eta-v8 w AT-16. Cztery kwalifikowane cele w KAT-35 i KAT-39 istnieją, a te dwa rozdziały nie zawierają bezpośrednich kwalifikowanych odsyłaczy z powrotem do AT. To kontrola jawnych krawędzi, nie pełny audyt cykliczności dowodów.
- Porównano treść trzech poprzednio audytowanych blobów z aktualnymi źródłami:
  - AT-18: adaa2c41ff42e048463350bdeb640555a23fc2ce → d3a30d018e779224186f6dcbd3ea7877a084ebd4. Zastąpienie historycznego href kwalifikowanym odsyłaczem DG-03::thm:tensor-hom; etykieta celu potwierdzona; bez zmiany dowodu.
  - AT-21: e016077bd05dd0b518e139947eb1bf41fc0b2e54 → 11d471bfdf8d426fb89f08277344c366181d8448. Wyłącznie dwa widoczne numery AT-18→19 oraz AT-20→21.
  - AT-28: 15298d86fdf559ffdc4be7a585cbbbab858287d7 → c7ded51b8376d1f26b5d405ecc21dd497eb07dd0. Wyłącznie widoczny numer AT-25→26.
- Przeniesiono znaczniki równoważności technicznej do E3 i DG-01; historyczne dowody audytowe pozostają niezmienione. AT-13 i AT-17: CI potwierdzone, formalny odbiór nadal otwarty do wizualnego odbioru PDF.
- Nie utworzono dodatkowego manifestu AT: aktywna kolejność należy do catalog/books.json, a inwentaryzacja i rejestry zawierają 32 rozdziały. Plan migracyjny zaktualizowany.

Pozostaje: wizualny odbiór PDF, końcowe CI po zmianie audytora, kontrola głównej gałęzi przed bezpiecznym fast-forward. Globalna weryfikacja niejawnych zależności dowodowych pozostaje odrębnym etapem. Nie powtarzano matematycznych audytów E3 ani DG-01.
