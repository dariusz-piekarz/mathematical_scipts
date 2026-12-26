# Korekta terminologii weak-star — zakres między skryptami (14.12.2026)

Decyzja użytkownika: „*-słabej albo słabej z gwiazdką”, korekta w skryptach teorii miary i całkowania, AF, OP, RRC. Globalny standard f1448d8d66d9e4bb8511d48093ee5c5e1aeee5e3; RTPC-26 poprawiony wcześniej (01dd2a3a3f8cd5e104a64f9768619ef60157352c). AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c. Przypięta baza 56a1835229ce026abbf1a6c33a0eeeb6943a2bbb; sprawdzono bloby wszystkich zmienianych plików. Wyłącznie terminologia, bez matematyki, bez zmiany statusów audytów.

Kontrola plików z aktualnego katalogu (włącznie z dokumentem głównym i zadeklarowanymi suplementami): AF 17, OP 29, ME 26, GMT 10, RTPC 30, RRC 34, FSG 3, rachunek ułamkowy 6. Łącznie 155 plików. Dodatkowo odczyt 14 plików testów, bez trafień badanych form. W GMT i rachunku ułamkowym brak trafień. Historyczne raporty i kopie archiwalne poza zakresem. Zmiany kontekstowe: gwiazdkow- w znaczeniu weak-star i dawny zapis słab*-*; dozwolone formy słaba z gwiazdką, *-słaba, *-słabo.

| Plik | Blob przed zmianą | Korekty |
|---|---|---:|
| chapters/pl/functional_analysis/08-pary-dualne-i-topologie-slabe.tex | a3687572d42483b0e41aa927eada135631e29bf7 | 7 |
| chapters/pl/functional_analysis/09-banach-alaoglu-krein-milman-i-topologia-mackeya.tex | d9c3b3e3044908f4b2e860025fb440e036929673 | 20 |
| chapters/pl/functional_analysis/26-geometria-przestrzeni-banacha-refleksywnosc-i-zwartosc-slaba.tex | fc0bf7b8bb0ef7dbb70a41fa44e70e0701399636 | 16 |
| chapters/pl/operator_theory/13-ciagly-rachunek-funkcyjny-i-przemienne-cstar-algebry.tex | cdf88b56535c03b14db20fa66ee345f38bc08111 | 7 |
| chapters/pl/measure_theory/15-dualnosc-wypuklosc-i-slaba-zbieznosc-w-przestrzeniach-lp.tex | 386a9569e6145d20dbc13b25a9f7e0e4e4fbbf14 | 3 |
| chapters/pl/measure_theory/22-zbieznosc-miar-twierdzenie-portmanteau-i-zwartosc-prochorowa.tex | cc46a9d4b50bf67e0ebc5fe7581157a88255287f | 9 |
| chapters/pl/measure_theory/supplements/indeks_definicji_i_twierdzen.tex | a2c23e5575a0c940caeb88db46715bd676db84e0 | 2 |
| chapters/pl/extended_differentiation_integration/17-pochodne-gateaux-i-frecheta-w-przestrzeniach-banacha-i-hilberta.tex | 72208e8feab3dc4efc91b63307376c4ea37b93b6 | 9 |
| chapters/pl/extended_differentiation_integration/24-dunford.tex | 7201e4ca5cf8dcc6a5eb490ae9d1f1e7dca43a49 | 2 |
| chapters/pl/extended_differentiation_integration/27-miary-i-porownanie-calek.tex | 26038f358a3986106ad07d8e01cd93aa7a4ea137 | 12 |
| chapters/pl/extended_differentiation_integration/28-rozniczkowanie-calek-wektorowych.tex | 7351fa41030ff6a9127a39e46ec4a71e4b13a62b | 15 |
| chapters/pl/function_space_geometry/04-funkcjonaly-wypukle-i-podstawy-rachunku-wariacyjnego.tex | c5e35c3b37605a7eb8867629b222ecd0e278f408 | 4 |
| chapters/pl/partial_differential_equations/28-rownania-naviera-stokesa.tex | d5853c142c69c26cd5e91e8a3591514d7a514008 | 1 |

Razem 13 plików, 107 korekt. We wszystkich zmienionych plikach sprawdzono zgodność sekwencji etykiet, odsyłaczy i środowisk LaTeX oraz brak badanych dawnych form. Nie zmieniano testów. Jeden zbiorczy commit zamiast wielu pushy. Nie uruchamiano ręcznie wspólnego CI/PDF; automatyczne bramki i odbiór centralny pozostają obowiązkowe. Zachować wcześniej wykonane odbiory merytoryczne, rozliczyć nowe bloby przy integracji i odczycie lokalnym. Następnie RTPC-26 sekcja 3, bez ponawiania matematyki sekcji 1–2.
