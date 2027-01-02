# AZ1-29 — pierwsza stabilizacja, partia 3: sekcja 3, część 2

13.12.2026. Przydział AZ I, gałąź az1-29-boundary-2026-12-13. Przypięty commit 8ad5422567767af4f18c87409fa114ef0704fee6, źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex, blob fc102c20998ce0b7408077fa4008fea15b5f1ce0. Wiersze 1284–1569, 6 jednostek, 4 dowody i tekst ciągły. Porównanie z c0fa1770aad87c5aa6d69fccc77682265bab68d9: cały zakres identyczny bajtowo z zakresem po audycie naprawczym. Odczyt AGENTS.md (763afaeca98643e8f8aed77158cfb218cd010b2c), aktualny plan, zgodne bloby standardów, inwentaryzacji i rejestrów.

| Jednostka | R3 | S3 | Wynik odczytu |
|---|---|---|---|
| az1:def:prime-end-impression | PASS | PASS | Ustalony punkt bazowy, reprezentant, przecięcie domknięć, wskazanie następnego lematu jako uzasadnienia dobrego określenia. |
| az1:lem:prime-end-impression | PASS | PASS | Obie inkluzje przecięć przez współkońcowość; niepuste zstępujące zwarte spójne zbiory, spójność przecięcia przez rozłączne otoczenia w odległości d/3 i własność skończonych przecięć; wykluczenie punktów wnętrza przez prime-chain-escapes. |
| az1:def:prime-end-topology | PASS | PASS | Suma rozłączna, jawna dziedzina przekrojów, kwantyfikacja po reprezentancie i indeksie, rodzina bazowa z uzasadnieniem w następnym lemacie. |
| az1:lem:prime-end-neighborhoods | PASS | PASS | Niezależność od reprezentanta, monotoniczność V^P, pokrycie przestrzeni, warunek przecięcia dla wnętrza i końców pierwszych przez maksimum indeksów, topologia indukowana, zstępująca baza przeliczalna i kryterium ciągowe. |
| az1:thm:prime-end-impression-sequences | PASS | PASS | Dobór z_n z V_n w odległości <1/n od p, zbieżność do P przez zstępowanie, odwrotna inkluzja przez przynależność granicy do każdego domknięcia. |
| az1:lem:prime-end-basepoint | PASS | PASS | Z dowodu prime-chain-escapes z K={b} wynika wspólna składowa a,b dla ogona, zgodność V_a i V_b. Reindeksacja, niezależność od N i reprezentanta przez zwiększanie indeksów, odwrotność po zamianie punktów bazowych. Równość obrazów bazowych otoczeń dla dowolnego Q dzięki przejściu do jego dopuszczalnego ogona, ciągłość obu odwzorowań i niezmienność przecięcia domknięć. |

Brak nowych defektów wymagających zmiany źródła; bez zmian źródła. Nie stwierdzono potrzeby powtarzania odebranych zakresów.

## Zależności i kontrola statyczna
Brak wystąpień atlasref w tej partii. Osiem wystąpień lokalnych ref do czterech celów: prime-chain-escapes, prime-end-topology, prime-end-neighborhoods, prime-chain-equivalence. Wszystkie cele istnieją; zależności wcześniejsze mają lokalny odbiór pierwszej stabilizacji na tym samym blobie. Cały rozdział: 50 etykiet unikatowych, stos środowisk bez błędów, wszystkie lokalne ref/eqref mają cele. Ręczny odczyt przez API, nie produkcyjny resolver; bez checkoutu i CI/PDF. Kwerenda właściciela twierdzenia Jordana–Schoenfliesa oraz archiwów nadal otwarta.

## Punkt wznowienia
Pierwsza stabilizacja 25/44 jednostek, 19/35 dowodów, 2/5 pełnych sekcji i dwie partie sekcji 3. Następnie sekcja 3, partia 3 (od az1:lem:prime-chain-existence do końca sekcji 3, 5 jednostek, 5 dowodów), potem sekcje 4–5. Druga stabilizacja, sceptyczny odbiór, kwerenda archiwalna, formalne DK-01, E3/DG-01, CI/PDF, aktywacja i integracja otwarte. Bez zmian ITER6 i ponawiania AZ1-01–28.
