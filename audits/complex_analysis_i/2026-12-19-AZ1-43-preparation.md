# AZ1-43 — rozpoznanie materiałowe i przygotowanie szkicu

19.12.2026. Baza odczytu `132c444ea3f2f9099055e6c43c199ce735885470`; rodzic zapisu `7680df341437d16c38e1b259e83930aca02234f6`.
Właściciel: czat AZ I, przydział wyłącznie do `drafts/pl/complex_analysis_i/43-faktoryzacja-hardyego.tex`,
planu lokalnego oraz raportów AZ1-43. Rozdział nieaktywny, bez zmian mastera, katalogu, manifestu i czterech rejestrów.
Szkic `b8c4c8b1c8fe2811bfec3a77525394aa3c3bbd1f` (928 wierszy, 39401 bajtów). 

## Kwerenda i decyzje materiałowe

- Aktualny plan 50 rozdziałów: AZ1-43 — faktoryzacja Hardy'ego (warunek Blaschkego, funkcje wewnętrzne i zewnętrzne, czynnik osobliwy, klasy Nevanlinny i Smirnowa). Nie znaleziono aktywnego ani nieaktywnego pliku AZ1-43 o docelowej nazwie.
- Celowana kwerenda indeksu repozytorium (aktywny ITER6, pliki archiwalne i raporty dostępne przez wyszukiwanie): hasła Blaschke/iloczyn Blaschkego, faktoryzacja Hardy'ego, czynnik osobliwy, Smirnow/klasa Smirnowa, funkcja zewnętrzna, Herglotz, Nevanlinna, nazwa docelowego pliku i katalog materiałów AZ I. Znaleziono właściciela skończonych iloczynów w AZ1-30 oraz materiał Hardy'ego w AZ1-42, odrębne wyniki HA-12 i AZ1-40. Nie znaleziono gotowej pełnej faktoryzacji lub archiwalnego dowodu do migracji. To kwerenda indeksu, nie pełne przeszukanie wszystkich historycznych gałęzi i plików binarnych.
- AZ1-30 pozostaje właścicielem skończonych iloczynów i klasyfikacji odwzorowań właściwych. AZ1-36 pozostaje właścicielem normalnej zbieżności iloczynów i dzielników zer, AZ1-38 wzoru Jensena, również przy zerach na okręgu. AZ1-40 posiada teorię charakterystyki meromorficznej na płaszczyźnie; nie utożsamiono jej ze zdefiniowaną tutaj klasą dyskową. AZ1-42 i HA-12 zachowują własność teorii H^p i H^2, Fatou, śladu i oszacowania maksymalnego dla funkcji. Nowa reprezentacja i granice niestyczne całek Poissona skończonych miar stanowią niezbędny most do faktoryzacji; wykorzystano lokalne oszacowanie jądra AZ1-42, Fejéra HA-03, Riesza ME-21, rozkłady ME-16/17 i RN ME-18. Bez powielania zakończonych audytów.
- Zachowano normalizację m(T)=1, nazewnictwo „granica niestyczna”, unormowanie dodatnie w zerze czynników bez zer i stabilne ID nowych etykiet. Nie przypisano twierdzenia o granicach niestycznych całek miar jedynie przypadkowi L². Zjawisko mianownika w klasie N i brak w N+ udowodnione osobno.

## Zakres szkicu

4 sekcje, 15 jednostek formalnych (w tym 3 definicje), 12 dowodów, 0 samodzielnych przykładów. Rachunki i konstrukcje w tekstach dowodów oraz tekst ciągły podlegają dalszemu odbiorowi.

| Jednostka | Treść |
|---|---|
| `az1:def:disk-nevanlinna` | Klasa Nevanlinny na dysku |
| `az1:thm:blaschke-condition` | Konieczny warunek na zera |
| `az1:thm:blaschke-product` | Unormowany iloczyn Blaschkego |
| `az1:prop:blaschke-division` | Dzielenie przez czynnik zerowy |
| `az1:thm:poisson-measure-representation` | Reprezentacja harmoniczna przez miarę |
| `az1:lem:poisson-measure-maximal` | Oszacowanie maksymalne dla miar |
| `az1:thm:poisson-measure-boundary` | Granice niestyczne całek Poissona miar |
| `az1:def:inner-outer` | Funkcje wewnętrzne i zewnętrzne |
| `az1:prop:outer-singular-properties` | Własności czynników |
| `az1:thm:disk-nevanlinna-factorization` | Kanoniczna faktoryzacja w klasie Nevanlinny |
| `az1:cor:nevanlinna-bounded-quotients` | Opis klasy Nevanlinny przez ilorazy |
| `az1:def:smirnov-class` | Klasa Smirnowa |
| `az1:thm:smirnov-characterization` | Brak osobliwego czynnika w mianowniku |
| `az1:thm:hardy-factorization` | Faktoryzacja Hardy'ego i kryterium brzegowe |
| `az1:cor:inner-characterization` | Charakterystyka funkcji wewnętrznych |
 
Rozliczenie zakresu: §1 warunek na zera, nieskończone iloczyny Blaschkego, unormowanie, permutacje i dzielenie przy zachowaniu norm; §2 reprezentacja harmoniczna przez miarę, granice niestyczne gęstości i części osobliwej z użyciem słabego oszacowania maksymalnego; §3 czynniki wewnętrzne, zewnętrzne i osobliwe, kanoniczna faktoryzacja N i opis ilorazowy; §4 N+ przez jednostajną całkowalność, warunek braku osobliwego mianownika, równoważne opisy, kryterium brzegowe H^p (także p<1 i p=∞), klasyfikacja funkcji wewnętrznych.

## Właściciele jawnych celów

- AZ1-42: `4211c95875af495a0bc03592668b238388a3c468` — `chapters/pl/complex_analysis_i/42-przestrzenie-hardyego.tex`.
- AZ1-21: `7def7627e7a79fdd258e4a1ad5fe892fb37046a1` — `chapters/pl/complex_analysis_i/21-funkcje-subharmoniczne.tex`.
- AZ1-09: `a4d65eb2a4b36b2d7c34be313b291b8da818c559` — `chapters/pl/complex_analysis_i/09-analitycznosc.tex`.
- AZ1-38: `027731538aa77ff1f88fa6b10207f5f4f4e926a8` — `chapters/pl/complex_analysis_i/38-funkcje-calkowite.tex`.
- ME-08: `f3b6b0a687891c507585dabd9738ef8acad83c7b` — `chapters/pl/measure_theory/08-twierdzenia-graniczne-dla-calki-lebesguea.tex`.
- AZ1-30: `4cd515ed574a6b4398244d5c9714148058ee8d03` — `chapters/pl/complex_analysis_i/30-odwzorowania-wlasciwe-i-wielospojnosc.tex`.
- AZ1-36: `1e646c4b27adfb1de2d23f45969f8b704c361a0d` — `chapters/pl/complex_analysis_i/36-iloczyny-holomorficzne.tex`.
- AZ1-10: `fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c` — `chapters/pl/complex_analysis_i/10-podstawowe-twierdzenia.tex`.
- ME-16: `9a5db7b53a74cc9ce4844f95cceba3ae81db3cc8` — `chapters/pl/measure_theory/16-miary-ze-znakiem-miary-zespolone-i-wariacja-calkowita.tex`.
- ME-20: `72a7b0cd58580c2b23bfeb020cca0fb2004cd96c` — `chapters/pl/measure_theory/20-miary-borelowskie-regularnosc-i-miary-radona.tex`.
- AZ1-19: `d08edb23eb4ac9f8a8e2568b3850f6473bad39bf` — `chapters/pl/complex_analysis_i/19-funkcje-harmoniczne.tex`.
- HA-03: `fd2de268aee143ba1b40c85a2b55d0b57807f1f1` — `chapters/pl/harmonic_analysis/03-jadra-fejera-i-poissona.tex`.
- ME-21: `87a497048f3ffde0bffb4898d00dfe6e92eb80be` — `chapters/pl/measure_theory/21-twierdzenie-riesza-markowa-kakutaniego.tex`.
- AZ1-20: `1393eb8b87ef2386463e5034baa3a3abf2ec9288` — `chapters/pl/complex_analysis_i/20-problem-dirichleta-na-dysku-i-polplaszczyznie.tex`.
- ME-12: `f19810777ce1c0780a1ccb53636b76199a9ffa0f` — `chapters/pl/measure_theory/12-miary-produktowe-twierdzenia-tonellego-i-fubiniego.tex`.
- ME-17: `055bac887817f29c183970646777a497e22271d9` — `chapters/pl/measure_theory/17-bezwzgledna-ciaglosc-osobliwosc-i-rozklad-lebesguea-miar.tex`.
- ME-14: `c7ece146b5628eb7211b52f8d1d39d64ebaeb1e5` — `chapters/pl/measure_theory/14-przestrzenie-lp-i-ich-podstawowe-wlasnosci.tex`.
- ME-18: `e009b08a5d480c55402cbf29d717e9c74805d26a` — `chapters/pl/measure_theory/18-twierdzenie-radona-nikodyma-i-pochodne-miar.tex`.
18 rzeczywistych właścicieli, 45 wystąpień atlasref do 39 różnych celów. Statusy AZ1 zgodne z aktualnymi odebranymi blobami. HA-03: historyczne verified/E3 na innym blobie, wykorzystane aktualne sformułowania Fejéra i aproksymacji Poissona odczytano; bez nowego awansu HA-03. ME-08/12/14/16/18/20/21: pending/E0; ME-17 pending/E2. Odczytano użyte kontrakty, nie nadano statusów właścicielom. AZ1-40 jest odrębnie otwarty formalnie, nie jest dowodową zależnością tego szkicu.

## Kontrole i granice etapu

- Lokalny parser i label_registry z przypiętej bazy, 46 rzeczywistych aktywnych źródeł AZ I i rzeczywiste źródła zewnętrzne (sprawdzenie blobów): 45/45 atlasref external_resolved do dokładnych właścicieli, 8/8 lokalnych ref, 20/20 unikatowych etykiet bez kolizji z 46 aktywnymi rozdziałami. Symulowana kanoniczna ścieżka rozdziału dla parsera, bez aktywacji; nie jest to produkcyjny resolver.
- Statyka: 329/329 klamer, 34/34 par wyświetleń, zagnieżdżenie środowisk czyste. Skaner `c5ad8265c6a759780b7f42447ea257a9c890bf1f`: self-test PASS i 0 kandydatów na izolowanym źródle po dopisaniu dwóch obszarów całkowania; nie jest to globalna bramka. Nie uruchomiono kompilacji PDF.
- Delta od bazy odczytu do rodzica obejmuje niezwiązane HA-14 (raport, źródło, dwa rejestry, plan) i nieaktywną ekspansję TD4-19, bez zmiany AZ I, 18 właścicieli ani infrastruktury. Plan AZ I i brak szkicu sprawdzono przy zapisie; nie nadpisano zmian równoległych.
- 46/50 rozdziałów aktywnych, brak aktywacji i formalnych statusów. Przygotowanie jest ukończone; nie jest audytem naprawczym, E3/DG-01 ani S3/R3.

**AZ1-43 — Następnie:** jeden audyt naprawczy całego szkicu, potem wspólny E3/DG-01 i wspólny S3/R3; bez ponawiania AZ1-42.
