# LIE-01–17 — aktualny CI i odbiór układu PDF (09.12.2026)

CI 48289634170, job 148253375773, head 9e208ca0195431e989bb4c07154c9994e8e3ae41, completed/success. Manifesty AA/TG/TR/LIE/DA PASS; log: Ran 3730 tests in 51.138s, OK. Trzy przebiegi LaTeX LIE: 114, 116, 116 stron; ostatnie dwa identyczne rozmiary, bramka stabilizacji AUX/TOC PASS. Artefakt 16277120345, algebra-books-validation, 5238744 bajty, SHA256 archiwum wg API 67711b26caf038ce0066e864e7c23bd96daa1379330c86bd9c7fe70796df8342. ZIP pobrany i rozpakowany; validated-revision.txt wskazuje dokładny head. PDF LIE 1091799 bajtów, 116 fizycznych stron A4, SHA256 06f25763f69955709b1a589380c72156985bbdda7e8fe092f3ff160329d4ebbc. Log TeX bez ostrzeżeń blokujących workflow (odsyłacze, brakujące znaki, overfull, duplikaty).

## Odbiór PDF
Wyrenderowano i obejrzano wszystkie 116 stron w dziesięciu planszach (układ, rysunki, tabele, wzory, przejścia rozdziałów, tytuł i spis treści). Automatycznie sprawdzono obecność tekstu, granice bloków tekstowych i brak znaku zastępczego w ekstrakcji. Nie zauważono obcięcia ani nakładania treści; krótkie końce rozdziałów 01, 04, 13 (np. str. fizyczna 97) to następstwo rozpoczęcia kolejnego rozdziału na nowej stronie, bez defektu blokującego. Jest to odbiór układu PDF, nie ponowny matematyczny odczyt każdego znaku.

| LIE | Strony fizyczne PDF | Drukowane |
|---|---|---|
| 01 | 5–15 | 1–11 |
| 02 | 16–25 | 12–21 |
| 03 | 26–35 | 22–31 |
| 04 | 36–41 | 32–37 |
| 05 | 42–47 | 38–43 |
| 06 | 48–53 | 44–49 |
| 07 | 54–61 | 50–57 |
| 08 | 62–68 | 58–64 |
| 09 | 69–73 | 65–69 |
| 10 | 74–79 | 70–75 |
| 11 | 80–85 | 76–81 |
| 12 | 86–92 | 82–88 |
| 13 | 93–97 | 89–93 |
| 14 | 98–101 | 94–97 |
| 15 | 102–106 | 98–102 |
| 16 | 107–111 | 103–107 |
| 17 | 112–116 | 108–112 |

17/17 aktualnych blobów źródeł na validated-revision zgodnych w M/E z kandydatami rewalidacji 01–09 lub pending_source_blob 10–17. Zachowano formalne historyczne dowody M/E i dependency_blobs. Uzgodnienie dowodów aktualnych zależności w rejestrach i końcowy zapis formalny 10–17 pozostają do rozliczenia bez powtarzania odebranych audytów. Nie przypisujemy formalnego E3/DG-01 na podstawie samego PDF. Zmiany po validated-revision do 2dad012cb377f2527640be29679db8d6d55285b5: raporty, plany, katalog przeglądów terminologicznych oraz AL-16, nie źródła AA/LIE ani manifesty algebraiczne. 
Bramka kontekstowa 48289633869, job 148253374870: FAIL 9 REVIEW (AT-33, DA-06/07, AL-07/10), bez trafień AA/LIE. Odrębny Algebra split regression validation 48289634008, job 148253375790: FAIL w Run repository tool tests, 5409 testów, 14 porażek w testach całego repozytorium (m.in. ALG monolit i DT/AF24), nie w zaliczonym etapie 3730 regresji algebraicznych. Nie utożsamiamy wyników; nie ingerujemy w inne zakresy. Pełny P2/rejestry do rozliczenia.

PDF AA 235 stron znajduje się w tym samym artefakcie i kompilacja PASS, ale nie wykonano jego pełnego wizualnego odbioru w tym zadaniu. Wąska blokada #18 (11 regresji i artefakt LIE) rozwiązana. Wznowienie LIE-18: raport 2026-12-09-LIE-18-dependency-r3-s3-preflight.md, naprawy kompletności przed integracją.
