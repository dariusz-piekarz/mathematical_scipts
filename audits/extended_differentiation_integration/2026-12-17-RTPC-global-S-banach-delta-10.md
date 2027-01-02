# RTPC-01–29 — globalny S, etap 10: uzgodnienie delt rachunku Banacha

Data 2026-12-17. Kontynuacja etapu 09 i trzech raportów skróconej procedury. Kandydat wspólnego odbioru `31bc06ba0af58100b6069c300811f760d07cd22c`, bezpośrednio ITER6, rodzic `8ea8655890aa8ef7530ed64ce1535778bce7c1ee`. Zmiana kandydata względem rodzica: wyłącznie żądanie CI `.github/ci-requests/rtpc-fsg-validation.json`. Nie ponawiać odebranej matematyki ani wcześniejszych audytów.

**Stan: delta merytoryczna rozliczona, kontrola grafu jawnego PASS, produkcyjny etap resolvera PASS; wspólny CI/PDF w toku. Globalny S i formalizacja bieżących blobów pozostają OPEN do końcowego odbioru technicznego.**

## 1. Manifest aktualnych źródeł i audytów

Porównanie wszystkich 29 aktualnych źródeł kandydata z inwentarzem: 26 identycznych blobów, dokładnie trzy zmiany. Dla każdej usunięcie tylko dodanych bloków przywraca bajtowo poprzednie źródło z `cdbf13374c6321bf202730af6a600a0521c0f1a1`. Zatem wcześniejsze jednostki zachowują świadectwa; nie przypisujemy jeszcze formalnego odbioru całych nowych blobów.

| Rozdział | Poprzedni blob | Aktualny blob | Raport delty (w tym jeden E3/DG-01 i jeden S3/R3) |
|---|---|---|---|
| RTPC-17 | `cf2ca95e6d4e7575c1790cf2e3ad6514a60ad5b1` | `e78c43fb1c46aacd57ba375ad313c6cede70b12d` | `2026-12-17-RTPC-17-hadamard-short-review.md` |
| RTPC-18 | `f5d619226eaf83139d5eae9de725d6500c5d79a3` | `c28b026d144ce6ca6f1f743a5b2dcc3542120d10` | `2026-12-17-RTPC-18-superposition-global-inverse-short-review.md` |
| RTPC-28 | `3d30a3f4e98962fb85c78245c078327b4952cc22` | `0cf4c9ebc61415d5a1f3188176ac41c0e212da02` | `2026-12-17-RTPC-28-banach-parameter-short-review.md` |

Wszystkie cztery uzgodnione rozszerzenia etapu 09 mają materiał i lokalne audyty: pochodne Hadamarda, operator superpozycji w C(K;E) i funkcjonały całkowe, globalna odwracalność Hadamarda–Lévy’ego, różniczkowanie całki Bochnera względem parametru Banacha. Warianty L^p operatorów superpozycji, pełny KKT i rozbudowana teoria wariacyjna pozostają poza uzgodnionym minimalnym zakresem; nie rozpoczynać nowych tematów w oczekiwaniu na CI.

## 2. Delta grafu zależności

711 różnych etykiet w 29 aktywnych rozdziałach (wcześniej 692); 19 nowych (8+8+3), żadnej utraconej, żadnej kolizji. W delcie 52 wystąpienia zwykłych odsyłaczy (32 w obrębie rozdziału, 20 między rozdziałami) i 4 nowe atlasref; wszystkie cele istnieją. 31 zwykłych odsyłaczy poza RTPC w całym skrypcie jest wcześniejszych, nie powstały w tej delcie; produkcyjny resolver obejmuje także je. Poniżej graf jawny zwykłych odsyłaczy RTPC po usunięciu z aktualnego multizbioru dokładnie nowych wystąpień:

| Relacja | Wcześniejsze wystąpienia | Nowe wystąpienia |
|---|---:|---:|
| RTPC-18 → RTPC-17 | 13 | 4 |
| RTPC-28 → RTPC-17 | 1 | 3 |
| RTPC-28 → RTPC-18 | 0 | 6 |
| RTPC-28 → RTPC-22 | 17 | 7 |

Dla każdej strzałki sprawdzono osiągalność w kierunku odwrotnym przed i po delcie: brak. Jedyna nowa para rozdziałów (28→18) nie zamyka cyklu. Nie oznacza to acykliczności całego historycznego grafu. Zależność RTPC-28 od RTPC-18 w raporcie delty z wcześniejszego etapu była związana ze starym blobem; nowe sekcje 18 zachowują dokładnie uprzednią treść wszystkich wykorzystanych jednostek.

Cztery odsyłacze między skryptami i przypięte wejścia (odczytane na kandydacie, zgodne z raportami; wszystkie etykiety odnalezione):
- GT-07::thm:topog-heine-borel oraz GT-07::thm:topog-zwartosc-trwalosc — `chapters/pl/general_topology/07-zwartosc.tex`, `68938a73015cb1857de29369f0d6939d0420fb18`.
- AM2-01::ma2:thm:finite — `chapters/pl/mathematical_analysis_ii/01-przestrzenie-unormowane-i-banacha.tex`, `d59f49a4be995e49ad0414898c1f0ba57d5d4f52`.
- AM2-21::ma2:cor:inverse-global-injective — `chapters/pl/mathematical_analysis_ii/21-twierdzenie-o-funkcji-odwrotnej.tex`, `38c7b24dd3b7413e9695e5b2d7e5f8d6095b93e4`.
- RTPC-22 (zależność wewnętrzna) — `5ce6320cc7a77d961ce59fbb95db85068c971e4a`, zgodny z raportem 28.

GT-07 i AM2-01 nie mają atlasref do RTPC. AM2-21 odsyła do wcześniejszych lokalnych twierdzeń RTPC-18 (inverse15, inverse-ck15) i przykładu inverse-hilbert15. Nowy odsyłacz RTPC-18 do AM2-21 ma charakter rozróżnienia zakresu poprzedniego wyniku (zakładano różnowartościowość), nie wykorzystuje w dowodzie wyniku zależnego od nowego twierdzenia. Zachowano istniejącą relację rozdziałów; nie powstał nowy cykl zależności dowodowej.

## 3. Odbiór techniczny i rozliczenia

Resolver produkcyjny: automatyczny przebieg `50116877402`, job `154529021987`, na commicie `77cdc8b8c566d4639eeb01c47afe1e8416c4c633` (trzy końcowe bloby już obecne). Etap resolvera: 810 dokumentów, 19833 etykiet, 29429 odsyłaczy (25110 resolved, 4153 external, 163 alias, 3 included), 0 nierozwiązanych, 0 niejednoznacznych, 0 kolizji wewnątrz skryptu. Dalsza kontrola terminologii map zgłosiła 4 wystąpienia w dwóch kopiach źródła dotyczącego Donaldsona w DG:
- `sources/pl/dg_td_split_2026_12_16/raw/4D/R34-34-donaldson.tex`: 181, 224;
- `sources/pl/differential_geometry_review_2026_12_16/tex/rozdzialy/34-donaldson.tex`: 181, 224.
Odrębny globalny skan presnopu `50116877556`: 5 wystąpień w `sources/pl/dg_td_split_2026_12_16/expansion_4d_surgery/TD4-15-chirurgie-torusow.tex`. Do właściciela DG/TD; całym przebiegom nie przypisujemy PASS. Według §2.2 AGENTS są to obce zakresy; zachowujemy PASS rzeczywistej kontroli resolvera dla uzgodnionych wejść RTPC i nie uruchamiamy ponownie wyłącznie z powodu niezwiązanej delty.

Regresje na końcowym commicie treści: `50116883344` migracje, `50116877406` notacja matematyczna, `50116877418` AF-14, `50116877480` AF-15, `50116877493` AF-15A, `50116877502` AF-15B, `50116877886` routing — PASS. Stary zintegrowany przebieg `50063757827` PASS jedynie dla wcześniejszego stanu z RTPC-17, nie jest dowodem PDF końcowego materiału 18/28.

Uruchomiono jeden istniejący wspólny workflow przez jawne żądanie, commit kandydata powyżej, [przebieg 50123285869](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50123285869). Scope PASS, walidacja żądania i checkout PASS, test kontraktu cache AM2, regresje AF, notacji RTPC i migracji TM PASS, krok Compile RTPC PASS. Job walidacji `154551214401` nadal in_progress (przy sprawdzeniu instalacja natywnego LaTeX dla AM2). To istniejący workflow siedmiu powiązanych książek, nie nowa globalna kompilacja; nie uruchamiać go drugi raz. Końcowa bramka PDF, artefakt i weryfikacja dokumentu jeszcze nie potwierdzone.

## 4. Domknięcie

Odebrać wyłącznie rozpoczęty run i jego artefakt PDF, porównać wejścia przed formalizacją czterech rejestrów (nie nadpisywać cudzych równoległych wpisów), zachować historię trzech starych blobów. Następnie zamknąć globalny S na podstawie etapów 01–10 i potwierdzonych delt; ewentualne rzeczywiste blokery zapisać osobno. Bez nowych kompilacji, ponownego audytu matematyki, E3/DG-01, S3/R3 ani ponownego resolvera z powodu obcych zmian. Raport nie jest formalnym odbiorem PDF ani nadaniem statusów na aktualne bloby.

### Dodatkowe rozliczenie wejść rejestrów (bez powtórnego audytu)

Wszystkie 21 różnych dotychczasowych ścieżek zewnętrznych w dependency_blobs RTPC-17/18/28 sprawdzone na przypiętym kandydacie: 21/21 zgodnych z poprzednimi blobami (w tym aktualna ścieżka DG-13, AM2-01 i AM2-21). Nowe GT-07 sprawdzono w §2. Wewnątrz RTPC stwierdzono 8 wpisów historycznych różnych od bieżących blobów tych trzech rozdziałów: 17→22, 18→17, 28→17/21/22/24/25/03. 17→22 to odsyłacz do całego rozdziału; 18/28→17 zachowują odbiory dzięki bajtowo identycznej starej treści RTPC-17. Dla pozostałych porównano dokładne źródła z kandydata odbioru RTPC-28 `bcce7ab204cdafe28892dc04f3d1541f8e164b55` z obecnymi źródłami; 5/5 historycznych SHA odpowiada dependency_blobs. Uzgodnienie na poziomie faktycznie użytych wyników:

- 28→03: `rtpc:thm:ac-lebesgue` zachowuje tezę i hipotezy; rozszerzono dowód (ciągłość miary z dołu i skończoność miar) oraz doprecyzowano kontekst. Dwa wywołania w RTPC-28 skalaryzują funkcję AC, nie wymagają nowego założenia.
- 28→21: `thm:ftc-lcs15a`, `thm:riemann-existence15a`, `thm:parametric-integral15a` zachowane; `thm:riemann-functorial15a` uogólniono z funkcji ciągłych i całkowalnych na całkowalne Riemanna. Użycie dla funkcji ciągłej w 28 pozostaje poprawne.
- 17/28→22: zmiany wyłącznie wprowadzenie do rozdziału oraz uogólnienie zgodności Riemanna i Bochnera na odpowiedni zakres mierzalności; 9 konkretnych celów użytych przez 28 (definicja Bochnera, twierdzenie o istnieniu, kryterium, mierzalność silna/normowa, wariacja, L^p i jego zupełność, tw. Pettisa) nie są zmienionymi jednostkami. Odesłanie 17 do całego rozdziału pozostaje adekwatne.
- 28→24/25: tylko odrębne wstawki o implikacjach całkowalności Riemanna; zachowane definicje Dunforda i Pettisa oraz dwa kontrprzykłady.
- Nowa 28→18 i nowe cele GT-07 już uzgodnione w §2. Przy formalizacji trzech rozdziałów można odświeżyć wyłącznie rozliczone wejścia.

Wpływ na pozostałe rozdziały: 18 wystąpień jawnych zwykłych odsyłaczy prowadzi z RTPC-02/19/20/21/29 do RTPC-17/18/28 (6 par rozdziałów). Wszystkie odnoszą się do zachowanych wcześniejszych etykiet. Spośród 8 historycznych wpisów zależności wskazujących 17/18/28, 7 mają dokładnie przedrozszerzeniowe bloby; ósmy (20→18) ma jeszcze starszy blob `37b9ebbc44dd238251197da39f16e716646c870a`, odczytany na `45a3d265551fcae6d1843aa4e3de07ec82d55ec9`. Blok od `\\label{thm:taylor15}` do następnej etykiety, zawierający tezę i cały dowód Taylora, identyczny bajtowo (4553 znaki) ze źródłem kandydata. Nie otwierać ponownie odbioru pięciu konsumentów ani przypisywać im nowego odbioru PDF; dowód zgodności interfejsów nie jest nowym audytem rozdziałów.

Stan run 50123285869 przy tym odczycie: RTPC compile PASS, instalacja oraz generowanie natywnego formatu TeX i identyfikacja cache AM2 PASS; przywracanie cache pominięte, trwa właściwa kompilacja AM2. Nie uruchomiono dodatkowego CI. Wszystkie cztery rejestry ponownie odczytano z ITER6, SHAs zgodne z poprzednim odczytem; nie dokonano nieuprawnionego awansu przed odbiorem PDF.
