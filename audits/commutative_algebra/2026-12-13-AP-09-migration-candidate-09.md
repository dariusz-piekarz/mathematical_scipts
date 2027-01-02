# AP-09 — migracja źródłowa i uzgodnienie wejść, partia 09

Gałąź ap-09-atomic-migration-2026-12-13, baza b0fa084b89bc8ac6ce253d1a2506376da3c15915. Przydział według partii 08. AGENTS.md i wymagane standardy odczytane. Na bieżącym ITER6 względem bazy stwierdzono zmiany raportu/planu AM2 i rejestru kanonicznego AM2; nie zmieniono źródeł AP/AA/ALG. Zachować zmiany AM2 przy scalaniu, porównać rekordy rejestru przed PR.

## Źródła i zachowane dowody

AP-09 w aktywnym katalogu kandydata, blob a847a44ab9910c24b241e67ec9a9db5634cd5c11 identyczny z odebranym szkicem. 29/29 etykiet, 15 dowodów, 9 przykładów, 15/15 lokalnych ref, poprawne zagnieżdżenie środowisk. DK-01 36/36 R3, 36/36 S3 oraz 7/7 2+1 bez zmian. Nie ponawiano odczytów matematycznych. Dziewięć raportów źródłowych AP-09 skopiowano z gałęzi szkicu; oryginalne dowody zachowane.

AA-23 d8d9d14db8ab2e451cf89d474afbc89b522257fa: 19 etykiet wydzielonych, rozdział nawigacyjny do AP-09/AP-02.
AA-24 a84e221644f6ec1180f072979d9ba4f933381022: 5 etykiet wydzielonych, nawigacja AP-07/AP-09.
ALG-04 f651403adf7059bb40803f0e6dae53b39d872faf: 2 etykiety wydzielone, 87 zachowanych; 53 -> 51 dowodów, dwa lokalne ref do kwalifikowanych AP-09; zachowano przykłady geometryczne. Definicję i dwa dowody zastąpiono odsyłaczami do kanonicznych wyników.
ALG-17 afa5955de3ffc871b0740060cc713cf8ed5d3ac1: 3 etykiety wydzielone, 118 zachowanych; 70 -> 68 dowodów, dwa lokalne ref do AP-09; zachowano definicję regularnego schematu oraz ga:cor:local-krull-height i dowód (AP-16). Brak nowego materiału dowodowego.

Archiwa 4/4 dokładne bloby przed migracją (partia 08); master i katalog AP 9/9 zgodne. 29 nowych aliasów + 2 przepięcia, 31/31 rekordów dokładnie raz i 31/31 celów fizycznie dokładnie raz w AP-09. Nie zmieniano pozostałych importerów. Monolit ALG I 11/11 kanonicznych rozdziałów identycznych po odcięciu końcowych białych znaków. Manifesty AP, AA, ALG I, ALG II: pięć rekordów źródłowych przeliczono SHA256/rozmiar z faktycznie pobranych tekstów; funkcja hash zweryfikowana na wektorze abc i 4/4 archiwalnych rekordach. Uruchomienie kanonicznego --check nadal wymagane.

## Regresje i status

Zaktualizowano application/tests/test_ap_migration.py, tools/tests/test_algebraic_geometry_monolith_sync.py i cztery testy AA-39/40, wskazując rzeczywisty aktywny materiał AP-09 i zachowując możliwość testu historycznego pliku przez zmienną środowiskową. Nie uruchomiono testów wykonawczych. W szczególności nie deklarować PASS pełnego resolvera ani provenance. Globalnych importerów spoza skanu 59/59 AA/ALG/AP należy rozliczyć na pełnym kandydacie. Niezależne zatwierdzenia qualified migrations wymagane na bazie PR; nie dopisywać fikcyjnych rekordów.

Cztery rejestry: zachować historyczne dowody przy dawnych blobach, uzupełnić nowy wpis AP-09 z udokumentowanym pokryciem (M in_progress, E2 do technicznego odbioru), przestawić dotknięte wejścia macierzyste na oczekiwanie techniczne, bez awansu E3/DG-01. CI/PDF/produkcyjny resolver otwarte. Nie otwierać PR przed zgodnym kandydatem. ITER6 nie została zmieniona.
