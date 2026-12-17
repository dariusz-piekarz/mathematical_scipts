# RTPC — odbiór techniczny delty: regresje 17.12.2026

Badany commit `494548a6ca3043b260fee6ae4519912cc86b586a`. Kontynuacja dwóch raportów skróconych, bez powtarzania odebranej matematyki. Baza zapisu korekt `faad8a251c690a5b5b8b78b5b07e0545d45d41ee`.

## Dowody z wykonanych przebiegów push
- [Router strukturalny 49999951073](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49999951073): success; RTPC-FSG job skipped, więc brak kompilacji RTPC.
- [Resolver 49999950926](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49999950926): indeks 810 dokumentów, 19809 indeksowanych etykiet, 29349 rozpoznanych odsyłaczy (25045 resolved + 4138 external_resolved + 163 alias_resolved + 3 included_resolved), 0 nierozpoznanych, 0 niejednoznacznych, 0 kolizji wewnątrz skryptu. Krok odrzucania nowych błędnych odsyłaczy success. Cały workflow failure wyłącznie na terminologii map: 4 wystąpienia w dwóch nieaktywnych kopiach Donaldsona (`sources/pl/dg_td_split_2026_12_16/raw/4D/R34-34-donaldson.tex` i `sources/pl/differential_geometry_review_2026_12_16/tex/rozdzialy/34-donaldson.tex`, w obu wiersze 181 i 224). Przekazać właścicielowi DG/TD; wykluczone z zakresu korekty RTPC, nie oznaczać całego workflow PASS.
- [AF15B 49999950865](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49999950865): 40/41 testów; jeden kontrakt tekstowy wymaga `v_n(b)=f(b)`, choć aktualny dowód mówi równoważnie „wartość f(b) w b”. Przywrócono dokładny zapis równości, bez zmiany matematycznej i bez osłabiania testu. Blob RTPC-22 `9bc3b72fb5b94dffce8fc714903d682a3987b614` → `5ce6320cc7a77d961ce59fbb95db85068c971e4a`.
- [Regresje IT 49999950820](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/49999950820): jeden błąd testu `test_no_forward_integration_chapter_references`. Zastany odsyłacz w RTPC-08 do definicji RS w RTPC-09 jest wyraźnie zapowiedziany w sformułowaniu twierdzenia, a dwa dalsze wyniki RS już dopuszczono. Bloby RTPC-08 `00fde330c5a2d3576fb07e6c570538ad2c41f43d` i dawnego testu `58dea0b46cda98ba5c68ea7e38dee51ceec1b72f` identyczne także na commicie ec528a0550d135f6252eed55b9fd52d368f99272, czyli wada kontraktu poprzedza ostatnią deltę. Dopuszczono wyłącznie wskazaną etykietę z rozdziału 08 do 09, wymagając również dosłownej zapowiedzi w źródle. Nie usuwano sprawdzenia pozostałych odsyłaczy. Test `58dea0b46cda98ba5c68ea7e38dee51ceec1b72f` → `b5fe671da3b1069cc83284bba92c0db82ba71bd3`.
- AF14, AF15, AF15A, standardy zapisu, polska terminologia, grading, zwartość ciągowa i odrębna terminologia map: success.

## Status
Korekty lokalne: zmiana równoważna redakcyjnie oraz ściśle ograniczony kontrakt regresji; nie powtarzać DG-01 ani E3 dawnych jednostek. Pełny techniczny odbiór pozostaje otwarty do potwierdzenia regresji po korekcie i PDF na blobach obejmujących RTPC-18/21/22/24/25. Nie przypisujemy starego PDF nowemu wsadowi; nowy resolver nie jest konieczny dla samych identycznych odsyłaczy po korekcie, o ile wejścia się nie zmieniły. Nie nadawano formalnego PASS.


## Odbiór po korekcie (commit produkcyjny `a6a6b1231c4df47107a860e6e092c1a7a054b071`)
- [AF15B 50000874279](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50000874279): success, 41/41.
- [IT 50000874265](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50000874265): success, 199/199.
- AF14, AF15, AF15A, standardy zapisu i terminologia: success.
- [Resolver 50000874177](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50000874177): 29349/29349 rozpoznanych; 0 nierozpoznanych, 0 niejednoznacznych, 0 kolizji wewnątrz skryptu. Workflow nadal failure z powodu wskazanej powyżej terminologii w archiwalnym DG, nie z powodu odsyłaczy RTPC.
- [AM1 50000874231](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50000874231): błąd routingu właścicielskiego dla `tests/mathematical/integration_theory/chapter-am1-migrated/test_kh_adaptation.py`. Przekazanie do centralnego właściciela CI; nie jest to negatywny odbiór matematyczny AM1 ani RTPC. Nie edytowano globalnego routera w zakresie RTPC.
- [Izolowany odbiór CI/PDF 50001084257](https://github.com/dariusz-piekarz/mathematical_scipts/actions/runs/50001084257): uruchomiony na dokładnie przypiętym commicie produkcyjnym; osobna gałąź wykonawcza zawiera wyłącznie workflow, nie materiał matematyczny. Potwierdzono przypięcie blobów RTPC-18/21/22/24/25 oraz test notacji całek. Kompilacja w toku; tylko rzeczywiści producenci AUX (AM1/FA/ME) i RTPC. Nie uruchamiać duplikatu; po ukończeniu odebrać faktyczny PDF oraz logi i rozliczyć wejścia względem ITER6.

Formalizacja końcowa i globalne S nadal otwarte. Nie powtarzać odebranych audytów matematycznych.
