# AL-10/11/15/23 — integracja odebranych uzupełnień (07.12.2026)

Migawka 744360a52cdfb6c8280ff755e3c8861a79af5038. Cztery szkice zgodne z odbiorami 2+1: drafts/pl/linear_algebra/AL-10-uzupelnienia-tensorowe.tex: ecd717605e18a9dce35fd6760a2ece33e3bfd7a8; drafts/pl/linear_algebra/AL-11-rozklad-drugiej-potegi.tex: c265843f5fe445ac130bc9a69c70c47ff6d41988; drafts/pl/linear_algebra/AL-15-schmidt-kronecker.tex: 665b2e2b0944a9ef37f081307ed35787698cd3f4; drafts/pl/linear_algebra/AL-23-clifford-rzeczywiste.tex: bb79ffc0946d8e7a9d270aad8727f1539e274eac. Aktywne źródła przed integracją zgodne z ostatnimi formalnymi odbiorami.
    
## Zmiany
- AL-10: sekcja vec/Kroneckera po przestawianiu czynników; dwie sekcje śladu częściowego po kontrakcji, przed podsumowaniem. Doprecyzowanie pozycji czynnika gdy V=W; odsyłacz do thm:lin10-kontrakcja wsparty jawnym wzorem na ślad w jego dowodzie.
- AL-11: wniosek po sekcji symetryzacji i alternowania, przed podsumowaniem.
- AL-15: dwie sekcje po SVD i przed najlepszym przybliżeniem.
- AL-23: pięć sekcji na końcu dotychczasowego rozdziału. Korekta językowa „Wieloliniowe odwzorowanie” i szyku „iloczyn tensorowy algebr”. Zachowana konwencja ujemnego kwadratu w istniejącym materiale. AL-24 pozostawiono niezmieniony; potrzebna rewalidacja jego zależności.
- Uzupełniono podsumowania AL-10/11/15. Nie zmieniono istniejących przykładów i kontrprzykładów; sprawdzono identyczność środowisk. Propozycje nowych przykładów pozostają poza integracją. Nie powtarzano ich rachunków ani wcześniejszych audytów. Szkice zachowano jako materiał historyczny odbiorów.

## Kontrole
16 nowych dowodów, 29 nowych etykiet, 29 różnych celów odsyłaczy ze szkiców; brak kolizji w sprawdzanych źródłach i brak nierozwiązanych celów. Wszystkie wcześniejsze etykiety zachowane; bilans środowisk PASS. Liczby dowodów i identyczność środowisk przykładów sprawdzono programowo. Manifest: przeliczono SHA-256 i długość UTF-8 zmienionych rozdziałów; algorytm zweryfikowano na wektorze testowym abc i czterech wcześniejszych wpisach manifestu.
- chapters/pl/linear_algebra/10-iloczyny-tensorowe.tex: SHA256 9570d7b041ecb72c55cd358eaefe37fd7f329bb7272cf257aec4170d7a43ab10, 51516 B, +4 dowodów, 5 jawnych środowisk przykładów/kontrprzykładów.
- chapters/pl/linear_algebra/11-algebry-tensorowa-symetryczna-i-zewnetrzna.tex: SHA256 d6169488fc29e66c22611b1ad1259ce8bc0a893058c2cd89ddbc6d5103d848bf, 52999 B, +1 dowodów, 6 jawnych środowisk przykładów/kontrprzykładów.
- chapters/pl/linear_algebra/15-rozklady-macierzy.tex: SHA256 4eafea2e8e7edd14ace63b6e1ae8bc4fe6b33305c7ac715415f9106e585fb76d, 57946 B, +4 dowodów, 7 jawnych środowisk przykładów/kontrprzykładów.
- chapters/pl/linear_algebra/23-algebry-clifforda.tex: SHA256 bf0a5f81962f18df7865ca02a7be6ccc04d5da36b23680df86148341a5b6f025, 29950 B, +7 dowodów, 1 jawnych środowisk przykładów/kontrprzykładów.
Nie zmieniono topic_registry.json (rejestr modułów do przyszłego scalania, nie katalog właścicieli etykiet); lista ścieżek w books.json nie zmienia się. Rejestry DG-01 i E3 zachowują poprzednie reviewed_blob i raporty, ale statusy czterech zmienionych rozdziałów cofnięto odpowiednio do in_progress i E0 do czasu rewalidacji. E0 nie oznacza wykrycia błędu ani utraty poprzedniej kontroli rachunkowej. Centralny audit_registry ma M/E linked i pozostałe unknown dla tych rozdziałów; pozostawiono go bez zmian. Nie oznaczano formalnego PASS na nowych źródłach.

Zakres otwarty: rewalidacja zależności (w tym AL-24), globalny resolver, CI, PDF, formalny odbiór E3/DG-01. Lokalna kontrola nie jest pełną kompilacją.
