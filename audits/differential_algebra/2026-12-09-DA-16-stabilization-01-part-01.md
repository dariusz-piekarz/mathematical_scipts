# DA-16 — pierwsza stabilizacja, partia 01 (sekcje 1–3)

2026-12-09. Podstawa c75bacd71286b6177d790702df7796cc7acbe219; wejściowy blob 7571701990d3a3e2d618ce563f4a0365e31d7e32. Źródło zgodne z ostatnim audytem naprawczym. Sprawdzono AGENTS, aktualny plan oraz zgodność blobów standardów, rejestrów i zależności z poprzednimi odczytami (4/4 zależności DA-01/05/12/14). Bez konfliktu właściciela. Odrębny odczyt dziewięciu grup z repair-01; sekcje 4–5 poza zakresem, zachowane bajtowo.

| Jednostka | R3 | S3 | Pierwszy odczyt i uzasadnienie |
|---|---|---|---|
| Wstęp i kontekst sekcji 1 | PASS | PASS | Czysty: m,n dodatnie, charakterystyka 0, pełna rodzina rozszerzeń, typy M_n, GL_n i A,Y przed użyciem. |
| da:def:ppv-constants | PASS | PASS | Czysty: oba zbiory stałych, dopuszczone E=K i określone C_0,C. |
| da:st:ppv-constant-field i dowód | PASS | PASS | Czysty: domknięcie na operacje, 0,1, odwrotności, komutowanie ograniczeń i przecięcie podciał. |
| da:def:ppv-parameter-closed | PASS | PASS | Czysty: F dowolne, m komutujących derywacji, r dodatnie, u,v nieujemne, ewaluacja w odpowiednim rozszerzeniu, puste rodziny. |
| Tekst po definicji domknięcia | PASS | defekt → naprawiony | Doprecyzowano kwantyfikację L i a oraz przynależność iloczynu wielomianów. |
| da:def:ppv-extension | PASS | defekt → naprawiony | Generowanie przez wszystkie pochodne i brak nowych D_0-stałych poprawne; doprecyzowano typ automorfizmu, indeks i składanie w grupie. |
| da:st:ppv-matrix-representation i dowód | PASS | PASS | Czysty: kolejność U^{-1}sigma(U), pochodna odwrotności, mnożenie macierzy, trywialne jądro, generowanie przez V i sprzężenie prawidłowe. |
| Tekst sekcji 3, topologia i grupa | defekt → naprawiony | defekt → naprawiony | Aksjomaty i usuwanie mianownika poprawne, brakowało jawnej niezależności topologii abstrakcyjnego G od U. Wykazano homeomorfizm przez sprzężenie o współczynnikach C_0 oraz podano typy. |
| da:thm:ppv-fundamental i uwaga źródłowa | PASS | PASS | Drobne dopisanie uzasadnienia E^G=K z odpowiedniości; ostrożnie nie zaliczamy jeszcze tej grupy do czystych. Porównano bezpośrednio obrazy s.122 i 141 Cassidy–Singera (tw. 3.5 i 9.5), w tym hipotezę różniczkowej domkniętości oraz normalność/surjekcję i poprawną kolejność ciał. |

Wynik: 5/9 grup czystych, 4/9 po lokalnych uzupełnieniach (4 zamiany), wymagają pierwszego czystego odczytu. Nie jest to pełna pierwsza stabilizacja. Źródło zewnętrzne: https://singer.math.ncsu.edu/papers/2New_Cassidy_Singer.pdf, tw. 3.5, 9.5. Nie dodano nowych przykładów ani nowych samodzielnych wyników; argument niezależności topologii uzupełnia istniejącą konstrukcję. Statycznie 13 etykiet zachowanych, 31 wystąpień odsyłaczy (nowe wystąpienie istniejącej etykiety da:st:ppv-matrix-representation), środowiska zbilansowane. Pełny grep archiwów, przykłady, formalne DK-01/E3/DG-01 i odbiór techniczny otwarte. Bez aktywacji rozdziału, zmian aktywnych źródeł i rejestrów, CLI/CI/PDF. Następnie odczyt czterech poprawionych grup oraz pierwsza stabilizacja sekcji 4–5.
