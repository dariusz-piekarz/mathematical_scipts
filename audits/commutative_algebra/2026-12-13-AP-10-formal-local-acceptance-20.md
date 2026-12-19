# AP-10 — odbiór formalny, partia 20 (13.12.2026)

Kandydat 499f9e608bb5cee686cc9b7e2a49a76f8c5fd30f, baza resolvera 757760a6901d5ca79a558fb3bdccd5c9189236e1; AP-10 blob 17fcd41efc20f5a780647e71a12645988d8180f6. 15 jednostek historycznych i 3 nowe; 10 historycznych dowodów, 2 nowe 2+1, 2 historyczne przykłady, DK-01 18/18 R3 i S3. Zachowane dowody partii 01–19, bez nowych audytów matematycznych.

## Odbiór techniczny
49135650612 PASS algebra/validate (3730/3730); 49133857641 geometry i ap-migration PASS (ALG 190/190, 4 manifesty); końcowy AP 49138123524 PASS na cc0ea57. Delta dotyczy mastera AP i planu, nie treści matematycznej.

Artefakt 16686098317: 93 strony, PDF SHA256 2713dca4b8d55424caf90e9c9c5c42160159ee253bf1317d4170c1df2b14b17c, ZIP SHA256 8a03d3eee469542bb293780622939441bcec34918255ca959714094ac1fe7a22; validated-revision cc0ea57e54de8e9edd7c369545ea6162893b7b6e. Odczyt wizualny stron fizycznych 87–93: poprawne nagłówki, ostatni przykład kompletny, bez samotnego wiersza; log czysty. Różnica do kandydata to plan. Nie przypisuje się wcześniejszym przebiegom nowego SHA jako nowego wykonania.

## Provenance i resolver
49138181563 PASS, job 151156703229, Scoped PR PASS full=True books=37, zero blokerów terminologicznych. Ponowny odczyt na bazie i kandydacie: AA-13 d86a7a1278197474403dc79d4083d72d23e65387 (3 klucze), ALG-04 f651403adf7059bb40803f0e6dae53b39d872faf (1), ALG-17 afa5955de3ffc871b0740060cc713cf8ed5d3ac1 (11). Każda etykieta dokładnie raz w dawnym źródle, zero w pozostałym źródle, raz w AP-10; 15 aliasów zgodnych. Partia 06: 12 pozostających lokalnych ref w ALG-17 i trzy wewnętrzne przenoszone; partia 12: 1711 plików skanu, bez dodatkowych importerów. Zmiany bazy po AP-09 dotyczą RTPC. Kontrakt tools/scoped_merge_gate.py wymaga niezależnej zgody dla zachowanego klucza kwalifikowanego o zmienionym celu, nie dla jawnie przepisanych lokalnych ref. Rejestr zatwierdzeń 0 AP-10, produkcyjny gate PASS; nie dodano fikcyjnych zatwierdzeń ani nie osłabiono kontroli.

Formalne E3, DG-01, R, CI/PDF wyłącznie AP-10. Nie nadano globalnego S ani PASS nieukończonemu RTPC/FSG. Przed scaleniem aktualne wymagane bramki i zgodność bazy. Następnie AP-11.
