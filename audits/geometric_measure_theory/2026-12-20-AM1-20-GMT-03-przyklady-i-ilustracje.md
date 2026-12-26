# AM1-20 / GMT-03 — przykłady i oryginalne wykresy

Zakres zatwierdzony przez użytkownika: przykład Takagiego w AM1-20 oraz wspólny przykład konstrukcji Kocha i Sierpińskiego w GMT-03. Baza: `63bb321f9a27bb8dc16422762d1ed4d5da25dd82`. Nie zmieniano AM2-34 ani istniejących ilustracji Cantora.

| Rozdział | Kotwica | Blob wejścia | Blob wyjścia |
|---|---|---|---|
| AM1-20 | `prz:am1-20-takagi` | `2839b704e2d8d2138ff56fd04b32c1c19b8597c7` | `45054ab78470efcc9d10804ef313efccf7683a47` |
| GMT-03 | `prz:gmt-03-koch-sierpinski` | `71a6089d3274f84437d07ce9a27b30c133551129` | `ba1cd6323f90e26bb5aabdb9abc6eca9e16259a2` |

- **Odczyt naprawczy:** odróżniono przybliżenia Takagiego od funkcji granicznej, odcinkową konstrukcję Kocha od płatka oraz liczebność trójkątów na etapach od pola ich przecięcia. Dowód wymiaru odwołuje się do twierdzenia Hutchinsona, §5.3(1), po sprawdzeniu warunku zbioru otwartego.
- **Odczyt E3/DG-01 delty (direct_e3_review):** 2/2 przykłady. Zsumowano majorantę ogona, sprawdzono znikanie składników w punktach diadycznych oraz zmianę nachylenia na obu połówkach. Sprawdzono kontrakcję, skale podobieństw, wierzchołki i rozłączność wnętrz obrazów pomocniczego trójkąta Kocha, a także trzy jednokładności i sumę pól dla Sierpińskiego.
- **Odczyt S3/R3 delty:** dziedzina, skale i hipotezy przed użyciem; argument dla siecznych także przy końcach dziedziny; wymiar dotyczy zbioru granicznego, nie skończonych etapów. Sprawdzenie wsadowe: identyczne dane Plotly bajt w bajt po dekompresji, Takagi na całej siatce, wszystkie długości odcinków Kocha i przynależność wszystkich trójkątów Sierpińskiego do właściwego etapu.
- **Odbiór techniczny:** testy rejestracji zasobów (3/3), kontraktu przeglądarkowego (6/6) i kontrola rzeczywistego mechanizmu Reader w Chromium. Unikatowe kotwice i działające elementy sterujące wszystkich 3 wykresów: Takagi 1–10, Koch i Sierpiński 0–6, zamykanie iframe. Liczba unikatowych wpisów w rejestrach czytnika: 357.
- **PDF zakresowy:** dwa przebiegi dla każdego z dwóch rozdziałów z preambułami produkcyjnymi. Obejrzano AM1 strony 5–6, GMT strony 12–13. SHA-256: AM1 `6f1162630547b72e0da1e2e09c492903db0995f1dfb8d7b22d25b4606aa837f0`, GMT `935e6ae72f62e46db3ffe6016eb7d007a85ac08f5d55ea52cb9036013c1aa5e9`. Niezmienione odsyłacze GMT do osobnego tomu o mierze pozostają poza kompilacją zakresową.
- Nie nadano nowych statusów całym rozdziałom i nie ponowiono CI/PDF Atlasu poza zmienionym zakresem.

SHA-256 plików archiwalnych: Takagi `680438c8e7cef8c4f51449bc984297f5b48340eb4ac5a78e964923c906797090`, Koch `aca8ac017dc3b21c75e30ac573b3014069fab923aca289f775bb269d3af287ac`, Sierpiński `6ac5af0b618abe3c605f7615b631fb544f3315da06ddc03b9f45de48150032ef`.
