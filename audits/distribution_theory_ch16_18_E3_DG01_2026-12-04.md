# DT-16–18 — uzgodnienie E3 i DG-01 (2026-12-04)

Porównano aktualne źródła i zależności z raportami distribution_theory_ch16/17/18_detail_2026-12-04.md. Źródła rozdziałów identyczne z odbiorowymi. Nie powtarzano zaliczonych audytów 2+1 ani odrębnego E3.

| DT | Blob | Jawne przykłady | CI potwierdzone | Historyczny PDF |
|---|---|---:|---|---|
| 16 | d165f9fbe2b766891a19e01333d1a4c114ea65b1 | 2 | 47319669303 | 130–135 |
| 17 | 98bceefc783483551c1d307a685032d9a619f7db | 2 | 47322107703 | 136–150 |
| 18 | 96b813d26a3d2dc32e6ce1812677be215eb336d5 | 2 | 47324590703 | 151–160 |

Odczyt wszystkich sześciu jawnych przykładów oraz wybranych uwag i argumentów przykładowych w dowodach:
- DT-16: konieczność wypukłości K (K={−1,1}, H_K=|eta|, transformata delty w 0 i jednoznaczność); pochodne delty w a (znak, test z wielomianem, dokładny nośnik); transformata przedziału, usuwalność osobliwości w zerze, wzrost i dokładny nośnik; przypadek R=0 we wniosku o kuli.
- DT-17: lemat Riesza i ciąg odseparowany w kuli jednostkowej; operator diagonalny 1/n, dokładna norma ogona 1/(N+1), Bessel i Cauchy–Schwarz dla każdego przedstawienia nuklearnego, rozbieżność harmoniczna; uwaga o nuklearnych przestrzeniach Banacha (normy równoważne i zwartość identyczności); rozróżnienie sieci i ciągów, skierowanie par (F,n), oddzielenie przez HB i brak zbieżności silnej.
- DT-18: różnowartościowość odwzorowania tensorów na funkcje, kontrprzykład macierzy jednostkowej dowolnego rzędu, przypadek skończonych i pustych zbiorów; równoważność norm w skończonym wymiarze, zupełność i przypadek n=0. Sprawdzono dodatkowo obliczenie epsilon(u_N)=1 i pi(u_N)=N w przestrzeni Hilberta, dwuliniowość nad C, normalizację v_N; uwagę o rozróżnieniu topologii i, pi i epsilon oraz argument o skończenie wymiarowych nuklearnych przestrzeniach Banacha. Bez koniecznych korekt.

Zależności DT-16: DT-01/03/07/09/10 zgodne z raportem; DT-06 zmieniony z e3b0e34782710d3ab3c32b024c2680459382dbc4 na b85a2ebe6bcf18be1ad9e350c9f18b08c1ee6baa. Porównano stare i nowe źródło: zmieniono „mapa ... jest ciągła” na „odwzorowanie ... jest ciągłe” w dowodzie dotyczącym topologii słabej-*. Bez zmiany sensu matematycznego.
Zależności DT-17: DT-01/03/09/10/11, GT-07, AM2-12, ME-10, PDE-07 zgodne z raportem. DT-02 zmieniony z 641eb73f55994c6fb71fad389a2997d3c8ccc1de na 22df660b717037c6abeff910cf2d5fd72971acc2: „ciągłe jako mapa” -> „ciągłe jako odwzorowanie” w przypadku K pustego. Bez zmiany treści twierdzenia.
Zależności DT-18: DT-01/04/17 i AA-18 zgodne z raportem. Zmiany DT-02/06 nie naruszają treści wykorzystanych wyników.

Liczby etykiet / zwykłych / kwalifikowanych odsyłaczy zgodne z raportami: 10/25/0, 32/62/4, 23/27/1. Nie wykonano nowego pełnego testu resolvera. Historyczne bramki standardów 47319668978, 47322107428, 47324590552 oraz CI rozdziałów ponownie potwierdzone przez odczyt wyników Actions: success. Historyczne oględziny PDF na właściwych blobach udokumentowane w raportach. Nie oglądano nowego PDF.

Porównanie drzew z commitami odbiorowymi d9466e024ccbc09c2987c186567721385a8c647d, 7253f327974b3cf90cfbcb3dec7ee45f5c43747b, fb2c93266029f622cfe3655e4dddfbe684e0c50b wykazało ponadto zmieniony master DT (lokalne hiperłącza, zgodnie z raportem DT-13–15) i wczesne korekty terminologiczne DT-02/06. Brak podstaw do zerowania odbiorów E3/DG-01; aktualny CI i PDF całej książki po integracji pozostają otwarte. Brak zmian TeX i nowych przykładów. Następna partia DT-19–21.
