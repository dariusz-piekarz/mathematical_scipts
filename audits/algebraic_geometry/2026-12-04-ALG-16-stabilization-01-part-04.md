# ALG-16 — zakończenie pierwszego odczytu stabilizacyjnego (sekcje 13–14)

Data: 2026-12-04. Szkic: drafts/pl/algebraic_geometry/16-proj-wielomian-hilberta-zanurzenia-rzutowe.tex.

## Zakres
2 dowody, 1 przykład, definicja pierścienia sekcji i podsumowanie.
- Pierścienie zgodne od pewnego stopnia: kontrakcja ideałów pierwszych, pokrycie potęgami, izomorfizmy części stopnia zero lokalizacji, także dla dzielników zera.
- Pierścień sekcji: jądro mapy z pierścienia wielomianów i nasycenie; zgodność dużych stopni; skończone generowanie modułów w klasach reszt modulo e, użycie noetherowskości i skończoności kohomologii. Kanoniczność identyfikacji map przez ilorazy sekcji, niezależność od wyboru zanurzenia, odtworzenie O(1) przy użyciu dwóch kolejnych bardzo obfitych potęg. Nie jest potrzebne założenie generowania pierścienia sekcji w stopniu jeden.
- Przykład O(2) na P^1 i kontrprzykład snopa trywialnego: rachunki poprawne.
- Podsumowanie zgodne z zakresem udowodnionych twierdzeń.

## Poprawki
Commit 62f11416a4749c35b87d38b3ce154698739128df, blob 3ac259d44f42fbe94ab05ce1e0bfe186e3431fbe (poprzedni 928c34f421bf42abe2dbaf510cc4541df47d5adb).
8 lokalnych zmian: szczegóły kontrakcji, rozróżnienie mapy z A i mapy z B=A/I, nasycenie ideału (nie pierścienia), jawne uzasadnienie mapy na przecięciach oraz niezależności od wyborów, zgodność lokalnego izomorfizmu O(1), doprecyzowanie podsumowania. Bez nowych przykładów.

## Bilans pierwszego odczytu
14/14 sekcji, 34/34 dowodów, 14/14 przykładów. Łącznie 46 lokalnych zmian (8+14+16+8) w czterech partiach. Nie znaleziono błędnych twierdzeń lub wyników przykładów; uszczegółowiono argumenty i zależności. Aktualny szkic: 2635 wierszy, 73 etykiety, 43 lokalne odsyłacze (brak nierozwiązanych źródłowo), 18 kwalifikowanych wystąpień / 12 celów. Stos środowisk LaTeX zrównoważony. Kontrola celów kwalifikowanych była prowadzona w poprzednich partiach; nie zastępuje testu grafu CI.
Pierwszy odczyt zakończony, ale nie jest czysty. Stabilizacja pozostaje 0/2. Kolejny etap: pierwszy czysty odczyt aktualnego szkicu, zaczynając od sekcji 1–4, z uwzględnieniem wszystkich zmian. Bez kompilacji, integracji i formalnego nadania E3/DG-01.
