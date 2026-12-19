# AZ I — centralna formalizacja, partia 14: AZ1-12

13.12.2026. Head wejściowy de93900073e44fbae151cf8bb9739bbce1273ff1. AGENTS.md i standardy aktualne. Bez ponawiania dowodów, bez zmian TeX.

Historyczny blob 82335b419a849c91613bae086a7d007a291f69df: 19/19 dowodów, 21/21 etykietowanych jednostek R3/S3, pełny tekst 6 sekcji, 2+1: 2026-12-09-AZ1-12-stabilization-01/02.md oraz skeptical-01.md. Dopisek o różniczkowalności rzeczywistej: fcdb36c531cff9b19793f86fc86d839301d75253, 2026-12-10-AZ1-12-13-local-repair-01.md i AZ1-12-note-stabilization-01/02, note-skeptical-01; 2+1 PASS dla samego dopisku, AZ1-02 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0. Usunięcie dopisku z tego bloba przywraca historyczny tekst po normalizacji białych znaków, włącznie z końcowym akapitem. 0314ce1b83e8da637d03b5a1a3e156e997270e6b: funkcja charakterystyczna i jawna miara w dwóch całkach Fubiniego, równoważne zapisy; 2026-12-12-AZ1-negative-green-convention-review-01.md. Aktualny d4158fe476e07f3252fc37b62875fd9324c8b03c: wyłącznie wiersz tytułu, 2026-12-12-AZ1-12-title-terminology.md. Porównano rzeczywiste bloby wszystkich czterech wersji. 19 dowodów, 22 etykiety (1 rozdziałowa), 33 odsyłacze kwalifikowane, 32 różne cele, 19 lokalnych według testu; brak odrębnych przykładów. E3 0/0 w zakresie pełnego odczytu, DK-01 21/21 jednostek etykietowanych i osobno nieetykietowany dopisek 2+1.

## Bezpośrednie zależności

Porównano historyczny commit sceptycznego odczytu 5b5e4fa7a667648c0621d6b80aff6adfa0aca68b i bieżący head, rzeczywistych właścicieli wszystkich celów z test_complex_analysis_i_ch12.py; 15/16 źródeł identycznych. 
- chapters/pl/complex_analysis_i/02-rozniczkowalnosc-zespolona.tex: 8d1392addfd1cf0d1d09bc99e1d18166f2df25e0 (identyczny)
- chapters/pl/complex_analysis_i/08-wzor-calkowy-cauchyego.tex: 364977f823fb630b0b4527625b960e003c1d8ba8 (identyczny)
- chapters/pl/complex_analysis_i/07-indeks-i-globalne-twierdzenie-cauchyego.tex: 0d5943891f4f73a96bde6b81d0f84c0c32684ed4 (identyczny)
- chapters/pl/distribution_theory/02-funkcje-testowe-i-scisle-granice-induktywne.tex: 22df660b717037c6abeff910cf2d5fd72971acc2 (identyczny)
- chapters/pl/distribution_theory/03-przestrzen-dystrybucji-i-topologie.tex: 332c62d9eccd6b590c69242f6033b953fbb997bd (identyczny)
- chapters/pl/distribution_theory/05-pochodne-dystrybucyjne-i-transpozycja-operatorow.tex: c6c6a4acd43aa160438236599faceab0bbe95bad (identyczny)
- chapters/pl/distribution_theory/21-rozwiazania-fundamentalne.tex: 5d39bbe3529280fb82e31d8d0b96ff75170074bc (identyczny)
- chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex: f3b6b0a687891c507585dabd9738ef8acad83c7b (identyczny)
- chapters/pl/distribution_theory/07-splot-dystrybucji-i-regularyzacja.tex: 3a7c49fb086bc2ff9da2e3e8923991fc1e294087 (identyczny)
- chapters/pl/measure_theory/04-miara-lebesguea-na-przestrzeni-euklidesowej.tex: 5909ede35bd1d0a5aede12c5c994003fd69d88a2 (identyczny)
- chapters/pl/distribution_theory/01-przestrzenie-funkcji-gladkich-i-schwartza.tex: 4ffef9134b31be75daf4d26c07d4baf70ab90448 (identyczny)
- chapters/pl/partial_differential_equations/07-dystrybucje-i-slabe-pochodne.tex: dfd8c662d38147ae1a02d655aafdb2d69e24dc22 (identyczny)
- chapters/pl/mathematical_analysis_ii/38-formy-rozniczkowe-i-calkowanie-form.tex: 9294eb78afe97338994874919da06fb23887e21f → 4bd914b69646540025f615a7a507445972eec063
- chapters/pl/extended_differentiation_integration/03-bv-ac-acg.tex: 8e17a40b15e2d5a461a8f089388c51553dfbc8e2 (identyczny)
- chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex: f19810777ce1c0780a1ccb53636b76199a9ffa0f (identyczny)
- chapters/pl/general_topology/11-zupelnosc-i-twierdzenie-bairea.tex: 5bffe8d4529bf64113ad4cd085daeffa6535ccdc (identyczny)

AM2-38: ma2:def:differential-form zachowuje przestrzeń styczną i przyporządkowanie formy oraz regularność w parametryzacjach, doprecyzowano typy r, ell, k, wartości form stopnia 0 i przypadek r>k. AZ1-12 używa tego pojęcia dla otwartego U w R², r=1, klasy C∞; zespolenie jawnie zdefiniowane lokalnie jako alfa+i beta. Hipotezy i wykorzystany sens nie zmieniły się. Bez ponawiania dowodów. Wszystkie inne kontrakty identyczne; nowy cel rozkładu Wirtingera w AZ1-02 na identycznym blobie.

## Odbiór techniczny i rejestry

Zachowano wcześniejszy techniczny odbiór centralny na zgodnych wejściach b0b99a64c40cd41cc90dc8f4ac26c44bd5c030c4: CI 49098318086, terminologia/resolver 49098318087, PDF 364 strony, artefakt 16645256999. Nie uruchomiono ponownie. Atomowy zapis M/E, kanoniczne wpisy linked bez zmian. Po zapisie E3/DK-01 28/28, DG-01 27/28, R/CI/PDF 28/28. Otwarte: AZ1-03 brakujący ślad odbioru 11 dowodów, globalna spójność S, archiwa/importery, manifest, końcowe bramki PR #30. Nie zmieniano ITER6.
