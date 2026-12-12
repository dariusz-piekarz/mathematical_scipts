# Kontrola standardów matematycznych w CI

Przed akceptacją zmian uruchom `python tools/check_math_standards.py --self-test` oraz `python tools/check_math_standards.py --root .`.

- Całki oznaczone wymagają jawnego obszaru lub granic oraz właściwej zmiennej, miary lub formy. Całki nieoznaczone nie wymagają obszaru, ale wymagają zmiennej. Całki form nie wymagają dodatkowej różniczki.
- Embedding tłumaczymy jako zanurzenie. Włączenie i włożenie w innych znaczeniach pozostają dozwolone. Nie stosować globalnych zamian.
- REVIEW oznacza konieczność oceny kontekstu; ERROR oznacza potwierdzone naruszenie; PASS oznacza uzasadnione poprawne użycie. REVIEW i ERROR powodują niepowodzenie workflow.
- Po rzeczywistym sprawdzeniu kontekstu popraw błąd albo zapisz w catalog/math_standards_reviews.json obiekt indeksowany identyfikatorem z raportu, np. {"identyfikator":{"decision":"PASS","reason":"Całka nieoznaczona względem x"}}. Nie zatwierdzaj zbiorczo bez sprawdzenia. Identyfikator zależy od całej treści pliku, więc zmiana unieważnia wcześniejsze rozstrzygnięcia.
- Pierwsza wersja skanera jest heurystyczna: wykrywa standardowe polecenia całkowania bez indeksów oraz wybrane odmiany terminów. Nie gwarantuje wykrycia brakującej miary, niepoprawnych indeksów ani własnych makr. Rozbudować testy i pokrycie przed uznaniem walidatora za kompletny. Wymagany odbiór matematyczny określa AGENTS.md §5; wynik skanera go nie zastępuje.
- Osobny workflow nie ustanawia samodzielnie ochrony gałęzi. Wymagany status należy skonfigurować w ustawieniach GitHub, jeżeli dostępne.

## Pilotaż trwałych dowodów (12.12.2026)

W gałęzi zakresowej dopuszcza się równoległy, wersjonowany identyfikator `context-v1:` związany z dokładnym kontekstem, jego sąsiedztwem, ścieżką i regułą. Historyczne identyfikatory pozostają ważne na ich źródłach. Tylko rzeczywisty zgodny PASS migruje do nowego klucza; niejednoznaczny kontekst i ERROR nie są automatycznie akceptowane. Wymaga to wykonawczego odbioru przed wdrożeniem produkcyjnym. Zob. [scalanie zakresowe](CI_ZAKRESOWE_SCALANIE.md).
