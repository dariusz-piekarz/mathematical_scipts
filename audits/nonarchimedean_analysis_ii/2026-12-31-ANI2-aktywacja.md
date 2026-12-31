# ANI2 — aktywacja i lokalny preflight techniczny

Aktywacja 43 źródeł: ANI2-00 (wprowadzenie)
i ANI2-01–42. Kopie kanoniczne i robocze bajtowo identyczne.
Globalny odbiór źródeł c344f1f, 424 dowody, 100 przykładów,
1087 odsyłaczy, 664 etykiety + etykieta wprowadzenia.

- Master: books/pl/nonarchimedean_analysis_ii.tex, 43 uporządkowane wejścia, odrębna preambuła ANI2 z globalnym listingiem.
- Katalog, manifest SHA256 (generator obsługuje ANI2), identyfikacja ANI2 w Readerze, generator projektu LaTeX, zakresowy routing i dedykowany workflow. SymPy==1.14.0 jawne w CI; nie zmieniono dotychczasowych rozdziałów innych tomów.
- Preflight Reader ujawnił trzy odsyłacze w ANI2-04 z historycznym prefiksem AL zamiast kanonicznego LA. AL-05/06 zmieniono na LA-05/06, etykiety i rzeczywiste pliki właścicieli bez zmian. Blob poprawionego źródła 69cf23b5e2a197bff3d8686e32b4b34e89dee91b. Odświeżono macierze 04,05,06,09,11,12,13 i globalną. Dalsza kontrola: 1087/1087 (832 wewnętrzne, 255 kwalifikowanych, 60 zewnętrznych właścicieli), unikalność 665 etykiet. Reader ANI2 3/3, ANI1 3/3, struktura 2/2, routing 23/23, synchronizacja 140 preambuł — bez rozbieżności.
- Pełny lokalny przebieg 42/42 plików regresyjnych zakończony: 2 944 447 dokładnych i 4418 dodatkowych numerycznych asercji PASS. Nie jest to dowód matematyczny zamiast przyjętych dowodów.
- Lokalna próba identycznego produkcyjnego składu TeX napotkała brak formatu pdflatex.fmt w środowisku oraz brak pakietów LaTeX; dedykowany workflow instaluje wymagane pakiety. Skład wcześniejszego tomu diagnostycznego w Tectonic nie jest odbiorem produkcyjnym; czekamy na rzeczywisty artefakt CI.
- Generator manifestów wymaga zapisanych w HEAD źródeł, dlatego sprawdzenie --check po lokalnym commicie aktywacji; manifest jest wygenerowany z rzeczywistych bajtów.
- Nie wpisujemy formalnego E3/DG-01 do rejestrów na podstawie wyłącznie preflightu.

Plan ANI3 aktualizuje tylko status zatwierdzenia na podstawie wiadomości Dariusza 31 XII 2026 21:00:45 CET. Realizacja ANI3 rozpoczyna się po pełnym odbiorze i dostarczeniu ANI2.
