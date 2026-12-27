# HA-01–25 — odbiór techniczny i naprawa składu (2026-12-27)

Baza niezaliczonego workflow: `feea3e90919b0a152a5d599b93a5128dd00e4a2a`, [run 52113885461](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/52113885461). Zaliczone: scope, walidacja żądania, aktywny katalog i inwarianty odsyłaczy, kompilacje FA, DT i HA, utworzenie PDF i TOC. Końcowa bramka logu FAIL na pięciu wystąpieniach Overfull hbox (log końcowy, nie ostrzeżenia pierwszego przebiegu). Artefakt diagnostyczny 17978096226. Bez oglądu PDF, nie nadano PASS. Poprawiono tylko typografię pięciu istniejących fragmentów; przypięta baza zapisu `aaf3ff366fc3e3defe00c56c2b042d45156573cd`; równoległe zmiany DG/TD4 pozostawione nienaruszone.

| Rozdział | Ostrzeżenie końcowego logu | Zmiana | Stary → nowy blob |
|---|---|---|---|
| HA-06 | 4.77776 pt, w. 643 | Dwa wzory opisujące dziedzinę i działanie generatora A — aligned, dwa wiersze. | `ef6e61bf4675a8ebfe18e37388ed8f814aa0f25d` → `bbf5a459047018d16ed422a1d871984ce2bd197a` |
| HA-09 | 14.95338 pt, w. 223–235 | Funkcja podcałkowa w uzasadnieniu Tonellego przeniesiona do osobnego wzoru. | `071b2dfc846354d1cd5675363f63e7813e63cf0f` → `fff780993558613dce769d7f9b29185aacebe4da` |
| HA-11 | 24.32439 pt, w. 344–361 | Granica obciętych całek przeniesiona do osobnego wzoru. | `0bb65bfe5fe722a4588ebf8624c9c26df8bd7f5a` → `86b3c0a29b8787dbb01a3c7b1964701d1861b348` |
| HA-18 | 17.18562 pt, w. 728 | Równość po podstawieniu w=1/v i oszacowanie ogona — aligned. | `1c8207cc9a1089b2665bde6e3e60bb2934c64084` → `be5b1986407d7dbaf7aa46ee32d317c8bb385059` |
| HA-20 | 23.09009 pt, w. 685–692 | Definicja całkowa transformaty Fouriera przeniesiona do osobnego wzoru. | `f423edc06ac094a4ca56131885f96f527031658c` → `c59eff6d647a345ea9bc634ddd694dd928c3b592` |

**Jednorazowa rewalidacja:** w każdym zmienionym fragmencie identyczna treść matematyczna, dziedziny, wykładniki, granice całek, znaki równości i nierówności, kwantyfikatory oraz zastosowania; zmiana wyłącznie display/aligned i złamania wierszy. R3/S3 oraz lokalne E3/DG-01 PASS dla delty równoważności. Nie dodano twierdzenia, przykładu ani etykiety, nie powtórzono rachunków historycznych. Po zmianach uruchomiono istniejący walidator DT/HA: active_pass, 994 etykiety; skaner standardów na zmaterializowanym zakresie 0 nierozstrzygniętych/5; cztery pobrane preambuły zgodne. Nie osłabiono żadnej bramki CI.

## Uzgodnienie rejestrów

Po pierwszym raporcie udało się pobrać trzy kompletne rejestry przez odczyt partiami, potwierdzając oryginalne SHA Git: M `8faacbf4a4504cdec3c93f470adac3ca02d08960`, E `3b4658c07f227ef6e70d084d58f3e30963933cf6`, kanoniczny `8fd77b7c12b5fdd73f16db61d05c064f42294b80`. Rozliczono lokalne mapy HA-02, 03, 04, 06, 11, 25 po poprzednim raporcie spójności i naprawie odsyłacza, następnie 16 wpisów M i 16 E dotkniętych równoważnymi zmianami składu, zachowując poprzednie rekordy w historii. W kanonicznym rejestrze 25/25 O mają aktualny dowód **wyłącznie integralności źródłowej**, nie pełnego resolvera. Zachowano dawne formalne E3/DG-01, historyczne CI/PDF i statusy innych skryptów bez zmian. Nie oznaczono niezaliczonego przebiegu jako PASS.

Następnie: pojedyncze żądanie ponownego odbioru `harmonic-analysis-book` dla tego kandydata, sprawdzenie końcowego logu i PDF, centralny zakresowy resolver/indeks. Bez ponawiania merytorycznych audytów.
