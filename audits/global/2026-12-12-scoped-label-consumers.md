# Obsługa współdzielonych etykiet w czytniku i generatorze — 12.12.2026

Kontynuacja audits/global/2026-12-12-label-collisions-cli.md.
Kandydat 04de93adeadccb312ccac813b3c9a9e1409c7c07, przebieg 48966273331 PASS: 4 testy nowych przypadków, 52 parsera, 10 rejestru etykiet, 7 nawigacji migracyjnej (73/73).
- API outline i entity_detail: odczyt wszystkich wystąpień z label_occurrences, w zakresie identyfikatora obiektu/rozdziału.
- Generator: kontrola rzeczywistego właściciela, nie tylko obecności nazwy; przepisywanie odsyłaczy oddzielnie dla źródłowych modułów. Kolizja nazw w wybranych fragmentach lub z prefiksem importu powoduje jawny błąd zamiast generowania dokumentu z niewłaściwymi odsyłaczami.
- Zachowano etykiety, kanoniczne źródła, aliasy, ścisły resolver i zabezpieczenia Lean. Nie twierdzimy, że generator potrafi już automatycznie rozdzielić wszystkie kolizyjne etykiety w jednym projekcie.
Przed integracją do afa001049fe542773c6949aaebfe77514989837b potwierdzono niezmienność blobów API, generatora, parsera i rejestru etykiet; nowy plik testowy nie istniał na ITER6. Nie przenoszono izolowanego workflow. Pełny odbiór aplikacyjny aktualnego HEAD pozostaje otwarty; 73 testy nie stanowią dowodu pełnego odbioru wszystkich funkcji generatora i PDF.
