# DA-16 — sceptyczny odbiór przykładów i rozliczenie lokalne DK-01

2026-12-09. Odrębny odczyt obu przykładów po zapisaniu [pierwszej czystej stabilizacji](2026-12-09-DA-16-examples-stabilization-01.md). Aktualny blob szkicu `af819f406dc414af484c5403d0df44657dd95dc1` zgodny z pierwszym czystym odczytem. Pięć zależności zgodnych z poprzednimi raportami. Wszystkie osiem różnych celów odsyłaczy obu przykładów zlokalizowano w aktualnych źródłach. Nie powtarzano zweryfikowanych rachunków, nie otwierano odebranej teorii.

| Jednostka | R3 | S3 | Sceptyczna kontrola |
|---|---|---|---|
| da:ex:ppv-dense-constant-group | PASS | PASS | Nie zakłada się, że F jest ciałem wszystkich stałych, lecz wyłącznie stałych D_0; C jest osobno określone. Różniczkowe domknięcie stosowane do jednej derywacji i skończonych warunków, w tym c≠0; nie przyjmuje się istnienia wykładniczej funkcji analitycznej. Przejście od u do v nie zmienia generowanego ciała. Zależność algebraiczna wykluczona normą także bez normalności rozszerzenia; twierdzenie o normie obejmuje skończone rozszerzenie algebraiczne w char 0. Dowód automorfizmów wykorzystuje przestępność v, ustalanie K i komutowanie sprawdzone na generatorach. Otrzymano dokładny obraz obu grup, nie wyłącznie inkluzje. Gęstość dotyczy topologii Zariskiego na F^×, domkniętość topologii Kolchina; nie utożsamia się tych topologii. |
| da:ex:ppv-nonintegrable-scalar | PASS | PASS | Dane i hipotezy jawnie odziedziczone z pierwszego przykładu. Warunek kompatybilności dla skalarów jest konieczny; dodatni przypadek uwzględnia wszystkie pary derywacji. Rozkład b=x^k p/q uwzględnia dowolny niezerowy element F(x), w tym wielomiany i bieguny; b=0 rozliczony osobno. Argument w zerze przeprowadzony po usunięciu mianowników, nie przez ewaluację samej funkcji 1/x. Charakterystyka zero wyklucza zanik współczynnika k dla k<0. Konkluzja o grupie PPV wynika z twierdzenia o pełnej całkowalności, a trywialność sprzężenia w GL_1 uzasadnia wniosek o niezawieraniu w C^×. Nie przypisuje się temu przykładowi pełnego wyznaczenia grupy. |

Oba przykłady spełniają lokalnie wymagania odbioru 1+1. Nie stwierdzono potrzeby zmian źródła. Rachunki zachowują dowód z pierwszej stabilizacji. Porównanie z blobem teorii `802f57a78ffbad94f51fadbb774472b01feaa982`: po usunięciu dwóch nowych środowisk z separatorami tekst identyczny bajtowo. Zachowano wszystkie historyczne etykiety, tezy i dowody.

## Rozliczenie pokrycia

- Teoria: 17/17 grup 2+1, z [raportem sceptycznym](2026-12-09-DA-16-skeptical-theory-review.md).
- Przykłady: 2/2 grup 1+1 na aktualnym blobie.
- R3: 19/19 grup; S3: 19/19 grup. Lokalne merytoryczne pokrycie DK-01 obejmuje wszystkie grupy rozdziału. Formalna rejestracja i odbiór techniczny pozostają otwarte.
- Zależności DA-01/02/05/12/14: 5/5 zgodne; ich bloby i ścieżki zgodne z raportem stabilizacji teorii. Nie dodano importów.

Bez zmian TeX, aktywnej książki, manifestu, wspólnych rejestrów i formalnych E3/DG-01. Pełny grep archiwów nieukończony. Nie uruchomiono CI ani nie odebrano PDF. Następnie przygotowanie integracji z zachowaniem odbiorów; globalny routing odrębny. DA-owner zachowany.
