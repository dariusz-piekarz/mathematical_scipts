# AL — zbiorczy odbiór techniczny 02 (09.12.2026)

Właściciel AL-DK01-R3S3-2026-12-09. Kontynuacja 2026-12-09-AL-R3-S3-technical-reconciliation-01.md. CI 48314769096, job 148341122651: 52 kroki zakończone sukcesem, w tym bramka żądania, kontrola katalogu, odsyłaczy i terminologii oraz regresje matematyczne; FAIL w Compile AL then TS until auxiliary files stabilize. Nie wytworzono PDF. Artefakt 16291154896 zawiera log i źródła, nie stanowi dowodu odbioru PDF.

Log: runaway argument „mnożenie Clifforda przez wektory…”, File ended while scanning use of \emph, przy \input AL-27 (linear_algebra.tex:167). Przyczyna: brak zakończenia frazy „styczne}.” w AL-27:1052 po naprawie R3/S3. Odtworzono brakujący tekst z wersji sprzed kampanii. W pierwszej, nieukończonej kompilacji odnotowano także 4 Underfull hbox (AL-06 779–790, AL-08 76–89 i 211–220, AL-15 1244–1256) oraz 1 Overfull hbox 26.8254pt (AL-24, 883 i nast.). Zastosowano miejscowe skrócenie równoważnych sformułowań, przeniesienie sumy do osobnego wzoru i przywrócenie domknięcia makra. Przejrzano zapisany patch: założenia, formuły, etykiety, sekwencje środowisk, dowody i cele odsyłaczy zachowane; bez dodatkowej stabilizacji matematycznej. Kontrola klamer (pominięcie znaków ucieczki i komentarzy) dla zmienionych źródeł oraz AL-28 bez niezrównoważonych klamer. Nie zmieniano TS, preambuł ani progów ostrzeżeń.

| Rozdział | Blob przed korektą | Blob po korekcie |
|---|---|---|
| AL-06 | b4d265c0973e71ac2b5181e3c4ff449961275f47 | f2365d6008aaa8954edd5170d0934cf9e7ba8b5c |
| AL-08 | 3d4b8e35e9e34a9862a3f694cc2eae52c00cf383 | 54e1301ee07faa6487020d5dc782dd4ab7f96266 |
| AL-15 | 1131522b4942d748c9d8e5e94cc1a0a4d18022c4 | b499617f174ee6ddab712ca76043b1c55a67c90e |
| AL-24 | 4b557f676b76ba14b6b74c5b1e804e4141d96654 | 762b0d0d9a6971bb06dd5390654e25878cd33c47 |
| AL-27 | bd03a676e0093cd3a0480253f086b2a250b82a09 | a9707a48758aed713e8fb96018e9d0701cd6ee62 |

Commit 1cd4ccbb11dc93c47cf1064929c233268bf28302 zawiera pięć źródeł i odświeżone odpowiednie wpisy manifestu (blob a234109668c70e0e2af5b780dece9a956dde2d89). SHA-256 i rozmiary starego tekstu zgodne z manifestem przed korektą, nowe przeliczone na rzeczywistym UTF-8. Nie uruchomiono lokalnego generatora Python. Osobny commit żądania fec81732de8d669e2c8f86451a8f7cd74b9c24d7, jedyny rodzic 1cd4ccb. Opublikowano przez bezpieczny fast-forward na aktualnym HEAD. Run AL/TS 48316667798 queued przy pierwszym odczycie, bramka terminologiczna 48316667648 in_progress.

653/653 wcześniejszych napraw i jednorazowych rewalidacji zachowane. Usunięcie ostrzeżeń wymaga potwierdzenia przez aktualny przebieg; dalsze ostrzeżenia po ukończeniu kompilacji są możliwe. P2 wykonawczy, odbiór aktualnego PDF i końcowe uzgodnienie zależności/rejestrów pozostają otwarte. Nie nadawano formalnego DK-01. Następny krok: odbiór CI 48316667798 i ewentualnych kolejnych usterek, potem PDF i rejestry.
