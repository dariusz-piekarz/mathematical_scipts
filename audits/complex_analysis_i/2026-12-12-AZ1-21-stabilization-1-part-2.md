# AZ1-21 — stabilizacja 1, partia 2

Odczyt 840ecf56cf3a47cffaa5fc5cceb0cc08a95682d6, blob c3803d38dd8f4657fd5ebff3f067b90ef99c4c40. Pojedyncza rewalidacja dziesięciu korekt z partii 1: PASS lokalnie (typ laplasjanu, topologia porządkowa, ogólna dziedzina średniej, przesłanka brzegowa, typ w, ograniczenie w, promienie, dane i rozwiązanie Dirichleta, normalizacja Fatou). Sekcje 1–2 niezmienione w tym zapisie; 10/10 dowodów po pierwszym odczycie i lokalnej rewalidacji. Kontrola styków: porównanie i średnie używane w sekcji 3.

| Jednostka sekcji 3–4 | R3 | S3 | Wynik |
|---|---|---|---|
| Monotoniczność średnich okręgowych | PASS | poprawiono | jawne r,R, dominacja na brzegu, ograniczenie h_n do otwartego dysku |
| Średnie po dyskach | PASS | PASS lokalnie | bezwzględna całkowalność, części dodatnia i ujemna, Tonelli, monotoniczność, granice |
| Definicja regularyzacji i przeskalowanie | PASS | poprawiono | nośnik, odległość przed użyciem, zakres ustalonego jądra i parametrów |
| Gładkość i zachowanie SH | PASS | poprawiono | typ dystrybucji i odsyłacz do PDE-07, konwencja ważenia -∞ przez zero, Fubini poprawny |
| Monotoniczność regularyzacji | PASS | poprawiono | dopuszczalny zakres s, waga, granica -∞ |
| Zbieżność lokalna L¹ | PASS | PASS lokalnie | zgodność jądra, dziedziny i p=1 z PDE-07 |
| Kryterium C² | PASS | poprawiono | typ gradientu, macierzy, reszty przed użyciem; jednostajny Taylor |
| Definicja laplasjanu dystrybucyjnego i zgodność klasyczna | poprawiono | poprawiono | kwantyfikacja testu, konstrukcja nieujemnego testu z jądra w otoczeniu ujemności |
| Nieujemny laplasjan SH | PASS | poprawiono | ustalone jądro, reprezentant do całek, nośnik pochodnej testu |
| Regularyzacja klasy z nieujemnym laplasjanem | PASS | poprawiono | pusty zbiór, parametr i iterowany splot przed użyciem |
| Istnienie i jednoznaczność reprezentanta | PASS | PASS lokalnie | malejąca granica na dyskach, Fatou, zgodność p.w., jednoznaczność przez średnie, brak koła logicznego |

Grupy korekt (19): S3-01 parameters; R3-02 boundary; S3-03 restriction; S3-04 support; S3-05 distance before use; S3-06 duplicate distance; S3-07 context; S3-08 distribution type; S3-09 weighted extended values; S3-10 radius; S3-11 Taylor symbols; S3-12 remainder type; S3-13 test quantifier; R3-14 test existence; S3-15 representative and kernel; R3-16 support of derivative; S3-17 epsilon; S3-18 iterated notation before use; S3-19 redundant text. 3/9 dowodów sekcji 3–4 bez lokalnych zmian, sześć wymaga odczytu zmienionych jednostek i styków wspólnej definicji. Łącznie 19/22 odczytanych dowodów, 13/22 bez otwartych lokalnych poprawek w obrębie odczytanych dowodów; nie jest to formalne zatwierdzenie całego rozdziału. Zależności: PDE-07 dfd8c662d38147ae1a02d655aafdb2d69e24dc22; PDE-14 52e83d128c67c3d18228f7ffaff226cb6e81b941; ME-08 f3b6b0a687891c507585dabd9738ef8acad83c7b; ME-12 f19810777ce1c0780a1ccb53636b76199a9ffa0f; ME-13 29a2ddd208d01b7a28d6fb8083b9cc0426d092c4; AZ1-19 d08edb23eb4ac9f8a8e2568b3850f6473bad39bf; AZ1-20 1393eb8b87ef2386463e5034baa3a3abf2ec9288. Etykiety zachowane. Sekcje 1–2 i 5 identyczne. Odczyt ręczny, bez uruchomienia produkcyjnego resolvera, CLI pilotażu lub CI/PDF. Archiwa i formalne rejestry otwarte.
