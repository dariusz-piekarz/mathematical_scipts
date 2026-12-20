# AZ1-43 — odbiór techniczny i formalizacja (20.12.2026)

Kandydat techniczny: `ad676e21d352ab392974f91b793eff880cfbad0d`. Rodzic zapisu rejestrów: `ca3b0187dce6762dbf6dc95bc484311e3e10df8b`. Aktywny rozdział `chapters/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex`, blob `53b676f0db93df56b9e1a286131d7201f0709a43`; zachowano dowody przygotowania, naprawczego, E3/DG-01 i S3/R3 z raportu 2026-12-20-AZ1-43-activation.md. Bez ponawiania matematyki.

## Odbiór techniczny

- 50605944038 PASS (job 156151359213): 39 zestawów, 90/90 testów PASS, listingi, trzy przebiegi LaTeX i stabilne AUX/TOC; zakresowe manifest/migracje 50605943826 PASS; routing 3/3 PASS.
- 50605943805 (job 156151161808), 814 dokumentów, 19912 etykiet, 0 nierozwiązanych, 0 niejednoznacznych i 0 kolizji wewnątrz skryptu; 4296 external_resolved, 163 alias_resolved, 3 included_resolved, 25282 resolved. Globalny workflow FAIL przez 4 wystąpienia terminologii w archiwalnym DG/TD; odbiór wyłącznie referencji AZ I.
- 624 strony fizyczne; AZ1-43 drukowane 569–579 (fizyczne 578–588), oględziny 11/11 oraz strony sąsiednie. Artefakt 17357293815, SHA256 PDF bc7532bf8a74a198ae7edd1652b00e73fa669b1659f702dc8716b6eb2359fcce. Bez overfull, brakujących znaków, nieokreślonych lub wielokrotnych odsyłaczy; AUX/TOC stabilne. Krótka strona końcowa AZ1-42 (568) nadal ma dwa wiersze zapowiedzi; bez utraty treści; uwaga składu do wspólnego odbioru końcowego AZ I.
- ZIP artefaktu SHA256 `8efaa58ac610e8cd861a98d551960b26f26a50991c6d2c9539bf2eea01aef426` zgodny z metadanymi. AUX/TOC pass 2 i 3 identyczne; pozycje AUX 42–47 potwierdzone. Obejrzano render wszystkich stron 569–579 oraz 568 i 580. Kontrola geometrii: wszystkie fragmenty tekstu w obszarze strony, 0 znaków zastępczych. Nie oglądano całych 624 stron; wcześniejszych odbiorów nie ponawiano.
- Scope PDF 17358335384: wyłącznie complex_analysis_i, zamknięcie 47 rozdziałów i master, brak nieklasyfikowanych ścieżek, reference_required=true. Brak dodatkowego CI/PDF.
- Globalne usterki odrębne: HA/DT (50605943788), manifesty AG (50605943959), AL/TS (50605943837), AA (50605943983), 3 kandydaty REVIEW w HA-02 i HA-09 (50605943736), 4 wystąpienia „karcie” w dwóch archiwalnych plikach Donaldsona. Workflow pełnej aplikacji 50605943878 jeszcze w toku w chwili odczytu. Nie nadano globalnego PASS; w tym odbiorze nie modyfikowano niezwiązanych skryptów ani aplikacji. Globalne S nadal otwarte.
- Uzgodnienie delty kandydata z rodzicem: 2 commity: HA-15 (źródło, plan, raport i dwa rejestry) oraz odrębna nieaktywna ekspansja TD4-19 (plan, szkic i audyt). Brak zmian AZ I, rzeczywistych osiemnastu właścicieli, mastera, manifestu i narzędzi wykonawczych. Pełne aktualne zmienione rejestry odczytano ponownie i zachowano zmiany HA; rekordy AZ I bez zmian od kandydata.

## Formalizacja

- E3: 1/1 istniejąca konstrukcja kontrprzykładowa w §4, 0 samodzielnych środowisk; bezpośrednio sprawdzono konstrukcję i tekst ciągły. DG-01: 15/15 jednostek, 12/12 dowodów, tekst ciągły 4/4 sekcji, formalnie verified; DK-01 R3 i S3 po 15/15. Zachowano oryginalne odczyty i świadectwa.
- Cztery rejestry: tylko rekord AZ1-43; R/CI/PDF pass, M/E linked, S unknown do końcowego globalnego S. Nie promowano właścicieli ME lub HA. 18/18 aktualnych właścicieli:
  - `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex`: `4211c95875af495a0bc03592668b238388a3c468`
  - `chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex`: `7def7627e7a79fdd258e4a1ad5fe892fb37046a1`
  - `chapters/pl/complex_analysis_i/09-analitycznosc.tex`: `a4d65eb2a4b36b2d7c34be313b291b8da818c559`
  - `chapters/pl/complex_analysis_i/38-funkcje-calkowite.tex`: `027731538aa77ff1f88fa6b10207f5f4f4e926a8`
  - `chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex`: `f3b6b0a687891c507585dabd9738ef8acad83c7b`
  - `chapters/pl/complex_analysis_i/30-odwzorowania-wlasciwe-i-wielospojnosc.tex`: `4cd515ed574a6b4398244d5c9714148058ee8d03`
  - `chapters/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex`: `1e646c4b27adfb1de2d23f45969f8b704c361a0d`
  - `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex`: `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c`
  - `chapters/pl/measure_theory/16-miary-ze-znakiem-miary-zespolone-i-wariacja-calkowita.tex`: `9a5db7b53a74cc9ce4844f95cceba3ae81db3cc8`
  - `chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex`: `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c`
  - `chapters/pl/complex_analysis_i/19-funkcje-harmoniczne.tex`: `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf`
  - `chapters/pl/harmonic_analysis/03-jadra-fejera-i-poissona.tex`: `fd2de268aee143ba1b40c85a2b55d0b57807f1f1`
  - `chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex`: `87a497048f3ffde0bffb4898d00dfe6e92eb80be`
  - `chapters/pl/complex_analysis_i/20-problem-dirichleta-na-dysku-i-polplaszczyznie.tex`: `1393eb8b87ef2386463e5034baa3a3abf2ec9288`
  - `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex`: `f19810777ce1c0780a1ccb53636b76199a9ffa0f`
  - `chapters/pl/measure_theory/17-bezwzgledna-ciaglosc-osobliwosc-i-rozklad-lebesguea-miar.tex`: `055bac887817f29c183970646777a497e22271d9`
  - `chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex`: `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5`
  - `chapters/pl/measure_theory/18-twierdzenie-radona-nikodyma-i-pochodne-miar.tex`: `e009b08a5d480c55402cbf29d717e9c74805d26a`
- Wycofanie nieaktywnego szkicu `262b06aeb16f7a7ec212ffa0b54981eaceec78ac` po formalnym odbiorze; zachowany w historii. Regresja 3/3 PASS na izolowanym zestawie z usuniętą kopią. Aktywny blob i wejścia kompilacji niezmienione; bez ponownego CI/PDF.
- AZ1-40: osobna otwarta formalizacja i wcześniejsze oględziny. Aktywny zakres nadal 47/50.

**AZ1-44 — Następnie:** rozpoznanie materiału o przestrzeniach Bergmana i jądrach, ewaluacji, jądrach Bergmana/Szegő, wzorach transformacji i rzutach, właścicielach AZ1-41/42/43, AF, HA i ME. Bez ponawiania AZ1-43.
