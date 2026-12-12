# DT-19–21 — uzgodnienie E3 i DG-01 (2026-12-04)

Aktualne źródła zgodne z odbiorami historycznymi. Zachowano wcześniejsze matematyczne 2+1; nie powtarzano stabilizacji.

| DT | Blob | Jawne przykłady | CI potwierdzone | Historyczny PDF |
|---|---|---:|---|---|
| 19 | 34651e72d62961f94cc2a066dd6e258165fe9f2d | 3 | 47327194276 | 161–166 |
| 20 | 20cf7d4f4f7cd2bd8bfed149299ac822329e5dfc | 2 | 47331022894 | 167–174 |
| 21 | 5d39bbe3529280fb82e31d8d0b96ff75170074bc | 2 | 47337663069 | 175–184 |

Odczyt siedmiu jawnych przykładów i wybranych uwag oraz argumentów przykładowych:
- DT-19: gładkie jądro, różniczkowanie pod całką, Fubini na iloczynie zwartych nośników; przekątna (ciągłość na etapach, dokładny nośnik, osobliwość przez Tonellego); jądra operatorów różniczkowych, dwa znaki pochodnej i niezależność współczynnika od x, zanik pochodnej stycznej. Rozróżnienie ciągłości osobnej i łącznej na LF.
- DT-20: kontrprzykład ciągłości łącznej z ewaluacjami pochodnych, lokalnie skończona suma, test cos(Nx−mπ/2) i wzrost N^(m−r), jądro sumy pochodnych delt; przykład przekątnej i seminorma L2, także nad C. Argument ścisłości i>pi dla dowolnych niepustych otwartych zbiorów (wybór punktów opuszczających wyczerpanie, testy lokalne), uwagi o transpozycji i rozróżnieniu topologii, diagram uniwersalności na poziomie źródłowym.
- DT-21: nieoznaczoność dzielenia przez x, dokładne jądro mnożenia i kontrprzykład delta'; oba rozwiązania operatora pierwszego rzędu i ich różnica, klasyfikacja rozwiązań przez pochodną zerową, przypadki Re a dodatni/ujemny/zerowy; rozróżnienie rozwiązania fundamentalnego i Greena, rozwiązywalność temperowana przez dzielenie wielomianowe, rozwiązania Laplace'a dla d=1,2 i d>=3 (znaki, lokalna całkowalność i stałe). Nie powtarzano pełnego dowodu Malgrange'a–Ehrenpreisa ani bibliograficznej kontroli zewnętrznego oszacowania. Bez koniecznych korekt w sprawdzonym zakresie.

Zależności: DT-19 ma zgodne DT-01/03/04/05/17/18 i LA-10; zmiana DT-02 jak niżej. DT-20 ma zgodne osiem z dziewięciu zależności zapisanych w clean_audit_evidence, DT-21 dziewięć z jedenastu. Pozostałe zmiany:
- DT-02: 641eb73f55994c6fb71fad389a2997d3c8ccc1de -> 22df660b717037c6abeff910cf2d5fd72971acc2. Sprawdzono dokładną równość pełnych źródeł po zamianie „zanurzenie jest ciągłe jako mapa” na „zanurzenie jest ciągłe jako odwzorowanie”.
- DT-06: e3b0e34782710d3ab3c32b024c2680459382dbc4 -> b85a2ebe6bcf18be1ad9e350c9f18b08c1ee6baa. Sprawdzono dokładną równość pełnych źródeł po zamianie „Dla każdego ustalonego $f$ mapa” na „Dla każdego ustalonego $f$ odwzorowanie” i uzgodnieniu rodzaju „jest ciągła słabo-*” -> „jest ciągłe słabo-*”.
Obie zmiany są równoważne matematycznie, nie zmieniają hipotez, tez, dowodów, odsyłaczy ani przykładów. Zachowano oryginalne clean_audit_evidence i dodano dependency_reconciliation. Aktualny selektor kolejki porównuje bezpośrednio historyczne dependency_blobs i nie uwzględnia jeszcze tego uzgodnienia: może nadal zgłosić revalidate_changed_scope dla DT-20/21. Nie zmieniano globalnego selektora ani nie fabrykowano nowych audytów.

Statystyka źródeł (etykiety / zwykłe odsyłacze / atlasref): 11/26/1, 15/62/1, 19/55/3 (58 łącznie). Potwierdzono ponownym odczytem wyniki trzech historycznych CI i bramek 47327194206, 47331022675, 47337662965: success. Historyczne oględziny PDF udokumentowane w raportach szczegółowych/technicznych; nie oglądano nowego PDF ani nie uruchamiano nowego CI. Porównanie drzew z commitami odbiorowymi aa8f3d0b17ed8f35ad33c2534fe66c92e308b521, 52181bbdeb75725b7fa42a9511a90d27571d769e, 36d7b09ec9c37dc07a805b52ed705a483e109d03 wykazało zmianę mastera DT i DT-02/06. Końcowy CI/PDF całego skryptu po integracji pozostaje otwarty. Brak zmian TeX i nowych przykładów. Następna partia DT-22–24.
