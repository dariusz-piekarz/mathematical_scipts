# AZ1-35 — formalny odbiór zakresowy (15.12.2026)

- PR #69, head 1a8d252d0102c1e5159e830d0774f8fbcb1d9981; rzeczywiście sprawdzony merge tree 7f3e960c6e67f443b12109be040afa33ec90b7ae, baza 1d28b6427297a1279ed1b89c8594980303e1e87c. Aktywny blob 77600e9a5edabf27eb4a0bfd8ee4fd0dfa71ad0c. Raporty stabilization-01–10 i skeptical-01–05 oraz activation-01: 25/25 jednostek, 22/22 dowodów, 5/5 sekcji (2+1); R3/S3 25/25. Bez ponawiania matematyki.
- 49536936634 PASS, AZ1-01–35, shared-listings, trzy kompilacje, stabilne AUX/TOC; manifest/migracje 49536936672 PASS.
- 49536936616 PASS; Scoped PR: books=1, full=False, terminology blockers=0; 27 wystąpień atlasref (23 cele, w tym TOP-11), 32 lokalne odsyłacze, 26 etykiet; regresja resolvera zakresowego PASS.
- 502 strony; artefakt 16876129972; SHA256 7c90cda351a6e4ef4ca08f0715d5519809b0b5488b7bf4c0868afbd99f5afd5f. Oględziny 15/15 nowych stron w montażu (PDF 488–502, druk 481–495); brak widocznych dużych usterek składu, log bez overfull i niezdefiniowanych odsyłaczy.
- E3 formalnie przyjęte w zakresie 0/0 samodzielnych przykładów; rachunki w dowodach objęte 2+1. DG-01 formalnie przyjęte na wskazanym blobie; globalne S pozostaje otwarte. Wszystkie 6/6 workflow PR success, w tym niezwiązany workflow RTPC/FSG (nie uruchamiano ponownie).
- Kwerenda właścicieli według preintegration-01 (16/16 AF, 26/26 GT, AM2-12, dwa szkice, 10/10 historycznych nieaktywnych blobów AF i aktualne archive/drafts); brak potwierdzonego odpowiednika obu lematów lokalnych. Resolver zakresowy potwierdza jednoznaczne cele i brak kolizji etykiet w sprawdzanych dokumentach. Oba lematy pozostają w AZ1-35. Pełny skan wszystkich wersji historii Git nie został wykonany; nie przypisuje się mu PASS.
- Aktualna przypięta baza 5243c25be2b55b49fd9e123013a3604ee6432946: względem faktycznie testowanej bazy wyłącznie dwa nowe raporty RTPC, bez zmian źródeł, zależności, routingu i rejestrów. Porównanie czterech rejestrów po odjęciu wpisu AZ1-35 (i liczby rozdziałów w inwentaryzacji) potwierdziło identyczność strukturalną z przypiętą bazą. Uzgodniono zachowanie raportów RTPC i wszystkich wpisów AT. Nie zmieniano źródeł matematycznych ani uruchamiano ponownie CI/PDF.
- Zapisane bloby 14 rzeczywistych rozdziałów zależnych na testowanym drzewie (nie jest to pełny graf niejawny):

  - `chapters/pl/mathematical_analysis_ii/12-teoria-aproksymacji.tex`: `4c045857c6b12f5ae86d896cf9a75e273532003b`
  - `chapters/pl/distribution_theory/07-splot-dystrybucji-i-regularyzacja.tex`: `3a7c49fb086bc2ff9da2e3e8923991fc1e294087`
  - `chapters/pl/general_topology/05-aksjomaty-oddzielania.tex`: `462acd8f3e1e350478d921429118ec19ac7f4ca8`
  - `chapters/pl/general_topology/08-spojnosc.tex`: `51b5cd2adf19a0345510bd14d5c0ac318cef3ae1`
  - `chapters/pl/algebraic_topology/11-przeciecia-dualnosc-i-klasy-charakterystyczne.tex`: `86ce39eb155ae126f3da4c4a03d806e0618a2f0a`
  - `chapters/pl/complex_analysis_i/11-granice-funkcji-holomorficznych.tex`: `d65646d3192f9a5a5396e7f7d8767c84af357ffe`
  - `chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex`: `0d5943891f4f73a96bde6b81d0f84c0c32684ed4`
  - `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex`: `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c`
  - `chapters/pl/complex_analysis_i/06-lokalne-twierdzenie-cauchyego.tex`: `eab47f367439aabfbadbf3b7351e2b7886b2ed31`
  - `chapters/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex`: `364977f823fb630b0b4527625b960e003c1d8ba8`
  - `chapters/pl/complex_analysis_i/12-operator-d-bar-w-jednej-zmiennej.tex`: `d4158fe476e07f3252fc37b62875fd9324c8b03c`
  - `chapters/pl/complex_analysis_i/01-geometria-plaszczyzny-zespolonej.tex`: `99a844b81bb8d224104e155350ca3988dcb67e85`
  - `chapters/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex`: `c4fbe001ea89eec48886ba550432cfc00455de99`
  - `chapters/pl/complex_analysis_i/28-twierdzenie-riemanna-o-odwzorowaniu.tex`: `cc4de72fad9ec9defb980e93293668c87c721271`
