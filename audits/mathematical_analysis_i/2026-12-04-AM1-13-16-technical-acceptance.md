# AM1-13–16 — końcowy odbiór E3 i DG-01

04.12.2026. Walidowany commit 95266d1e068c59f601dd69d28c1cff76efc27137; stan źródeł i rejestrów sprawdzony na d5c98c65d76a69481f307291e60bb7d06951f18a. Porównanie commitów (19 zmienionych plików) nie wykazuje zmian w AM1, jego workflow ani w źródłach AF, ME, RTPC lub wspólnym LaTeX. Wszystkie 16 blobów z rejestru E3 sprawdzono i potwierdzono zgodność.

| Rozdział | Blob | Dowody | Przykłady jawne | Strony PDF (od 1) |
|---|---|---:|---:|---|
| AM1-13 | 7b6859cf165fc3533b2d20542d7fbf455aacf6b2 | 8 | 4 | 101–104 |
| AM1-14 | 2c5802f765dac22176d1ea2def07fba9c1794af7 | 12 | 7 | 105–110 |
| AM1-15 | 976f21e09e69ae92832803d885163b666896f0dc | 13 | 6 | 111–116 |
| AM1-16 | d85c6c0846d30ac4a4598b42c73fd6001907d643 | 9 | 7 | 117–122 |

## Dowody merytoryczne
Wykorzystano istniejące raporty 2026-12-04-AM1-09-13-15-stabilizacja.md oraz 2026-12-04-AM1-13-16-18-stabilizacja.md i wpisy rejestrów E/DG. Każdy z czterech rozdziałów ma 2 czyste odczyty oraz odrębną kontrolę sceptyczną tego samego audytora; nie deklarujemy drugiego człowieka ani nowego pełnego audytu. Bez zmian TeX.

## CI i PDF
- CI AM1 47424226379: wszystkie kroki validate zakończone sukcesem, w tym testy regresji, kontekst RTPC, końcowa kompilacja i kontrola ostrzeżeń o odsyłaczach/etykietach.
- Artefakt 15890197560 (mathematical-analysis-i): pobrany ZIP, PDF 288 stron, rozdziały 13–16 na stronach fizycznych 101–122 (drukowanych 95–116). Wszystkie 22 strony wyrenderowano i obejrzano w dwóch arkuszach kontaktowych (400 pikseli szerokości na stronę); sprawdzono układ, cztery rysunki/schematy, wzory i brak widocznych kolizji/obcięcia. Ekstrakcja tekstu każdej strony: brak ciągów ??, brak bloków tekstowych wychodzących poza kontrolowany margines 20 pt poziomo i 10 pt pionowo. Nie jest to ponowna kontrola wszystkich znaków matematycznych w PDF w dużym powiększeniu.
- Globalna bramka standardów w poprzednim przebiegu 47423294188 nie miała zgłoszeń AM1; dwa zgłoszenia innych skryptów nie są zaliczeniem globalnej bramki.

Wynik: formalne E3 i DG-01 dla AM1-13–16, w zakresie obowiązującej procedury 2+1 i odbioru technicznego; pozostałe rozdziały nie są odbierane wizualnie w tym raporcie. Globalny audyt zależności pozostaje osobnym etapem. AM2 bez zmian.
