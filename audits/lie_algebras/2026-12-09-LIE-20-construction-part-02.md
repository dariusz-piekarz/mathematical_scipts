# LIE-20 — konstrukcja, partia 02 (09.12.2026)

Właściciel LIE-owner. Szkic drafts/pl/lie_algebras/20-rozszerzenia-whitehead-levi.tex, commit 5009c2544b21bcb5c5fd712bf6c1ebb85d307280, blob d536908c71b045d2bc089805eff8f8207c559c06. Ukończono sekcję 3; sekcje 1–2 niezmienione (poza aktualizacją komentarza nagłówkowego).

## Nowe jednostki
- lie:lem:casimir-two-cocycle: dla dowolnego ciała, skończenie wymiarowej algebry z symetryczną niezdegenerowaną niezmienniczą formą, dowolnego modułu i 2-kocyklu; b(x)=sum u_i·omega(v_i,x), d¹b=C_B omega. Rozpisano znaki CE, rozdzielono składniki i zastosowano tożsamość tensorową z LIE-11.
- lie:thm:whitehead-two: H²(g,M)=0 nad dowolnym ciałem char. 0 przy skończonych wymiarach i półprostocie g. Przypadek trywialny: Killing, derywacja D, wewnętrzność i znak kobrzegu. Nietrywialny nieprzywiedlny: komutujące ideały, Killing na jądrze reprezentacji, wierna forma śladu na dopełnieniu, c dim M=dim dopełnienia; Casimir odwracalny dla tej konkretnej formy. Następnie twierdzenie Weyla i zejście z domknięcia algebraicznego przez układ liniowy nad K. Przypadki zerowe jawne.
- lie:cor:whitehead-one-descent: rozszerzenie zastosowalności pierwszego lematu Whiteheada na dowolne ciało char. 0, bez powtarzania dowodu z LIE-11; potrzebne do sprzężoności.

R3/S3 uwzględniono podczas pisania, nie wykonano odrębnego odbioru. Nie dodano przykładów. Kontrola statyczna przed zapisem: 3 sekcje, 9 dowodów, 14 unikalnych etykiet, 30/30 różnych celów ref/eqref znalezionych, zbilansowane środowiska; odczyt po zapisie potwierdził blob. Zależności: LIE-02 185d0df723aa0fea74bfe9782bbe824f105e7e2c, LIE-03 62c47b460862349d6fae32fa07697839883cb791, LIE-11 3a92b587b657eb784db0c6d2c47bf63244fa4994, szkic LIE-19 cd88310719b98fd2386f6784a38ce08e8b934d7b. Wszystkie zgodne z przeglądem materiałowym. Bez P2, globalnego resolvera, CI/PDF, formalnych awansów i aktywacji; pełny skan historii Git pozostaje otwarty.

Następnie sekcja 4: rozkład Leviego z indukcją po wymiarze, abelowym ideałem i rozszczepieniem na mocy H²=0; potem sprzężoność. Integracja LIE-18–19 niezależna.
