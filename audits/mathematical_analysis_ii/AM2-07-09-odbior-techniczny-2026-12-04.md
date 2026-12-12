# AM2-07–09 — odbiór techniczny przykładów (04.12.2026)

PDF z CI 47334380201 (job 145046207689), artefakt 15840638960, commit 2ab96769630117c4403e24d32663ae11de706771. Obejrzano render wszystkich stron PDF 58–63 i 65–78 (łącznie 20 stron; PDF 64 to karta części II, poza rozdziałami). W ekstrakcji tekstu brak ciągów ??. Nie stwierdzono nachodzenia tekstu, obcięcia wzorów ani błędnego położenia rysunków.

- AM2-07, blob 9cf7174cf3f46f2805009b10b2ceb0d3d450fea9, PDF 58–63: pięć przykładów, bez rysunków i listingów. Skład czytelny, ostatnia strona częściowo pusta. Odbiór E3.
- AM2-08, blob 10d7344d55ab6de4117a21af7d79472ac834a379, PDF 65–71: trzy przykłady, dwa rysunki statyczne, listing wędrujących maksimów. Rysunki i wzory czytelne. Listing odtworzono lokalnie bez fig.show() i wygenerowano samodzielny HTML; 20 krzywych oraz znaczniki maksimów, poprawne wzory. Próby otwarcia w Chromium zarówno file:// jak i przez lokalny serwer HTTP zwróciły ERR_BLOCKED_BY_ADMINISTRATOR. Nie potwierdzono rzeczywistej interakcji WebGL. E3 oczekuje.
- AM2-09, blob d785519952e7f0f9bfd6059938714aa92bfb5772, PDF 72–78: siedem przykładów, dwa rysunki statyczne, listing sum częściowych. Czytelny skład; samotny wiersz fig.show() na PDF 76 po przełamaniu listingu jest drobną niedoskonałością typograficzną, nie błędem matematycznym. Lokalnie odtworzono listing bez fig.show(), wygenerowano HTML z siedmioma krzywymi i znacznikami końcowymi. Próby otwarcia w Chromium zablokowane jak dla AM2-08. E3 oczekuje.
- AM2-01: ponowne próby uruchomienia wcześniej wygenerowanego HTML również zablokowane; nie zmieniono statusu.
- AM2-06: nowe CI 47338501694 po poprawce odsyłaczy nadal w toku w chwili kontroli. Bez przypisania E3.

Brak zmian źródeł AM2-07–09, bez powtarzania audytów matematycznych.
