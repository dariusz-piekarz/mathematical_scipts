# RTPC-27 — sceptyczny odbiór sekcji 5, partia 2 (14.12.2026)

Przydział RTPC-DK01-27-2026-12-14; podstawa ITER6 ebaf29f32864e9a805a74d9ffc2b365cacc45cd7; źródło 9e3e3c4ddb940d4f6d9f3fd16984dd8030a05e77, wiersze 2017–2365. Raport zakresu 456a2416bb14882b3ceaf31b67552544abd76bdf; naprawa 1e08910e4d8e67d9dde24fa026e6795ba404e12a, pierwsza stabilizacja 980327c3249bb7136346d4311e31db2acd86401a, druga stabilizacja a09d140bdd89f659599b1503a99c6ea813eec1eb; poprzedni punkt wznowienia ce24ac5e16d487eeeb9efd00fd2fe7171474704a. AGENTS 763afaeca98643e8f8aed77158cfb218cd010b2c, bloby standardów i planu zgodne z poprzednim odczytem. Aktualny blob identyczny z drugą stabilizacją.

| Jednostka | R3 | S3 | Sceptyczny odbiór |
|---|---|---|---|
| rtpc:cor:vitali-q-equivalence | PASS | PASS | PASS (2+1) |
| cor:bochner-vitali15b | PASS | PASS | PASS (2+1) |
| ex:weak-vitali-distinction15b | PASS | PASS | PASS (1+1) |
| rtpc:ex:uniform-scalar-not-norm-measure | PASS | PASS | PASS (1+1) |

Kryterium półnormowe: kierunek dostateczny stosuje jednostajnego Vitaliego z mierzalnością wynikającą z całkowalności granicy. Odwrotny kierunek Markowa jest jednostajny względem testów, gdyż prawa strona nie zależy od funkcjonału. Normowa przeliczalna addytywność miar każdej funkcji jest założona, a zerowanie na zbiorach miary zero wynika z ewaluacji. Równość półwariacji miary Dunforda i q nie wymaga utożsamienia X''' z X': używa formuły przez kombinacje skończonych podziałów i normy w X'' wyznaczonej na kuli X'. Fazy sprzężone z jawnym przypadkiem zerowym dają przeciwną nierówność przez wariację skalarnej miary o całkowalnej gęstości. Alternatywne oszacowanie przez C_K d_f wystarcza do jednostajnej małości na zbiorach małej miary. Wspólny próg dla wszystkich n uzyskuje się z zanikającej półnormy różnic dla ogona i minimum dodatnich progów dla skończonego początku, także N=1; ograniczoność norm L1 wykazana osobno. Wersja Gelfanda ma własny argument z półwariacją i Markowem, bez nieuprawnionego utożsamienia Y z Y''. W przypadku Pettisa ciągłość zanurzenia J_X przenosi normową addytywność, bez refleksywności. Nie wnioskuje się o normowej addytywności dowolnej miary Dunforda lub Gelfanda.

Vitali Bochnera: silna mierzalność i zupełność dają mierzalność norm różnic. Zbieżność według miary norm funkcji wynika z odwrotnej nierówności trójkąta, pierwszy Vitali daje całkowalność normy granicy oraz oszacowanie jej całki po A. Kryterium Bochnera ma wszystkie hipotezy. Normy różnic są całkowalne i ich rodzina spełnia oba warunki UI przez dwukrotność supremum całek norm f_n. Drugie zastosowanie Vitaliego dotyczy norm różnic zbieżnych według miary do zera. Nie założono zbieżności punktowej ani wspólnej majoranty punktowej.

Przykład dwóch rozróżnień: w modelu jednopunktowym UI po kuli nie zapewnia jednostajnej zbieżności według miary; funkcjonał testujący może zależeć od n, co jest dozwolone w supremum. W modelu c0 każda ustalona skalaryzacja ma całkowalną majorantę, lecz wspólna UI po kuli zawodzi na atomach; granica silnie mierzalna nie jest Pettisowska z powodu niereprezentowalnej całki Dunforda po całym S. Dane, rachunki i odsyłacz do wcześniejszego przykładu zgodne z naprawą i pierwszą stabilizacją; nie ponawiano rachunków.

Przykład jednostajnej zbieżności skalaryzacji: mierzalne podziały mają właściwą miarę, końce i n=1 są uwzględnione. Użyto rzeczywistej przestrzeni l2, więc współczynniki reprezentacji Riesza mają właściwą postać. Oszacowanie liczności przez kwadraty jest jednostajne po kuli; UI wynika z ograniczenia modułu przez 1. Udokumentowany rachunek q=1/sqrt(n) wraz z wektorem osiągającym supremum pozostaje niezmieniony. Oszacowanie całek daje normową zbieżność po wszystkich A mimo stałej normy funkcji 1; dowodzi braku konieczności normowej zbieżności według miary. Bez powtórzenia rachunków.

Zależności zgodne z obiema stabilizacjami: RTPC-22 0fd7a8e40ecd2149f495e405b1580a33b9b29aff, RTPC-25 88cbd3ebd86ad248036ba46e53c5c93a6ec53868, FA-12 1054d3936c5cb3977bf7075087c242ea97add9e7, FA-13 a929412e3ed8784163d6fd3101c468d518a836a3. 13/13 różnych celów odsyłaczy rozpoznano źródłowo przez bieżący tekst i zgodność z poprzednimi odczytami (siedem lokalnych). Cztery etykiety, dwa dowody, dwa przykłady, stos środowisk zbilansowany.

Rejestry i inwentaryzacja zgodne z poprzednim punktem: audit_registry e95a92bdde4f8d0cd52973f4f08c889e7a209137, global_library_inventory 1deb72582abc1ec39260ceee144f60eae62b734b, example_detail_audit fd0aa5adc4a5b2b33d6e98fb0c02ff5e29854283, global_detail_audit d59356875d946e62d0a42fc1ef1e808ad268d114. Bez nowych defektów, zmian źródła, rejestrów, wykonawczego resolvera i CI/PDF. Formalne E3/DG-01 otwarte.

Sekcja 5: 8/8 jednostek, 5/5 dowodów, 2/2 przykłady sceptycznie odebrane. Sceptyczny odbiór RTPC-27: 29/60 jednostek, 24/49 teorii w dotychczasowej klasyfikacji, 19/39 dowodów, 5/11 formalnych przykładów. Sekcje 1–5 zakończone.

**RTPC-27 — Następnie:** sceptyczny odbiór sekcji 6 — zależność całki Gelfanda od całek Dunforda i Pettisa, kontrprzykład całki Gelfanda bez Pettisa oraz środek ciężkości całki Pettisa. Trzy jednostki, dwa dowody, jeden przykład. Bez ponawiania sekcji 1–5 i historycznych rachunków.
