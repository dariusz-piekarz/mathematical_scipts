# Globalny audyt spójności — inwentaryzacja 1 (04.12.2026)

Migawka: d798c3aa1b2bd1f09ea53898aca805ca6ff0b5a9. Katalog i drzewo Git odczytano na tym samym commicie; drzewo rozdziałów nie było obcięte.

## Potwierdzone

- catalog/books.json: 34 tomy, 704 rozdziały, 4 suplementy.
- Zbiór 708 aktywnych plików TeX jest równy zbiorowi ścieżek rozdziałów i suplementów z katalogu. Brak duplikatów, brak osieroconych modułów, brak brakujących plików.
- Wszystkie 34 pliki główne istnieją. Dodatkowe 27 plików głównych to arkusz ćwiczeń CAT oraz 26 osobnych wejść rozdziałowych TO; nie klasyfikowano ich jako zbędnych.
- Sześć modułów kanonicznych topic_registry.json: ścieżki źródłowe zaczynające się od chapters/pl/ istnieją, także odwołania do katalogów.

## Rozbieżności względem historycznej inwentaryzacji

global_library_inventory.json jest migawką historyczną aktualizowaną częściowo. Zawiera 29 tomów i 608 wpisów rozdziałowych. Względem katalogu: 115 aktualnych rozdziałów nie ma wpisu, 19 starych ścieżek nie należy już do aktywnego katalogu, 243 wspólne ścieżki mają inny blob. Brak pięciu tomów: harmonic_analysis, operator_theory, extended_differentiation_integration, fractional_calculus, function_space_geometry. Nie jest to dowód błędu matematycznego ani utraty materiału; nie wolno przenosić statusów audytu między blobami bez weryfikacji. Zachować historyczne dowody, wydzielić aktualną inwentaryzację lub zaktualizować ją z jawnym rozróżnieniem blobów historycznych i bieżących.

## Kolejne kontrole (otwarte)

1. Porównać kolejność input w każdym pliku głównym z katalogiem; sprawdzić importy zewnętrznych etykiet i kolejność kompilacji.
2. Uzgodnić mapy migracji DT/HA, AF/OP/FSG/RTPC, ME/GMT, AA/TG, LOG/TM i AM1/AM2 z aktywnym katalogiem.
3. Zbudować mapę etykiet i odsyłaczy (ref, eqref, atlasref, xr-hyper); sprawdzić brakujące oraz błędnie przypisane cele, także wielokrotne deklaracje.
4. Przeczytać ręczne odsyłacze do numerów rozdziałów i tomów; sprawdzić nie tylko istnienie numeru, ale zgodność tematu. Szczególny priorytet ostatnim migracjom i uzupełnieniom AM1.
5. Zweryfikować kolejność pojęć, duplikaty definicji, zgodność notacji i powiązania nowych fragmentów. Nie powtarzać pełnych audytów matematycznych bez konkretnego powodu.
6. Rejestry DG-01/E3, indeks Atlasu i manifesty: sprawdzić względem rzeczywistych blobów, nie nadawać automatycznych odbiorów.

Lokalny klon niedostępny z powodu DNS. Nie uruchomiono lokalnych testów, globalnego skanu treści, kompilacji ani kontroli PDF. Nie zmieniano TeX i nie przyznawano DG-01/E3. Ten raport nie oznacza zakończenia globalnego audytu.
