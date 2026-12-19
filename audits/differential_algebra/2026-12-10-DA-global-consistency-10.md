# DA — globalny audyt spójności, partia 10 (10.12.2026)

DA-owner. Podstawa odczytu af44582a78fdc1443f73d94444b35dc5480f10cd, podstawa integracji 7a51e0b284af1eda978a7b4b0744f2646b12bb5c. Kontynuacja partii 09, ostatnia lokalna naprawa S3 w DA-17.

- Stary kandydat: 4ad85c6187acc87e44599a9ae11b4ba3bba28221.
- Nowy kandydat: 59422145b798a4c1bf9552d53224a3b8dbc7b975 (63014 bajtów, SHA256 8d012a3c3b18e597ae741abd81c921d172033c5e4fe7bf81d62bf33ab2e466b7).
- Zakres: wyłącznie wstęp przed pierwszą sekcją; reszta źródła i wszystkie deklaracje etykiet identyczne. Jeden nowy odsyłacz do aa:lem:pv-solutions-constants, cel zlokalizowany w aktywnym DA-05.

Jednorazowa lokalna rewalidacja wg AGENTS §5.1: ciało bazowe charakterystyki zero, rozszerzenia E/K i F/K, dodatni rozmiar macierzy, macierz A nad K, macierz fundamentalna Y nad E, dwa zanurzenia różniczkowe E→F ustalające K. Obrazy Y są odwracalne i spełniają ten sam układ, bo zanurzenia komutują z derywacją i ustalają A. Lemat DA-05 w dokładnie tych warunkach daje jedyną macierz przejścia po prawej z GL_n(C_F), gdzie C_F to ciało stałych F, bez wymogu algebraicznej domkniętości C_F. Zgodne z istniejącym dowodem da:st:sn-pv-implies. R3 PASS, S3 PASS lokalnie. Brak nowego wyniku, brak zmian zastosowań, dowodów i przykładów. Bez ponawiania odebranych rachunków.

Dowód historycznego odbioru: audits/differential_algebra/2026-12-09-DA-17-technical-acceptance.md, blob 84f914d8e6124812ffecd0775844a248f9a405a4, CI 48411906940, PDF 16339440388 (150 stron). Zachowano reviewed_blob i historyczne E3/DG-01 oraz dowody zależności. M/E, rejestr kanoniczny, inwentarz i manifest uzgodniono w zakresie nowego kandydata, CI/PDF pozostają stale. Zachowano poprzednią historię statusów. SHA256 i rozmiar manifestu obliczono po sprawdzeniu zgodności funkcji na starym wpisie. Kontrole wykonano statycznie przez GitHub; nie uruchomiono generatora manifestu ani walidatorów wykonawczych w tej partii.

Stan: diagnostyka interfejsów 17/17; naprawy 9/9 i jednorazowa lokalna rewalidacja 9/9. 171 odsyłaczy do wcześniejszych DA z partii diagnostycznych; dodatkowe dwa odsyłacze między rozdziałami z napraw 08 i 10 sprawdzone lokalnie. Nie jest to nowy pełny DK-01. Następnie globalny graf zależności, kontrola archiwów, produkcyjny resolver oraz końcowy CI/PDF i odbiór aplikacyjny w zakresie DA. Bez ponawiania E3/DG-01. 

Integracja: pierwotna próba przesunięcia ref nie powiodła się z powodu równoległego przesunięcia gałęzi. Ponowne porównanie 7a51e0b284af1eda978a7b4b0744f2646b12bb5c → e7dd1ae9913c437b5aad9710194de41286b068cb wykazało wyłącznie zmiany poza DA i jego zależnościami; zachowano je, budując drzewo na nowej podstawie e7dd1ae9913c437b5aad9710194de41286b068cb.
