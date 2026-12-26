# ALG-00–04 — kontrola odsyłaczy i zachowanie odbiorów (07.12.2026)

Porównano aktualne bloby z raportem uzgodnienia 00–10; wszystkie pięć zgodnych. ALG-01–03: zachowano udokumentowane E3/DG-01 i historyczne CI/PDF; raporty 2026-12-07-ALG-01-example-acceptance.md oraz 2026-12-07-ALG-02-03-example-acceptance.md obejmują 50 przykładów. Nie powtarzano audytów.

## Kontrola statyczna źródeł
| Rozdział | Blob | Etykiety | Zwykłe odsyłacze | atlasref | proof | przyklad |
|---|---|---:|---:|---:|---:|---:|---:|
| ALG-00 | 6922325774887d7945841f089514de65c8b215b1 | 25 | 14 | 2 | 33 | 28 |
| ALG-04 | f41dfeca18ed712e032b1c87d5374f7d71e3a789 | 107 | 86 | 9 | 70 | 48 |

Brak powtórzonych etykiet w obu źródłach. Wszystkie zwykłe odsyłacze mają cel lokalny lub w innym rozdziale ALG (ALG-04: ch:pierscienie w ALG-00, ch:rzutowa w ALG-02, ch:osobliwosci w ALG-03). Sprawdzono rzeczywiste etykiety wszystkich 11 atlasref w aktualnych źródłach: AA-09/11 (ALG-00), AA-12/16/18/24/22/23/21 i KAT-03/09 (ALG-04); 11/11 istnieje. Brak środowisk lstlisting/minted. Jest to kontrola tekstowa, nie wykonanie resolvera aplikacji ani kompilacji.

## Otwarte bramki
Próby pobrania kolekcji przebiegów dedykowanych workflow ALG-00 i ALG-04 przez API zwróciły HTTP 400 (endpoint niedostępny dla konektora). Nie potwierdzono aktualnego CI/PDF tych dwóch rozdziałów. Bez zmian TeX i bez nowych certyfikatów E3/DG-01. Rejestry formalne pozostają niezmienione; historyczne pokrycie merytoryczne pozostaje ważne w zakresie opisanym w uzgodnieniu 00–10. Globalny resolver, cykliczność i zgodność semantyczna zależności pozostają osobne.
