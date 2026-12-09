# DA — globalny audyt spójności, partia 01 (09.12.2026)

DA-owner. Rewizja odczytu 5112b66e138e842e6f45a5f8a916f241e36acdc6. AGENTS.md 601eb2ded9c7e0ab844e288344be7981eaf09d8a, standard DG-01 9dd68d40cbea4105bd1e4686c3b3a039d30d6d82. Odczyt katalogu, rejestrów M/E, kanonicznego, inwentaryzacji, planu, wszystkich 17 źródeł DA, entrypointu 89a49d3116b8ab82b2248e773e0eb1782cd5e223 i manifestu a7d40fa668ea7c09d9ac2b57eed93ef5f64c6db3. Zgodność 17/17 aktualnych blobów z M/E/CI/inwentaryzacją; kolejność 17 inputów identyczna z katalogiem, manifest obejmuje 17 rozdziałów. Pełnego przeliczenia SHA-256 manifestu i wykonawczego walidatora nie uruchamiano; wcześniejsze CI 48411906940 PASS na zgodnych wejściach.

## Etykiety i jawny graf odsyłaczy

Leksykalny skan treści po odcięciu komentarzy (polecenia label, ref, eqref, autoref, cref, Cref, atlasref, pageref, nameref, vref): 364 deklaracje/364 różne etykiety, 493 wystąpienia odsyłaczy, 458 wewnętrznych i 35 zewnętrznych (33 różne cele). Zero nieistniejących celów wewnętrznych, zero odsyłaczy do późniejszych rozdziałów i zero odsyłaczy do później zadeklarowanych etykiet w tym samym rozdziale. Graf między rozdziałami skierowany ściśle wstecz; acykliczny w tej projekcji. Krawędzie (liczba wystąpień):
- 2→1:3; 3→1:11; 4→3:8,1:4; 5→1:7,4:5,2:5; 6→3:1,5:6,4:5; 7→6:5,5:3; 8→7:7,6:2,1:3,5:3; 9→7:4,8:4,5:3,6:2; 10→2:5; 11→10:6,2:3; 12→2:3,11:7; 13→1:1,2:2,10:9,12:3; 14→1:1,10:2,2:1,13:1; 15→1:1,5:6; 16→5:7,14:3,12:2,1:3,2:2; 17→5:5,1:5,2:2.

## Cele zewnętrzne

Wszystkie 33 różne cele istnieją w odczytanych źródłach; sprawdzono 14 plików: AA-09/11/12/18, TG-01/02/04, KAT-19/20/21/22, ALG-04/19/20. Trzy nieprefiksowane historyczne etykiety aa:wn:charzero-separable, aa:tw:primitive-element, aa:tw:trace-norm-embeddings mają właścicieli TG-01, TG-04, TG-04 (import galois_theory bez prefiksu); AA- prefiks zgodny z importem abstract_algebra. Potwierdzono AA-12 lokalizację i nasycenie; AA-09 definicja ideału generowanego obejmuje dowolny zbiór, również pusty, zgodnie z DA-02. Cele KAT-19/21/22 dotyczą odpowiednio struktury tensorowej/symetrii, dualności/sztywności i abelowości. Dwa cele AA-18 i 11 celów ALG-04/19/20 w atlasref mają istniejące etykiety w wskazanych plikach. ALG-19/20 należą do dalszego tomu; nie utożsamiać istnienia źródła z aktywnym routingiem. Brak bezpośrednich odsyłaczy zwrotnych do DA w 14 badanych plikach (skan poleceń ref/eqref/atlasref z prefiksami DA-/DA:/da:). Nie przesądza to o cyklach pośrednich, niejawnych zależnościach ani semantycznym dopasowaniu wszystkich hipotez. Resolver produkcyjny, pełny grep archiwów i globalny graf logiczny otwarte.

## Defekty terminologiczne

DG-01 zakazuje słowa „tensorowanie” i odmian. Pięć wystąpień:
- DA-15 w.207–208: „Dokładność tensorowania wynika z dokładności tensorowania przestrzeni nad ciałem”; zastąpić opisem dokładności funktora iloczynu tensorowego.
- DA-15 w.317: „bo tensorowanie ciałem jest dokładne”; zastąpić dokładnością rozszerzenia skalarów nad ciałem.
- DA-17 w.1074 i 1076: „Po tensorowaniu z F”, „tensorowania przestrzeni liniowych”; zastąpić odpowiednio zmianą bazy do F i dokładnością funktora iloczynu tensorowego.
DA-15 w.436 „półliniowe względem sigma” jest poprawnym terminem dla działania półliniowego automorfizmu ciała (nie formy półtoraliniowej). Etykieta cat:def:dual-object nie jest naruszeniem terminologicznym. Pozostałe skany terminologii mają charakter heurystyczny; nie zastępują globalnej bramki CI.

W tej partii nie zmieniano TeX, nie powtarzano E3/DG-01/R3/S3 ani CI. Następnie pięć celowanych korekt terminologicznych w dwóch źródłach z porównaniem treści matematycznej i zachowaniem odbiorów, uzgodnienie aktualnych blobów, dalszy audyt semantycznych zależności oraz techniczny odbiór po zmianach. Brak wykonawczego checkoutu; nie deklaruje się pełnego globalnego PASS.
