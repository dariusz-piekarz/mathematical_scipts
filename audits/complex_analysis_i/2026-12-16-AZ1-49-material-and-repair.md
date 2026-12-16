# AZ1-49 — przygotowanie i jeden audyt naprawczy

16.12.2026. Przydział właściciela AZ I do drafts/pl/complex_analysis_i/49-funkcje-eliptyczne.tex, planu i lokalnych raportów. Zakres użytkownika 38,39,47–50 (40–46 wyłączone). Gałąź robocza po AZ1-48 (rodzic e9110e3a274c1afb47500fad17c6732484d56f3e); nie jest aktywacją. Migawka ITER6 b403f9a878a322ae306304c9f08bfca6ed770d44. Odczytane AGENTS i aktualne plany, DG-01, E3, DK-01, CI, standard terminologiczny, rejestry.

## Pokrycie
AM1-35 zachowuje K,E oraz rzeczywiste sn,cn,dn i konwencję modułu k. HA-06 zachowuje rzeczywistą tożsamość theta Gaussa bez powtarzania Poissona. ALG-03,09,19 odczytano celowanie (lokalna geometria, przygotowanie Weierstrassa, krzywe eliptyczne i odmiany abelowe); nie zastępują analitycznej konstrukcji wp, pierwiastków i Jacobiego. Wyszukiwanie kodu gałęzi domyślnej nie zwróciło trafień; pełna historyczna kwerenda archiwów niepotwierdzona. Nie jest to dowód nieistnienia historycznego odpowiednika.
Zakres: kraty i bilans; wp, równanie, półokresy, ciało; theta; krata prostokątna, pierwiastki, Jacobi. 4 sekcje, 13 jednostek, 11 dowodów, 0 nowych samodzielnych przykładów. Najmniejsza krata okresów poszczególnych funkcji Jacobiego i dodatkowe wzory addycyjne nie są orzekane; wyznaczono wspólną kratę 2Λ.

## Naprawczy
Wejście 4ab8065b158b0ce18e5312a1aa03fd0a4de3f089, blob b7a953b6429350688de5b5e8a73b6141085b387d. Wynik 2a66d3389434b685206e8063147ba631fd0b3cd3, blob 443fdd8cf908c691399a45de1f7b3a575e5a5d3b.
1. Lokalna odwrotność: kontrakt AZ1-09 dla holomorficznej funkcji bez osobnego założenia C¹ zamiast AZ1-02.
2. Pierwiastek globalny: doprecyzowano drogę kawałkami gładką, rozpisano F'/F=j/(w-s)+u'/u oraz kwalifikowany odsyłacz do residuów.
3. Jawny typ theta3; całkowita funkcja eliptyczna zamiast wieloznacznej okresowej; moduły różnic w H, redakcja.
4. Długa formuła przy podstawieniu na osi urojonej przeniesiona do osobnego wzoru. Kontrpróby: pojedynczy biegun prosty niemożliwy; k=0 nie używa K(1); same zera parzyste niewystarczające bez parzystych biegunów; krata nie oznacza pełnej grupy okresów.

Kontrole: 14 etykiet unikatowych, 11/11 lokalnych wystąpień, 17/17 kwalifikowanych wystąpień (14 celów), poprawne środowiska. Dwa lokalne przebiegi pdflatex -draftmode z zastępczą definicją atlasref i minimalną preambułą: bez błędów, overfull i niezdefiniowanych odsyłaczy lokalnych. Nie powstał produkcyjny PDF ani wynik CI/resolvera. SHA256 źródła d42b92e14dae94b26a627cefb7a0f67aceb6f06cd4eaead7fc55119a545ee066.

| ID | Blob | Odbiór |
|---|---|---|
| AZ1-15 | 3069de24d94968db4b7f016c192c1badbea7f516 | E3/DG-01 reviewed_blob zgodny |
| AZ1-16 | d1a4fdb4883d3250f72366190751fe294fb2c04e | E3/DG-01 reviewed_blob zgodny |
| AZ1-17 | aa153a8726c57a1bdf4af6525a0ca5960f13293b | E3/DG-01 reviewed_blob zgodny |
| AZ1-10 | fc45bb597160c6dbfff3f1b79ed2557c43bc3c7c | E3/DG-01 reviewed_blob zgodny |
| AZ1-11 | d65646d3192f9a5a5396e7f7d8767c84af357ffe | E3/DG-01 reviewed_blob zgodny |
| AZ1-13 | 94b44aa8876513d99ccc90cfa6c2c690ad460a47 | E3/DG-01 reviewed_blob zgodny |
| AZ1-09 | a4d65eb2a4b36b2d7c34be313b291b8da818c559 | E3/DG-01 reviewed_blob zgodny |
| AM1-35 | ce8f40ece57be8591bc63454696748098dbfe00a | E3/DG-01 historyczne + consolidation_revalidation.source_blob zgodny; 2026-12-11-AM1-R3-S3-impact-and-consistency-10 oraz 2026-12-13-AM1-final-registry-closure |
8/8 bezpośrednich blobów gałęzi szkicu zgodnych z migawką ITER6. Cele znalezione w źródłach. Bez formalnego awansu AZ1-49; odbiór techniczny i pełny graf centralnie.
