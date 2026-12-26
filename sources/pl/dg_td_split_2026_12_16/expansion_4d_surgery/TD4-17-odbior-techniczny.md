# TD4-17 — izolowany odbiór techniczny

18.12.2026 • baza podglądu `9548858addfbf07cefcdc43c62e06a954b3d9af4`, źródło `b2014aa408023686a366762d3341bf56041bef65` zgodne z S3/R3. Baza zapisu `e957a1944853c28fe2f2af465396af1da13d8168`; delta AZ1-41, bez zmian źródła, zależności oraz preambuł. Zmiana katalogu dotyczy AZ I; porównano całe wpisy TOP/DG/GW/ALG i są identyczne.

- [Recepta](preview_td4_17.py) i [metryka](TD4-17-preview-receipt.json). Wszystkie 24/24 zależności zgodne blobowo. Użyto aktualnej preambuły DG, drukowego atlasref z LA i kanonicznych listingów. TD4-15/16 są przypiętymi źródłami tymczasowych celów, nie aktywnymi rozdziałami katalogu. Numer 17 ustawiono tylko dla podglądu.
- latexmk PASS, trzy przebiegi pdflatex, 38 stron A4, 470057 bajtów. Wykorzystano lokalny TeX Live z prywatną kopią formatu i mapy fontów z wcześniejszego izolowanego odbioru. Zero blokujących diagnostyk końcowych: błędy LaTeX, Overfull, brakujące znaki, nierozpoznane i zdublowane etykiety. 38/38 niepustych stron w ekstrakcji, bez dosłownych „??” lub znaków zastępczych.
- Kontrola składu wszystkich 38 stron na pięciu arkuszach pomniejszonych rastrów (85 dpi), bez dostrzeżonego ucięcia lub wyjścia poza obszar składu. Ostatnia strona zawiera krótki akapit zamykający; nie zmieniano źródła dla paginacji podglądu. To kontrola układu, nie odczyt każdego znaku w pełnej rozdzielczości.
- 57/57 etykiet w AUX, 129/129 lokalnych ref i 34/34 kwalifikowanych wystąpień (30 różnych celów, 10 wystąpień do TD4-15/16); sprawdzenie rzeczywistych etykiet w przypiętych źródłach, nie produkcyjny resolver.
- Bez zmian matematyki, bez powtarzania audytów, bez globalnego CI/PDF i bez formalnych statusów. PDF SHA256 `ced47eedd95c42837569576794bc4a57eb078ef60933a02be28b06f91cb79801`.

Uruchomienie z katalogu repozytorium i działającym TeX Live:

```bash
python sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/preview_td4_17.py --root . --out /tmp/td4-17-preview
```

TD4-15–17: lokalne odczyty i izolowane podglądy zakończone. Aktywacja wspólna po złożeniu mastera TD4, katalogu, manifestu, aliasów oraz odbiorze produkcyjnego CI/PDF i resolvera; wpisy formalne dopiero po bramkach. Następnie TD4-18 (P0) — rozpoznanie korków Akbuluta, skręceń Glucka i wymiany z brzegiem.
