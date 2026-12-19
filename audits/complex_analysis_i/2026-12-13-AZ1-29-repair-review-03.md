# AZ1-29 — audyt naprawczy, partia 3: sekcja 3, część 2

13.12.2026. Przydział AZ I i gałąź az1-29-boundary-2026-12-13 bez zmian. Wznowienie z bfcac74194b4daf1a7d65fc3eacd1f2d8b89dc24; AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, odczytano aktualny plan, potwierdzono bloby standardów, inwentaryzacji i rejestrów zgodne z poprzednim odczytem. Źródło drafts/pl/complex_analysis_i/29-zachowanie-na-brzegu.tex: przed 91607c39fe09b83404488551445be48b8d27d316, po 785bf286c3c8f8f03cc9b1a6aa8910d257fde93a, commit c0fa1770aad87c5aa6d69fccc77682265bab68d9. Zakres wiersze 1284–1485 przed, 1284–1569 po (do końca lematu prime-end-basepoint wraz z odstępem). 6 jednostek, 4 dowody, tekst ciągły. 24 lokalne zamiany.

| Jednostka | R3 | S3 | Kontrola |
|---|---|---|---|
| az1:def:prime-end-impression | bez defektu | doprecyzowano | Reprezentant zerowy względem a, przecięcie domknięć, zależność od reprezentanta rozliczona w następnym lemacie. |
| az1:lem:prime-end-impression | uzupełniono uzasadnienie | poprawiono | Obie inkluzje, jawna własność skończonych przecięć, typ K_inf, zwartość części hipotetycznego rozspojenia, dodatnia odległość i otoczenia, wykluczenie punktów wnętrza. |
| az1:def:prime-end-topology | uzupełniono dobre określenie | poprawiono | Rozłączne kopie, kwantyfikatory po reprezentantach i indeksach, przekroje omijające a, zapowiedź uzasadnienia istnienia topologii. |
| az1:lem:prime-end-neighborhoods | uzupełniono uzasadnienie | poprawiono | Niezależność od reprezentanta, monotoniczność, pokrycie, przecięcia dla wnętrza i brzegu, topologia indukowana, otwartość Omega, zstępująca baza otoczeń i jawne kwantyfikatory kryterium ciągowego. |
| az1:thm:prime-end-impression-sequences | bez defektu | bez defektu | Dobór z_n z V_n w odległości <1/n od p, zstępowanie, obie implikacje kryterium zbieżności, brak wymogu jednoznaczności granicy euklidesowej. |
| az1:lem:prime-end-basepoint | uzupełniono konstrukcję | poprawiono | Typy obu przestrzeni, jawne odwzorowania Phi i H, reindeksacja ogona, niezależność od N i reprezentanta, obie inkluzje, odwrotność, równość obrazów bazowych otoczeń i ciągłość w obu kierunkach, niezmienność przecięcia domknięć. |

W odczytanym zakresie nie stwierdzono kontrprzykładu do tez. Nie dodano jednostek ani przykładów. Wszystkie 50 etykiet rozdziału zachowane i unikatowe; stos środowisk LaTeX i lokalne ref/eqref bez brakujących celów; zakresy przed i po partii bajtowo niezmienione z konstrukcji aktualizacji. Brak wystąpień atlasref w tej partii; lokalne zależności: crosscut-separation, null-chain, prime-chain-escapes, prime-end, prime-chain-equivalence oraz jednostki niniejszej partii. Odczyt ręczny API, bez checkoutu i produkcyjnego resolvera. CI/PDF nie uruchamiano. Kwerenda archiwalna i właściciel Jordana–Schoenfliesa pozostają otwarte. Nie nadawano formalnego DK-01, E3/DG-01; nie jest to czysty odczyt stabilizacyjny.

## Punkt wznowienia
Audyt naprawczy 25/44 jednostek, 19/35 dowodów. Dwie pełne sekcje i dwie partie sekcji 3. Następnie od az1:lem:prime-chain-existence: konstrukcja łańcuchów odpowiadających punktom okręgu, identyfikacja punktu okręgu i twierdzenie Carathéodory'ego, dalej pozostała część sekcji 3. Bez aktywacji, zmian ITER6 i ponawiania AZ1-01–28.
