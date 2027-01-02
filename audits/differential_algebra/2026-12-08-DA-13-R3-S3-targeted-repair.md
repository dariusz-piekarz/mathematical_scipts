# DA-13 — uzupełniająca naprawa R3/S3

Punkt wyjścia ITER6: 9bfd853d179158a5b21a49e9ed46e3df0d7333a8.
Źródło: chapters/pl/differential_algebra/13-stopien-przestepnosci-rozniczkowej-i-wielomian-wymiaru-kolchina.tex.
Blob przed: b9382bdc38b623002dede3873b4e9584df576f3c.
Blob po: 2b960ffc91f2c8053b036f096ecc952dd4e25b9f.
Commit źródłowy: c245aca9da30c7bd4eacf75056742c48f99d4071.

Użytkownik potwierdził brak równoległych prac nad DA, więc naprawę wykonuje czat dotychczas prowadzący diagnostykę. Wprowadzono 16 celowanych zastąpień fragmentów. Wykorzystano wcześniejsze ustalenia DK-01 (A38, A39, B47–B51; raporty na gałęzi audit/da-dk01-full-text-2026-12-08), bez ponawiania pełnego odczytu diagnostycznego.

## Zmienione jednostki

| Jednostka | Kryterium | Naprawa |
|---|---|---|
| Wstęp | S3 | Jawny podmiot zdania o ciele generowanym przez pochodne: K⟨a⟩. |
| da:thm:diff-algebraic-finite-trdeg, dowód | S3, R3 | Typ P, r, formalne zmienne y^(r) i Y_j, określenie F oraz uzasadnienie zamknięcia F na derywację. |
| da:ex:diff-algebraic-rational | S3 | Formalna zmienna y, y'=Dy i typ ewaluacji. Rachunek niezmieniony. |
| da:def:kolchin-dimension-function | R3, S3 | Definicja również dla m=0, L^0={()}, E_r(())=K, h_()(r)=0. |
| da:thm:kolchin-filtration-comparison, sformułowanie i dowód | R3, S3 | Wspólne rozszerzenie L, długości m,k, przypadek k=0 z s=0 i zakres indeksów. |
| da:thm:kolchin-differential-trdeg, dowód | S3 | Typ i konwencja pustej rodziny C; c_ν∈E, N,j,s∈N_0, puste warunki dla N=0. |
| da:thm:kolchin-prime-realization-invariance, sformułowanie i dowód | S3 | Jawne R, ewaluacje, r∈N_0, f_a i f_b oraz kierunek f_b∘f_a^{-1}. |

## Kontrola statyczna i zakres rewalidacji

Porównanie pobranych tekstów obu blobów: kolejność 18 etykiet i 21 wystąpień ref identyczna; kolejność znaczników begin/end, label, ref identyczna. 4 z 8 bloków proof oraz 4 z 5 bloków przykładów są identyczne bajtowo. Nie zmieniano rachunków w poprawionym przykładzie. To kontrola zachowania struktury, nie wynik kompilacji.

Sprawdzić podczas stabilizacji przypadki pustego a i b oraz porównanie w przypadku E=K; wpływ rozszerzonej definicji funkcji wymiaru na sformułowania DA-13 i odsyłacze DA-14. W DA-14 zachować odrębny kontekst wielu derywacji. Brak nowego formalnego PASS dla R3, S3, E3 i DG-01; wcześniejsze dowody pozostają historyczne. Kolejny krok: czysty odczyt zmienionych jednostek, następnie druga stabilizacja i sceptyczny odbiór teorii oraz 1+1 zmienionego przykładu; uzupełnienie rejestrów i manifestu, odbiór techniczny na właściwym etapie. Nie zlecano CI, nie twierdzimy, że automatyczne wyzwalacze nie uruchomią się przy integracji.
