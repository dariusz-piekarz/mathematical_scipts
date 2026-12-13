# RTPC-17 — przejęcie AM2-15/16, partia 2 (13.12.2026)

Przydział RTPC-17-AM2-reuse-part2-2026-12-13, sekcje 5–6, kontynuacja preflight ec712e71. Baza af6f548b68bafcca4621c3b9f2281ddb4f87392e, blob wejściowy f98fbccbc812ac9f9d5fabb7f098404762c9ebb6; AM2-15 50ec063f8b7734a15a1aba5a0fb1a6d9ce8e82ac, AM2-16 8616b2a5f08b3069255c4002af7d06c8ef7041bf. RTPC-01, AM2 i inne rozdziały bez zmian. Partia 1 technicznie odebrana według raportu preflight.

Partia 2: AM2 odsyła do własnych dowodów RTPC reguły łańcuchowej, dwuliniowej i definicji C1. Nie kopiowano zwrotnych odsyłaczy; zachowano odrębną jednostkę liniowości z operatorem T i odrębne historyczne etykiety, rozszerzono na przestrzenie unormowane. Łańcuchowa: szczegółowy fragment dowodu AM2 z typami reszt, k=0, BA; dwuliniowa: sformułowanie AM2 z normą maksimum i C≥0, zachowany pełny dowód RTPC; C1: definicja AM2 bez odsyłacza zwrotnego; FTC: jawne a,b∈R, warunki jednostronne i F Banacha, zachowany samodzielny dowód; przyrost: E unormowana, F Banacha, całkowa nierówność AM2 i dotychczasowe oszacowanie przez M, prefiksy (R). Brak nowej jednostki teoretycznej lub przykładu. Nie deklaruje się identyczności całych bloków ani automatycznego dziedziczenia PASS.

Kontrola statyczna: na przypiętej bazie odczyt 29/29 rozdziałów w trzech paczkach (01–10, 11–20, 21–29), 0 deklaracji pięciu nowych etykiet; cel sec:integral-vector15b w RTPC-22, blob 94417400b0fcad227a04be0c1ed4be4e743748a7. 44/44 etykiet zachowanych, 49/49 różnych w RTPC-17, osiem dotychczasowych zwykłych odsyłaczy zachowanych i rozwiązywalnych w RTPC, liczby i parowanie środowisk niezmienione. Test kontraktu etykiet i hipotez dostosowany bez usuwania globalnej kontroli. Nowy CI/PDF/resolver i odczyt delty R3/S3 otwarte; brak awansu formalnego E3/DG-01. Inwentarz aktualizowany na nowy blob. Nie ponawiać odebranej matematyki AM2.

Rozbudowa: propozycje z preflight pozostają do odrębnej decyzji; brak rozszerzenia programu w tym commicie.

Następnie: odbiór delty i drugiej partii; porównanie pozostałych oszacowań AM2-16 i ciągłej pochodnej Gâteaux.

## Odczyt po zapisie
Na blobie a7c1b7208fb889630ce955c5c68b418c3d6163cb wykryto rozbieżność S3: sformułowanie reguły dwuliniowej używa p, zachowany dowód używał x. Ujednolicono p w całym dowodzie, jawnie wskazano punkt pochodnej pary. Poprawiono interpunkcję przy pochodnych jednostronnych. Nie zmieniano rachunku ani etykiet. Odbiór lokalny poprawionego fragmentu oraz CI/PDF na nowych wejściach pozostają otwarte. Poprzednie przebiegi nie dowodzą odbioru nowego bloba.
