# AP-12 — inwentaryzacja i nieaktywny szkic, partia 01

Baza 82ab757063140911a445c9f2aa823bd2c9193356 (kandydat PR #39, nie jest jeszcze scalony). AP-owner, wyłącznie nieaktywny szkic. Blob c7d7e545a854a7a9dc6ff0e9b4f3b178c4aefb39. 5 sekcji, 7 etykiet, 5 dowodów, 0 nowych przykładów.

## Źródła i decyzje
- DA-19 c3e85218031137391ea4d146570e58e951f454d8, dwa dowody z sekcji 5 przeniesione znakowo (poza etykietami), zachować ich odbiory na źródłowym blobie; kontekst i właściciel do uzgodnienia z DA przed aktywacją. Nie usuwać ani nie edytować DA-19.
- AA-12 nawigacyjne 15080c3effc114752de7fa6c1ca6731122accef1; właściciel lokalizacji i nasycenia AP-02 8e3db6109456cea2e30f50360be24672cff09d8e.
- AA-16 a814f9d6e56f33f7d7f580702c134fde3919cf07 vs historyczny c0ccd6903a604d28fa98c2e536dae5643c2561ef: w sekcji modułów wolnych i prezentacji dwa dowody bez zmian, uzupełnienia definicji R3/S3; tylko odsyłacz, nie migrować AA-16.
- AP-05 51bad8d07f7e4f166b579dc60ff226485972984e, AP-11 ea461bc46df2ee3918db1955a1c3111c77b18405; zachować istniejące dowody.
- Nowy zakres: definicja syzygii, skończone generowanie, syzygie bazy Gröbnera przez pary i przeniesienie na układ generatorów; 3 nowe dowody, wymagają R3/S3 i 2+1. Sprawdzić również nieformalne oznaczenia, przypadki zerowe, obliczalność i zależności. Nie dodano przykładów. Przeniesienie pełnych wyników DA do AP oraz zastąpienie dowodów odsyłaczami wymaga uzgodnienia przydziału i stabilnych aliasów; obecnie tylko szkic.

Nie zmieniono PR #39, mastera, katalogu, manifestu, rejestrów ani aktywnych źródeł. CI/PDF/resolver i formalne odbiory AP-12 otwarte. Następnie audyt naprawczy, po nim 2+1 wyłącznie nowych dowodów; aktywacja po integracji AP-11 i uzgodnieniu DA.
