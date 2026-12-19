# DA-09–10 — pierwsza partia napraw R3/S3

Data: 2026-12-09. Właściciel DA. Gałąź robocza da-r3-s3-09-12-repair-20261209 utworzona z ITER6 0a1eae5f04d00e3e0856b7a43900b1e55e16e906. Podstawa: [diagnostyka DA-09–12](2026-12-09-DA-09-12-R3-S3-diagnostic-01.md), AGENTS.md §4.1a i §5.1. Zachowujemy historyczne odbiory; naprawy nie są nowym pełnym audytem DG-01 ani E3.

| Rozdział | Blob przed | Blob po | Grupy z poprawkami | Zamiany |
|---|---|---|---:|---:|
| DA-09 | cd7f029141563e040410b8cc56381a50992a7047 | 667f21566dabfd624ee51c4efd8c50348378ec86 | 10 | 22 |
| DA-10 | 229900dd337ee902eab58ceb6a691c7e476d272a | 466dc9840aff151ea62399c13f0eb0fcfbf7bc71 | 8 | 19 |

## Zakres zmian i otwarte kryteria

| Zgłoszenie | Zmiana | R3 | S3 |
|---|---|---|---|
| 09-01 | K, D, q, formalna zmienna T i algebraiczne pierwiastki warunkowo po spełnieniu rekurencji | otwarte | otwarte |
| 09-02 | jawny współczynnik Laurenta przy skończonym biegunie | otwarte | otwarte |
| 09-03 | rozszerzenie PV, przestrzeń V, reprezentacja i ograniczenie algebraiczności do V | otwarte | otwarte |
| 09-04 | warunki wstępne, zakresy indeksów, wybór pierwiastka, puste operacje, egzystencjalna teza z pełną rekurencją | otwarte | otwarte |
| 09-05 | jawne dane rekurencji, typ P i zakres indeksów | otwarte | otwarte |
| 09-06 | wspólne hipotezy lematu; P_{-1} obliczane z kroku i=0, nie jest dowolną dodatkową daną; odwrotna implikacja daje pozostałe kroki i P_{-1}=0 | otwarte | otwarte |
| 09-07 | domknięcie algebraiczne K i typ pierwiastków | otwarte | otwarte |
| 09-08 | bezkwadratowa część, regularny punkt, lokalna gałąź holomorficzna i opis zarodka bez wyliczania funkcji pierwotnej | otwarte | otwarte |
| 09-09 | wykładnik zespolony; zmiana znaku w zmiennej 1/x | otwarte | otwarte |
| 09-10 | typy pierwiastków, indeksy i współczynniki w przykładach | otwarte | otwarte |
| 10-01 | zakres zmiennych i porządku, prim | otwarte | otwarte |
| 10-02 | pierścień współczynników, separant, typ B_k | otwarte | otwarte |
| 10-03 | formalna zmienna t i współczynnik wiodący | otwarte | otwarte |
| 10-04 | liczba elementów i pierścień reszty oraz mnożników | otwarte | otwarte |
| 10-05 | pierścienie przykładów i ciała punktów | otwarte | otwarte |
| 10-06 | porównanie rang, równość rang, pusty ciąg | otwarte | otwarte |
| 10-07 | kwantyfikacja f i każdej reszty r | otwarte | otwarte |
| 10-08 | lokalne pierścienie i rozszerzenie różniczkowe | otwarte | otwarte |

Status otwarte oznacza, że poprawka została zapisana, lecz nie odbył się jeszcze wymagany jeden czysty odczyt zmienionej jednostki. Szczególnej uwagi wymaga równoważność transportowa (dla i=0 warunek wyznaczonego P_{-1}=0), sformułowanie cytowanego twierdzenia o danych lokalnych oraz zakres odwrotnej implikacji. Zachować udokumentowane dowody historyczne; nie powtarzać niezmienionych dowodów i rachunków. W DA-10 sprawdzić także jawność ewaluacji w przykładach oraz dziedziczenie kontekstu przez następne jednostki.

## Kontrola statyczna

DA-09: 25/25 etykiet zachowanych, bez duplikatów, środowiska domknięte. Etykieta aa:eq:kov3-recurrence przeniesiona do twierdzenia o listach lokalnych, formuła niezmieniona; dodane odsyłacze wymagają sprawdzenia na aktualnym źródle. DA-10: 24/24 etykiet zachowanych, bez duplikatów, środowiska domknięte, multizbiór odsyłaczy niezmieniony. To nie jest pełna kontrola kompilacji ani P2/P3.

Nie zmieniano DA-11–12, manifestu, rejestrów formalnych ani ITER6. Nie zlecano dodatkowego CI. Pozostały celowane naprawy 11 grup DA-11–12, jednorazowa rewalidacja zmienionych jednostek DA-09–10, uzupełnienie pokrycia tekstu ciągłego i konstrukcji oraz odbiór techniczny i integracja. 
